#!/usr/bin/env python3
"""Illustrated 2D "explainer story" pipeline (flat vector style, karaoke captions).

    python3 director/flat_run.py projects/<name> [--from align|build|render|assemble] [--workers N] [--stills]

projects/<name>/input/   script.txt  +  voice-over (mp3/wav/m4a...)
projects/<name>/direction.json  (or direction.py that writes it): cast + scenes, each element synced
                                 on a word of the voice-over with "on": "mot" (see README)
projects/<name>/output/final_tiktok_video.mp4   (1080x1920, 30 fps, H.264 High + AAC)
"""
import argparse
import glob
import json
import os
import re
import shutil
import subprocess
import sys
import time
import unicodedata

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)

import audio_align  # noqa: E402
import flat_captions  # noqa: E402

FPS = 30
STAGES = ["align", "build", "render", "assemble"]
AUDIO_EXT = (".mp3", ".wav", ".m4a", ".aac", ".ogg", ".flac", ".opus")


def log(*a):
    print("[flat]", *a, flush=True)


def norm(w):
    w = unicodedata.normalize("NFD", w.lower().replace("’", "'").replace("œ", "oe").replace("æ", "ae"))
    return re.sub(r"[^a-z0-9']", "", "".join(c for c in w if unicodedata.category(c) != "Mn"))


def jdump(o, p):
    with open(p, "w", encoding="utf-8") as f:
        json.dump(o, f, indent=1, ensure_ascii=False)


class Words:
    """Find words / phrases of the voice-over and return their times."""

    def __init__(self, words):
        self.w = words
        self.n = [norm(x["word"]) for x in words]

    def find(self, phrase, start_idx=0, end_idx=None):
        m = re.match(r"^(.*?)#(\d+)$", phrase.strip())
        nth = 1
        if m:
            phrase, nth = m.group(1), int(m.group(2))
        toks = [norm(t) for t in re.split(r"[\s\-]+", phrase.replace("’", "'")) if norm(t)]
        if not toks:
            raise ValueError(f"empty cue {phrase!r}")
        end_idx = len(self.n) if end_idx is None else end_idx
        hits = 0
        for i in range(start_idx, len(self.n) - len(toks) + 1):
            if self.n[i:i + len(toks)] == toks:
                hits += 1
                if hits == nth:
                    return i
        # tolerant: allow the elision forms (l'immeuble vs immeuble)
        for i in range(start_idx, len(self.n)):
            if self.n[i].split("'")[-1] == toks[0].split("'")[-1]:
                return i
        raise ValueError(f"cue {phrase!r} not found in the voice-over text after word #{start_idx}")


