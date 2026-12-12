#!/usr/bin/env python3
"""Music (ELECTROSOULS, slowed: drop on the landing) + sound effects for WHO MAKES THE JUMP? (36 s).
usage: audio_jump.py music.mp3 out.wav"""
import subprocess
import sys
import numpy as np
from scipy.io import wavfile

import audio as A

A.DUR = 36.0
A.N = int(A.SR * A.DUR)
SR = A.SR
import audio_rope as R  # noqa: E402
import jump as J  # noqa: E402

A.DUR = 36.0           # audio_rope sets 12 s on import: restore
A.N = int(A.SR * A.DUR)

MUSIC_DROP = 46.2            # drop of ELECTROSOULS (slowed), in seconds
OFFSET = MUSIC_DROP - J.LAND


def load_music(path):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-ss', '%.3f' % OFFSET, '-t', '%.3f' % A.DUR, '-i', path,
                          '-ac', '2', '-ar', str(SR), '-f', 's16le', '-'], capture_output=True, check=True).stdout
    m = np.frombuffer(raw, np.int16).astype(np.float64).reshape(-1, 2) / 32768
    out = np.zeros((A.N, 2))
    out[:len(m)] = m[:A.N]
    return out


def step(gain=1.0):
    n = int(0.09 * SR)
    t = np.arange(n) / SR
    return (A.lp(A.rng.standard_normal(n), 900) * np.exp(-t * 45) + np.sin(2 * np.pi * 90 * t) * np.exp(-t * 40) * 0.5) * gain


def sfx():
    b = A.Bus()
    # runs (footsteps) and take-offs
    conf_days = [1.7, J.DAY30 + 0.6, J.DAY100 + 0.2]
    for t0 in conf_days:
        for i in range(4):
            b.add(t0 + 0.42 + i * 0.13, step(), 0.35, pan=0.3)
        b.add(t0 + 0.95, A.whoosh(0.4), 0.5, pan=0.3)
        b.add(t0 + 1.6, A.thud(0.5), 0.45, pan=0.3)
    for a, _, _ in J.COUR_FAILS:
        for i in range(4):
            b.add(a + 0.47 + i * 0.12, step(), 0.4)
        b.add(a + 0.95, A.whoosh(0.4), 0.55)
        b.add(a + 1.15, R.fall_whistle(0.8), 0.45)
        b.add(a + 1.5, A.impact(0.6, 38), 0.55)
    for i in range(4):
        b.add(J.TAKE - 0.55 + i * 0.13, step(), 0.5)
    b.add(J.TAKE, A.whoosh(0.6), 0.7)
    b.add(J.LAND, A.impact(1.0, 40), 1.0)
    b.add(J.LAND, A.crack(), 0.6)
    b.add(J.LAND + 0.05, A.shimmer(1.6), 0.8)
    b.add(J.MORPH, A.shimmer(1.4), 0.6)
    # the two CONFIDENCE runners after the landing: steps, take-offs, landings, counter ticks
    for who, pan in (('cour', -0.15), ('conf', 0.25)):
        prev_n, prev_step, air = 0, None, False
        for i in range(int((36 - J.RUN0[who]) * 240)):
            t = J.RUN0[who] + i / 240
            xw = J.run_xw(who, t)
            n = J.gaps_jumped(who, t)
            in_air = any(J.EL + k * J.P - 30 <= xw <= J.ER + k * J.P + 110 for k in range(1, 30))
            if n != prev_n:
                b.add(t, A.whoosh(0.35), 0.45, pan=pan)
                b.add(t, A.tick(2600), 0.3, pan=pan)
                prev_n = n
            if air and not in_air:
                b.add(t, A.thud(0.45), 0.45, pan=pan)
            air = in_air
            k = int(xw // 130)
            if not in_air and prev_step is not None and k != prev_step:
                b.add(t, step(), 0.3, pan=pan)
            prev_step = k
    # rocks of thoughts falling on FEAR
    for t0, *_ in J.ROCKS:
        b.add(t0 + 0.35, A.thud(0.6), 0.55, pan=-0.3)
    # counter ticks (COURAGE montage)
    last = None
    for i in range(int(5.0 * 60)):
        t = J.DAY30 + i / 60
        n = J.count('cour', t)
        if n != last:
            b.add(t, A.tick(2600), 0.25)
            last = n
    # time cards, punchline, call to action
    for c in (J.CARD1, J.CARD2):
        b.add(c, A.whoosh(0.6), 0.5)
        b.add(c + 0.1, A.impact(0.5, 45), 0.5)
    b.add(26.7, A.impact(0.7, 42), 0.6)
    b.add(31.5, A.impact(0.8, 40), 0.7)
    b.add(31.55, A.shimmer(1.2), 0.5)
    return b.x


def main():
    music, out = sys.argv[1], sys.argv[2]
    m = load_music(music)
    s = sfx()
    s = s / (np.max(np.abs(s)) + 1e-9)
    mix = m * 0.55 + s * 0.85
    fo = int(0.65 * SR)
    mix[-fo:] *= np.linspace(1, 0, fo)[:, None] ** 2
    mix = np.tanh(mix * 0.9)
    wavfile.write(out, SR, (mix / (np.max(np.abs(mix)) + 1e-9) * 0.95 * 32767).astype(np.int16))
    print('audio', out, len(mix) / SR, 'music offset %.2f s' % OFFSET)


if __name__ == '__main__':
    main()
