"""Voice-over analysis: transcription with word-level timestamps.

Pipeline
  1. decode the audio to 16 kHz mono (ffmpeg)
  2. Silero VAD cuts it into speech chunks (<= 24 s, split on the longest inner pause)
  3. NVIDIA Parakeet TDT 0.6B v3 (sherpa-onnx, 25 European languages, FR + EN included)
     transcribes each chunk with punctuation, casing and token timestamps
  4. tokens are merged into words; each word gets start / end; sentences are split on . ! ? …
  5. per-word loudness + pause after each word are measured (used for emphasis and cut points)

Output (transcript.json)
  { "duration", "language", "text",
    "words":     [{"i", "w" (as spoken, with punctuation), "norm" (lowercase, no punctuation),
                   "s", "e", "pause_after", "loud"}],
    "sentences": [{"i", "text", "s", "e", "w0", "w1"}] }

Models live in $STUDIO2D_MODELS (default ~/models or /home/user/models), see studio2d/setup_models.sh.
"""
import json
import os
import re
import subprocess
import sys
import unicodedata

import numpy as np

SR = 16000
MODEL_DIRS = [os.environ.get("STUDIO2D_MODELS", ""), "/home/user/models", os.path.expanduser("~/models")]


def _model_dir():
    for d in MODEL_DIRS:
        if d and os.path.isdir(os.path.join(d, "sherpa-onnx-nemo-parakeet-tdt-0.6b-v3-int8")):
            return d
    raise SystemExit("ASR models not found: run studio2d/setup_models.sh")


def load_pcm(path):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-ac", "1", "-ar", str(SR), "-f", "s16le", "-"],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, dtype=np.int16).astype(np.float32) / 32768.0


def speech_chunks(x, md, max_len=24.0):
    import sherpa_onnx
    cfg = sherpa_onnx.VadModelConfig()
    cfg.silero_vad.model = os.path.join(md, "silero_vad.onnx")
    cfg.silero_vad.min_silence_duration = 0.25
    cfg.silero_vad.min_speech_duration = 0.1
    cfg.silero_vad.max_speech_duration = max_len
    cfg.sample_rate = SR
    vad = sherpa_onnx.VoiceActivityDetector(cfg, buffer_size_in_seconds=600)
    win = cfg.silero_vad.window_size
    segs = []
    for i in range(0, len(x), win):
        vad.accept_waveform(x[i:i + win])
        while not vad.empty():
            segs.append((vad.front.start / SR, (vad.front.start + len(vad.front.samples)) / SR))
            vad.pop()
    vad.flush()
    while not vad.empty():
        segs.append((vad.front.start / SR, (vad.front.start + len(vad.front.samples)) / SR))
        vad.pop()
    # merge short gaps into chunks of <= max_len, keep 0.15 s of padding
    chunks = []
    for s, e in segs:
        s, e = max(0.0, s - 0.15), min(len(x) / SR, e + 0.15)
        if chunks and e - chunks[-1][0] <= max_len and s - chunks[-1][1] < 1.5:
            chunks[-1][1] = e
        else:
            chunks.append([s, e])
    return chunks or [[0.0, len(x) / SR]]


def recognizer(md):
    import sherpa_onnx
    p = os.path.join(md, "sherpa-onnx-nemo-parakeet-tdt-0.6b-v3-int8") + "/"
    return sherpa_onnx.OfflineRecognizer.from_transducer(
        encoder=p + "encoder.int8.onnx", decoder=p + "decoder.int8.onnx", joiner=p + "joiner.int8.onnx",
        tokens=p + "tokens.txt", model_type="nemo_transducer", num_threads=os.cpu_count() or 4)


def whisper_recognizer(md, language=""):
    import sherpa_onnx
    p = os.path.join(md, "sherpa-onnx-whisper-turbo") + "/"
    if not os.path.isdir(p):
        return None
    return sherpa_onnx.OfflineRecognizer.from_whisper(
        encoder=p + "turbo-encoder.int8.onnx", decoder=p + "turbo-decoder.int8.onnx", tokens=p + "turbo-tokens.txt",
        language=language, task="transcribe", num_threads=os.cpu_count() or 4)


