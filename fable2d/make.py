"""fable2d — one command from script to finished TikTok video.

    python3 fable2d/make.py projects2d/<name>            # voice -> render -> sound -> final
    python3 fable2d/make.py projects2d/<name> --from render   # keep voice/timings, re-render
    python3 fable2d/make.py projects2d/<name> --stills 1,5,12  # quick look at a few instants

Output: projects2d/<name>/output/final_tiktok_video.mp4 (1080x1920, 30 fps, H.264 + AAC) and a
contact sheet work/contact_sheet.jpg for quality control.
"""
import json
import math
import os
import subprocess
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(ROOT, "director"))
import sfx as SFX  # noqa: E402  (procedural sound library of the repo)

SR = SFX.SR


def run(cmd):
    print("$", " ".join(cmd)); subprocess.run(cmd, check=True)


def note(f, d, amp=1.0, decay=2.2, bright=0.25):
    t = np.arange(int(SR * d)) / SR
    x = np.sin(2 * np.pi * f * t) + bright * np.sin(4 * np.pi * f * t) * np.exp(-t * 6) + 0.12 * np.sin(6 * np.pi * f * t) * np.exp(-t * 9)
    e = np.exp(-t * decay) * np.minimum(1, t / 0.006)
    return amp * x * e


def music(duration, mood="tender", seed=3):
    """soft piano-like arpeggios over a pad: Am F C G (tender) — low under the voice."""
    n = int(SR * duration); out = np.zeros(n + SR * 12)
    A = 440.0
    hz = lambda semi: A * 2 ** (semi / 12)
    prog = [(-12, [0, 3, 7]), (-16, [0, 4, 7]), (-9, [0, 4, 7]), (-14, [0, 4, 7])]  # A3m, F3, C4, G3
    bar = 3.2
    i = 0; t = 0.0
    while t < duration + bar:
        root, tri = prog[i % 4]
        # pad
        pad = np.zeros(int(SR * (bar + 1.5)))
        tt = np.arange(len(pad)) / SR
        for k in tri:
            f = hz(root + k - 12)
            pad += 0.22 * (np.sin(2 * np.pi * f * tt) + 0.3 * np.sin(2 * np.pi * f * 2.003 * tt))
        env = np.minimum(1, tt / 0.8) * np.minimum(1, np.maximum(0, (bar + 1.5 - tt) / 1.4))
        o = int(t * SR); out[o:o + len(pad)] += pad * env * 0.5
        # arpeggio (8 notes per bar)
        seq = [0, 1, 2, 1, 0, 2, 1, 2] if i % 2 == 0 else [0, 2, 1, 2, 0, 1, 2, 1]
        for j, s in enumerate(seq):
            f = hz(root + tri[s] + (12 if j in (2, 5) else 0))
            nt = note(f, 1.4, 0.32 if j % 4 == 0 else 0.22)
            o = int((t + j * bar / 8) * SR); out[o:o + len(nt)] += nt
        t += bar; i += 1
    out = out[:n]
    # gentle low-pass smoothing
    k = np.ones(6) / 6; out = np.convolve(out, k, mode="same")
    fade = np.minimum(1, np.arange(n) / (SR * 1.5)) * np.minimum(1, (n - np.arange(n)) / (SR * 2.0))
    return out / (np.max(np.abs(out)) + 1e-9) * fade


