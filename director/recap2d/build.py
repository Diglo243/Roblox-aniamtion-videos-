#!/usr/bin/env python3
"""Recap-2D pipeline: voice-over + direction.py -> 1080x1920 TikTok video in the « Recap 2D » art direction.

usage: python3 director/recap2d/build.py projects/<p> [--stills] [--skip-render]

projects/<p>/input/voiceover.(mp3|wav|m4a)
projects/<p>/direction.py   SHOTS = [{"w": <first word index>, "bg": ..., "actors": [...], ...}, ...]
                            WORD_FIX = {index: "text" or ""}   (optional, fixes transcription)
projects/<p>/input/words.json word timings (auto-created with faster-whisper if WHISPER_MODEL is set)
"""
import json
import os
import re
import runpy
import subprocess
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))

SR = 48000


def sh(cmd):
    print("+", " ".join(cmd[:6]), "…" if len(cmd) > 6 else "")
    subprocess.run(cmd, check=True)


def probe_dur(p):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p],
                                capture_output=True, text=True).stdout)


def transcribe(audio, out):
    from faster_whisper import WhisperModel
    m = WhisperModel(os.environ["WHISPER_MODEL"], device="cpu", compute_type="int8")
    a = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", audio, "-ac", "1", "-ar", "16000", "-f", "f32le", "-"],
                                     capture_output=True).stdout, np.float32)
    segs, _ = m.transcribe(a, language="fr", word_timestamps=True, beam_size=5)
    words = [{"w": w.word.strip(), "s": w.start, "e": w.end} for s in segs for w in s.words]
    json.dump(words, open(out, "w"), ensure_ascii=False, indent=0)


def merge_words(raw, fixes):
    toks = []
    for i, w in enumerate(raw):
        txt = fixes.get(i, w["w"]) if fixes else w["w"]
        toks.append(dict(w, w=txt, i=i))
    out = []
    for t in toks:
        if t["w"] == "":
            continue
        if out and (t["w"].startswith("'") or t["w"].startswith("-") or t.get("join")):
            out[-1]["w"] += t["w"]; out[-1]["e"] = t["e"]; out[-1]["last"] = t["i"]; continue
        out.append(dict(t, first=t["i"], last=t["i"]))
    return out


def caption_groups(words, max_words=4, max_chars=17):
    groups, cur = [], []
    for k, w in enumerate(words):
        if cur:
            prev = cur[-1]
            chars = sum(len(x["w"]) + 1 for x in cur) + len(w["w"])
            if len(cur) >= max_words or re.search(r"[,.;:!?]$", prev["w"]) or w["s"] - prev["e"] > 0.45 or chars > max_chars + 6:
                groups.append(cur); cur = []
        cur.append(w)
    if cur:
        groups.append(cur)
    res = []
    for gi, g in enumerate(groups):
        t1 = groups[gi + 1][0]["s"] if gi + 1 < len(groups) else g[-1]["e"] + 0.6
        if t1 - g[-1]["e"] > 0.7:
            t1 = g[-1]["e"] + 0.45
        res.append({"t0": round(g[0]["s"] - 0.03, 3), "t1": round(t1 - 0.03, 3),
                    "words": [{"w": w["w"].upper(), "t": round(w["s"] - 0.03, 3)} for w in g]})
    return res


def main():
    proj = os.path.abspath(sys.argv[1]); stills = "--stills" in sys.argv
    work = os.path.join(proj, "work"); os.makedirs(work, exist_ok=True)
    inp = os.path.join(proj, "input")
    vo = next(os.path.join(inp, f) for f in sorted(os.listdir(inp)) if f.startswith("voiceover"))
    vdur = probe_dur(vo)
    wpath = os.path.join(inp, "words.json")
    if not os.path.exists(wpath):
        transcribe(vo, wpath)
    raw = json.load(open(wpath))
    d = runpy.run_path(os.path.join(proj, "direction.py"))
    words = merge_words(raw, d.get("WORD_FIX", {}))
    caps = caption_groups(words)
    start_of = {w["first"]: w["s"] for w in words}
    shots = []
    S = d["SHOTS"]
    duration = round(vdur + 0.35, 3)
    for k, s in enumerate(S):
        t0 = 0.0 if k == 0 else max(0.0, raw[s["w"]]["s"] - 0.06)
        shots.append(dict(s, id=k, t0=round(t0, 3)))
    for k, s in enumerate(shots):
        s["dur"] = round((shots[k + 1]["t0"] if k + 1 < len(shots) else duration) - s["t0"], 3)
    tl = {"duration": duration, "shots": shots, "captions": caps}
    json.dump(tl, open(os.path.join(work, "timeline.json"), "w"), ensure_ascii=False, indent=1)
    durs = [s["dur"] for s in shots]
    print(f"[recap2d] {len(shots)} shots, avg {np.mean(durs):.2f}s median {np.median(durs):.2f}s min {min(durs):.2f} max {max(durs):.2f}; "
          f"{len(shots) / duration * 60:.1f} cuts/min; {len(caps)} caption groups")
    if stills:
        sh(["node", os.path.join(HERE, "render.js"), os.path.join(work, "timeline.json"), "-", "--stills", os.path.join(work, "stills")])
        return
    silent = os.path.join(work, "video_silent.mp4")
    if "--skip-render" not in sys.argv:
        sh(["node", os.path.join(HERE, "render.js"), os.path.join(work, "timeline.json"), silent])
    # audio: the voice-over only (channel rule: no music, no sound effects), loudness-normalised for TikTok
    out_dir = os.path.join(proj, "output"); os.makedirs(out_dir, exist_ok=True)
    final = os.path.join(out_dir, "final_tiktok_video.mp4")
    sh(["ffmpeg", "-y", "-loglevel", "error", "-i", silent, "-i", vo,
        "-filter_complex", "[1:a]aresample=48000,loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000,aformat=channel_layouts=stereo[a]",
        "-map", "0:v", "-map", "[a]", "-c:v", "libx264", "-preset", "slow", "-crf", "18", "-profile:v", "high",
        "-pix_fmt", "yuv420p", "-r", "30", "-c:a", "aac", "-b:a", "192k", "-t", str(duration), "-movflags", "+faststart", final])
    os.makedirs(os.path.join(ROOT, "output", os.path.basename(proj)), exist_ok=True)
    sh(["cp", final, os.path.join(ROOT, "output", os.path.basename(proj), "final_tiktok_video.mp4")])
    # publication text (title + 4 hashtags + thumbnail prompt), required for every video
    title, tags = d.get("TITLE"), d.get("HASHTAGS", [])
    if not title or len(tags) != 4:
        print("[recap2d] WARNING: direction.py needs TITLE and exactly 4 HASHTAGS")
    else:
        txt = title + "\n\n" + " ".join(t if t.startswith("#") else "#" + t for t in tags) + "\n"
        if d.get("THUMB_PROMPT"):
            txt += "\nPrompt miniature TikTok (9:16) :\n" + d["THUMB_PROMPT"].strip() + "\n"
        else:
            print("[recap2d] WARNING: direction.py has no THUMB_PROMPT (thumbnail prompt)")
        for dst in (os.path.join(out_dir, "publication.txt"), os.path.join(ROOT, "output", os.path.basename(proj), "publication.txt")):
            open(dst, "w", encoding="utf-8").write(txt)
        print("[recap2d] publication.txt:\n" + txt)
    print("[recap2d] ->", final)


if __name__ == "__main__":
    main()