def resolve(direction, timing):
    W = Words(timing["words"])
    dur = timing["duration"]
    scenes = direction["scenes"]
    # scene start word indexes
    idx = []
    cur = 0
    for k, sc in enumerate(scenes):
        if k == 0 and not sc.get("start"):
            idx.append(0)
            continue
        i = W.find(sc["start"], cur)
        idx.append(i)
        cur = i
    starts = [0.0] + [max(0.0, W.w[i]["start"] - 0.06) for i in idx[1:]]
    ends = starts[1:] + [dur]
    shots, sfx = [], []
    hud0 = direction.get("hud")
    for k, sc in enumerate(scenes):
        t0, t1 = starts[k], ends[k]
        f0, f1 = round(t0 * FPS), round(t1 * FPS)
        wi0 = idx[k]
        wi1 = idx[k + 1] if k + 1 < len(idx) else len(W.w)

        def at(el, key="on", default=0.0):
            if el.get(key) is None:
                return el.get("at", default) if key == "on" else el.get("until")
            v = el[key]
            if isinstance(v, (int, float)):
                return float(v)
            i = W.find(v, wi0)
            base = W.w[i]["end"] if el.get(key + "End") else W.w[i]["start"]
            return round(base - f0 / FPS + el.get("delay" if key == "on" else "offDelay", 0.0), 3)

        def conv(el):
            e = dict(el)
            e["at"] = max(0.0, at(el))
            u = at(el, "off")
            if u is not None:
                e["until"] = u
            for k2 in ("on", "off", "delay", "onEnd", "offEnd", "offDelay"):
                e.pop(k2, None)
            for k2 in ("circleOn", "crossOn"):
                if k2 in e:
                    e[k2.replace("On", "At")] = at({"on": e.pop(k2)})
            return e

        actors = []
        for a in sc.get("actors", []):
            a2 = conv(a)
            a2["changes"] = sorted((conv(c) for c in a.get("changes", [])), key=lambda c: c["at"])
            actors.append(a2)
        props = [conv(p) for p in sc.get("props", [])]
        tags = [conv(t) for t in sc.get("tags", [])]
        cams = [conv(c) for c in sc.get("cam", [])]
        fx = [conv(f) for f in sc.get("fx", [])]
        hud = sc.get("hud", hud0)
        if hud and hud0 and sc.get("hud") is not None:
            hud = dict(hud0, **sc["hud"])
        shot = {
            "id": f"s{k:02d}", "frames": f1 - f0, "duration": (f1 - f0) / FPS, "start": f0 / FPS, "end": f1 / FPS,
            "set": sc.get("set", "void"), "setOpts": sc.get("setOpts", {}), "night": sc.get("night", False),
            "actors": actors, "props": props, "tags": tags, "cam": cams, "fx": fx, "hud": hud,
            "drift": sc.get("drift", direction.get("drift", 0.012)), "tint": sc.get("tint"), "grey": sc.get("grey"),
            "vignette": sc.get("vignette", direction.get("vignette", 0.42)),
            "fadeIn": sc.get("fadeIn", 0), "fadeOut": sc.get("fadeOut", 0),
            "text": " ".join(w["display"] for w in W.w[wi0:wi1]),
        }
        shots.append(shot)
        # sound design: soft pops on labels, whoosh on scene changes, custom cues
        if direction.get("auto_sfx", True):
            if k > 0:
                sfx.append({"name": "whoosh", "t": shot["start"] - 0.12, "gain": -30})
            for el in tags + [p for p in props if p.get("at", 0) > 0.05]:
                if el.get("at", 0) > 0.02 or k > 0:
                    sfx.append({"name": "pop", "t": shot["start"] + el.get("at", 0), "gain": -27})
        for s in sc.get("sfx", []):
            sfx.append({"name": s["name"], "t": shot["start"] + max(0.0, at(s)), "gain": s.get("gain", -24), **({"dur": s["dur"]} if s.get("dur") else {})})
    return {"engine": "flat", "cast": direction.get("cast", {}), "shots": shots, "sfx": sfx}