def mix(proj):
    work = os.path.join(proj, "work")
    meta = json.load(open(os.path.join(work, "meta.json")))
    dur = meta["duration"]
    # sfx bed (+ an extra "snap" effect)
    SFX.LIBRARY.setdefault("snap", lambda: SFX.crack(0.9, seed=41))
    bed_path = os.path.join(work, "sfx.wav")
    cfg = {"music_db": -27, "sfx_offset_db": 0}
    cp = os.path.join(proj, "audio.json")
    if os.path.exists(cp):
        cfg.update(json.load(open(cp)))
    # thin out the sfx: never two effects closer than sfx_min_gap seconds
    # (a "pop" yields to any other effect that lands in its window)
    gap = cfg.get("sfx_min_gap", 0)
    evs = sorted(meta["sfx"], key=lambda e: e["t"])
    kept = []
    for e in evs:
        if kept and e["t"] - kept[-1]["t"] < gap:
            if kept[-1].get("name") == "pop" and e.get("name") != "pop":
                kept[-1] = e
            continue
        kept.append(e)
    print("[make] sfx: %d kept of %d" % (len(kept), len(evs)))
    ev = [dict(e, gain=e.get("gain", -24) + cfg["sfx_offset_db"]) for e in kept]
    SFX.render_bed(ev, dur, bed_path, default_gain_db=-24)
    mus = music(dur) * 10 ** (cfg["music_db"] / 20)
    SFX.write_wav(os.path.join(work, "music.wav"), mus)
    out = os.path.join(work, "mix.wav")
    duck = cfg.get("sfx_duck", False)
    graph = ("[0:a]aresample=48000,aformat=channel_layouts=stereo,apad,asplit=3[v][vk][vk2];"
             "[2:a]volume=1.0[m];[m][vk]sidechaincompress=threshold=0.05:ratio=4:attack=20:release=400[md];")
    if duck:  # soften the effects and push them further down while the narrator speaks
        graph += ("[1:a]lowpass=f=5500[sf];[sf][vk2]sidechaincompress=threshold=0.03:ratio=6:attack=5:release=300[sd];"
                  "[v][sd][md]")
    else:
        graph += "[vk2]anullsink;[v][1:a][md]"
    graph += "amix=inputs=3:normalize=0:duration=longest,atrim=0:%.3f" % dur
    pre = os.path.join(work, "premix.wav")
    run(["ffmpeg", "-y", "-v", "error", "-i", os.path.join(work, "voice.wav"), "-i", bed_path, "-i", os.path.join(work, "music.wav"),
         "-filter_complex", graph + "[o]", "-map", "[o]", "-ar", "48000", pre])
    # two-pass linear loudnorm: one constant gain, so quiet gaps (where the
    # effects live) are never pumped up between the narrator's sentences
    r = subprocess.run(["ffmpeg", "-hide_banner", "-i", pre, "-af", "loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json",
                        "-f", "null", "-"], capture_output=True, text=True).stderr
    m = json.loads(r[r.rindex("{"):r.rindex("}") + 1])
    run(["ffmpeg", "-y", "-v", "error", "-i", pre, "-af",
         "loudnorm=I=-14:TP=-1.5:LRA=11:linear=true:measured_I=%s:measured_TP=%s:measured_LRA=%s:measured_thresh=%s:offset=%s"
         % (m["input_i"], m["input_tp"], m["input_lra"], m["input_thresh"], m["target_offset"]),
         "-ar", "48000", out])
    return out


def contact(video, out, n=24):
    run(["ffmpeg", "-y", "-v", "error", "-i", video, "-vf", f"fps={n}/{probe(video)},scale=216:-1,tile=6x4", "-frames:v", "1", out])


def probe(p):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p], capture_output=True, text=True).stdout)


def main():
    proj = sys.argv[1].rstrip("/")
    args = sys.argv[2:]
    frm = args[args.index("--from") + 1] if "--from" in args else "voice"
    work = os.path.join(proj, "work")
    if "--stills" in args:
        run(["node", os.path.join(HERE, "render.js"), proj, "--stills", args[args.index("--stills") + 1]]); return
    if frm == "voice":
        import voice
        voice.main(proj)
    if frm in ("voice", "render"):
        run(["node", os.path.join(HERE, "render.js"), proj])
    a = mix(proj)
    os.makedirs(os.path.join(proj, "output"), exist_ok=True)
    final = os.path.join(proj, "output", "final_tiktok_video.mp4")
    run(["ffmpeg", "-y", "-v", "error", "-i", os.path.join(work, "video.mp4"), "-i", a, "-map", "0:v", "-map", "1:a",
         "-c:v", "libx264", "-profile:v", "high", "-preset", "slow", "-crf", "18", "-pix_fmt", "yuv420p", "-r", "30",
         "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", final])
    contact(final, os.path.join(work, "contact_sheet.jpg"))
    print("[make] done ->", final, f"({probe(final):.1f}s)")


if __name__ == "__main__":
    main()
