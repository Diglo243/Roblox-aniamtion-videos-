#!/usr/bin/env python3
"""2D animated history video pipeline (TikTok 1080x1920, 30 fps, H.264).

    python3 histoire/make.py histoire/projets/<name> [--from voice|align|render|mix] [--stills] [--workers N]

Project folder:
    script.txt        narration (used verbatim, never modified)
    direction.py      cast + shot list (each shot starts on a cue phrase of the script)
    input/voiceover.* optional recorded narration; otherwise a French neural TTS (Piper) reads the script
Output:
    output/final_tiktok_video.mp4  (+ copy in output/<name>/)
"""
import argparse
import difflib
import json
import math
import os
import re
import shutil
import subprocess
import sys
import unicodedata
import wave

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import audio  # noqa: E402

FPS = 30
VOICE_MODEL = os.environ.get("PIPER_VOICE", os.path.join(HERE, "voices", "fr_FR-tom-medium.onnx"))


def log(*a):
    print("[histoire]", *a, flush=True)


def run(cmd, **kw):
    r = subprocess.run(cmd, capture_output=True, text=True, **kw)
    if r.returncode:
        print(r.stdout[-3000:], r.stderr[-3000:])
        raise SystemExit(f"command failed: {' '.join(cmd[:4])}")
    return r.stdout


