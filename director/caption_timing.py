#!/usr/bin/env python3
"""Exact word timing read from the reference's burned-in captions (OCR).

When the voice-over comes from the reference video itself, its word-by-word captions say exactly when
each word is spoken. This reads them (tesseract, French) and re-times work/timing.json:

    python3 director/caption_timing.py projects/<p> [--y0 0.585 --y1 0.66]

Each caption event (a change in the caption band) is OCR'd, the OCR tokens are aligned on the script
words (difflib), every matched word takes the start time of its caption, the others are interpolated.
"""
import argparse
import difflib
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import unicodedata

import numpy as np
from PIL import Image, ImageFilter

FPS = 10


def norm(w):
    w = unicodedata.normalize("NFD", w.lower().replace("’", "'"))
    return re.sub(r"[^a-z0-9']", "", "".join(c for c in w if unicodedata.category(c) != "Mn"))


def caption_events(video, y0, y1):
    probe = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height", "-of", "csv=p=0", video],
                           capture_output=True, text=True).stdout.strip().split(",")
    W, H = int(probe[0]), int(probe[1])
    h = int((y1 - y0) * H)
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", video, "-vf", f"fps={FPS},crop={W}:{h}:0:{int(y0 * H)},format=gray", "-f", "rawvideo", "-"],
                         capture_output=True).stdout
    n = len(raw) // (W * h)
    fr = np.frombuffer(raw, np.uint8)[: n * W * h].reshape(n, h, W)
    events, prev = [], None
    for i in range(n):
        g = fr[i]
        dark = Image.fromarray(((g < 60) * 255).astype(np.uint8)).filter(ImageFilter.MaxFilter(11))
        m = (g > 228) & (np.asarray(dark) > 0)  # white letters inside their thick black outline
        if m.sum() < 120:
            prev = None
            continue
        if prev is not None and (m ^ prev).sum() < 0.3 * max(m.sum(), 1):
            continue
        prev = m
        events.append((i / FPS, m))
    return events, W, h


def ocr(mask, tmp):
    img = Image.fromarray(np.where(mask, 0, 255).astype(np.uint8)).resize((mask.shape[1] * 2, mask.shape[0] * 2))
    img.save(tmp)
    out = subprocess.run(["tesseract", tmp, "-", "-l", "fra", "--psm", "7"], capture_output=True, text=True).stdout
    return out.strip()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("project")
    ap.add_argument("--y0", type=float, default=0.585)
    ap.add_argument("--y1", type=float, default=0.66)
    a = ap.parse_args()
    if not shutil.which("tesseract"):
        sys.exit("caption_timing: tesseract not found (apt-get install tesseract-ocr tesseract-ocr-fra)")
    inp = os.path.join(a.project, "input")
    ref = next(os.path.join(inp, f) for f in sorted(os.listdir(inp)) if f.lower().endswith((".mp4", ".mov", ".webm")))
    tp = os.path.join(a.project, "work", "timing.json")
    timing = json.load(open(tp))
    words = timing["words"]
    events, _, _ = caption_events(ref, a.y0, a.y1)
    tmp = os.path.join(tempfile.mkdtemp(), "c.png")
    toks = []  # (normalized token, time)
    for t, m in events:
        for w in ocr(m, tmp).split():
            nw = norm(w)
            if nw:
                toks.append((nw, t))
    # collapse repeats of the same caption (a caption re-detected after a cut)
    ded = []
    for k, (w, t) in enumerate(toks):
        if ded and ded[-1][0] == w and t - ded[-1][1] < 0.8:
            continue
        ded.append((w, t))
    sw = [norm(w["word"]) for w in words]
    sm = difflib.SequenceMatcher(a=sw, b=[w for w, _ in ded], autojunk=False)
    times = [None] * len(words)
    for blk in sm.get_matching_blocks():
        for k in range(blk.size):
            times[blk.a + k] = ded[blk.b + k][1]
    # near-matches inside replaced spans (OCR typos): take them in order
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag == "replace":
            for k in range(i2 - i1):
                jj = j1 + round(k * (j2 - j1) / max(1, i2 - i1))
                if jj < j2 and difflib.SequenceMatcher(a=sw[i1 + k], b=ded[jj][0]).ratio() > 0.6:
                    times[i1 + k] = ded[jj][1]
    matched = sum(t is not None for t in times)
    # monotonic clean-up + interpolation (fall back on the audio alignment's spacing)
    # keep the longest non-decreasing chain of matched times (drops OCR mismatches)
    idx = [i for i, t in enumerate(times) if t is not None]
    best, prev = [1] * len(idx), [-1] * len(idx)
    for a_ in range(len(idx)):
        for b_ in range(max(0, a_ - 60), a_):
            if times[idx[b_]] <= times[idx[a_]] and best[b_] + 1 > best[a_]:
                best[a_], prev[a_] = best[b_] + 1, b_
    keep, k = set(), max(range(len(idx)), key=lambda q: best[q]) if idx else -1
    while k >= 0:
        keep.add(idx[k]); k = prev[k]
    for i in idx:
        if i not in keep:
            times[i] = None
    known = [i for i, t in enumerate(times) if t is not None]
    if not known:
        sys.exit("no caption matched")
    for i in range(len(words)):
        if times[i] is not None:
            continue
        lo = max([k for k in known if k < i], default=None)
        hi = min([k for k in known if k > i], default=None)
        if lo is None:
            times[i] = max(0.0, times[hi] - (words[hi]["start"] - words[i]["start"]))
        elif hi is None:
            times[i] = times[lo] + (words[i]["start"] - words[lo]["start"])
        else:
            a0, a1 = words[lo]["start"], words[hi]["start"]
            f = (words[i]["start"] - a0) / (a1 - a0) if a1 > a0 else (i - lo) / (hi - lo)
            times[i] = times[lo] + f * (times[hi] - times[lo])
    # words sharing one caption: spread them over the caption's duration
    i = 0
    while i < len(words):
        j = i
        while j + 1 < len(words) and abs(times[j + 1] - times[i]) < 1e-6:
            j += 1
        if j > i:
            nxt = times[j + 1] if j + 1 < len(words) else timing["duration"]
            span = min(nxt - times[i], 0.35 * (j - i + 1))
            for k in range(i, j + 1):
                times[k] = times[i] + span * (k - i) / (j - i + 1)
        i = j + 1
    for k, w in enumerate(words):
        w["start"] = round(times[k], 3)
        w["end"] = round(times[k + 1] if k + 1 < len(words) else min(timing["duration"], times[k] + 0.4), 3)
    timing["method"] = "reference-captions"
    json.dump(timing, open(tp, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    print(f"[captions] {len(events)} caption events, {len(ded)} OCR tokens, {matched}/{len(words)} script words matched -> {tp}")


if __name__ == "__main__":
    main()
