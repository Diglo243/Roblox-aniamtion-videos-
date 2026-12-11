"""Production entry point.

    python3 -m studio2d.run projects2d/<name>                 # full production
    python3 -m studio2d.run projects2d/<name> --preview 1.2,5,9.5   # stills for review
    python3 -m studio2d.run projects2d/<name> --sheet          # one still per shot (contact sheet)
    python3 -m studio2d.run projects2d/<name> --range 10-20    # render a time range only

Project layout
    input/voiceover.(wav|mp3|m4a)   the voice-over (never modified)
    input/script.txt                optional: exact text (fixes spelling of the transcription)
    storyboard.py                   def build(S): ... (shots timed on the spoken words)
    work/transcript.json            words + timings (auto)
    work/shots.txt                  readable shot list (auto)
    output/final.mp4                1080x1920, 30 fps, H.264 High + AAC 192k
"""
import argparse
import glob
import hashlib
import importlib.util
import json
import multiprocessing as mp
import os
import shutil
import subprocess
import sys
import time

import numpy as np

from .story import Story
from .render.gfx import W, H, FPS

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STORY = None


def find_voice(proj):
    for ext in ("wav", "mp3", "m4a", "aac", "flac", "ogg", "mp4", "mov", "webm"):
        c = glob.glob(os.path.join(proj, "input", f"*.{ext}"))
        c = [x for x in c if "reference" not in os.path.basename(x)]
        if c:
            return sorted(c)[0]
    raise SystemExit(f"no voice-over found in {proj}/input/")


def file_hash(p):
    h = hashlib.md5()
    with open(p, "rb") as f:
        h.update(f.read())
    return h.hexdigest()


def get_transcript(proj, voice):
    work = os.path.join(proj, "work")
    os.makedirs(work, exist_ok=True)
    tp = os.path.join(work, "transcript.json")
    script = os.path.join(proj, "input", "script.txt")
    key = file_hash(voice) + (file_hash(script) if os.path.exists(script) else "")
    if os.path.exists(tp):
        t = json.load(open(tp))
        if t.get("key") == key:
            return t
    from .audio.transcribe import transcribe
    print("[1/5] transcription …")
    t = transcribe(voice, open(script, encoding="utf-8").read() if os.path.exists(script) else None)
    t["key"] = key
    json.dump(t, open(tp, "w"), ensure_ascii=False, indent=1)
    with open(os.path.join(work, "transcript.txt"), "w") as f:
        for s in t["sentences"]:
            f.write(f"{s['s']:7.2f} – {s['e']:7.2f}  {s['text']}\n")
    print(f"      {t['duration']:.1f}s · {len(t['words'])} mots · {len(t['sentences'])} phrases · {t['method']}")
    return t


def load_story(proj, transcript):
    sb = os.path.join(proj, "storyboard.py")
    if not os.path.exists(sb):
        from .planning.autoplan import write_draft
        write_draft(transcript, sb)
        print(f"[!] no storyboard.py: an automatic draft was written to {sb}")
    spec = importlib.util.spec_from_file_location("storyboard", sb)
    mod = importlib.util.module_from_spec(spec)
    sys.path.insert(0, ROOT)
    spec.loader.exec_module(mod)
    S = Story(transcript)
    mod.build(S)
    S.finalize()
    write_shotlist(S, os.path.join(proj, "work", "shots.txt"))
    return S


def write_shotlist(S, path):
    with open(path, "w") as f:
        for sh in S.shots:
            words = " ".join(w["w"] for w in S.words if sh.t0 <= w["s"] < sh.t1)
            f.write(f"#{sh.idx:02d} {sh.t0:6.2f}-{sh.t1:6.2f} ({sh.t1 - sh.t0:4.2f}s) [{sh.trans:5s}] {sh.setname}/{sh.mood:7s} "
                    f"cam={sh.camspec.get('preset', 'medium'):12s} acts={len(sh.acts)} ui={len(sh.overlays)} | {words}\n")
        d = np.array([sh.t1 - sh.t0 for sh in S.shots])
        f.write(f"\nshots {len(d)}  mean {d.mean():.2f}s  median {np.median(d):.2f}s  min {d.min():.2f}  max {d.max():.2f}  "
                f"cuts/min {len(d) / S.end * 60:.1f}\n")


