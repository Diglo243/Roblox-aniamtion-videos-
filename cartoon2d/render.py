"""Frame rendering (skia, CPU) -> one H.264 clip per scene, in parallel, with a per-scene cache."""
import hashlib
import json
import os
import subprocess

import numpy as np
import skia

from .engine import scene as S
from .engine.gfx import H, W

FPS = 30


def _surface():
    info = skia.ImageInfo.Make(W, H, skia.kRGBA_8888_ColorType, skia.kPremul_AlphaType)
    return skia.Surface.MakeRaster(info)


def scene_hash(scene, cast, subs, words, style):
    s0, s1 = scene["start"], scene["end"]
    sub = [g for g in subs if g["e"] > s0 and g["s"] < s1]
    wd = sorted({i for g in sub for i in g["words"]})
    blob = json.dumps([scene, {a["id"]: cast[a["id"]] for a in scene["actors"]}, sub, [words[i] for i in wd],
                       style.get("chips"), open(__file__).read()[:0]], sort_keys=True, default=str)
    eng = os.path.join(os.path.dirname(__file__), "engine")
    for f in sorted(os.listdir(eng)):
        if f.endswith(".py"):
            blob += hashlib.md5(open(os.path.join(eng, f), "rb").read()).hexdigest()
    return hashlib.md5(blob.encode()).hexdigest()[:16]


def frame_range(scene):
    return int(round(scene["start"] * FPS)), int(round(scene["end"] * FPS))


def render_scene(args):
    idx, scene, cast, subs, words, style, out_path = args
    f0, f1 = frame_range(scene)
    n = max(1, f1 - f0)
    cmd = ["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgba", "-s", f"{W}x{H}", "-r", str(FPS),
           "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", "17", "-profile:v", "high",
           "-pix_fmt", "yuv420p", "-r", str(FPS), out_path + ".tmp.mp4"]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    surf = _surface()
    cv = surf.getCanvas()
    buf = np.empty((H, W, 4), np.uint8)
    for fi in range(f0, f0 + n):
        t = fi / FPS
        S.draw_frame(cv, scene, t, cast, subs, words, style)
        surf.readPixels(skia.ImageInfo.Make(W, H, skia.kRGBA_8888_ColorType, skia.kPremul_AlphaType), buf)
        proc.stdin.write(buf.tobytes())
    proc.stdin.close()
    if proc.wait() != 0:
        raise RuntimeError(f"ffmpeg failed on scene {idx}")
    os.replace(out_path + ".tmp.mp4", out_path)
    return idx, n


def still(scene, t, cast, subs, words, style, path):
    surf = _surface()
    S.draw_frame(surf.getCanvas(), scene, t, cast, subs, words, style)
    surf.makeImageSnapshot().save(path, skia.kPNG)
