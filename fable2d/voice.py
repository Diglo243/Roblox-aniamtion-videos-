"""fable2d — voice-over + word timings.

* script.txt : the story. `*mots*` = keywords shown in gold; « … » = dialogue (italic captions);
  a blank line = a longer pause (paragraph). Captions are grouped automatically by clause.
* If input/voiceover.(mp3|wav|m4a) exists it is used untouched; otherwise a French voice is
  synthesised locally with Piper (sentence by sentence, with controlled pauses).
* Whisper (faster-whisper) gives word timestamps; the script's words are aligned onto them (DP), so
  captions show the script's exact text and land on the spoken word.
Output: work/voice.wav, work/timings.json
"""
import glob
import hashlib
import json
import os
import re
import subprocess
import sys
import unicodedata
import wave

import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
VOICES = os.environ.get("PIPER_VOICES", os.path.join(ROOT, "assets", "voices"))


def parse_script(txt):
    """-> list of tokens {text, hl, it, para} (punctuation kept on tokens, typographic spaces merged)."""
    toks, hl, it = [], False, False
    txt = re.sub(r"^\s*\[[^\]]*\]\s*$", "", txt, flags=re.M)  # stage directions like [Ruhiger Ton]
    txt = re.sub(r"\n\s*\n(\s*\n)+", "\n\n", txt)
    for pi, para in enumerate(re.split(r"\n\s*\n", txt.strip())):
        raw = para.replace("\n", " ").split()
        merged = []
        for r in raw:
            if r in ("«",) and True:
                merged.append(r); continue
            if r in ("»", ":", ";", "!", "?", "…") and merged:
                merged[-1] += ("\u00a0" if r != "…" else "") + r; continue
            if merged and merged[-1] == "«":
                merged[-1] = "«\u00a0" + r; continue
            merged.append(r)
        force = False
        for j, r in enumerate(merged):
            if r == "|":  # manual caption break
                force = True
                continue
            word = r
            starts_q = "«" in word
            if starts_q:
                it = True
            core = word.lstrip("«\u00a0")
            if core.startswith("*"):
                hl = True
            tok_hl = hl
            if "*" in core[1:] or (core.startswith("*") is False and "*" in core):
                hl = False
            word = word.replace("*", "")
            toks.append({"text": word, "hl": tok_hl, "it": it, "para": pi, "pfirst": j == 0, "force": force})
            force = False
            if "»" in word:
                it = False
    return toks


def norm(w):
    w = unicodedata.normalize("NFD", w.lower())
    w = "".join(c for c in w if unicodedata.category(c) != "Mn")
    return re.sub(r"[^a-z0-9']", "", w.replace("’", "'"))


def sentences(toks):
    """split tokens into TTS chunks: (text, pause_after)."""
    out, cur = [], []
    for i, t in enumerate(toks):
        cur.append(t["text"].replace("\u00a0", " "))
        nxt = toks[i + 1] if i + 1 < len(toks) else None
        end = re.search(r"[.!?…]\s*»?$", t["text"]) or (nxt and nxt["para"] != t["para"]) or nxt is None
        colon = t["text"].endswith(":")
        if end or colon:
            pause = 0.75 if (nxt is None or nxt["para"] != t["para"]) else (0.32 if colon else 0.42)
            out.append((" ".join(cur), pause))
            cur = []
    return out


def tts(toks, out_wav, voice="fr_FR-tom-medium", length_scale=1.0):
    from piper import PiperVoice, SynthesisConfig
    model = os.path.join(VOICES, voice + ".onnx")
    v = PiperVoice.load(model)
    sr = v.config.sample_rate
    cfg = SynthesisConfig(length_scale=length_scale, noise_scale=0.6, noise_w_scale=0.75)
    pcm = [np.zeros(int(0.25 * sr), np.int16)]
    for text, pause in sentences(toks):
        text = text.replace("«", "").replace("»", "").replace("*", "").strip()
        audio = b"".join(ch.audio_int16_bytes for ch in v.synthesize(text, cfg))
        pcm.append(np.frombuffer(audio, np.int16))
        pcm.append(np.zeros(int(pause * sr), np.int16))
    x = np.concatenate(pcm)
    with wave.open(out_wav, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes(x.tobytes())


def whisper_words(wav, model="small", lang="fr"):
    from faster_whisper import WhisperModel
    a = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", wav, "-ac", "1", "-ar", "16000", "-f", "f32le", "-"],
                                     capture_output=True, check=True).stdout, np.float32)
    m = WhisperModel(model, device="cpu", compute_type="int8")
    segs, _ = m.transcribe(a, language=lang, word_timestamps=True, vad_filter=False)
    return [{"w": norm(w.word), "t0": w.start, "t1": w.end} for s in segs for w in s.words if norm(w.word)]


def sim(a, b):
    if a == b:
        return 1.0
    if not a or not b:
        return 0.0
    # cheap similarity: common prefix + length ratio
    p = 0
    while p < min(len(a), len(b)) and a[p] == b[p]:
        p += 1
    return 0.8 * p / max(len(a), len(b))


