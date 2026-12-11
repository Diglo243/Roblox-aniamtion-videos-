"""Shots made from external footage (3D renders, animation clips): fit to 9:16, then the planned camera
move is applied as a smooth sub-pixel reframe (push / pull / pan / crash zoom), slow motion uses motion
interpolation, scene transitions get the same zoom / whip blur as the 3D engine. Output = one H.264
segment with the exact frame count of the shot."""
import math
import subprocess

import numpy as np
from PIL import Image, ImageFilter

W, H, FPS = 1080, 1920, 30
HEAD = 1.22  # decode with headroom so moves never reveal borders


def _ease(u):
    u = min(1.0, max(0.0, u))
    return -(math.cos(math.pi * u) - 1) / 2


def framing(cam, u, dur):
    """-> (zoom >= 1, dx, dy) in fractions of the frame for a normalised time u"""
    mv = cam.get("move", "push_in")
    e = _ease(u)
    side = cam.get("side", 1)
    if mv in ("push_in", "slow_push", "low_angle", "tracking", "follow", "follow_behind"):
        return 1.0 + 0.14 * e, 0.0, 0.0
    if mv in ("pull_out", "reveal", "crane_up"):
        return 1.18 - 0.18 * e, 0.0, -0.02 * e
    if mv in ("truck", "truck_left", "truck_right", "orbit", "drift"):
        return 1.08, side * (-0.06 + 0.12 * e), 0.0
    if mv == "crash_zoom":
        at = cam.get("crashAt", 0.3)
        k = 1 - 2 ** (-10 * min(1.0, max(0.0, (u - at) / (0.22 / max(dur, 0.5)))))
        return 1.0 + 0.6 * k, 0.0, -0.03 * k
    if mv in ("tilt_up", "tilt_reveal"):
        return 1.12, 0.0, 0.05 - 0.1 * e
    return 1.0 + 0.08 * e, 0.0, 0.0


def render_clip_shot(shot, out_path):
    c = shot["clip"]
    frames = shot["frames"]
    speed = c.get("speed", 1.0)
    dur = frames / FPS
    sw, sh = int(W * HEAD) // 2 * 2, int(H * HEAD) // 2 * 2
    vf = [f"scale={sw}:{sh}:force_original_aspect_ratio=increase:flags=lanczos", f"crop={sw}:{sh}"]
    if speed < 0.99:
        vf = [f"setpts={1 / speed:.4f}*PTS", "minterpolate=fps=30:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1"] + vf
    else:
        vf = ["fps=30"] + vf
    src_dur = dur * speed + 0.5
    dec = subprocess.Popen(["ffmpeg", "-v", "error", "-ss", f"{c.get('in', 0):.3f}", "-t", f"{src_dur:.3f}", "-i", c["path"], "-an",
                            "-vf", ",".join(vf), "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
    enc = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                            "-c:v", "libx264", "-preset", "veryfast", "-crf", "14", "-pix_fmt", "yuv420p", out_path], stdin=subprocess.PIPE)
    fsz = sw * sh * 3
    last = None
    cam = shot.get("camera", {})
    ti, to = shot.get("trans_in") or {}, shot.get("trans_out") or {}
    for i in range(frames):
        buf = dec.stdout.read(fsz)
        if len(buf) == fsz:
            last = Image.frombuffer("RGB", (sw, sh), buf, "raw", "RGB", 0, 1)
        if last is None:
            last = Image.new("RGB", (sw, sh))
        u = i / max(1, frames - 1)
        z, dx, dy = framing(cam, u, dur)
        blur = 0.0
        t = i / FPS
        if ti.get("kind") in ("zoom", "whip", "flash"):
            k = 1 - min(1.0, t / (ti.get("frames", 6) / FPS))
            z *= 1 + 0.25 * k * k
            blur = max(blur, k * k)
        if to.get("kind") in ("zoom", "whip", "flash"):
            k = min(1.0, max(0.0, (t - (dur - to.get("frames", 6) / FPS)) / (to.get("frames", 6) / FPS)))
            z *= 1 + 0.2 * k * k
            blur = max(blur, k * k)
        cw, ch = sw / HEAD / z, sh / HEAD / z
        cx, cy = sw / 2 + dx * sw, sh / 2 + dy * sh
        cx = min(max(cx, cw / 2), sw - cw / 2)
        cy = min(max(cy, ch / 2), sh - ch / 2)
        img = last.transform((W, H), Image.Transform.EXTENT, (cx - cw / 2, cy - ch / 2, cx + cw / 2, cy + ch / 2), Image.Resampling.BICUBIC)
        if blur > 0.02:  # cheap radial zoom blur
            acc = np.asarray(img, dtype=np.float32)
            for s in (1.03, 1.06, 1.09):
                zz = 1 + (s - 1) * blur
                sub = img.transform((W, H), Image.Transform.EXTENT, (W / 2 - W / 2 / zz, H / 2 - H / 2 / zz, W / 2 + W / 2 / zz, H / 2 + H / 2 / zz), Image.Resampling.BILINEAR)
                acc += np.asarray(sub, dtype=np.float32)
            img = Image.fromarray(np.clip(acc / 4, 0, 255).astype(np.uint8))
        enc.stdin.write(img.tobytes())
    enc.stdin.close()
    enc.wait()
    dec.stdout.close()
    dec.kill()
    if enc.returncode:
        raise RuntimeError("clip encode failed for " + shot["id"])
