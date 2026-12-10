"""Soundtrack for 2D videos: procedural light-hearted music bed (plucks + marimba + bass + shaker),
sound effects placed from the timeline (pops on appearances, whooshes on whip transitions, dings),
mixed UNDER the untouched voice-over, then muxed with the rendered picture.
usage: python3 director2d/audio.py <timeline.json> <voiceover> <video.mp4> <out.mp4> [--voice-only | --with-music]
Default output (DA v2): voice-over + cartoon sound effects at LOW level (no music)."""
import json
import os
import subprocess
import sys
import wave

import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "director"))
import sfx  # noqa: E402

SR = sfx.SR
NOTE = {n: i for i, n in enumerate(["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"])}


def hz(name, octave):
    return 440.0 * 2 ** ((NOTE[name] + 12 * (octave + 1) - 69) / 12)


def pluck(f, d=0.7, bright=1.0):
    t = np.arange(int(SR * d)) / SR
    x = np.zeros_like(t)
    for k in range(1, 7):
        x += np.sin(2 * np.pi * f * k * t) * (1 / k ** 1.4) * np.exp(-t * (4 + k * 2.2 / bright))
    x *= np.minimum(1, t / 0.004)
    return x


def marimba(f, d=0.6):
    t = np.arange(int(SR * d)) / SR
    x = np.sin(2 * np.pi * f * t) * np.exp(-t * 6) + 0.35 * np.sin(2 * np.pi * f * 3.93 * t) * np.exp(-t * 18)
    return x * np.minimum(1, t / 0.003)


def bass(f, d=0.5):
    t = np.arange(int(SR * d)) / SR
    x = np.sin(2 * np.pi * f * t) + 0.25 * np.sin(2 * np.pi * 2 * f * t)
    return x * np.exp(-t * 3.2) * np.minimum(1, t / 0.01)


def shaker(d=0.08, seed=0):
    n = int(SR * d)
    x = np.random.default_rng(seed).standard_normal(n)
    x = np.diff(np.concatenate([[0], x]))  # high-pass
    return x * np.exp(-np.arange(n) / SR * 60)


