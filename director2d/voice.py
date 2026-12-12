#!/usr/bin/env python3
"""Demo voice-over: synthesises script.txt with a local Piper French voice (one sentence per line).
Only used when the project has no voiceover of its own.
    python3 director2d/voice.py projects2d/<p>   ->  input/voiceover.wav
"""
import os, sys, wave
import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def synth(proj, voice="fr_FR-siwis-medium", speed=0.86, gap=0.28):
    from piper import PiperVoice
    from piper.config import SynthesisConfig
    v = PiperVoice.load(os.path.join(ROOT, "assets", "voices", voice + ".onnx"))
    sr = v.config.sample_rate
    lines = [l.strip() for l in open(os.path.join(proj, "input", "script.txt"), encoding="utf-8") if l.strip()]
    parts = [np.zeros(int(0.15 * sr), np.int16)]
    for i, line in enumerate(lines):
        a = np.concatenate([c.audio_int16_array for c in v.synthesize(line.replace("…", ","), SynthesisConfig(length_scale=speed))])
        # trim silence at both ends
        nz = np.where(np.abs(a) > 300)[0]
        if len(nz):
            a = a[max(0, nz[0] - int(0.02 * sr)): nz[-1] + int(0.06 * sr)]
        parts.append(a)
        pause = gap + (0.15 if line.endswith(("?", "»")) else 0)
        parts.append(np.zeros(int(pause * sr), np.int16))
    a = np.concatenate(parts)
    out = os.path.join(proj, "input", "voiceover.wav")
    with wave.open(out, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes(a.tobytes())
    print(f"[voice] {out}  {len(a)/sr:.2f}s")
    return out


if __name__ == "__main__":
    synth(sys.argv[1])
