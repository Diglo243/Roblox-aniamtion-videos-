"""Sound: a soft dark ambient bed + discreet UI sounds, mixed UNDER the untouched voice-over
(STYLE_BIBLE §9). Everything is synthesised (no third-party music)."""
import subprocess
import wave

import numpy as np
from scipy.signal import fftconvolve, butter, sosfilt

SR = 48000


def load(path):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).reshape(-1, 2).copy()


def _env(n, a, r):
    e = np.ones(n, np.float32)
    na, nr = min(n, int(a * SR)), min(n, int(r * SR))
    if na:
        e[:na] = np.linspace(0, 1, na) ** 2
    if nr:
        e[-nr:] *= np.linspace(1, 0, nr) ** 2
    return e


def _reverb_ir(sec=2.8, seed=0):
    rng = np.random.default_rng(seed)
    n = int(sec * SR)
    t = np.arange(n) / SR
    ir = rng.standard_normal((n, 2)).astype(np.float32) * np.exp(-t * 2.4)[:, None]
    sos = butter(2, 5000, "low", fs=SR, output="sos")
    return sosfilt(sos, ir, axis=0).astype(np.float32) * 0.08


NOTE = {"A2": 110.0, "C3": 130.81, "D3": 146.83, "E3": 164.81, "F2": 87.31, "F3": 174.61, "G2": 98.0, "G3": 196.0,
        "A3": 220.0, "B3": 246.94, "C4": 261.63, "D4": 293.66, "E4": 329.63, "F4": 349.23, "G4": 392.0, "A4": 440.0,
        "E5": 659.25, "C5": 523.25, "B4": 493.88, "D5": 587.33}
PROG = {
    "dark": [("A2", "E3", "A3", "C4", "E4"), ("F2", "C3", "F3", "A3", "C4"), ("C3", "G3", "C4", "E4", "G4"), ("G2", "D3", "G3", "B3", "D4")],
    "tender": [("F2", "C3", "F3", "A3", "C4"), ("A2", "E3", "A3", "C4", "E4"), ("C3", "G3", "C4", "E4", "G4"), ("G2", "D3", "G3", "B3", "D4")],
}


def music_bed(dur, mood="dark", seed=1):
    """Sustained pad (detuned partials, slow swells), a soft pulsing high tone and air, through reverb."""
    n = int((dur + 3) * SR)
    t = np.arange(n) / SR
    out = np.zeros((n, 2), np.float32)
    chord_len = 4.0
    prog = PROG.get(mood, PROG["dark"])
    k = 0
    while k * chord_len < dur + 3:
        ch = prog[k % len(prog)]
        s0 = int(k * chord_len * SR)
        s1 = min(n, int((k + 1) * chord_len * SR + 1.2 * SR))
        tt = t[s0:s1] - t[s0]
        e = _env(s1 - s0, 0.9, 1.3)
        seg = np.zeros((s1 - s0, 2), np.float32)
        for j, nm in enumerate(ch):
            f = NOTE[nm]
            for det, pan in ((-0.0025, 0.3), (0.0025, 0.7)):
                ph = 2 * np.pi * f * (1 + det) * tt + j
                v = np.sin(ph) + 0.25 * np.sin(2 * ph) + 0.08 * np.sin(3 * ph)
                amp = 0.06 if j < 2 else 0.045
                seg[:, 0] += (amp * v * (1 - pan)).astype(np.float32)
                seg[:, 1] += (amp * v * pan).astype(np.float32)
        out[s0:s1] += seg * e[:, None]
        k += 1
    # pulsing high tone (as in the references' bed)
    trem = 0.5 + 0.5 * np.sin(2 * np.pi * 4.0 * t)
    hi = 0.018 * np.sin(2 * np.pi * NOTE["E5"] * t) * trem * (0.6 + 0.4 * np.sin(2 * np.pi * 0.07 * t))
    out += hi[:, None].astype(np.float32)
    # air
    rng = np.random.default_rng(seed)
    air = rng.standard_normal((n, 2)).astype(np.float32) * 0.004
    air = sosfilt(butter(2, [800, 3000], "band", fs=SR, output="sos"), air, axis=0)
    out += air.astype(np.float32)
    out = sosfilt(butter(2, 3500, "low", fs=SR, output="sos"), out, axis=0).astype(np.float32)
    wet = np.stack([fftconvolve(out[:, ch], _reverb_ir()[:, ch])[:n] for ch in range(2)], 1).astype(np.float32)
    out = 0.55 * out + 0.9 * wet
    fade = _env(n, 0.4, 2.5)
    return (out * fade[:, None])[: int(dur * SR)]


