#!/usr/bin/env python3
"""Reference-video analysis -> calibrated style profile.

    python3 edu3d/reference.py references/*.mp4 [--out assets/edu_style_profile.json]

For each reference video it measures
  * editing rhythm: every hard cut (shot lengths: median / p10 / p90, cuts per minute)
  * camera motion per shot from frame-to-frame registration (scale + translation search):
    push-in / pull-out / pan-truck / crash zoom / static, and how often each occurs
  * transitions: hard cut vs blurred (motion-blur dip at the cut) vs flash (luminance spike)
  * captions: white text with black outline -> vertical position, glyph height (font size), width,
    caption changes per second
  * info boxes: gold/yellow framed panels -> presence, vertical position, width, display time
  * colour: brightness / saturation
  * sound: integrated loudness, true peak, loudness range, and the level of the bed (music + ambience +
    sfx) measured in the narrator's pauses relative to the speech level
and writes a contact sheet per reference. The median over all references becomes the `config` block of
the profile, which edu3d/run.py merges over its defaults (assets/edu_style_profile.json = channel-wide).
"""
import argparse
import json
import os
import re
import subprocess
import sys

import numpy as np
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)


def sh(cmd):
    return subprocess.run(cmd, capture_output=True, text=True)


def probe(p):
    j = json.loads(sh(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height,r_frame_rate:format=duration", "-of", "json", p]).stdout)
    n, d = j["streams"][0]["r_frame_rate"].split("/")
    return float(j["format"]["duration"]), int(j["streams"][0]["width"]), int(j["streams"][0]["height"]), float(n) / float(d)


def frames(p, fps, w, gray=False):
    pix = "gray" if gray else "rgb24"
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", p, "-vf", f"fps={fps},scale={w}:-2", "-f", "rawvideo", "-pix_fmt", pix, "-"], capture_output=True, check=True).stdout
    return raw


def cuts(p, lag=3, k=3.5, absmin=0.05, mingap=0.6):
    """Shot changes, robust to the motion-blurred / whip transitions of 3D shorts (ffmpeg's scene score misses them):
    colour-histogram (Bhattacharyya) + coarse 4x4 colour-grid distance between frames `lag` apart, caption and box
    bands excluded, local peaks above max(absmin, k x median)."""
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", p, "-vf", "scale=64:114,format=rgb24", "-f", "rawvideo", "-"], capture_output=True).stdout
    a = np.frombuffer(raw, np.uint8).reshape(-1, 114, 64, 3)[:, 8:80]
    if len(a) <= lag + 1:
        return []
    fps = probe(p)[3]
    q = (a // 32).astype(np.int32)
    idx = q[..., 0] * 64 + q[..., 1] * 8 + q[..., 2]
    Hh = np.stack([np.bincount(f.ravel(), minlength=512) for f in idx]).astype(float)
    Hh /= Hh.sum(1, keepdims=True)
    g = a.reshape(len(a), 4, 18, 4, 16, 3).mean((2, 4)).reshape(len(a), -1) / 255.0
    d = np.zeros(len(a))
    for i in range(lag, len(a)):
        d[i] = 0.6 * (1 - np.sum(np.sqrt(Hh[i] * Hh[i - lag]))) + 1.2 * np.abs(g[i] - g[i - lag]).mean()
    thr = max(absmin, float(np.median(d[lag:])) * k)
    out = []
    for i in range(lag, len(d)):
        if d[i] > thr and d[i] == d[max(0, i - 8):i + 9].max():
            t = (i - lag / 2) / fps
            if t > 0.3 and (not out or t - out[-1] > mingap):
                out.append(round(t, 3))
    return out


def _phase_corr(a, b):
    A, B = np.fft.rfft2(a), np.fft.rfft2(b)
    R = A * np.conj(B)
    R /= np.abs(R) + 1e-9
    r = np.fft.irfft2(R, s=a.shape)
    k = np.unravel_index(np.argmax(r), r.shape)
    dy, dx = [(v if v < s // 2 else v - s) for v, s in zip(k, a.shape)]
    return r.max(), dx, dy


def _scale(img, s):
    h, w = img.shape
    im = Image.fromarray(img.astype(np.float32))
    cw, ch = w / s, h / s
    return np.asarray(im.transform((w, h), Image.Transform.EXTENT, ((w - cw) / 2, (h - ch) / 2, (w + cw) / 2, (h + ch) / 2), Image.Resampling.BILINEAR), dtype=np.float32)


def motion(gray, n, w, h):
    """per frame pair: (scale, dx/w, dy/h) by searching the zoom that best registers the two frames"""
    win = np.outer(np.hanning(h), np.hanning(w)).astype(np.float32)
    out = []
    scales = np.linspace(0.96, 1.04, 17)
    for i in range(n - 1):
        a = gray[i].astype(np.float32)
        b = gray[i + 1].astype(np.float32)
        best = (-1, 1.0, 0, 0)
        for s in scales:
            pk, dx, dy = _phase_corr(a * win, _scale(b, 1 / s) * win)
            if pk > best[0]:
                best = (pk, s, dx, dy)
        out.append((best[1], best[2] / w, best[3] / h, best[0]))
    return out


def captions_and_boxes(rgb, n, w, h):
    caps, boxes, sig = [], [], []
    for i in range(n):
        f = rgb[i].astype(np.int16)
        mx, mn = f.max(axis=2), f.min(axis=2)
        white = (mn > 215) & (mx - mn < 30)
        dark = mx < 45
        darkn = dark.copy()
        for dy, dx in ((0, 2), (0, -2), (2, 0), (-2, 0)):
            darkn |= np.roll(np.roll(dark, dy, 0), dx, 1)
        text = white & darkn  # white glyph pixels touching a black outline
        rows = text.sum(axis=1)
        band = rows > max(3, w * 0.012)
        if band.sum() > 2:
            ys = np.where(band)[0]
            # largest contiguous band
            groups = np.split(ys, np.where(np.diff(ys) > 3)[0] + 1)
            g = max(groups, key=len)
            xs = np.where(text[g[0]:g[-1] + 1].any(axis=0))[0]
            caps.append({"i": i, "y": float((g[0] + g[-1]) / 2 / h), "height": float((g[-1] - g[0] + 1) / h), "width": float((xs[-1] - xs[0] + 1) / w) if len(xs) else 0})
            sig.append(text[max(0, g[0] - 2):g[-1] + 3].sum(axis=0)[:: max(1, w // 60)] > 0)
        else:
            sig.append(None)
        # gold / yellow border: long horizontal runs of saturated yellow
        r, gg, b = f[..., 0], f[..., 1], f[..., 2]
        gold = (r > 190) & (gg > 140) & (b < 110) & (r - b > 110)
        runs = gold.sum(axis=1)
        rr = np.where(runs > w * 0.25)[0]
        if len(rr) >= 2 and rr[-1] - rr[0] > h * 0.03:
            boxes.append({"i": i, "y": float((rr[0] + rr[-1]) / 2 / h), "width": float(runs[rr].max() / w), "height": float((rr[-1] - rr[0]) / h)})
    changes = sum(1 for a, b in zip(sig, sig[1:]) if a is not None and b is not None and (len(a) != len(b) or np.mean(a != b) > 0.25)) + sum(1 for a, b in zip(sig, sig[1:]) if (a is None) != (b is None) and b is not None)
    return caps, boxes, changes


def sound(p):
    r = sh(["ffmpeg", "-nostats", "-i", p, "-vn", "-af", "ebur128=peak=true", "-f", "null", "-"]).stderr
    num = lambda pat: (float(re.findall(pat, r)[-1]) if re.findall(pat, r) else None)  # noqa: E731
    out = {"integrated_lufs": num(r"I:\s+(-?[0-9.]+) LUFS"), "lra": num(r"LRA:\s+(-?[0-9.]+) LU"), "true_peak": num(r"Peak:\s+(-?[0-9.]+) dBFS")}
    try:
        import loudness
        import sound as snd
        x = snd.load_audio(p, stereo=True)
        t, m = loudness.momentary(x, 0.1)
        sp = m[m > np.percentile(m, 60)]
        speech = float(np.median(sp)) if len(sp) else None
        quiet = m[(m < (speech or 0) - 10) & (m > -70)] if speech else m[:0]  # windows clearly below speech = narrator pauses
        bed = float(np.median(quiet)) if len(quiet) else None
        out.update({"speech_momentary_lufs": speech, "bed_in_pauses_lufs": bed, "bed_below_speech_db": round(speech - bed, 1) if speech and bed else None})
    except Exception as e:  # pragma: no cover
        out["error"] = str(e)
    return out


def analyze(p, work):
    os.makedirs(work, exist_ok=True)
    dur, W, H, fps = probe(p)
    cs = [c for c in cuts(p) if 0.2 < c < dur - 0.2]
    bounds = [0.0] + cs + [dur]
    shots = np.diff(bounds)
    # motion at 10 fps on 160px-wide grey frames
    mw = 160
    mh = int(round(H * mw / W / 2) * 2)
    g = np.frombuffer(frames(p, 10, mw, gray=True), np.uint8)
    n = len(g) // (mw * mh)
    gray = g[: n * mw * mh].reshape(n, mh, mw)
    mo = motion(gray, n, mw, mh)
    kinds = {"push_in": 0, "pull_out": 0, "pan": 0, "crash_zoom": 0, "static": 0}
    per_shot = []
    for k in range(len(bounds) - 1):
        i0, i1 = int(bounds[k] * 10) + 1, int(bounds[k + 1] * 10) - 1
        seg = [m for m in mo[i0:i1] if m[3] > 0.04]
        if len(seg) < 2:
            continue
        z = float(np.prod([m[0] for m in seg]))
        px = float(np.sum([m[1] for m in seg]))
        rate = max(abs(np.log(m[0])) for m in seg)
        kind = "crash_zoom" if rate > 0.03 and z > 1.08 else "push_in" if z > 1.035 else "pull_out" if z < 0.965 else "pan" if abs(px) > 0.08 else "static"
        kinds[kind] += 1
        per_shot.append({"t0": round(bounds[k], 2), "len": round(bounds[k + 1] - bounds[k], 2), "zoom": round(z, 3), "pan": round(px, 3), "kind": kind})
    # transitions at cuts: blur dip / flash
    trans = {"cut": 0, "blur": 0, "flash": 0}
    lap = [float(np.var(np.diff(gray[i].astype(np.float32), 2, axis=1))) for i in range(n)]
    lum = [float(gray[i].mean()) for i in range(n)]
    for c in cs:
        i = int(c * 10)
        if i < 3 or i > n - 4:
            continue
        around = lap[i - 1:i + 2]
        base = np.median(lap[max(0, i - 8):i - 3] + lap[i + 3:i + 8]) if n > i + 8 else np.median(lap)
        if max(lum[i - 1:i + 2]) > np.median(lum[max(0, i - 8):i + 8]) * 1.35:
            trans["flash"] += 1
        elif min(around) < base * 0.55:
            trans["blur"] += 1
        else:
            trans["cut"] += 1
    # captions / boxes at 4 fps
    cw = 270
    ch = int(round(H * cw / W / 2) * 2)
    r = np.frombuffer(frames(p, 4, cw), np.uint8)
    nf = len(r) // (cw * ch * 3)
    rgb = r[: nf * cw * ch * 3].reshape(nf, ch, cw, 3)
    caps, boxes, changes = captions_and_boxes(rgb, nf, cw, ch)
    sat = float(np.mean((rgb.max(axis=3).astype(float) - rgb.min(axis=3)) / (rgb.max(axis=3) + 1e-3)))
    # contact sheet (frame at the middle of each shot)
    thumbs = []
    for k in range(min(len(bounds) - 1, 48)):
        i = min(nf - 1, int((bounds[k] + bounds[k + 1]) / 2 * 4))
        thumbs.append(Image.fromarray(rgb[i]).resize((135, int(135 * ch / cw))))
    if thumbs:
        cols = 8
        sheet = Image.new("RGB", (cols * 135, ((len(thumbs) + cols - 1) // cols) * thumbs[0].height))
        for i, t in enumerate(thumbs):
            sheet.paste(t, ((i % cols) * 135, (i // cols) * t.height))
        sheet.save(os.path.join(work, os.path.splitext(os.path.basename(p))[0] + "_contact.jpg"), quality=85)
    box_frames = len(boxes)
    return {
        "file": os.path.basename(p), "duration": round(dur, 2), "resolution": f"{W}x{H}", "fps": round(fps, 3),
        "shots": len(shots), "cuts_per_min": round(len(cs) / dur * 60, 1), "shot_median": round(float(np.median(shots)), 2),
        "shot_p10": round(float(np.percentile(shots, 10)), 2), "shot_p90": round(float(np.percentile(shots, 90)), 2),
        "camera_moves": kinds, "moving_shot_ratio": round(1 - kinds["static"] / max(1, sum(kinds.values())), 2), "per_shot": per_shot,
        "transitions": trans,
        "captions": {"coverage": round(len(caps) / max(1, nf), 2), "y": round(float(np.median([c["y"] for c in caps])), 3) if caps else None,
                     "height": round(float(np.median([c["height"] for c in caps])), 4) if caps else None,
                     "width": round(float(np.median([c["width"] for c in caps])), 3) if caps else None, "changes_per_sec": round(changes / dur, 2)},
        "info_boxes": {"coverage": round(box_frames / max(1, nf), 3), "y": round(float(np.median([b["y"] for b in boxes])), 3) if boxes else None,
                       "width": round(float(np.median([b["width"] for b in boxes])), 3) if boxes else None},
        "colour": {"saturation": round(sat, 3), "brightness": round(float(rgb.mean() / 255), 3)},
        "sound": sound(p),
    }


def profile(results):
    med = lambda k: float(np.median([v for v in k if v is not None])) if [v for v in k if v is not None] else None  # noqa: E731
    cfg = {"rhythm": {}, "captions": {}, "infobox": {}, "audio": {}}
    sm, p10, p90 = med([r["shot_median"] for r in results]), med([r["shot_p10"] for r in results]), med([r["shot_p90"] for r in results])
    if sm:
        cfg["rhythm"].update({"shot_target": round(sm, 2), "shot_min": round(max(0.6, p10), 2), "shot_max": round(max(sm * 1.4, p90), 2)})
    cy = med([r["captions"]["y"] for r in results])
    chh = med([r["captions"]["height"] for r in results])
    if cy:
        cfg["captions"]["y"] = round(min(0.8, max(0.4, cy)), 3)
    if chh:
        cfg["captions"]["size"] = int(round(min(150, max(60, chh * 1920 / 0.72))))  # cap height ~0.72 em for Montserrat Black
    cps = med([r["captions"]["changes_per_sec"] for r in results])
    if cps:
        cfg["captions"]["every"] = round(min(2.5, max(0.5, 1 / cps)), 2)
    by = med([r["info_boxes"]["y"] for r in results])
    if by:
        cfg["infobox"]["y"] = round(by, 3)
    bed = med([r["sound"].get("bed_below_speech_db") for r in results])
    if bed:
        cfg["audio"]["music_below_db"] = round(min(25, max(18, bed)), 1)
    return {"references": [{k: v for k, v in r.items() if k != "per_shot"} for r in results], "config": {k: v for k, v in cfg.items() if v}}


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("videos", nargs="+")
    ap.add_argument("--out", default=os.path.join(ROOT, "assets", "edu_style_profile.json"))
    ap.add_argument("--work", default=os.path.join(ROOT, "references", "analysis"))
    a = ap.parse_args()
    res = []
    for v in a.videos:
        print("[reference] analysing", v, flush=True)
        r = analyze(v, a.work)
        res.append(r)
        json.dump(r, open(os.path.join(a.work, os.path.splitext(os.path.basename(v))[0] + ".json"), "w"), indent=1)
        print(f"   {r['shots']} shots, median {r['shot_median']}s, {r['cuts_per_min']} cuts/min, moves {r['camera_moves']}, transitions {r['transitions']}, "
              f"captions y={r['captions']['y']} h={r['captions']['height']}, boxes {r['info_boxes']}, sound {r['sound']}")
    prof = profile(res)
    json.dump(prof, open(a.out, "w"), indent=1, ensure_ascii=False)
    print("[reference] profile ->", a.out)
    print(json.dumps(prof["config"], indent=1))
