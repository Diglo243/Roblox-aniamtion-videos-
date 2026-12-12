#!/usr/bin/env python3
"""Word-level alignment of a script on its voice-over.
Whisper (faster-whisper, local) gives timed words; the script's own words are matched onto them
(sequence alignment on normalised spellings), unmatched script words are interpolated.
Output: list of sentences [{text, start, end, words:[{w, start, end}]}]  (script spelling kept).
"""
import difflib, json, os, re, subprocess, sys, unicodedata
import numpy as np


def norm(w):
    w = unicodedata.normalize("NFD", w.lower())
    w = "".join(c for c in w if unicodedata.category(c) != "Mn")
    return re.sub(r"[^a-z0-9]", "", w)


def tokenize(script):
    sents = []
    for line in [l.strip() for l in script.splitlines() if l.strip()]:
        # split a line into sentences on . ! ? followed by space + capital
        for s in re.split(r"(?<=[.!?…»])\s+(?=[A-ZÀ-Ü«])", line):
            words = [w for w in re.findall(r"«\s*[^\s]+|[^\s«»]+(?:\s*»)?|[«»]", s) if norm(w) or w in "«»"]
            words = [w for w in words if norm(w)]
            sents.append({"text": s, "words": words})
    return sents


def load_audio(path):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-ac", "1", "-ar", "16000", "-f", "s16le", "-"],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.int16).astype(np.float32) / 32768


def whisper_words(audio, model="small", prompt=None):
    from faster_whisper import WhisperModel
    m = WhisperModel(model, device="cpu", compute_type="int8")
    segs, _ = m.transcribe(audio, language="fr", word_timestamps=True, initial_prompt=prompt)
    out = []
    for s in segs:
        for w in s.words:
            for piece in w.word.split():
                if out and piece[0] in "'’-" and len(piece) > 1:
                    st, _, prev = out[-1]
                    out[-1] = (st, w.end, prev + piece)
                else:
                    out.append((w.start, w.end, piece))
    return out


def align(script, audio_path, model="small"):
    audio = load_audio(audio_path)
    dur = len(audio) / 16000
    sents = tokenize(script)
    flat = [(si, w) for si, s in enumerate(sents) for w in s["words"]]
    hyp = whisper_words(audio, model)
    a = [norm(w) for _, w in flat]
    b = [norm(w[2]) for w in hyp]
    times = [None] * len(flat)
    sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag == "equal":
            for k in range(i2 - i1):
                times[i1 + k] = (hyp[j1 + k][0], hyp[j1 + k][1])
        elif tag == "replace":
            t0, t1 = hyp[j1][0], hyp[j2 - 1][1]
            n = i2 - i1
            for k in range(n):
                times[i1 + k] = (t0 + (t1 - t0) * k / n, t0 + (t1 - t0) * (k + 1) / n)
    # interpolate the gaps
    known = [i for i, t in enumerate(times) if t]
    for i in range(len(times)):
        if times[i] is None:
            prv = max([k for k in known if k < i], default=None)
            nxt = min([k for k in known if k > i], default=None)
            t0 = times[prv][1] if prv is not None else 0.0
            t1 = times[nxt][0] if nxt is not None else dur
            lo = prv if prv is not None else -1
            hi = nxt if nxt is not None else len(times)
            n = hi - lo - 1
            k = i - lo - 1
            times[i] = (t0 + (t1 - t0) * k / n, t0 + (t1 - t0) * (k + 1) / n)
    # monotonic
    for i in range(1, len(times)):
        if times[i][0] < times[i - 1][0]:
            times[i] = (times[i - 1][1], max(times[i][1], times[i - 1][1] + 0.05))
    out = [{"text": s["text"], "words": []} for s in sents]
    for (si, w), t in zip(flat, times):
        out[si]["words"].append({"w": w, "start": round(t[0], 3), "end": round(t[1], 3)})
    for s in out:
        s["start"], s["end"] = s["words"][0]["start"], s["words"][-1]["end"]
    matched = sum(1 for op in sm.get_opcodes() if op[0] == "equal" for _ in range(op[2] - op[1]))
    return {"duration": round(dur, 3), "match": round(matched / max(1, len(flat)), 3), "sentences": out}


if __name__ == "__main__":
    r = align(open(sys.argv[1], encoding="utf-8").read(), sys.argv[2])
    json.dump(r, open(sys.argv[3], "w"), ensure_ascii=False, indent=1)
    print("match", r["match"], "dur", r["duration"], "sentences", len(r["sentences"]))