def _sfx(kind):
    rng = np.random.default_rng(abs(hash(kind)) % 1000)
    if kind in ("pop", "pop_soft", "pop_big"):
        L = 0.09 if kind != "pop_big" else 0.16
        tt = np.arange(int(L * SR)) / SR
        f0, f1 = (1100, 380) if kind == "pop" else (800, 300) if kind == "pop_soft" else (700, 160)
        f = f1 + (f0 - f1) * np.exp(-tt * 45)
        x = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt * (38 if kind != "pop_big" else 22))
        if kind == "pop_big":
            x += 0.3 * rng.standard_normal(len(tt)) * np.exp(-tt * 60)
        g = {"pop": 0.5, "pop_soft": 0.3, "pop_big": 0.6}[kind]
        return (x * g).astype(np.float32)
    if kind == "tick":
        tt = np.arange(int(0.05 * SR)) / SR
        x = np.sin(2 * np.pi * 2400 * tt) * np.exp(-tt * 120) * 0.35
        return x.astype(np.float32)
    if kind in ("whoosh", "swipe"):
        L = 0.38 if kind == "whoosh" else 0.25
        n = int(L * SR)
        x = rng.standard_normal(n).astype(np.float32)
        e = np.sin(np.linspace(0, np.pi, n)) ** 2
        x = sosfilt(butter(2, [500, 4000], "band", fs=SR, output="sos"), x) * e
        return (x * (0.18 if kind == "whoosh" else 0.22)).astype(np.float32)
    if kind == "ding":
        tt = np.arange(int(0.9 * SR)) / SR
        x = (np.sin(2 * np.pi * 1318.5 * tt) + 0.5 * np.sin(2 * np.pi * 2637 * tt)) * np.exp(-tt * 5) * 0.22
        return x.astype(np.float32)
    if kind == "thunder":
        n = int(1.6 * SR)
        x = rng.standard_normal(n).astype(np.float32)
        x = sosfilt(butter(2, 180, "low", fs=SR, output="sos"), x)
        tt = np.arange(n) / SR
        return (x * np.exp(-tt * 2.2) * 1.4 * np.minimum(1, tt * 30)).astype(np.float32)
    if kind == "thud":
        tt = np.arange(int(0.35 * SR)) / SR
        x = np.sin(2 * np.pi * (55 + 60 * np.exp(-tt * 30)) * tt) * np.exp(-tt * 12) * 0.7
        return x.astype(np.float32)
    if kind == "heartbeat":
        tt = np.arange(int(0.6 * SR)) / SR
        b = np.sin(2 * np.pi * 50 * tt) * np.exp(-tt * 25)
        x = b + np.roll(b, int(0.22 * SR)) * 0.7
        return (x * 0.6).astype(np.float32)
    if kind == "type":
        n = int(0.03 * SR)
        x = rng.standard_normal(n).astype(np.float32) * np.exp(-np.arange(n) / SR * 200) * 0.15
        return x
    return np.zeros(10, np.float32)


def mix(voice_path, events, dur, out_wav, music=True, music_db=-6.0, sfx_db=-14.0, mood="dark"):
    v = load(voice_path)
    n = max(len(v), int(dur * SR))
    out = np.zeros((n, 2), np.float32)
    out[: len(v)] += v
    vr = np.sqrt(np.mean(v ** 2)) + 1e-9
    if music:
        bed = music_bed(n / SR, mood)
        br = np.sqrt(np.mean(bed ** 2)) + 1e-9
        # gentle ducking under speech
        env = np.abs(v).mean(1)
        win = int(0.25 * SR)
        envs = np.convolve(env, np.ones(win) / win, "same")
        thr = np.percentile(envs, 40)
        duck = np.where(envs > thr, 10 ** (-9.0 / 20), 1.0).astype(np.float32)
        duck = np.convolve(duck, np.ones(win) / win, "same").astype(np.float32)
        duck = np.pad(duck, (0, n - len(duck)), constant_values=1.0)
        out[: len(bed)] += bed * (vr / br) * 10 ** (music_db / 20) * duck[: len(bed), None]
    sg = vr / 0.12 * 10 ** (sfx_db / 20)
    last = {}
    for (t, kind, gain) in sorted(events):
        if kind in last and t - last[kind] < 0.08:
            continue
        last[kind] = t
        x = _sfx(kind) * gain * sg
        s0 = int(t * SR)
        if s0 >= n:
            continue
        x = x[: n - s0]
        out[s0:s0 + len(x)] += x[:, None]
    peak = np.abs(out).max()
    if peak > 0.98:  # never touch the voice: only pull the bed/sfx down if needed
        extra = out - np.pad(v, ((0, n - len(v)), (0, 0)))
        vpk = np.abs(v).max()
        scale = max(0.0, (0.98 - vpk) / max(1e-6, np.abs(extra).max()))
        out = np.pad(v, ((0, n - len(v)), (0, 0))) + extra * min(1.0, scale)
    pcm = (np.clip(out, -1, 1) * 32767).astype(np.int16)
    w = wave.open(out_wav, "wb")
    w.setnchannels(2)
    w.setsampwidth(2)
    w.setframerate(SR)
    w.writeframes(pcm.tobytes())
    w.close()
    return out_wav