def fuse(timed, text_words):
    """Give the spelling of `text_words` (reference text: script or Whisper) the timing of `timed`
    (Parakeet words with s/e). difflib alignment on normalised forms; inserted words take the gap
    between their neighbours (or share the neighbours' time)."""
    import difflib
    merged = []  # standalone punctuation (« » ? …) sticks to its neighbour, never a caption of its own
    for w in text_words:
        if not norm(w) and merged:
            merged[-1] = merged[-1] + ("" if w in ("»", ".", ",") else " ") + w if w != "«" else merged[-1]
            if w == "«":
                merged.append("«")
        elif merged and merged[-1] == "«":
            merged[-1] = "« " + w
        else:
            merged.append(w)
    text_words = merged
    a = [norm(w["w"]) for w in timed]
    b = [norm(w) for w in text_words]
    out = []
    sm = difflib.SequenceMatcher(a=a, b=b, autojunk=False)
    for op, i0, i1, j0, j1 in sm.get_opcodes():
        if op == "equal":
            for k in range(i1 - i0):
                out.append({"w": text_words[j0 + k], "s": timed[i0 + k]["s"], "e": timed[i0 + k]["e"]})
        elif op == "delete":
            continue
        else:
            if i1 > i0:
                s, e = timed[i0]["s"], timed[i1 - 1]["e"]
                if j1 - j0 > i1 - i0 and i1 < len(timed):  # more words than the ASR heard: use the silence after
                    e = max(e, min(timed[i1]["s"] - 0.05, e + 0.32 * (j1 - j0 - (i1 - i0))))
            else:
                s = timed[i0 - 1]["e"] if i0 > 0 else 0.0
                e = timed[i0]["s"] if i0 < len(timed) else s + 0.3 * (j1 - j0)
                if e - s < 0.12 * (j1 - j0):  # no room: borrow from the neighbours
                    if i0 > 0:
                        s = (timed[i0 - 1]["s"] + timed[i0 - 1]["e"]) / 2
                        out[-1]["e"] = s if out else s
                    if i0 < len(timed):
                        e = max(e, (timed[i0]["s"] + timed[i0]["e"]) / 2)
            lens = [max(1, len(norm(w))) for w in text_words[j0:j1]]
            tot, acc = sum(lens), 0
            for k, L in enumerate(lens):
                ws = s + (e - s) * acc / tot
                acc += L
                out.append({"w": text_words[j0 + k], "s": ws, "e": s + (e - s) * acc / tot})
    for k in range(1, len(out)):  # keep monotonic
        out[k]["s"] = max(out[k]["s"], out[k - 1]["s"] + 0.04)
        out[k]["e"] = max(out[k]["e"], out[k]["s"] + 0.08)
    return out


def norm(w):
    w = w.lower().replace("’", "'")
    w = re.sub(r"[^\w'\-]+", "", w, flags=re.UNICODE)
    return w.strip("'-")


def detect_language(text):
    t = " " + text.lower() + " "
    fr = sum(t.count(f" {w} ") for w in ("le", "la", "les", "et", "est", "une", "des", "il", "elle", "que", "pas", "vous", "qui", "c'est", "je", "tu"))
    en = sum(t.count(f" {w} ") for w in ("the", "and", "is", "a", "he", "she", "you", "that", "it", "they", "to", "of", "her", "his"))
    de = sum(t.count(f" {w} ") for w in ("der", "die", "das", "und", "ist", "nicht", "er", "sie", "ich", "du", "dich", "dass", "ein", "eine", "mit", "auf"))
    best = max(("fr", fr), ("en", en), ("de", de), key=lambda kv: kv[1])
    return best[0]