def find_inputs(proj):
    files = sorted(glob.glob(os.path.join(proj, "input", "*")))
    script = next((f for f in files if f.lower().endswith((".txt", ".md"))), None)
    audio = next((f for f in files if f.lower().endswith(AUDIO_EXT)), None)
    if not script or not audio:
        sys.exit(f"need input/script.txt and a voice-over in {proj}/input")
    return script, audio


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("project")
    ap.add_argument("--from", dest="start", default="align", choices=STAGES)
    ap.add_argument("--to", dest="stop", default="assemble", choices=STAGES)
    ap.add_argument("--workers", type=int, default=4)
    ap.add_argument("--stills", action="store_true", help="render 2 stills per scene instead of video (fast preview)")
    args = ap.parse_args()
    proj = os.path.abspath(args.project)
    name = os.path.basename(proj.rstrip("/"))
    work = os.path.join(proj, "work")
    os.makedirs(work, exist_ok=True)
    os.makedirs(os.path.join(proj, "output"), exist_ok=True)
    script_p, audio_p = find_inputs(proj)
    stages = STAGES[STAGES.index(args.start): STAGES.index(args.stop) + 1]
    t_start = time.time()
    timing_p = os.path.join(work, "timing.json")
    sb_p = os.path.join(work, "storyboard.json")
    seg_dir = os.path.join(work, "shots")
    final_p = os.path.join(proj, "output", "final_tiktok_video.mp4")

    if "align" in stages:
        if not os.environ.get("WHISPER_MODEL"):
            try:
                import faster_whisper  # noqa: F401
                os.environ["WHISPER_MODEL"] = "small"
                os.environ.setdefault("WHISPER_LANG", "fr")
            except ImportError:
                pass
        log("1/4 aligning the voice-over on the script (", os.environ.get("WHISPER_MODEL") or "vad", ")")
        timing = audio_align.analyze(audio_p, open(script_p, encoding="utf-8").read())
        jdump(timing, timing_p)
        log(f"    duration={timing['duration']:.2f}s words={len(timing['words'])} method={timing['method']}")
    timing = json.load(open(timing_p))

    dpy = os.path.join(proj, "direction.py")
    djs = os.path.join(proj, "direction.json")
    if "build" in stages:
        if os.path.exists(dpy):
            subprocess.run([sys.executable, dpy], check=True, cwd=proj)
        direction = json.load(open(djs, encoding="utf-8"))
        sb = resolve(direction, timing)
        jdump(sb, sb_p)
        with open(os.path.join(work, "storyboard.txt"), "w", encoding="utf-8") as f:
            for s in sb["shots"]:
                f.write(f'{s["id"]} {s["start"]:6.2f}-{s["end"]:6.2f} {s["set"]:<10} tags={[t["text"] for t in s["tags"]]}\n      « {s["text"]} »\n')
        log(f"2/4 {len(sb['shots'])} scenes, {sum(len(s['tags']) for s in sb['shots'])} labels, {len(sb['sfx'])} sound cues")
    sb = json.load(open(sb_p))

    if "render" in stages:
        log(f"3/4 rendering {len(sb['shots'])} scenes (workers={args.workers})")
        cmd = ["node", os.path.join(HERE, "render.js"), sb_p, seg_dir, "--workers", str(args.workers), "--engine", "flat"]
        if args.stills:
            cmd.append("--stills")
        if subprocess.run(cmd, cwd=ROOT).returncode:
            sys.exit("render failed")
        if args.stills:
            sheet = os.path.join(work, "stills_sheet.jpg")
            subprocess.run(["ffmpeg", "-y", "-v", "error", "-pattern_type", "glob", "-i", os.path.join(seg_dir, "*_b.jpg"),
                            "-vf", "scale=216:-1,tile=8x4", "-frames:v", "1", sheet])
            log("    stills ->", seg_dir, "| sheet:", sheet)
            return

    if "assemble" in stages:
        log("4/4 assembling: scenes + karaoke captions + voice-over + sound design")
        direction = json.load(open(djs, encoding="utf-8")) if os.path.exists(djs) else {}
        ass, _ = flat_captions.build_ass(timing["words"], timing["duration"], direction.get("red_words", []), direction.get("captions"))
        open(os.path.join(work, "captions.ass"), "w", encoding="utf-8").write(ass)
        lst = os.path.join(work, "concat.txt")
        with open(lst, "w") as f:
            for s in sb["shots"]:
                f.write(f"file '{os.path.join(seg_dir, s['id'] + '.mp4')}'\n")
        raw = os.path.join(work, "video_raw.mp4")
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", raw], check=True)
        inputs = ["-i", raw, "-i", audio_p]
        afc = ""
        if sb.get("sfx"):
            import sfx as sfxmod
            bed = os.path.join(work, "sfx_bed.wav")
            sfxmod.render_bed(sb["sfx"], timing["duration"], bed, -26)
            inputs += ["-i", bed]
            afc = (";[1:a]aresample=48000,aformat=channel_layouts=stereo,asplit=2[vo][vsc];[2:a]aresample=48000,aformat=channel_layouts=stereo[fx];"
                   "[fx][vsc]sidechaincompress=threshold=0.02:ratio=4:attack=10:release=250:makeup=1[fxd];"
                   "[vo][fxd]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.95[a]")
        vf = f"ass=captions.ass:fontsdir={os.path.join(ROOT, 'assets', 'fonts')},format=yuv420p"
        cmd = ["ffmpeg", "-y", "-v", "error"] + inputs + ["-filter_complex", f"[0:v]{vf}[v]{afc}",
               "-map", "[v]", "-map", "[a]" if afc else "1:a:0", "-c:v", "libx264", "-preset", "slow", "-crf", "17",
               "-profile:v", "high", "-level", "4.2", "-r", "30", "-g", "60", "-pix_fmt", "yuv420p",
               "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-movflags", "+faststart", "-t", f"{timing['duration']:.3f}", final_p]
        subprocess.run(cmd, check=True, cwd=work)
        repo_out = os.path.join(ROOT, "output", name)
        os.makedirs(repo_out, exist_ok=True)
        shutil.copy2(final_p, os.path.join(repo_out, "final_tiktok_video.mp4"))
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", final_p, "-vf", "fps=1,scale=180:-1,tile=10x10", "-frames:v", "1",
                        os.path.join(work, "contact_sheet.jpg")])
        log("    ->", final_p)
    log(f"done in {time.time() - t_start:.0f}s")


if __name__ == "__main__":
    main()