# ------------------------------------------------------------------ rendering
def _worker(args):
    f0, f1, path, crf = args
    from .renderer import Renderer
    R = Renderer(STORY)
    cmd = ["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgba", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
           "-c:v", "libx264", "-preset", "medium", "-crf", str(crf), "-pix_fmt", "yuv420p", "-profile:v", "high",
           "-g", "60", "-bf", "2", "-movflags", "+faststart", path]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for i in range(f0, f1):
        p.stdin.write(R.frame(i).tobytes())
    p.stdin.close()
    p.wait()
    return path


def render_video(S, proj, workers, crf=17, t_range=None):
    global STORY
    STORY = S
    work = os.path.join(proj, "work", "segments")
    shutil.rmtree(work, ignore_errors=True)
    os.makedirs(work)
    f_start, f_end = 0, S.nframes
    if t_range:
        f_start, f_end = int(t_range[0] * FPS), min(S.nframes, int(t_range[1] * FPS))
    n = f_end - f_start
    chunk = max(30, int(np.ceil(n / (workers * 3))))
    jobs = []
    for k, a in enumerate(range(f_start, f_end, chunk)):
        jobs.append((a, min(f_end, a + chunk), os.path.join(work, f"seg_{k:03d}.mp4"), crf))
    t0 = time.time()
    ctx = mp.get_context("fork")
    with ctx.Pool(workers) as pool:
        done = 0
        for _ in pool.imap(_worker, jobs):
            done += 1
            print(f"\r      {done}/{len(jobs)} segments · {time.time() - t0:5.0f}s", end="", flush=True)
    print()
    lst = os.path.join(work, "list.txt")
    with open(lst, "w") as f:
        for j in jobs:
            f.write(f"file '{os.path.abspath(j[2])}'\n")
    silent = os.path.join(proj, "work", "video_silent.mp4")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", silent], check=True)
    return silent, (f_start / FPS, f_end / FPS)


def mux(proj, silent, voice, S, rng):
    from .audio.mix import mix
    wav = os.path.join(proj, "work", "mix.wav")
    mix(voice, S.sfx, S.end, wav, music=S.music.get("on", True), music_db=S.music.get("gain_db", -6.0), mood=S.music.get("mood", "dark"))
    out_dir = os.path.join(proj, "output")
    os.makedirs(out_dir, exist_ok=True)
    name = "final.mp4" if rng[0] == 0 and abs(rng[1] - S.end) < 0.1 else f"extrait_{rng[0]:.0f}-{rng[1]:.0f}.mp4"
    out = os.path.join(out_dir, name)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", silent, "-ss", f"{rng[0]:.3f}", "-t", f"{rng[1] - rng[0]:.3f}", "-i", wav,
                    "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
                    "-shortest", "-movflags", "+faststart", out], check=True)
    return out


def stills(S, proj, times, name="preview"):
    from .renderer import Renderer
    from PIL import Image
    R = Renderer(S)
    d = os.path.join(proj, "work", name)
    os.makedirs(d, exist_ok=True)
    paths = []
    for t in times:
        i = min(S.nframes - 1, int(round(t * FPS)))
        arr = R.frame(i, with_grain=False)
        p = os.path.join(d, f"{name}_{t:07.2f}.png")
        Image.fromarray(arr[:, :, :3]).save(p)
        paths.append(p)
    return paths