def music(duration, bpm=112):
    beat = 60 / bpm
    n = int(SR * (duration + 2))
    out = np.zeros(n)

    def put(sig, t, g):
        o = int(t * SR)
        L = min(len(sig), n - o)
        if L > 0:
            out[o:o + L] += sig[:L] * g

    prog = [("C", ["C", "E", "G"]), ("G", ["B", "D", "G"]), ("A", ["C", "E", "A"]), ("F", ["C", "F", "A"])]
    melody = [[0, 2, 4, 2, 1, 2, 0, None], [1, 2, 3, 2, 1, None, 0, 1], [0, 2, 4, 5, 4, 2, 1, None], [2, 1, 0, 1, 2, None, 1, 0]]
    scale = ["C", "D", "E", "F", "G", "A", "B"]
    bar = 4 * beat
    t = 0.0
    i = 0
    while t < duration + bar:
        root, chord = prog[i % 4]
        put(bass(hz(root, 2), beat * 1.6), t, 0.55)
        put(bass(hz(root, 2), beat * 1.2), t + 2 * beat, 0.45)
        for k in range(8):  # arpeggio 8ths
            nn = chord[[0, 1, 2, 1][k % 4]]
            put(pluck(hz(nn, 4), 0.6), t + k * beat / 2, 0.16)
        mel = melody[(i // 1) % 4]
        if i % 8 >= 2:  # melody enters after 2 bars
            for k, deg in enumerate(mel):
                if deg is None:
                    continue
                note = scale[deg % 7]
                put(marimba(hz(note, 5), 0.5), t + k * beat / 2, 0.22)
        for k in range(8):
            put(shaker(0.07, k + i * 8), t + k * beat / 2, 0.05 if k % 2 else 0.08)
        t += bar
        i += 1
    out = out[: int(SR * duration)]
    fade = int(SR * 0.6)
    out[:fade] *= np.linspace(0, 1, fade)
    out[-int(SR * 1.2):] *= np.linspace(1, 0, int(SR * 1.2))
    return out / (np.max(np.abs(out)) + 1e-9) * 0.9


def effects(tl):
    ev = []
    for s in tl["shots"]:
        t0 = s["t0"]
        if s.get("trans") == "whip":
            ev.append({"name": "whoosh", "t": t0 - 0.12, "gain": -16})
        for p in s.get("props", []):
            if p.get("in") is None or p["in"] < 0:
                continue
            ty = p["type"]
            t = t0 + p["in"]
            if ty == "sym" and p.get("kind") == "sparkle":
                ev.append({"name": "sparkle", "t": t, "gain": -22})
            elif ty in ("bubble", "sym", "card", "bottle", "pacifier", "calendar"):
                ev.append({"name": "pop", "t": t, "gain": -15})
            elif ty in ("text", "haha"):
                ev.append({"name": "pop", "t": t, "gain": -13})
        for f in s.get("fx", []):
            if f["type"] == "confetti":
                ev.append({"name": "cheer", "t": t0 + f.get("from", 0), "gain": -24})
            if f["type"] == "punch":
                ev.append({"name": "whoosh", "t": t0 + f["at"] - 0.05, "gain": -24})
        if s["set"] == "calendarInsert" and s.get("setOpts", {}).get("mark") == "check":
            ev.append({"name": "ding", "t": t0 + s["setOpts"].get("markAt", 0) + 0.3, "gain": -16})
        if s["set"] == "phoneInsert":
            for m in s["setOpts"].get("messages", []):
                if m["at"] >= 0:
                    ev.append({"name": "ding", "t": t0 + m["at"], "gain": -20})
    return ev


# ---- DA v2: cartoon sound effects derived from what appears on screen -------------------------
SYM_SFX = {"?": ("boing", -25), "!": ("pop", -21), "!?": ("boing", -23), "heart": ("bloop_up", -26), "note": ("blip", -27),
           "anger": ("buzz", -29), "sparkle": ("sparkle", -28), "loop": ("swish", -28), "scribble": ("scribble", -31),
           "drop": ("plink", -24), "check": ("ding", -23), "cross": ("wrong", -26), "bolt": ("zap", -25)}


def effects_v2(tl):
    ev = []

    def add(name, t, gain, **kw):
        if t >= 0:
            ev.append(dict(name=name, t=round(t, 3), gain=gain, **kw))

    for s in tl["shots"]:
        t0, t1 = s["t0"], s["t1"]
        if s.get("trans") == "whip":
            add("swish", t0 - 0.12, -24)
        for p in s.get("props", []):
            ty = p["type"]
            pin = p.get("in")
            t = t0 + (pin if pin is not None and pin >= 0 else 0)
            fresh = pin is not None and pin >= 0
            if ty == "sym" and fresh:
                name, g = SYM_SFX.get(p.get("kind"), ("pop", -23))
                add(name, t, g)
            elif ty == "bubble" and fresh:
                add("blip", t, -22)
            elif ty == "thought" and fresh:
                add("ding" if p.get("bulb") else "blip", t, -25 if p.get("bulb") else -24)
            elif ty == "tag" and fresh:
                add("pop", t, -22)
                if p.get("xAt") is not None:
                    add("wrong", t + p["xAt"], -27)
            elif ty in ("text", "haha") and fresh:
                add("slam", t, -22)
            elif ty == "battery":
                lv = p.get("level")
                if p.get("charging"):
                    add("bloop_up", t0 + 0.25, -27)
                elif isinstance(lv, list) and len(lv) > 1 and lv[-1][1] < lv[0][1]:
                    add("bloop_down", t0 + 0.25, -28)
            elif ty == "gauge":
                lv = p.get("level")
                if isinstance(lv, list) and len(lv) > 1:
                    add("bloop_down" if lv[-1][1] < lv[0][1] else "bloop_up", t0 + lv[1][0] - 0.3 if lv[1][0] > 0.4 else t0 + 0.2, -28)
            elif ty == "glass" and p.get("dropAt") is not None:
                add("plink", t0 + p["dropAt"] + 0.42, -23)
            elif ty == "door" and p.get("openAt") is not None:
                add("swish", t0 + p["openAt"], -24)
                add("sparkle", t0 + p["openAt"] + 0.1, -28)
            elif ty == "icon":
                if p.get("path"):
                    add("whoosh" if p.get("kind") == "plane" else "swish", t0 + p["path"][0][0] + 0.05, -27)
                add("pop", t0 + p.get("in", 0) + 0.02, -23)
            elif ty == "flagcard":
                add("pop", t0 + p.get("in", 0), -22)
            elif ty == "door" and p.get("slamAt") is not None:
                add("slam", t0 + p["slamAt"], -19)
            elif ty == "days":
                for i in range(p.get("n", 10)):
                    add("tick", t0 + p.get("tickFrom", 0) + i * p.get("tickEvery", 0.18), -27)
            elif ty == "timeline":
                add("swish", t0 + 0.3, -28)
            elif ty == "screen":
                add("blip", t0 + 0.1, -27)
            elif ty == "chat":
                for m in p.get("msgs", []):
                    if t0 + m[0] < t1:
                        add("blip", t0 + m[0], -24)
            elif ty == "num":
                add("pop", t0 + p.get("in", 0), -21)
                add("sparkle", t0 + p.get("in", 0) + 0.05, -29)
            elif ty == "crowdgrid":
                add("sparkle", t0 + 0.05, -29)
            elif ty == "bigclock":
                add("ticktock", t0 + 0.05, -31, dur=max(0.5, min(4.0, t1 - t0 - 0.1)))
            elif ty == "phonebuzz":
                add("buzz", t0 + 0.1, -28)
            elif ty == "whiteboard":
                ats = p.get("writeAts") or ([p["writeAt"] + 0.4 * i for i in range(len(p.get("lines", [])))] if p.get("writeAt") is not None else [])
                for i, a in enumerate(ats):
                    if a is not None and a > 0 and i < len(p.get("lines", [])) and p["lines"][i]:
                        add("scribble", t0 + a, -30, dur=0.45)
            elif ty == "rays" and fresh:
                add("swish", t, -30)
        for f in s.get("fx", []):
            if f["type"] == "confetti":
                add("tada", t0 + f.get("from", 0), -26)
            elif f["type"] == "punch":
                add("whoosh", t0 + f["at"] - 0.06, -27)
            elif f["type"] == "flash":
                add("zap", t0 + f["at"], -27)
            elif f["type"] == "shake":
                add("rumble", t0 + f.get("from", 0), -33, dur=max(1.3, min(2.0, min(f.get("to", 9), t1 - t0) - f.get("from", 0))))
            elif f["type"] == "memory":
                add("whoosh", t0 + f.get("from", 0) + 0.02, -28)
            elif f["type"] == "ring":
                add("slam", t0 + f["at"], -24)
            elif f["type"] == "speedlines":
                add("whoosh", t0 + f.get("from", 0), -26)
        for a in s.get("actors", []):
            for w in a.get("hop") or []:
                add("boing", t0 + w[0], -27)
        for e in s.get("sfx", []):  # explicit cues written in story.py
            add(e["name"], t0 + e.get("at", 0), e.get("gain", -24), **({"dur": e["dur"]} if e.get("dur") else {}))
    ev.sort(key=lambda e: e["t"])
    out = []
    for e in ev:  # no machine-gun: same sound within 0.12 s is merged
        if out and out[-1]["name"] == e["name"] and e["t"] - out[-1]["t"] < 0.12:
            continue
        out.append(e)
    return out


def _lufs(path):
    r = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", path, "-af", "ebur128", "-f", "null", "-"],
                       capture_output=True, text=True).stderr
    return float(r.rsplit("I:", 1)[1].split("LUFS")[0])


def voice_sfx(tl_path, voice, video, out):
    """default (DA v2): voice-over on top + cartoon sound effects, low and lightly ducked under the voice.
    CapCut-friendly master (10/12/2026): no dynamic loudnorm (it rides the gain and makes CapCut's
    speed x1.1 sound robotic), high-quality resampling, stereo 48 kHz AAC 320k, a single static gain
    + true-peak limiter. Also writes stems (voice / sfx / silent video) in <out dir>/capcut/."""
    tl = json.load(open(tl_path))
    work = os.path.dirname(os.path.abspath(tl_path))
    fxp = os.path.join(work, "sfx.wav")
    ev = effects_v2(tl)
    sfx.render_bed(ev, tl["duration"], fxp, default_gain_db=-26)
    rs = "aresample=48000:resampler=soxr:precision=28"
    vg = -16 - _lufs(voice)  # static voice gain to -16 LUFS
    vox = os.path.join(work, "voice_clean.wav")
    fxd = os.path.join(work, "sfx_ducked.wav")
    mix = os.path.join(work, "mix.wav")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", voice, "-i", fxp, "-filter_complex",
                    "[0:a]%s,highpass=f=60,volume=%.2fdB,pan=stereo|c0=c0|c1=c0,asplit=3[v][vs][vm];"
                    "[1:a]%s,pan=stereo|c0=c0|c1=c0[f];[f][vs]sidechaincompress=threshold=0.08:ratio=2:attack=30:release=400[fd];"
                    "[fd]asplit=2[fd1][fd2];[vm]apad[vp];[fd1]apad[fp];[vp][fp]amix=inputs=2:normalize=0:duration=longest[m]" % (rs, vg, rs),
                    "-map", "[v]", "-c:a", "pcm_s24le", "-t", "%.3f" % tl["duration"], vox,
                    "-map", "[fd2]", "-c:a", "pcm_s24le", "-t", "%.3f" % tl["duration"], fxd,
                    "-map", "[m]", "-c:a", "pcm_s24le", "-t", "%.3f" % tl["duration"], mix], check=True)
    g = -14 - _lufs(mix)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", mix, "-i", video,
                    "-filter_complex", "[0:a]volume=%.2fdB,alimiter=limit=0.84:attack=5:release=80:level=disabled[a]" % g,
                    "-map", "1:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "320k",
                    "-ar", "48000", "-ac", "2", "-movflags", "+faststart", "-t", "%.3f" % tl["duration"], out], check=True)
    cc = os.path.join(os.path.dirname(os.path.abspath(out)), "capcut")
    os.makedirs(cc, exist_ok=True)
    for src, name in ((vox, "voix_seule.wav"), (fxd, "bruitages_seuls.wav")):
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", src, "-af", "volume=%.2fdB" % g,
                        "-c:a", "pcm_s16le", os.path.join(cc, name)], check=True)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", video, "-c:v", "copy", "-an",
                    "-movflags", "+faststart", os.path.join(cc, "video_sans_son.mp4")], check=True)
    print("-> %s (%d sound effects, CapCut stems in %s)" % (out, len(ev), cc))