def duration(path):
    return float(run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", path]).strip())


def read_pcm(path, sr=16000):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-ac", "1", "-ar", str(sr), "-f", "s16le", "-"], capture_output=True).stdout
    return np.frombuffer(raw, np.int16).astype(np.float32) / 32768


# ---------------------------------------------------------------- text
def norm_tok(w):
    w = w.lower().replace("’", "'").replace("œ", "oe")
    w = unicodedata.normalize("NFD", w)
    w = "".join(c for c in w if unicodedata.category(c) != "Mn")
    return re.sub(r"[^a-z0-9']", "", w)


def tokenize(text):
    text = re.sub(r"\[[^\]]*\]", " ", text)  # voice-direction tags ([Grave], [Ironique]...) are not spoken nor captioned
    toks = []
    for m in re.finditer(r"\S+", text):
        raw = m.group(0)
        core = raw.strip("«»\"“”()…—–-.,;:!?")
        if not core:
            if toks:
                toks[-1]["punct"] += raw
            continue
        lead = raw[: raw.find(core)]
        punct = raw[raw.find(core) + len(core):]
        toks.append({"w": core, "lead": lead, "punct": punct, "n": norm_tok(core)})
    return toks


# ---------------------------------------------------------------- voice
def make_voice(proj, work):
    inp = os.path.join(proj, "input")
    for ext in ("wav", "mp3", "m4a", "aac", "flac", "ogg"):
        p = os.path.join(inp, f"voiceover.{ext}")
        if os.path.exists(p):
            log("voice-over provided:", p)
            run(["ffmpeg", "-y", "-v", "error", "-i", p, "-ac", "1", "-ar", "48000", os.path.join(work, "voice.wav")])
            return
    if not os.path.exists(VOICE_MODEL):
        raise SystemExit(f"No voiceover in {inp} and no TTS voice at {VOICE_MODEL} (run histoire/setup.sh)")
    cfg = load_direction(proj)
    log("synthesising narration with Piper:", os.path.basename(VOICE_MODEL))
    text = open(os.path.join(proj, "script.txt"), encoding="utf-8").read()
    speak = re.sub(r"\[[^\]]*\]", " ", text)
    for a, b in cfg.get("SAY", {}).items():  # pronunciation hints for the TTS only (captions keep the script)
        speak = speak.replace(a, b)
    raw = os.path.join(work, "tts_raw.wav")
    subprocess.run([sys.executable, "-m", "piper", "-m", VOICE_MODEL, "--length-scale", str(cfg.get("TTS_SPEED", 0.9)),
                    "--sentence-silence", str(cfg.get("TTS_PAUSE", 0.18)), "-f", raw], input=speak, text=True, check=True, capture_output=True)
    # light broadcast polish: trim leading silence, gentle EQ/compression
    run(["ffmpeg", "-y", "-v", "error", "-i", raw, "-af",
         "silenceremove=start_periods=1:start_threshold=-45dB,highpass=f=70,equalizer=f=3000:t=q:w=1.2:g=2,acompressor=threshold=-20dB:ratio=3:attack=5:release=80,apad=pad_dur=0.05",
         "-ac", "1", "-ar", "48000", os.path.join(work, "voice.wav")])


# ---------------------------------------------------------------- alignment
def align(script_text, voice, lang="fr"):
    from faster_whisper import WhisperModel
    a = read_pcm(voice)
    model = WhisperModel(os.environ.get("WHISPER_MODEL", "small"), device="cpu", compute_type="int8")
    segs, _ = model.transcribe(a, language=lang, word_timestamps=True)
    hw = []
    for s in segs:
        for w in s.words:
            for part in w.word.strip().split():
                hw.append({"n": norm_tok(part), "s": w.start, "e": w.end})
    hw = [h for h in hw if h["n"]]
    toks = tokenize(script_text)
    A, B = [t["n"] for t in toks], [h["n"] for h in hw]
    sm = difflib.SequenceMatcher(a=A, b=B, autojunk=False)
    for blk in sm.get_matching_blocks():
        for k in range(blk.size):
            toks[blk.a + k]["s"], toks[blk.a + k]["e"] = hw[blk.b + k]["s"], hw[blk.b + k]["e"]
    # unmatched script words (numbers read aloud, etc.): map to the whisper words that sit in the gap
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag in ("replace", "delete") and i2 > i1:
            if tag == "replace" and i2 - i1 == j2 - j1:  # same number of words: pair them one to one
                for k in range(i2 - i1):
                    toks[i1 + k]["s"], toks[i1 + k]["e"] = hw[j1 + k]["s"], hw[j1 + k]["e"]
                continue
            if j2 > j1:
                s, e = hw[j1]["s"], hw[j2 - 1]["e"]
            else:
                s = toks[i1 - 1]["e"] if i1 > 0 and "e" in toks[i1 - 1] else 0.0
                e = next((toks[k]["s"] for k in range(i2, len(toks)) if "s" in toks[k]), s + 0.3 * (i2 - i1))
            L = sum(max(1, len(toks[k]["n"])) for k in range(i1, i2))
            acc = 0
            for k in range(i1, i2):
                ln = max(1, len(toks[k]["n"]))
                toks[k]["s"] = s + (e - s) * acc / L
                acc += ln
                toks[k]["e"] = s + (e - s) * acc / L
    dur = duration(voice)
    for i, t in enumerate(toks):  # safety: monotonic
        t.setdefault("s", toks[i - 1]["e"] if i else 0.0)
        t.setdefault("e", t["s"] + 0.25)
        if i and t["s"] < toks[i - 1]["s"]:
            t["s"] = toks[i - 1]["s"] + 0.01
        t["e"] = min(max(t["e"], t["s"] + 0.05), dur)
    matched = sum(blk.size for blk in sm.get_matching_blocks())
    log(f"alignment: {matched}/{len(toks)} script words matched to the audio")
    return toks


# ---------------------------------------------------------------- direction
def load_direction(proj):
    g = {"__file__": os.path.join(proj, "direction.py")}
    exec(open(os.path.join(proj, "direction.py"), encoding="utf-8").read(), g)
    return g


def find_cue(toks, cue, start):
    want = [norm_tok(x) for x in cue.split() if norm_tok(x)]
    for i in range(start, len(toks) - len(want) + 1):
        if all(toks[i + k]["n"] == w or toks[i + k]["n"].split("'")[-1] == w for k, w in enumerate(want)):
            return i
    raise SystemExit(f"cue not found after word {start}: «{cue}»")


def resolve_times(obj, toks, i0, t0):
    """replace '@word' / '@word+0.3' / '@word:end' strings by local seconds."""
    if isinstance(obj, dict):
        return {k: resolve_times(v, toks, i0, t0) for k, v in obj.items()}
    if isinstance(obj, list):
        return [resolve_times(v, toks, i0, t0) for v in obj]
    if isinstance(obj, str) and obj.startswith("@"):
        m = re.match(r"@(.+?)(:end)?([+-][0-9.]+)?$", obj)
        phrase, end, off = m.group(1), m.group(2), float(m.group(3) or 0)
        i = find_cue(toks, phrase.replace("_", " "), i0)
        n = len([x for x in phrase.replace("_", " ").split() if norm_tok(x)])
        t = toks[i + n - 1]["e"] if end else toks[i]["s"]
        return round(max(0.0, t - t0 + off), 3)
    return obj


def build_timeline(proj, work, toks, vdur, cfg):
    shots_in = cfg["SHOTS"]
    tail = cfg.get("TAIL", 0.9)
    total = vdur + tail
    lead = cfg.get("LEAD", 0.06)
    pos, starts = 0, []
    for k, s in enumerate(shots_in):
        if k == 0:
            starts.append((0, 0.0))
            continue
        i = find_cue(toks, s["at"], pos)
        pos = i
        starts.append((i, max(0.0, toks[i]["s"] - lead)))
    shots, header = [], {"series": cfg.get("SERIES", "")}
    for k, s in enumerate(shots_in):
        i0, t0 = starts[k]
        t1 = starts[k + 1][1] if k + 1 < len(shots_in) else total
        s2 = {kk: v for kk, v in s.items() if kk not in ("at", "date", "place", "sfx")}
        s2 = resolve_times(s2, toks, i0, t0)
        for key in ("date", "place"):
            if key in s:
                header[key] = s[key]
        s2["header"] = dict(header)
        s2["t0"], s2["t1"] = round(t0, 4), round(t1, 4)
        s2["_i0"] = i0
        s2["_sfx"] = resolve_times(s.get("sfx", []), toks, i0, t0)
        shots.append(s2)
    # captions
    red = {norm_tok(w) for w in cfg.get("RED", [])}
    groups, cur = [], []
    maxw, maxc = cfg.get("CAP_WORDS", 3), cfg.get("CAP_CHARS", 17)
    for i, t in enumerate(toks):
        cur.append(t)
        chars = sum(len(x["w"]) + 1 for x in cur)
        nxt = toks[i + 1] if i + 1 < len(toks) else None
        brk = bool(re.search(r"[.!?…,;:]", t["punct"])) or len(cur) >= maxw or chars >= maxc
        if nxt and not brk and chars + len(nxt["w"]) > maxc + 2:
            brk = True
        if brk:
            groups.append(cur)
            cur = []
    if cur:
        groups.append(cur)
    caps = []
    for gi, g in enumerate(groups):
        st = g[0]["s"] - 0.03
        en = groups[gi + 1][0]["s"] - 0.03 if gi + 1 < len(groups) else g[-1]["e"] + 0.5
        if gi + 1 < len(groups) and groups[gi + 1][0]["s"] - g[-1]["e"] > 0.7:
            en = g[-1]["e"] + 0.35
        words = []
        for x in g:
            disp = x["lead"].replace("«", "").replace("“", "") + x["w"] + re.sub(r"[«»\"“”]", "", x["punct"])
            disp = disp.rstrip(",;:")
            words.append({"w": disp, "red": x["n"] in red or bool(re.search(r"\d", x["w"])) or x["n"].split("'")[-1] in red, "t0": x["s"]})
        caps.append({"t0": round(st, 3), "t1": round(en, 3), "words": words})
    # mouth amplitude envelope
    a = read_pcm(os.path.join(work, "voice.wav"), 16000)
    hop = 16000 // FPS
    env = np.array([np.sqrt(np.mean(a[i:i + hop * 2] ** 2)) for i in range(0, len(a), hop)])
    env = np.clip(env / (np.percentile(env, 95) + 1e-6), 0, 1)
    env[env < 0.12] = 0
    tl = {"duration": round(total, 3), "cast": cfg["CAST"], "extras": cfg.get("EXTRAS", []), "shots": shots,
          "captions": caps, "amp": [round(float(x), 3) for x in env], "amp_fps": FPS, "capStyle": cfg.get("CAP_STYLE", {}), "lift": cfg.get("LIFT", 0)}
    return tl


# ---------------------------------------------------------------- layout check
def layout_check(tl, cfg):
    """warn when a character (body or face) would sit under the caption band."""
    cap_y = tl.get("capStyle", {}).get("y", 1572)
    band = (cap_y - 52, cap_y + 52)
    probs = []
    for k, s in enumerate(tl["shots"]):
        if s.get("noCaption"):
            continue
        dur = s["t1"] - s["t0"]
        cz = max(s.get("cam", {}).get("from", {}).get("z", 1), s.get("cam", {}).get("to", {}).get("z", 1)) if "keys" not in s.get("cam", {}) else 1.0
        for a in s.get("actors", []):
            look = tl["cast"].get(a["id"], {})
            sc = a.get("s", 1) * (0.82 if look.get("kid") else 1) * look.get("size", 1)
            ys = [a["y"]] + [p[2] for p in a.get("path", []) if len(p) > 2]
            xs = [a["x"]] + [p[1] for p in a.get("path", [])]
            for y in ys:
                top = y - 560 * sc
                # project through the camera zoom around the screen centre
                lift = s.get("lift", tl.get("lift", 0))
                y_s, top_s = 960 + (y - lift - 960) * cz, 960 + (top - lift - 960) * cz
                if y_s > band[0] + 10 and top_s < band[1] and any(-100 < x < 1180 for x in xs):
                    probs.append(f"shot #{k} ({s['t0']:.1f}s): {a['id']} feet at {y_s:.0f}px overlap the caption band {band[0]}–{band[1]}")
                    break
    for p in probs:
        log("LAYOUT", p)
    if probs and cfg.get("STRICT_LAYOUT", True):
        raise SystemExit(f"{len(probs)} layout problem(s): characters under the captions")


# ---------------------------------------------------------------- sound design
AUTO = {"whip": ("swish", -12), "whipL": ("swish", -12), "punch": ("thud", -14), "flash": ("hit", -16), "glitch": ("glitch", -18),
        "drop": ("thud", -12), "zoomout": ("whoosh", -16), "rise": ("swish", -16)}


def sound_events(tl, cfg):
    ev = []
    for s in tl["shots"]:
        T = s["t0"]
        tr = s.get("trans", "cut")
        if s.get("quiet"):  # solemn shots: only the effects written by hand
            for x in s.get("_sfx", []):
                ev.append({"name": x[1], "t": T + x[0], "gain": x[2] if len(x) > 2 else -14, **({"d": x[3]} if len(x) > 3 else {})})
            continue
        if tr in AUTO:
            ev.append({"name": AUTO[tr][0], "t": T, "gain": AUTO[tr][1]})
        for p in (s.get("props", []) + s.get("overlay", []) + s.get("propsBack", [])):
            t0 = T + (p.get("t0") or 0)
            ty = p["type"]
            if ty == "stamp":
                ev.append({"name": "stamp", "t": t0 + 0.08, "gain": -9})
            elif ty == "doc":
                ev.append({"name": "paper", "t": t0, "gain": -14})
                if p.get("stamp"):
                    ev.append({"name": "stamp", "t": T + p["stamp"].get("t0", 0) + 0.08, "gain": -9})
                if p.get("sign") is not None:
                    ev.append({"name": "scribble", "t": T + p["sign"], "gain": -16})
                if p.get("strike"):
                    for st in p["strike"].values() if isinstance(p["strike"], dict) else p["strike"]:
                        if st is not None:
                            ev.append({"name": "scribble", "t": T + st, "gain": -18})
            elif ty == "counter":
                ev.append({"name": "roll", "t": t0 + 0.1, "gain": -15})
            elif ty in ("photo", "calendar"):
                ev.append({"name": "paper", "t": t0, "gain": -14})
                if ty == "photo" and p.get("erase"):
                    ev.append({"name": "scribble", "t": T + p["erase"]["t0"], "gain": -14})
            elif ty == "envelope":
                ev.append({"name": "swish", "t": t0, "gain": -14})
            elif ty in ("symbol", "bubble", "label", "reticle"):
                ev.append({"name": "pop", "t": t0, "gain": -17})
            elif ty == "grid":
                ev.append({"name": "typewriter", "t": t0, "gain": -18})
            elif ty == "van" and p.get("dur"):
                ev.append({"name": "car", "t": max(T, t0 - 0.3), "gain": -14, "d": p["dur"] + 0.8})
            elif ty == "door":
                for k in p.get("knock", []):
                    ev.append({"name": "knock", "t": T + k, "gain": -6})
            elif ty == "title":
                ev.append({"name": "hit", "t": t0, "gain": -12})
            elif ty == "train":
                ev.append({"name": "car", "t": t0, "gain": -16, "d": p.get("dur", 3)})
        if s.get("roulette"):
            o = s["roulette"]
            spin, N, step = o.get("spin", 3.0), len(o["cards"]), 1.0
            total = (o.get("turns", 2) * N + o["winner"]) * step
            ev.append({"name": "drumroll", "t": T, "gain": -16, "d": spin})
            for k in range(1, int(total) + 1):
                tk = spin * (1 - (1 - k / total) ** (1 / 3))
                ev.append({"name": "tick", "t": T + tk, "gain": -10})
            ev.append({"name": "hit", "t": T + spin, "gain": -10})
        if s.get("reveal"):
            lock = s["reveal"].get("lock", 0.9)
            ev.append({"name": "glitch", "t": T, "gain": -14})
            ev.append({"name": "riser", "t": T + max(0, lock - 0.9), "gain": -16, "d": 0.9})
            ev.append({"name": "hit", "t": T + lock, "gain": -6})
        for fx in s.get("fx", []):
            if fx["type"] == "shake":
                ev.append({"name": "thud", "t": T + fx.get("t", 0), "gain": -10})
            if fx["type"] in ("flash", "redflash"):
                ev.append({"name": "hit", "t": T + fx.get("t", 0), "gain": -12})
        for x in s.get("_sfx", []):
            e = {"name": x[1], "t": T + x[0], "gain": x[2] if len(x) > 2 else -14}
            if len(x) > 3:
                e["d"] = x[3]
            ev.append(e)
    return ev


# ---------------------------------------------------------------- main
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("project")
    ap.add_argument("--from", dest="start", default="voice", choices=["voice", "align", "timeline", "render", "mix"])
    ap.add_argument("--stills", action="store_true")
    ap.add_argument("--workers", default=str(os.cpu_count() or 4))
    args = ap.parse_args()
    proj = os.path.abspath(args.project)
    name = os.path.basename(proj)
    work = os.path.join(proj, "work")
    os.makedirs(work, exist_ok=True)
    order = ["voice", "align", "timeline", "render", "mix"]
    st = order.index(args.start)
    cfg = load_direction(proj)
    script = open(os.path.join(proj, "script.txt"), encoding="utf-8").read().strip()

    if st <= 0:
        make_voice(proj, work)
    vpath = os.path.join(work, "voice.wav")
    vdur = duration(vpath)
    log(f"narration: {vdur:.2f}s")
    if st <= 1:
        toks = align(script, vpath, cfg.get("LANG", "fr"))
        json.dump(toks, open(os.path.join(work, "words.json"), "w"), ensure_ascii=False, indent=0)
    toks = json.load(open(os.path.join(work, "words.json")))
    if st <= 2:
        tl = build_timeline(proj, work, toks, vdur, cfg)
        json.dump(tl, open(os.path.join(work, "timeline.json"), "w"), ensure_ascii=False)
        with open(os.path.join(work, "storyboard.txt"), "w", encoding="utf-8") as f:
            for k, s in enumerate(tl["shots"]):
                nxt = tl["shots"][k + 1]["_i0"] if k + 1 < len(tl["shots"]) else len(toks)
                words = " ".join(t["w"] + t["punct"] for t in toks[s["_i0"]:nxt])
                actors = ", ".join(f"{a['id']}:{a.get('action', 'idle')}/{a.get('face', 'neutral')}" for a in s.get("actors", []))
                props = ", ".join(p["type"] for p in s.get("props", []) + s.get("overlay", []))
                f.write(f"#{k:02d} {s['t0']:6.2f}-{s['t1']:6.2f}s  [{s['bg']}] cam={s.get('cam', {})} trans={s.get('trans', 'cut')}\n"
                        f"     « {words} »\n     acteurs: {actors}\n     accessoires: {props}\n\n")
        layout_check(tl, cfg)
        log(f"timeline: {len(tl['shots'])} shots, {len(tl['captions'])} caption groups, {tl['duration']:.2f}s")
    tl = json.load(open(os.path.join(work, "timeline.json")))
    frames = os.path.join(work, "frames")
    if args.stills:
        stills = os.path.join(work, "stills")
        shutil.rmtree(stills, ignore_errors=True)
        subprocess.run(["node", os.path.join(HERE, "render.js"), os.path.join(work, "timeline.json"), stills, "--stills", "--workers", args.workers], check=True)
        run(["ffmpeg", "-y", "-v", "error", "-pattern_type", "glob", "-i", os.path.join(stills, "still_*.jpg"), "-vf", "scale=270:-1,tile=8x6:padding=4", "-frames:v", "1", os.path.join(work, "stills_sheet.jpg")])
        log("stills:", os.path.join(work, "stills_sheet.jpg"))
        return
    if st <= 3:
        subprocess.run(["node", os.path.join(HERE, "render.js"), os.path.join(work, "timeline.json"), frames, "--workers", args.workers], check=True)
        run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", os.path.join(frames, "concat.txt"), "-c", "copy", os.path.join(work, "video.mp4")])
    # ---- audio
    D = tl["duration"]
    ev = sound_events(tl, cfg)
    json.dump(ev, open(os.path.join(work, "sfx.json"), "w"), indent=0)
    audio.render_sfx(ev, D, os.path.join(work, "sfx.wav"))
    m = cfg.get("MUSIC", {})
    out_dir = os.path.join(proj, "output")
    os.makedirs(out_dir, exist_ok=True)
    final = os.path.join(out_dir, "final_tiktok_video.mp4")
    sg = cfg.get("SFX_GAIN_DB", 0)
    inputs = ["-i", os.path.join(work, "video.mp4"), "-i", vpath, "-i", os.path.join(work, "sfx.wav")]
    if m.get("off"):
        # loudness normalisation in its own pass (inside a filter graph loudnorm can drop the tail of the voice)
        vnorm = os.path.join(work, "voice_norm.wav")
        run(["ffmpeg", "-y", "-v", "error", "-i", vpath, "-af", "loudnorm=I=-15:TP=-2:LRA=11", "-ar", "48000", "-ac", "1", vnorm])
        if duration(vnorm) < duration(vpath) - 0.05:
            raise SystemExit("voice normalisation shortened the narration")
        inputs[3] = vnorm
        fc = (f"[1:a]aresample=48000,apad,atrim=0:{D}[v];[2:a]volume={sg}dB,apad,atrim=0:{D}[s];"
              f"[v][s]amix=inputs=2:normalize=0:duration=longest,alimiter=limit=0.89:level=false,atrim=0:{D}[a]")
    else:
        intro = next((s["t1"] for s in tl["shots"] if s.get("reveal")), 0.0)
        audio.music(D, os.path.join(work, "music.wav"), bpm=m.get("bpm", 100), intro=intro, sections=[tuple(x) for x in m.get("sections", [])] or None)
        inputs += ["-i", os.path.join(work, "music.wav")]
        mg = m.get("gain_db", -21)
        fc = (f"[1:a]aresample=48000,apad,atrim=0:{D},asplit=2[v][vk];"
              f"[3:a]volume={mg}dB[m0];[m0][vk]sidechaincompress=threshold=0.03:ratio=5:attack=20:release=350[m];"
              f"[2:a]volume={sg}dB[s];"
              f"[v][m][s]amix=inputs=3:normalize=0:duration=first,loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000[a]")
    run(["ffmpeg", "-y", "-v", "error", *inputs,
         "-filter_complex", fc, "-map", "0:v", "-map", "[a]", "-c:v", "libx264", "-profile:v", "high", "-preset", "slow", "-crf", "18", "-pix_fmt", "yuv420p",
         "-r", "30", "-s", "1080x1920", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-t", f"{D:.3f}", "-movflags", "+faststart", final])
    os.makedirs(os.path.join(ROOT, "output", name), exist_ok=True)
    shutil.copy(final, os.path.join(ROOT, "output", name, "final_tiktok_video.mp4"))
    qc(final, work, D)


def qc(path, work, D):
    info = json.loads(run(["ffprobe", "-v", "error", "-show_entries", "stream=codec_name,width,height,r_frame_rate,profile:format=duration", "-of", "json", path]))
    v = next(s for s in info["streams"] if s["codec_name"] == "h264")
    a = next(s for s in info["streams"] if s["codec_name"] == "aac")
    dur = float(info["format"]["duration"])
    black = subprocess.run(["ffmpeg", "-i", path, "-vf", "blackdetect=d=0.1:pix_th=0.06", "-an", "-f", "null", "-"], capture_output=True, text=True).stderr
    nb = black.count("black_start")
    run(["ffmpeg", "-y", "-v", "error", "-i", path, "-vf", f"fps={36 / D:.4f},scale=216:-1,tile=6x6:padding=4", "-frames:v", "1", os.path.join(work, "qc_sheet.jpg")])
    rep = {"audio_duration": 0, "video": f"{v['width']}x{v['height']} {v['codec_name']} {v.get('profile')} {v['r_frame_rate']}", "audio": a["codec_name"],
           "duration": round(dur, 2), "expected": round(D, 2), "black_segments": nb}
    adur = float(run(["ffprobe", "-v", "error", "-select_streams", "a", "-show_entries", "stream=duration", "-of", "csv=p=0", path]).strip() or 0)
    rep["audio_duration"] = round(adur, 2)
    ok = adur >= D - 0.1 and v["width"] == 1080 and v["height"] == 1920 and v["r_frame_rate"] == "30/1" and abs(dur - D) < 0.15 and nb == 0
    rep["ok"] = ok
    json.dump(rep, open(os.path.join(work, "qc.json"), "w"), indent=1)
    log("QC", "OK" if ok else "PROBLEM", rep)
    log("final video:", path)


if __name__ == "__main__":
    main()