def contact_sheet(paths, out, cols=6, labels=None):
    from PIL import Image, ImageDraw, ImageFont
    ims = [Image.open(p).convert("RGB").resize((270, 480)) for p in paths]
    rows = (len(ims) + cols - 1) // cols
    sheet = Image.new("RGB", (cols * 270, rows * 480), (0, 0, 0))
    dr = ImageDraw.Draw(sheet)
    try:
        fnt = ImageFont.truetype(os.path.join(ROOT, "assets", "fonts", "Inter-Bold.otf"), 18)
    except Exception:
        fnt = None
    for k, im in enumerate(ims):
        x, y = (k % cols) * 270, (k // cols) * 480
        sheet.paste(im, (x, y))
        if labels:
            dr.rectangle([x, y, x + 120, y + 24], fill=(0, 0, 0))
            dr.text((x + 4, y + 2), labels[k], fill=(255, 220, 0), font=fnt)
    sheet.save(out)
    return out


def qc(out, S, voice):
    pr = json.loads(subprocess.run(["ffprobe", "-v", "error", "-show_streams", "-show_format", "-of", "json", out],
                                   capture_output=True, text=True).stdout)
    v = [s for s in pr["streams"] if s["codec_type"] == "video"][0]
    a = [s for s in pr["streams"] if s["codec_type"] == "audio"]
    dur = float(pr["format"]["duration"])
    checks = [
        ("1080x1920", v["width"] == 1080 and v["height"] == 1920),
        ("30 fps", v["r_frame_rate"] in ("30/1", "30000/1000")),
        ("H.264 High yuv420p", v["codec_name"] == "h264" and v.get("pix_fmt") == "yuv420p"),
        ("audio AAC", bool(a) and a[0]["codec_name"] == "aac"),
        (f"durée {dur:.2f}s ≥ voix {S.duration:.2f}s", dur >= S.duration - 0.05),
    ]
    d = np.array([sh.t1 - sh.t0 for sh in S.shots])
    checks.append((f"rythme: {len(d)} plans, médiane {np.median(d):.2f}s, {len(d) / S.end * 60:.1f} coupes/min", 12 <= len(d) / S.end * 60 <= 40))
    for name, ok in checks:
        print(f"      {'OK ' if ok else '!! '} {name}")
    return all(ok for _, ok in checks)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("project")
    ap.add_argument("--preview", default=None, help="comma separated times (s)")
    ap.add_argument("--sheet", action="store_true", help="one still per shot")
    ap.add_argument("--range", default=None, help="a-b seconds")
    ap.add_argument("--workers", type=int, default=os.cpu_count() or 4)
    ap.add_argument("--crf", type=int, default=17)
    args = ap.parse_args()
    proj = os.path.abspath(args.project)
    voice = find_voice(proj)
    T = get_transcript(proj, voice)
    print("[2/5] storyboard …")
    S = load_story(proj, T)
    print(f"      {len(S.shots)} plans · {S.end:.1f}s · {S.nframes} images → work/shots.txt")
    if args.preview:
        ps = stills(S, proj, [float(x) for x in args.preview.split(",")])
        contact_sheet(ps, os.path.join(proj, "work", "preview_sheet.jpg"), cols=min(6, len(ps)),
                      labels=[os.path.basename(p)[8:-4] for p in ps])
        print("      →", os.path.join(proj, "work", "preview_sheet.jpg"))
        return
    if args.sheet:
        times = [min(sh.t1 - 0.05, sh.t0 + min(1.2, (sh.t1 - sh.t0) * 0.6)) for sh in S.shots]
        ps = stills(S, proj, times, "sheet")
        contact_sheet(ps, os.path.join(proj, "work", "shots_sheet.jpg"), labels=[f"#{sh.idx} {sh.t0:.1f}" for sh in S.shots])
        print("      →", os.path.join(proj, "work", "shots_sheet.jpg"))
        return
    rng = None
    if args.range:
        a, b = args.range.split("-")
        rng = (float(a), float(b))
    print(f"[3/5] rendu ({args.workers} processus) …")
    silent, rr = render_video(S, proj, args.workers, args.crf, rng)
    print("[4/5] mixage + encodage …")
    out = mux(proj, silent, voice, S, rr)
    print("[5/5] contrôle qualité …")
    qc(out, S, voice)
    od = os.path.join(ROOT, "output", os.path.basename(proj))
    os.makedirs(od, exist_ok=True)
    shutil.copy(out, os.path.join(od, os.path.basename(out)))
    print("      →", out)


if __name__ == "__main__":
    main()
