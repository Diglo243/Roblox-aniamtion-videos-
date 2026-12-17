"""Frame-by-frame renderer: shots -> parallel raw frames -> ffmpeg segments -> final MP4 with audio."""
import json, os, subprocess, sys, time, wave
from multiprocessing import Process
import numpy as np
import skia
from .core import W, H, FPS, C, seg, clamp
from . import captions as CAP

INFO = skia.ImageInfo.Make(W, H, skia.kRGBA_8888_ColorType, skia.kPremul_AlphaType)


def find_shot(shots, T):
    for i, s in enumerate(shots):
        if s["t0"] <= T < s["t1"]:
            return i
    return len(shots) - 1


def draw_shot(c, shot, T):
    c.save()
    shot["fn"](c, T - shot["t0"], T)
    c.restore()


def render_frame(film, i, surf=None, surf2=None):
    T = i / FPS
    surf = surf or skia.Surface.MakeRaster(INFO)
    c = surf.getCanvas()
    c.clear(C("#000000"))
    shots = film.SHOTS
    k = find_shot(shots, T)
    sh = shots[k]
    lt = T - sh["t0"]
    tr = sh.get("in")
    if tr and tr[0] == "xfade" and k > 0 and lt < tr[1]:
        surf2 = surf2 or skia.Surface.MakeRaster(INFO)
        c2 = surf2.getCanvas()
        c2.clear(C("#000000"))
        prev = shots[k - 1]
        draw_shot(c2, prev, min(T, prev["t1"] - 1e-3))
        c.drawImage(surf2.makeImageSnapshot(), 0, 0)
        c.saveLayerAlpha(None, int(255 * seg(lt, 0, tr[1])))
        draw_shot(c, sh, T)
        c.restore()
    elif tr and tr[0] == "whip" and lt < tr[1]:
        k2 = 1 - seg(lt, 0, tr[1])
        c.save()
        c.translate(-k2 * k2 * W * 0.6 * (tr[2] if len(tr) > 2 else 1), 0)
        draw_shot(c, sh, T)
        c.restore()
    else:
        draw_shot(c, sh, T)
    if tr and tr[0] == "flash" and lt < tr[1]:
        c.drawRect(skia.Rect(0, 0, W, H), skia.Paint(Color=C(tr[2] if len(tr) > 2 else "#ffffff",
                                                               0.8 * (1 - seg(lt, 0, tr[1])))))
    if hasattr(film, "overlay"):
        film.overlay(c, T)
    return surf


def _worker(film_path, frames, out_path):
    sys.path.insert(0, os.path.dirname(film_path))
    import importlib.util
    spec = importlib.util.spec_from_file_location("film", film_path)
    film = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(film)
    ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgba", "-s", f"{W}x{H}",
                           "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "slow", "-crf", "16", "-profile:v", "high", "-level", "4.2",
                           "-pix_fmt", "yuv420p", out_path], stdin=subprocess.PIPE)
    surf = skia.Surface.MakeRaster(INFO)
    surf2 = skia.Surface.MakeRaster(INFO)
    buf = np.zeros((H, W, 4), np.uint8)
    for i in frames:
        render_frame(film, i, surf, surf2)
        surf.readPixels(INFO, buf, W * 4)
        ff.stdin.write(buf.tobytes())
    ff.stdin.close()
    ff.wait()


def render_video(film_path, n_frames, work, workers=4, only=None):
    os.makedirs(work, exist_ok=True)
    frames = list(range(n_frames)) if only is None else list(only)
    parts = [frames[len(frames) * j // workers: len(frames) * (j + 1) // workers] for j in range(workers)]
    procs, outs = [], []
    for j, fr in enumerate(parts):
        out = os.path.join(work, f"part{j}.mp4")
        outs.append(out)
        p = Process(target=_worker, args=(film_path, fr, out))
        p.start()
        procs.append(p)
    for p in procs:
        p.join()
    lst = os.path.join(work, "parts.txt")
    with open(lst, "w") as f:
        for o in outs:
            f.write(f"file '{os.path.abspath(o)}'\n")
    silent = os.path.join(work, "video_silent.mp4")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", silent], check=True)
    return silent


def still(film, T, path, scale=1.0):
    surf = render_frame(film, int(round(T * FPS)))
    img = surf.makeImageSnapshot()
    if scale != 1:
        s2 = skia.Surface(int(W * scale), int(H * scale))
        s2.getCanvas().drawImageRect(img, skia.Rect(0, 0, W * scale, H * scale), skia.SamplingOptions(skia.FilterMode.kLinear))
        img = s2.makeImageSnapshot()
    img.save(path, skia.kPNG)
