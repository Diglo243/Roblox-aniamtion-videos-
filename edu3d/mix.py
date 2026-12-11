"""Automatic mix: the voice-over stays on top, always.

  voice   : normalised to `voice_lufs` (default -16 LUFS integrated, stereo / dual-mono)
  music   : integrated loudness = voice - music_below_db (default 22 dB), ducked a further few dB while
            the narrator speaks, fades in/out
  SFX     : every cue is measured (max momentary loudness) and set `rel_db` below the voice for its
            category (whoosh -20, impact -18, animal -16 ... ), sidechain-ducked under speech; vocal
            animal sounds are moved into the nearest pause when possible
  ambience: continuous bed per scene biome, crossfaded, ~ -26 dB under the voice, ducked
  master  : true-peak limiter (4x oversampled, look-ahead), ceiling below `true_peak` (default -1 dBTP)

Returns the mixed stereo signal + a report with the measured levels of every stem / cue.
"""
import numpy as np
from scipy.ndimage import maximum_filter1d, uniform_filter1d
from scipy.signal import resample_poly

import loudness as L
import sound

SR = sound.SR


def voice_activity(v, sr=SR):
    """0..1 envelope of speech activity (smoothed RMS vs. adaptive threshold)"""
    mono = v.mean(axis=1) if v.ndim == 2 else v
    hop = int(0.01 * sr)
    n = len(mono) // hop
    fr = mono[: n * hop].reshape(n, hop)
    e = 10 * np.log10(np.mean(fr ** 2, axis=1) + 1e-10)
    floor, peak = np.percentile(e, 10), np.percentile(e, 95)
    thr = floor + max(8.0, 0.35 * (peak - floor))
    act = (e > thr).astype(float)
    act = maximum_filter1d(act, 15)          # hold 150 ms
    act = uniform_filter1d(act, 8)            # soften edges (80 ms)
    full = np.repeat(act, hop)
    return np.concatenate([full, np.zeros(len(mono) - len(full))])


def place(bed, x, t, gain=1.0):
    if x is None:
        return
    x = np.asarray(x)
    if x.ndim == 1:
        x = np.stack([x, x], axis=1)
    o = int(round(t * SR))
    if o < 0:
        x, o = x[-o:], 0
    n = min(len(x), len(bed) - o)
    if n > 0:
        bed[o:o + n] += x[:n] * gain


def limiter(x, ceiling_db=-1.5, lookahead=0.005, release=0.08):
    """true-peak brickwall: gain computed on the 4x oversampled peak envelope"""
    ceil = L.db(ceiling_db)
    up = np.abs(resample_poly(x, 4, 1, axis=0)).max(axis=1)
    pk = up.reshape(-1, 4).max(axis=1)[: len(x)]
    if len(pk) < len(x):
        pk = np.concatenate([pk, np.zeros(len(x) - len(pk))])
    la = max(1, int(lookahead * SR))
    pk = maximum_filter1d(pk, 2 * la + 1)
    g = np.minimum(1.0, ceil / (pk + 1e-12))
    # instant attack (the look-ahead max filter already anticipates peaks), exponential release
    blk = 64
    nb = int(np.ceil(len(g) / blk))
    gb = np.pad(g, (0, nb * blk - len(g)), constant_values=1.0).reshape(nb, blk).min(axis=1)
    coef = np.exp(-blk / (release * SR))
    ob = np.empty(nb)
    cur = 1.0
    for i in range(nb):
        m = gb[i]
        cur = m if m < cur else m - (m - cur) * coef
        ob[i] = cur
    out = np.minimum(uniform_filter1d(np.repeat(ob, blk)[: len(g)], la), g)
    y = x * out[:, None]
    for _ in range(3):  # final safety: static trim if the oversampled peak still exceeds the ceiling
        tp = L.true_peak_db(y)
        if tp <= ceiling_db + 0.05:
            break
        y *= L.db(ceiling_db - tp - 0.1)
    return y, float(20 * np.log10(out.min() + 1e-12))


