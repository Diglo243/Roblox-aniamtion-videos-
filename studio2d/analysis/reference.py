"""Measure a reference (or our own render) the way STYLE_BIBLE §1 / §7 was measured.

  python3 -m studio2d.analysis.reference video.mp4 [more.mp4 …] [--json out.json]

Per video: duration, cuts (adaptive frame difference — ffmpeg's scene filter misses cuts on
dark sets), shot lengths (mean / median), cuts per minute, mean luminance, share of warm vs
blue pixels, red-accent share, and voice/music gap level (loudness of the quietest 10 % of
50 ms windows relative to the loudest 50 %, in dB).
"""
import json
import subprocess
import sys

import numpy as np

FW, FH = 90, 160


def frames(path):
    out = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-vf", f"scale={FW}:{FH}", "-f", "rawvideo",
                          "-pix_fmt", "rgb24", "-"], capture_output=True, check=True).stdout
    return np.frombuffer(out, np.uint8).reshape(-1, FH, FW, 3).astype(np.float32)


def fps_of(path):
    r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=r_frame_rate",
                        "-of", "csv=p=0", path], capture_output=True, text=True).stdout.strip()
    a, b = (r.split("/") + ["1"])[:2]
    return float(a) / float(b or 1)


def detect_cuts(a, min_gap=4):
    d = np.abs(a[1:] - a[:-1]).mean(axis=(1, 2, 3))
    cuts = []
    for i in range(len(d)):
        loc = np.median(d[max(0, i - 15):i + 15])
        if d[i] > max(5.0, 4.0 * loc) and (not cuts or i + 1 - cuts[-1] > min_gap):
            cuts.append(i + 1)
    return cuts


def colour_stats(a):
    s = a[:: max(1, len(a) // 120)]
    r, g, b = s[..., 0], s[..., 1], s[..., 2]
    lit = s.max(-1) > 40
    warm = lit & (r > b + 18) & (g > b)
    blue = lit & (b > r + 18)
    red = (r > 170) & (g < 90) & (b < 110)
    n = s[..., 0].size
    return dict(lum=float(s.mean()), warm=float(warm.sum() / n), blue=float(blue.sum() / n), red=float(red.sum() / n))


def audio_gap_db(path):
    out = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-ac", "1", "-ar", "16000", "-f", "f32le", "-"],
                         capture_output=True).stdout
    x = np.frombuffer(out, np.float32)
    if x.size < 16000:
        return None
    w = 800
    rms = np.sqrt((x[: x.size // w * w].reshape(-1, w) ** 2).mean(1) + 1e-12)
    db = 20 * np.log10(rms)
    srt = np.sort(db)
    return float(np.mean(srt[: len(srt) // 10]) - np.mean(srt[len(srt) // 2:]))


def analyse(path):
    fps = fps_of(path)
    a = frames(path)
    dur = len(a) / fps
    cuts = detect_cuts(a)
    b = [0] + cuts + [len(a)]
    shots = np.diff(b) / fps
    res = dict(file=path, fps=fps, duration=round(dur, 2), cuts=len(cuts),
               cut_times=[round(c / fps, 2) for c in cuts],
               shot_mean=round(float(shots.mean()), 2), shot_median=round(float(np.median(shots)), 2),
               cuts_per_min=round(len(cuts) / dur * 60, 1))
    res.update({k: round(v, 4) for k, v in colour_stats(a).items()})
    g = audio_gap_db(path)
    res["gap_db"] = round(g, 1) if g is not None else None
    return res


if __name__ == "__main__":
    args = sys.argv[1:]
    out = None
    if "--json" in args:
        k = args.index("--json")
        out = args[k + 1]
        args = args[:k] + args[k + 2:]
    allr = []
    for p in args:
        r = analyse(p)
        allr.append(r)
        print(f"{p}: {r['duration']}s · {r['cuts']} coupes · plan moyen {r['shot_mean']}s / médian {r['shot_median']}s · "
              f"{r['cuts_per_min']}/min · lum {r['lum']:.0f} · chaud {r['warm']:.1%} · bleu {r['blue']:.1%} · "
              f"rouge {r['red']:.2%} · creux audio {r['gap_db']} dB")
    if out:
        json.dump(allr, open(out, "w"), indent=1, ensure_ascii=False)
