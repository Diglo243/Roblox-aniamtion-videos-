"""Soundtrack for 2D videos: procedural light-hearted music bed (plucks + marimba + bass + shaker),
sound effects placed from the timeline (pops on appearances, whooshes on whip transitions, dings),
mixed UNDER the untouched voice-over, then muxed with the rendered picture.
usage: python3 director2d/audio.py <timeline.json> <voiceover> <video.mp4> <out.mp4> [--with-music]
Default output: voice-over only (no music, no sound effects)."""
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
    # default = voice only (the user's choice); pass --with-music to add the music bed and sound effects
    if "--with-music" in sys.argv:
        main(*[a for a in sys.argv[1:] if a != "--with-music"][:4])
    else:
        voice_only(sys.argv[2], sys.argv[3], sys.argv[4])