def align(toks, rec):
    """DP alignment of script tokens onto recognised words -> t0/t1 per token (interpolated if unmatched)."""
    S = [norm(t["text"]) for t in toks]
    n, m = len(S), len(rec)
    INF = 1e9
    D = np.full((n + 1, m + 1), INF); D[0, :] = np.arange(m + 1) * 0.6; D[:, 0] = np.arange(n + 1) * 0.6
    B = np.zeros((n + 1, m + 1), np.int8)
    for i in range(1, n + 1):
        for j in range(1, m + 1):
            c = [D[i - 1, j - 1] + (1 - sim(S[i - 1], rec[j - 1]["w"])) * 1.2, D[i - 1, j] + 0.6, D[i, j - 1] + 0.6]
            k = int(np.argmin(c)); D[i, j] = c[k]; B[i, j] = k
    i, j, match = n, m, {}
    while i > 0 and j > 0:
        k = B[i, j]
        if k == 0:
            if sim(S[i - 1], rec[j - 1]["w"]) > 0.3:
                match[i - 1] = rec[j - 1]
            i, j = i - 1, j - 1
        elif k == 1:
            i -= 1
        else:
            j -= 1
    # fill timings
    for i, t in enumerate(toks):
        if i in match:
            t["t0"], t["t1"] = float(match[i]["t0"]), float(match[i]["t1"])
    known = [i for i in range(n) if "t0" in toks[i]]
    for i in range(n):
        if "t0" in toks[i]:
            continue
        prv = max([k for k in known if k < i], default=None)
        nxt = min([k for k in known if k > i], default=None)
        a = toks[prv]["t1"] if prv is not None else 0.2
        b = toks[nxt]["t0"] if nxt is not None else a + 0.4 * (n - i)
        span = list(range((prv + 1) if prv is not None else 0, nxt if nxt is not None else n))
        L = sum(max(2, len(toks[k]["text"])) for k in span)
        acc = a
        for k in span:
            d = (b - a) * max(2, len(toks[k]["text"])) / max(L, 1)
            toks[k]["t0"], toks[k]["t1"] = acc, acc + d
            acc += d
    return toks


def group(toks, max_words=14, max_chars=80):
    cur_w, cur_c = 0, 0
    for i, t in enumerate(toks):
        prev = toks[i - 1] if i else None
        brk = i == 0
        if prev is not None:
            if re.search(r"[.!?…:]\s*»?$", prev["text"]) or prev["para"] != t["para"]:
                brk = True
            elif t.get("force"):
                brk = True
            elif "«" in t["text"] and cur_w > 0:
                brk = True
            elif cur_w >= max_words or cur_c + len(t["text"]) > max_chars:
                brk = True
            elif prev["text"].endswith(",") and cur_w >= 6:
                rest = 0
                for u in toks[i:]:
                    rest += 1
                    if re.search(r"[.!?…:]\s*»?$", u["text"]) or u["para"] != t["para"]:
                        break
                brk = rest >= 4
        if brk:
            cur_w, cur_c = 0, 0
        t["brk"] = brk
        cur_w += 1
        cur_c += len(t["text"]) + 1
    return toks


def wav_duration(p):
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p], capture_output=True, text=True).stdout
    return float(out.strip())


def main(proj, voice="fr_FR-tom-medium", length_scale=1.0):
    work = os.path.join(proj, "work"); os.makedirs(work, exist_ok=True)
    toks = parse_script(open(os.path.join(proj, "script.txt"), encoding="utf-8").read())
    vo = [p for p in glob.glob(os.path.join(proj, "input", "voiceover.*"))]
    wav = os.path.join(work, "voice.wav")
    cache = os.path.join(work, "whisper.json")
    script_sig = hashlib.sha1(open(os.path.join(proj, "script.txt"), encoding="utf-8").read().replace("*", "").encode()).hexdigest()
    sig_path = os.path.join(work, "voice.sig")
    fresh = os.path.exists(wav) and os.path.exists(sig_path) and open(sig_path).read() == script_sig + str(vo) and os.environ.get("REDO_VOICE") != "1"
    if fresh:
        print("[voice] reusing", wav)
    elif vo:
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", vo[0], "-ac", "1", "-ar", "48000", wav], check=True)
        print("[voice] using provided voice-over", vo[0])
    else:
        tts(toks, wav, voice, length_scale)
        print("[voice] synthesised with Piper", voice)
    if fresh and os.path.exists(cache):
        rec = json.load(open(cache))
    else:
        lang = open(os.path.join(proj, "lang.txt")).read().strip() if os.path.exists(os.path.join(proj, "lang.txt")) else "fr"
        rec = whisper_words(wav, lang=lang)
        json.dump(rec, open(cache, "w"))
    open(sig_path, "w").write(script_sig + str(vo))
    toks = group(align(toks, rec))
    dur = wav_duration(wav)
    words = [{k: t[k] for k in ("text", "t0", "t1", "hl", "it", "brk")} for t in toks]
    json.dump({"duration": round(dur + 1.0, 3), "voice_duration": dur, "words": words}, open(os.path.join(work, "timings.json"), "w"), ensure_ascii=False, indent=1)
    with open(os.path.join(work, "timings.txt"), "w") as f:
        for w in words:
            f.write(f"{'|' if w['brk'] else ' '} {w['t0']:6.2f} {w['t1']:6.2f} {'*' if w['hl'] else ' '} {w['text']}\n")
    print(f"[voice] {len(words)} words, {dur:.1f}s, {sum(1 for w in words if w['brk'])} caption groups")


if __name__ == "__main__":
    main(sys.argv[1], *(sys.argv[2:3]))
