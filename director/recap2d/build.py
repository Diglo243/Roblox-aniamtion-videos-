#!/usr/bin/env python3
"""Recap-2D pipeline: voice-over + direction.py -> 1080x1920 TikTok video in the « Recap 2D » art direction.

usage: python3 director/recap2d/build.py projects/<p> [--stills] [--skip-render]

projects/<p>/input/voiceover.(mp3|wav|m4a)
projects/<p>/direction.py   SHOTS = [{"w": <first word index>, "bg": ..., "actors": [...], ...}, ...]
                            WORD_FIX = {index: "text" or ""}   (optional, fixes transcription)
projects/<p>/input/words.json word timings (auto-created with faster-whisper if WHISPER_MODEL is set)
"""
import json
import os
import re
import runpy
import subprocess
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.join(ROOT, "director"))
import sfx  # noqa: E402

SR = 48000


def sh(cmd):
    print("+", " ".join(cmd[:6]), "…" if len(cmd) > 6 else "")
    subprocess.run(cmd, check=True)


def probe_dur(p):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p],
                                capture_output=True, text=True).stdout)


def transcribe(audio, out):
    from faster_whisper import WhisperModel
    m = WhisperModel(os.environ["WHISPER_MODEL"], device="cpu", compute_type="int8")
    a = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", audio, "-ac", "1", "-ar", "16000", "-f", "f32le", "-"],
                                     capture_output=True).stdout, np.float32)
    segs, _ = m.transcribe(a, language="fr", word_timestamps=True, beam_size=5)
    words = [{"w": w.word.strip(), "s": w.start, "e": w.end} for s in segs for w in s.words]
    json.dump(words, open(out, "w"), ensure_ascii=False, indent=0)


def merge_words(raw, fixes):
    toks = []
    for i, w in enumerate(raw):
        txt = fixes.get(i, w["w"]) if fixes else w["w"]
        toks.append(dict(w, w=txt, i=i))
    out = []
    for t in toks:
        if t["w"] == "":
            continue
        if out and (t["w"].startswith("'") or t["w"].startswith("-") or t.get("join")):
            out[-1]["w"] += t["w"]; out[-1]["e"] = t["e"]; out[-1]["last"] = t["i"]; continue
        out.append(dict(t, first=t["i"], last=t["i"]))
    return out


def caption_groups(words, max_words=4, max_chars=17):
    groups, cur = [], []
    for k, w in enumerate(words):
        if cur:
            prev = cur[-1]
            chars = sum(len(x["w"]) + 1 for x in cur) + len(w["w"])
            if len(cur) >= max_words or re.search(r"[,.;:!?]$", prev["w"]) or w["s"] - prev["e"] > 0.45 or chars > max_chars + 6:
                groups.append(cur); cur = []
        cur.append(w)
    if cur:
        groups.append(cur)
    res = []
    for gi, g in enumerate(groups):
        t1 = groups[gi + 1][0]["s"] if gi + 1 < len(groups) else g[-1]["e"] + 0.6
        if t1 - g[-1]["e"] > 0.7:
            t1 = g[-1]["e"] + 0.45
        res.append({"t0": round(g[0]["s"] - 0.03, 3), "t1": round(t1 - 0.03, 3),
                    "words": [{"w": w["w"].upper(), "t": round(w["s"] - 0.03, 3)} for w in g]})
    return res


# ------------------------------------------------------------------ music (procedural, dark tension bed)
def _lp_fft(x, cutoff):
    X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / SR)
    X *= 1 / (1 + (f / cutoff) ** 4)
    return np.fft.irfft(X, len(x))


def _note(f, d, kind="saw", a=0.01, r=0.2):
    t = np.arange(int(d * SR)) / SR
    if kind == "saw":
        x = sum(np.sin(2 * np.pi * f * k * t + k) / k for k in range(1, 9))
    elif kind == "sine":
        x = np.sin(2 * np.pi * f * t)
    elif kind == "pluck":
        x = (np.sin(2 * np.pi * f * t) + 0.4 * np.sin(4 * np.pi * f * t)) * np.exp(-t * 6)
    env = np.ones_like(t); na, nr = max(1, int(a * SR)), max(1, int(r * SR))
    env[:na] = np.linspace(0, 1, na); env[-nr:] *= np.linspace(1, 0, nr)
    return x * env


