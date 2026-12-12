#!/usr/bin/env python3
"""Render NOW vs LATER (3 micro-stories x 11 s, 9:16) to a silent H.264 file.

usage: render.py out.mp4            full render
       render.py --stills dir t1 t2  PNG stills at global times (seconds)
"""
import math
import os
import subprocess
import sys
from multiprocessing import Pool

import cairo
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rig import W, H, FPS, ss  # noqa: E402
import importlib  # noqa: E402

PROJECTS = {'now_vs_later': (['scene1', 'scene2', 'scene3'], 11.0),
            'rope365': (['rope'], 12.0),
            'mdo': (['rope', 'lake', 'dig'], 12.0),
            'fcc': (['beam', 'dive', 'forest'], 12.0),
            'beam': (['beam'], 12.0), 'dive': (['dive'], 12.0), 'forest': (['forest'], 12.0),
            'jump': (['jump'], 36.0),
            'wisdom': (['wisdom'], 36.0)}
PROJECT = os.environ.get('PROJECT', 'now_vs_later')
_mods, SEG = PROJECTS[PROJECT]
SCENES = [importlib.import_module(m).draw for m in _mods]
TOTAL = SEG * len(SCENES)
# output resolution / frame rate: SCALE=2 renders native 4K (2160x3840), OUT_FPS=60 for smooth motion
SCALE = float(os.environ.get('SCALE', '1'))
OUT_FPS = int(os.environ.get('OUT_FPS', str(FPS)))
OW, OH = int(W * SCALE), int(H * SCALE)
NF = int(round(TOTAL * OUT_FPS))

_grain = None


def grain_surfaces():
    global _grain
    if _grain is None:
        rng = np.random.default_rng(7)
        _grain = []
        for _ in range(4):
            n = rng.normal(128, 38, (H // 2, W // 2)).clip(0, 255).astype(np.uint8)
            a = np.empty((H // 2, W // 2, 4), np.uint8)
            a[..., 0] = a[..., 1] = a[..., 2] = n
            a[..., 3] = 255
            s = cairo.ImageSurface.create_for_data(memoryview(a), cairo.FORMAT_ARGB32, W // 2, H // 2)
            _grain.append((s, a))
    return _grain


def frame(T):
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, OW, OH)
    ctx = cairo.Context(surf)
    ctx.scale(SCALE, SCALE)
    ctx.set_source_rgb(0.03, 0.03, 0.04)
    ctx.paint()
    k = min(int(T // SEG), len(SCENES) - 1)
    t = T - k * SEG
    ctx.save()
    SCENES[k](ctx, t)
    ctx.restore()
    ctx.new_path()
    # vignette
    g = cairo.RadialGradient(540, 960, 420, 540, 960, 1250)
    g.add_color_stop_rgba(0, 0, 0, 0, 0)
    g.add_color_stop_rgba(1, 0, 0, 0, 0.62)
    ctx.set_source(g)
    ctx.paint()
    # film grain
    gs, _ = grain_surfaces()[int(T * 30) % 4]
    ctx.save()
    ctx.scale(2, 2)
    ctx.set_operator(cairo.OPERATOR_OVERLAY)
    ctx.set_source_surface(gs, 0, 0)
    ctx.paint_with_alpha(float(os.environ.get('GRAIN', '0.10')))
    ctx.restore()
    # black fades between micro-stories (no intertitles)
    fade_in = 0.0 if k == 0 else 1 - ss(0.0, 0.3, t)
    fade_out = ss(SEG - 0.5, SEG, t) if k < len(SCENES) - 1 else ss(SEG - 0.65, SEG, t)
    a = max(fade_in, fade_out)
    if a > 0:
        ctx.set_source_rgba(0, 0, 0, a)
        ctx.paint()
    surf.flush()
    return surf


def frame_bytes(i):
    s = frame(i / OUT_FPS)
    return bytes(s.get_data())


def main():
    if sys.argv[1] == '--stills':
        out = sys.argv[2]
        os.makedirs(out, exist_ok=True)
        for ts in sys.argv[3:]:
            frame(float(ts)).write_to_png(os.path.join(out, 'f_%06.2f.png' % float(ts)))
        return
    out = sys.argv[1]
    crf = os.environ.get('CRF', '17')
    # SUPERSAMPLE=1: draw at SCALE x size, then shrink to 1080x1920 (sharper edges and text, phone-friendly file)
    vf = []
    if os.environ.get('SUPERSAMPLE') == '1':
        vf = ['-vf', 'scale=%d:%d:flags=lanczos,unsharp=3:3:0.4' % (W, H)]
    cmd = ['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgra', '-s', '%dx%d' % (OW, OH),
           '-r', str(OUT_FPS), '-i', '-'] + vf + ['-c:v', 'libx264', '-preset', os.environ.get('PRESET', 'medium'),
           '-crf', crf, '-pix_fmt', 'yuv420p', '-profile:v', 'high', '-level', '4.1', '-tune', 'animation',
           '-color_primaries', 'bt709', '-color_trc', 'bt709', '-colorspace', 'bt709',
           '-movflags', '+faststart', out]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    with Pool(os.cpu_count()) as pool:
        for i, b in enumerate(pool.imap(frame_bytes, range(NF), chunksize=3)):
            p.stdin.write(b)
            if i % 60 == 0:
                print('frame %d/%d' % (i, NF), flush=True)
    p.stdin.close()
    p.wait()
    print('done', out)


if __name__ == '__main__':
    main()