def mix(voice_path, duration, plan, cfg, bank, music_path=None, sfx_override=None):
    a = cfg["audio"]
    n = int(round(duration * SR))
    rep = {"cues": []}
    v = sound.load_audio(voice_path, stereo=True)
    v = v[:n] if len(v) >= n else np.concatenate([v, np.zeros((n - len(v), 2))])
    vin = L.integrated(v)
    g = a["voice_lufs"] - vin
    v *= L.db(g)
    rep["voice"] = {"input_lufs": round(vin, 2), "gain_db": round(g, 2), "lufs": round(L.integrated(v), 2)}
    act = voice_activity(v)[:n]
    duck_db = a.get("duck_db", 6.0)
    duck = 1 - (1 - L.db(-duck_db)) * act  # gain multiplier for beds
    vt, vm = L.momentary(v, 0.05)

    def voice_lufs_at(t0, t1):
        sel = vm[(vt >= t0 - 0.2) & (vt <= t1)]
        return float(sel.max()) if len(sel) else -70.0

    # ------------------------------------------------------------- music
    mus = np.zeros((n, 2))
    if a.get("music", True):
        if music_path:
            m = sound.load_audio(music_path, stereo=True)
            src = "file"
        else:
            m = sound.music(duration + 1, mood=cfg.get("music_mood", "wonder"))
            m = np.stack([m, np.roll(m, int(0.011 * SR))], axis=1)  # slight stereo width
            src = "procedural"
        if len(m) < n:  # loop with crossfade
            xf = int(2 * SR)
            out = m.copy()
            while len(out) < n:
                ramp = np.linspace(0, 1, xf)[:, None]
                out[-xf:] = out[-xf:] * (1 - ramp) + m[:xf] * ramp
                out = np.concatenate([out, m[xf:]])
            m = out
        m = m[:n] * sound.env(n, 1.5, 2.5, 1.0)[:, None]
        mi = L.integrated(m)
        target = a["voice_lufs"] - a["music_below_db"]
        m *= L.db(target - mi)
        mus = m * duck[:, None]
        rep["music"] = {"source": src, "lufs": round(L.integrated(mus), 2), "below_voice_db": round(rep["voice"]["lufs"] - L.integrated(mus), 2)}
    # ---------------------------------------------------------- ambience
    amb = np.zeros((n, 2))
    if a.get("ambience", True):
        for k, seg in enumerate(plan["ambience"]):
            d = seg["t1"] - seg["t0"] + 1.6
            files = bank.files_for("amb_" + seg["biome"])
            if files:
                x = sound.load_audio(files[0])
                x = np.tile(x, int(np.ceil(d * SR / len(x))))[: int(d * SR)]
            else:
                x = sound.ambience(seg["biome"], d, seed=31 + k, time=seg["time"])
            x = x * sound.env(len(x), 0.8, 0.8, 1.0)
            place(amb, x, seg["t0"] - 0.8)
        ai = L.integrated(amb)
        if ai > -69:
            amb *= L.db(a["voice_lufs"] + a["rel_db"]["ambience"] - ai)
        amb *= duck[:, None]
        rep["ambience"] = {"lufs": round(L.integrated(amb), 2), "segments": len(plan["ambience"])}
    # --------------------------------------------------------------- sfx
    fx = np.zeros((n, 2))
    speech_pauses = _pauses(act)
    for i, c in enumerate(plan["sfx"]):
        x = bank.get(c["name"], c.get("dur"), c.get("variant", 0), seed=i)
        if x is None:
            continue
        cat = c.get("category") or sound.category(c["name"])
        rel = a["rel_db"].get(cat, -20)
        t = c["t"]
        if c.get("avoid_speech"):
            t = _to_pause(t, len(x) / SR, speech_pauses, window=1.2) if speech_pauses else t
        lvl = L.max_momentary(x)
        gain_db = a["voice_lufs"] + rel - lvl + c.get("gain_db", 0.0)
        x = x * L.db(gain_db)
        # sidechain duck under speech (whooshes / impacts are synced to cuts and stay audible but low)
        o = int(round(t * SR))
        seg_act = act[max(0, o): max(0, o) + len(x)]
        if len(seg_act) < len(x):
            seg_act = np.concatenate([seg_act, np.zeros(len(x) - len(seg_act))])
        dk = a.get("sfx_duck_db", {}).get(cat, duck_db)
        x = x * (1 - (1 - L.db(-dk)) * seg_act)
        place(fx, x, t)
        cue_l = L.max_momentary(x)
        rep["cues"].append({"name": c["name"], "category": cat, "t": round(t, 3), "dur": round(len(x) / SR, 2), "source": bank.used.get(c["name"], "?"),
                            "level_lufs_max": round(cue_l, 1), "voice_lufs_at": round(voice_lufs_at(t, t + len(x) / SR), 1),
                            "below_voice_db": round(voice_lufs_at(t, t + len(x) / SR) - cue_l, 1) if voice_lufs_at(t, t + len(x) / SR) > -60 else None,
                            "moved_to_pause": round(t - c["t"], 2) if abs(t - c["t"]) > 0.01 else 0})
    # ------------------------------------------------------------ master
    master = v + mus + amb + fx
    master, gr = limiter(master, a.get("limiter_ceiling", -1.5))
    rep["master"] = {"lufs": round(L.integrated(master), 2), "true_peak_dbtp": round(L.true_peak_db(master), 2), "max_gain_reduction_db": round(gr, 2)}
    return master.astype(np.float32), rep


def _pauses(act, min_len=0.35):
    hop = int(0.01 * SR)
    a = act[::hop] < 0.05
    out, i = [], 0
    while i < len(a):
        if a[i]:
            j = i
            while j < len(a) and a[j]:
                j += 1
            if (j - i) * 0.01 >= min_len:
                out.append((i * 0.01, j * 0.01))
            i = j
        else:
            i += 1
    return out


def _to_pause(t, d, pauses, window=1.2):
    """move a cue into the closest pause that starts within `window` s (keeps the original time otherwise)"""
    best = None
    for p0, p1 in pauses:
        if p0 - 0.05 <= t <= p1 - 0.3:
            return t
        if abs(p0 - t) <= window:
            if best is None or abs(p0 - t) < abs(best - t):
                best = p0 + 0.03
    return best if best is not None else t