def music(duration, marks):
    """marks: dict with 'drop' (list of t where the beat stops for ~1 bar), 'build' t, 'hit' list."""
    n = int(duration * SR) + SR
    bpm = 84; beat = 60 / bpm; bar = beat * 4
    # C minor: Cm  Ab  Eb  Bb  (i VI III VII)
    prog = [(130.81, [261.63, 311.13, 392.0]), (103.83, [207.65, 261.63, 311.13]), (155.56, [233.08, 311.13, 392.0]), (116.54, [233.08, 293.66, 349.23])]
    pad = np.zeros(n); bass = np.zeros(n); drums = np.zeros(n); arp = np.zeros(n)
    rng = np.random.default_rng(7)
    kick = sfx._norm(np.sin(2 * np.pi * np.cumsum(55 + 110 * np.exp(-np.arange(int(0.35 * SR)) / SR * 30)) / SR) * np.exp(-np.arange(int(0.35 * SR)) / SR * 9))
    hat = sfx._norm(np.diff(rng.standard_normal(int(0.05 * SR) + 1)) * np.exp(-np.arange(int(0.05 * SR)) / SR * 90))
    clapn = rng.standard_normal(int(0.2 * SR)); clap = sfx._norm(np.diff(np.concatenate([[0], clapn])) * np.exp(-np.arange(len(clapn)) / SR * 22))
    nb = int(duration / bar) + 2
    drops = marks.get("drop", [])
    for b in range(nb):
        t0 = b * bar
        root, chord = prog[(b // 2) % 4]
        o = int(t0 * SR)
        p = sum(_note(f, bar + 0.3, "saw", 0.4, 0.5) for f in chord) * 0.22
        L = min(len(p), n - o)
        if L > 0:
            pad[o:o + L] += p[:L]
        in_drop = any(d - 0.05 <= t0 < d + bar - 0.05 for d in drops)
        for k in range(8):  # bass 8ths
            tt = t0 + k * beat / 2
            if k in (0, 3, 4, 6):
                s = _note(root / 2, beat * 0.45, "sine", 0.005, 0.08); oo = int(tt * SR); LL = max(0, min(len(s), n - oo))
                if LL > 0 and not in_drop:
                    bass[oo:oo + LL] += s[:LL]
        if not in_drop and t0 > 0.5:
            for k in (0, 2.5):
                oo = int((t0 + k * beat) * SR); LL = max(0, min(len(kick), n - oo)); drums[oo:oo + LL] += kick[:LL] * 0.9
            for k in (1, 3):
                oo = int((t0 + k * beat) * SR); LL = max(0, min(len(clap), n - oo)); drums[oo:oo + LL] += clap[:LL] * 0.35
            for k in range(8):
                oo = int((t0 + k * beat / 2) * SR); LL = max(0, min(len(hat), n - oo)); drums[oo:oo + LL] += hat[:LL] * (0.22 if k % 2 else 0.12)
            if t0 >= marks.get("build", 1e9):
                for k in range(16):
                    if k % 2:
                        oo = int((t0 + k * beat / 4) * SR); LL = max(0, min(len(hat), n - oo)); drums[oo:oo + LL] += hat[:LL] * 0.08
        # dark pluck arpeggio
        for k in range(8):
            f = chord[[0, 1, 2, 1, 0, 2, 1, 2][k]] * 2
            s = _note(f, beat * 0.9, "pluck", 0.002, 0.2) * (0.16 if not in_drop else 0.24)
            oo = int((t0 + k * beat / 2) * SR); LL = max(0, min(len(s), n - oo))
            if LL > 0:
                arp[oo:oo + LL] += s[:LL]
    pad = _lp_fft(pad, 900)
    # sidechain pump from kick positions
    pump = np.ones(n)
    for b in range(nb):
        for k in (0, 2.5):
            oo = int((b * bar + k * beat) * SR); L = int(0.25 * SR)
            if oo < n:
                seg = 1 - 0.45 * np.exp(-np.arange(min(L, n - oo)) / SR * 14)
                pump[oo:oo + len(seg)] = np.minimum(pump[oo:oo + len(seg)], seg)
    mix = pad * pump * 0.9 + bass * pump * 0.55 + drums * 0.55 + _lp_fft(arp, 3500) * 0.8
    for h in marks.get("hit", []):
        s = sfx.boom(1.6) * 0.8; oo = int(h * SR); LL = max(0, min(len(s), n - oo)); mix[oo:oo + LL] += s[:LL]
    mix = mix[: int(duration * SR)]
    fade = int(1.5 * SR); mix[-fade:] *= np.linspace(1, 0, fade); mix[: int(0.3 * SR)] *= np.linspace(0, 1, int(0.3 * SR))
    return sfx._norm(mix, 0.7)


def main():
    proj = os.path.abspath(sys.argv[1]); stills = "--stills" in sys.argv
    work = os.path.join(proj, "work"); os.makedirs(work, exist_ok=True)
    inp = os.path.join(proj, "input")
    vo = next(os.path.join(inp, f) for f in sorted(os.listdir(inp)) if f.startswith("voiceover"))
    vdur = probe_dur(vo)
    wpath = os.path.join(inp, "words.json")
    if not os.path.exists(wpath):
        transcribe(vo, wpath)
    raw = json.load(open(wpath))
    d = runpy.run_path(os.path.join(proj, "direction.py"))
    words = merge_words(raw, d.get("WORD_FIX", {}))
    caps = caption_groups(words)
    start_of = {w["first"]: w["s"] for w in words}
    shots = []
    S = d["SHOTS"]
    duration = round(vdur + 0.35, 3)
    for k, s in enumerate(S):
        t0 = 0.0 if k == 0 else max(0.0, raw[s["w"]]["s"] - 0.06)
        shots.append(dict(s, id=k, t0=round(t0, 3)))
    for k, s in enumerate(shots):
        s["dur"] = round((shots[k + 1]["t0"] if k + 1 < len(shots) else duration) - s["t0"], 3)
    tl = {"duration": duration, "shots": shots, "captions": caps}
    json.dump(tl, open(os.path.join(work, "timeline.json"), "w"), ensure_ascii=False, indent=1)
    durs = [s["dur"] for s in shots]
    print(f"[recap2d] {len(shots)} shots, avg {np.mean(durs):.2f}s median {np.median(durs):.2f}s min {min(durs):.2f} max {max(durs):.2f}; "
          f"{len(shots) / duration * 60:.1f} cuts/min; {len(caps)} caption groups")
    if stills:
        sh(["node", os.path.join(HERE, "render.js"), os.path.join(work, "timeline.json"), "-", "--stills", os.path.join(work, "stills")])
        return
    silent = os.path.join(work, "video_silent.mp4")
    if "--skip-render" not in sys.argv:
        sh(["node", os.path.join(HERE, "render.js"), os.path.join(work, "timeline.json"), silent])
    # audio: music + sfx bed + voice
    marks = d.get("MUSIC")  # default: no background music (channel choice); a dict enables it
    if marks is None:  # MUSIC = None in direction.py -> no background music
        m = np.zeros(int(duration * SR))
    else:
        m = music(duration, {"drop": [raw[i]["s"] for i in marks.get("drop_words", [])],
                                 "build": raw[marks["build_word"]]["s"] if "build_word" in marks else 1e9,
                             "hit": [raw[i]["s"] for i in marks.get("hit_words", [])]})
    sfx.write_wav(os.path.join(work, "music.wav"), m)
    events = []
    for s in shots:
        for e in s.get("sfx", []):
            events.append({"name": e[0], "t": s["t0"] + e[1], "gain": e[2] if len(e) > 2 else -16})
        if s.get("stamp"):
            events.append({"name": "boom", "t": s["t0"] + s["stamp"].get("at", 0.25), "gain": -15})
        if s.get("whoosh"):
            events.append({"name": "whoosh", "t": s["t0"] - 0.2, "gain": -20})
    sfx.render_bed(events, duration, os.path.join(work, "sfx.wav"))
    out_dir = os.path.join(proj, "output"); os.makedirs(out_dir, exist_ok=True)
    final = os.path.join(out_dir, "final_tiktok_video.mp4")
    mg = d.get("MUSIC_GAIN_DB", -15)
    fc = (f"[1:a]aresample=48000,loudnorm=I=-14:TP=-1.5:LRA=7,aresample=48000,acompressor=threshold=-18dB:ratio=3:attack=5:release=80,asplit[v][vk];"
          f"[2:a]volume={mg}dB[m];[3:a]volume=0dB[s];"
          f"[m][vk]sidechaincompress=threshold=0.05:ratio=4:attack=20:release=300[md];"
          f"[v][md][s]amix=inputs=3:normalize=0:duration=longest,loudnorm=I=-10:TP=-1:LRA=6,aresample=48000[a]")
    sh(["ffmpeg", "-y", "-loglevel", "error", "-i", silent, "-i", vo, "-i", os.path.join(work, "music.wav"), "-i", os.path.join(work, "sfx.wav"),
        "-filter_complex", fc, "-map", "0:v", "-map", "[a]", "-c:v", "libx264", "-preset", "slow", "-crf", "18", "-profile:v", "high",
        "-pix_fmt", "yuv420p", "-r", "30", "-c:a", "aac", "-b:a", "192k", "-t", str(duration), "-movflags", "+faststart", final])
    os.makedirs(os.path.join(ROOT, "output", os.path.basename(proj)), exist_ok=True)
    sh(["cp", final, os.path.join(ROOT, "output", os.path.basename(proj), "final_tiktok_video.mp4")])
    print("[recap2d] ->", final)


if __name__ == "__main__":
    main()
