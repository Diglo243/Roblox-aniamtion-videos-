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


STATIC_EXPR = {"neutral"}
MOVING = {"rowboat", "boat", "car", "pod"}


def lint(shots):
    """Consistency checks: actors must ride moving props, sit on something, stay in frame, and act (not stay static)."""
    issues = []
    for s in shots:
        props = s.get("props", []); actors = s.get("actors", []); ids = {p.get("id") for p in props if p.get("id")}
        tag = f"shot {s['id']} (w={s['w']}, {s['dur']:.1f}s)"
        for p in props:
            if p["type"] in MOVING and (p.get("vx") or p.get("vy")) and actors and not (p.get("id") and any(a.get("on") == p["id"] for a in actors)):
                issues.append(f"{tag}: moving {p['type']} but no actor rides it (give the prop an id and the actor on=<id>)")
        for a in actors:
            if a.get("on") and a["on"] not in ids:
                issues.append(f"{tag}: actor {a['c']} on={a['on']} but no prop has that id")
            if a.get("sit") and not a.get("on") and s.get("bg") not in ("interior", "cell", "spotlight", "red", "dark", "war", "gold"):
                issues.append(f"{tag}: {a['c']} sits on nothing")
            x = a.get("x", 540)
            if not (a.get("enter") or a.get("to")) and not (40 <= x <= 1040):
                issues.append(f"{tag}: {a['c']} x={x} is off-screen")
        if s["dur"] > 2.2 and actors and all(a.get("expr", "neutral") in STATIC_EXPR and not (a.get("acts") or a.get("to") or a.get("poseAt") or a.get("exprAt") or a.get("enter") or a.get("walk")) for a in actors):
            issues.append(f"{tag}: long shot with only neutral, inactive actors — add acts/to/poseAt/exprAt")
        if s["dur"] > 2.8 and not (s.get("cam") or s.get("shake") or any(a.get("acts") or a.get("to") or a.get("poseAt") or a.get("enter") for a in actors)):
            issues.append(f"{tag}: long shot without any action — split it or add an action")
    for i in issues:
        print("[recap2d] LINT:", i)
    return issues


def check_sheet(d, out):
    """One row per shot: start / middle / end frames, to verify motion and continuity."""
    from PIL import Image
    fs = sorted(f for f in os.listdir(d) if f.endswith(".jpg"))
    shots = sorted({f.split("_")[1] for f in fs}); cw, chh = 180, 320
    per = 4; rows = (len(shots) + per - 1) // per
    im = Image.new("RGB", (per * 3 * cw + (per - 1) * 20, rows * chh), (20, 20, 20))
    for i, sid in enumerate(shots):
        for j, f in enumerate(sorted(x for x in fs if x.split("_")[1] == sid)):
            im.paste(Image.open(os.path.join(d, f)).resize((cw, chh)), ((i % per) * (3 * cw + 20) + j * cw, (i // per) * chh))
    im.save(out, quality=82); print("[recap2d] check sheet ->", out)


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
    if lint(shots) and "--strict" in sys.argv:
        sys.exit("[recap2d] lint failed (--strict)")
    json.dump(tl, open(os.path.join(work, "timeline.json"), "w"), ensure_ascii=False, indent=1)
    durs = [s["dur"] for s in shots]
    print(f"[recap2d] {len(shots)} shots, avg {np.mean(durs):.2f}s median {np.median(durs):.2f}s min {min(durs):.2f} max {max(durs):.2f}; "
          f"{len(shots) / duration * 60:.1f} cuts/min; {len(caps)} caption groups")
    if stills:
        sh(["node", os.path.join(HERE, "render.js"), os.path.join(work, "timeline.json"), "-", "--stills", os.path.join(work, "stills"), "--frames", "0.08,0.5,0.95"])
        check_sheet(os.path.join(work, "stills"), os.path.join(proj, "check_sheet.jpg"))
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