def transcribe(audio_path, script_text=None, use_whisper=True):
    md = _model_dir()
    x = load_pcm(audio_path)
    dur = len(x) / SR
    rec = recognizer(md)
    wrec = whisper_recognizer(md) if (use_whisper and not script_text) else None
    words, whisper_words = [], []
    for cs, ce in speech_chunks(x, md):
        if wrec is not None:
            st = wrec.create_stream()
            st.accept_waveform(SR, x[int(cs * SR):int(ce * SR)])
            wrec.decode_stream(st)
            whisper_words += st.result.text.split()
        st = rec.create_stream()
        st.accept_waveform(SR, x[int(cs * SR):int(ce * SR)])
        rec.decode_stream(st)
        r = st.result
        toks, ts = list(r.tokens), list(r.timestamps)
        durs = list(getattr(r, "durations", []) or [])
        cur = None
        for k, (tok, t) in enumerate(zip(toks, ts)):
            t = cs + float(t)
            tend = t + (float(durs[k]) if k < len(durs) and durs[k] > 0 else 0.08)
            if tok.startswith(" ") or tok.startswith("▁") or cur is None:
                if cur:
                    words.append(cur)
                cur = {"w": tok.strip(" ▁"), "s": t, "e": tend}
            else:
                # punctuation tokens attach to the previous word without extending its time
                if re.fullmatch(r"[\.,!?;:…\"»«)]+", tok):
                    cur["w"] += tok
                else:
                    cur["w"] += tok
                    cur["e"] = max(cur["e"], tend)
        if cur:
            words.append(cur)
    words = [w for w in words if w["w"].strip()]
    method = "parakeet"
    ref_words = script_text.split() if script_text else whisper_words
    if ref_words:
        n_p, n_r = len(words), len(ref_words)
        # a reference that differs wildly (hallucination / wrong file) is ignored
        if abs(n_p - n_r) <= max(3, 0.12 * n_p):
            words = fuse(words, ref_words)
            method = "parakeet+" + ("script" if script_text else "whisper")
    # word end = min(next start, end estimate); minimum length 0.12 s
    for k, w in enumerate(words):
        nxt = words[k + 1]["s"] if k + 1 < len(words) else dur
        w["e"] = min(max(w["e"], w["s"] + 0.12), nxt) if nxt > w["s"] else w["s"] + 0.12
        w["pause_after"] = round(max(0.0, nxt - w["e"]), 3)
    # loudness per word (relative dB)
    for w in words:
        seg = x[int(w["s"] * SR):max(int(w["e"] * SR), int(w["s"] * SR) + 160)]
        w["loud"] = float(20 * np.log10(np.sqrt(np.mean(seg ** 2)) + 1e-6))
    if words:
        ref = np.median([w["loud"] for w in words])
        for w in words:
            w["loud"] = round(w["loud"] - ref, 2)
    out_words = []
    for k, w in enumerate(words):
        out_words.append({"i": k, "w": w["w"], "norm": norm(w["w"]), "s": round(w["s"], 3), "e": round(w["e"], 3),
                          "pause_after": w["pause_after"], "loud": w["loud"]})
    sentences, w0 = [], 0
    for k, w in enumerate(out_words):
        end = re.search(r"[\.!?…]+[\"»]?$", w["w"]) or k == len(out_words) - 1
        if end:
            ws = out_words[w0:k + 1]
            sentences.append({"i": len(sentences), "text": " ".join(v["w"] for v in ws), "s": ws[0]["s"], "e": ws[-1]["e"],
                              "w0": w0, "w1": k})
            w0 = k + 1
    text = " ".join(w["w"] for w in out_words)
    return {"audio": os.path.abspath(audio_path), "method": method, "duration": round(dur, 3), "language": detect_language(text),
            "text": text, "words": out_words, "sentences": sentences}


def main():
    if len(sys.argv) < 3:
        print("usage: python3 -m studio2d.audio.transcribe <audio> <out.json> [script.txt]")
        sys.exit(1)
    script = None
    if len(sys.argv) > 3 and os.path.exists(sys.argv[3]):
        script = open(sys.argv[3], encoding="utf-8").read()
    t = transcribe(sys.argv[1], script)
    os.makedirs(os.path.dirname(os.path.abspath(sys.argv[2])), exist_ok=True)
    json.dump(t, open(sys.argv[2], "w"), ensure_ascii=False, indent=1)
    print(f"[transcribe] {t['duration']:.1f}s  {len(t['words'])} words  {len(t['sentences'])} sentences  lang={t['language']}  ({t['method']})")
    for s in t["sentences"]:
        print(f"  {s['s']:6.2f}-{s['e']:6.2f}  {s['text']}")


if __name__ == "__main__":
    main()