def write(path, x):
    x = np.clip(x, -1, 1)
    with wave.open(path, "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes((np.stack([x, x], 1) * 32767).astype(np.int16).tobytes())


def voice_only(voice, video, out):
    """default: the voice-over alone (no music, no sound effects), loudness-normalised for TikTok"""
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", voice, "-i", video,
                    "-filter_complex", "[0:a]aresample=48000,loudnorm=I=-14:TP=-1.5:LRA=11[a]",
                    "-map", "1:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k",
                    "-ar", "48000", "-movflags", "+faststart", "-shortest", out], check=True)
    print("->", out)


def main(tl_path, voice, video, out):
    tl = json.load(open(tl_path))
    d = tl["duration"]
    work = os.path.dirname(os.path.abspath(tl_path))
    mus = os.path.join(work, "music.wav")
    fxp = os.path.join(work, "sfx.wav")
    write(mus, music(d))
    sfx.render_bed(effects(tl), d, fxp, default_gain_db=-18)
    filt = ("[0:a]aresample=48000,asplit=2[v][vs];[1:a]volume=0.11[m];[2:a]volume=1.0[f];"
            "[m][vs]sidechaincompress=threshold=0.05:ratio=4:attack=20:release=300[md];"
            "[v][md][f]amix=inputs=3:normalize=0:duration=first,loudnorm=I=-14:TP=-1.5:LRA=11[a]")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", voice, "-i", mus, "-i", fxp, "-i", video,
                    "-filter_complex", filt, "-map", "3:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k",
                    "-ar", "48000", "-movflags", "+faststart", "-shortest", out], check=True)
    print("->", out)


if __name__ == "__main__":
    # default = voice + low cartoon sound effects; --voice-only = narration alone; --with-music = old music mix
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if "--with-music" in sys.argv:
        main(*args[:4])
    elif "--voice-only" in sys.argv:
        voice_only(args[1], args[2], args[3])
    else:
        voice_sfx(*args[:4])
