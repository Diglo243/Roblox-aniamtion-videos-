#!/usr/bin/env python3
"""2D pencil-style video builder.

A project's plan.py describes shots whose cuts and element appearances are tied to WORDS of the
voice-over (aligned with director/audio_align.py). This module resolves those cues to times, adds
one-word captions (keywords yellow, others white), a low-level SFX bed, renders with Chromium and
mixes everything to a TikTok-ready MP4 (1080x1920, 30 fps, -14 LUFS).

usage: python3 director2d/build.py projects/<p> [--check] [--stills t1,t2,...] [--no-render] [--force]
"""
import importlib.util
import json
import os
import re
import subprocess
import sys
import unicodedata

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(ROOT, "director"))
sys.path.insert(0, HERE)

STOP = set("""le la les l un une des de du d au aux a à et ou mais donc or ni car ne n pas plus que qu qui quoi dont où
il ils elle elles on je j tu te t me m se s nous vous leur leurs lui y en ce c ça cette ces cet son sa ses mon ma mes ton ta tes
est sont a ont été être avoir fait pour par sur sous dans avec sans chez entre vers comme si tout tous toute toutes très
même aussi encore déjà quand alors puis ici là""".split())


def norm(w):
    w = unicodedata.normalize("NFD", w.lower())
    w = "".join(c for c in w if unicodedata.category(c) != "Mn")
    return re.sub(r"[^a-z0-9]", "", w)


def is_key(word):
    parts = [p for p in re.split(r"[’'\-]", word.lower()) if p]
    core = parts[-1] if parts else word.lower()
    if re.search(r"\d", word):
        return True
    return not (core in STOP or len(core) <= 2)


TEXT_ITEMS = {"title", "label", "badge", "banner", "bubble", "stamp", "ftitle"}
TEXT_HOLD = 1.0    # a text must be readable this long before a cut
LEAD = 0.08        # an image appears this long before its word
MIN_HOLD = 0.9     # an image stays on screen at least this long
AFTER_WORD = 0.35  # and never leaves before its word has been fully said + this margin


class Shot:
    def __init__(self, plan, start, bg, **kw):
        self.plan, self.bg = plan, bg
        self.i0 = plan.find(start, plan.cursor)
        plan.cursor = self.i0 + 1
        self.t0 = max(0.0, plan.words[self.i0]["start"] - 0.06) if self.i0 > 0 else 0.0
        self.kw = kw
        self.items = []
        self.clears = []  # (time, number of items before the clear)

    def cue_index(self, cue):
        if isinstance(cue, tuple):
            return self.cue_index(cue[0])
        if isinstance(cue, str):
            return self.plan.find(cue, self.i0)
        return None

    def at(self, cue):
        if cue is None:
            return 0.0
        if isinstance(cue, (int, float)):
            return float(cue)
        if isinstance(cue, tuple):
            return self.at(cue[0]) + cue[1]
        i = self.plan.find(cue, self.i0)
        # images pop a hair BEFORE the word, like in the reference (never after it)
        return max(0.0, self.plan.words[i]["start"] - self.t0 - LEAD)

    def add(self, type, at=None, **kw):
        it = dict(type=type, **kw)
        it["at"] = self.at(at)
        it["_cue"] = self.cue_index(at)
        it["_cue_txt"] = at if isinstance(at, (str, tuple)) else None
        for key in ("out", "until"):
            if isinstance(kw.get(key), (str, tuple)):
                it["_" + key + "_cue"] = self.cue_index(kw[key])
        if type == "banner":
            it.setdefault("anim", "none")  # the ribbon unfurls by itself
        if "out" in kw:
            it["out"] = self.at(kw["out"])
        if "until" in kw:
            it["until"] = self.at(kw["until"])
        if "click" in kw:
            it["click"] = self.at(kw["click"])
        if "empty" in kw:
            it["empty"] = self.at(kw["empty"])
        if "fall" in kw:
            it["fall"] = self.at(kw["fall"])
        self.items.append(it)
        return it

    def clear(self, at, keep=()):
        """Shrink out every visible item (reference grammar) except those listed in keep."""
        t = self.at(at)
        ci = self.cue_index(at)
        self.clears.append((t, len(self.items)))
        for it in self.items:
            if it in keep or it.get("out") is not None or it.get("until") is not None or it["at"] >= t:
                continue
            it["out"] = t
            if ci is not None:
                it["_out_cue"] = ci
        return t

    # shorthands
    def char(self, x, y, s=1.0, at=None, **kw):
        kw.setdefault("anim", "none" if at is None else "pop")
        return self.add("char", at, x=x, y=y, s=s, **kw)

    def chibi(self, x, y, s=1.0, at=None, **kw):
        kw.setdefault("anim", "none" if at is None else "pop")
        return self.add("chibi", at, x=x, y=y, s=s, **kw)

    def prop(self, name, x, y, s=1.0, at=None, **kw):
        kw.setdefault("anim", "none" if at is None else "pop")
        return self.add("prop", at, name=name, x=x, y=y, s=s, **kw)


def ensure_align(pdir):
    """work/align.json from input/voiceover.mp3 + input/script.txt (re-done when an input changes).
    Uses the espeak+DTW aligner (tts_align, ~0.1 s median error); falls back to audio_align."""
    work = os.path.join(pdir, "work")
    os.makedirs(work, exist_ok=True)
    ap = os.path.join(work, "align.json")
    voice, script = os.path.join(pdir, "input", "voiceover.mp3"), os.path.join(pdir, "input", "script.txt")
    fresh = os.path.exists(ap) and all(os.path.getmtime(ap) >= os.path.getmtime(f) for f in (voice, script))
    if fresh:
        al = json.load(open(ap))
        if al.get("method") == "tts-dtw" or "--keep-align" in sys.argv:
            return al
    text = open(script, encoding="utf-8").read()
    try:
        import tts_align
        al = tts_align.align(voice, text)
    except Exception as e:  # espeak-ng / librosa missing
        print("[build2d] tts_align unavailable (%s) -> audio_align fallback" % e)
        import audio_align
        al = audio_align.analyze(voice, text)
    json.dump(al, open(ap, "w"), ensure_ascii=False, indent=0)
    print("[build2d] alignment:", al["method"], len(al["words"]), "words")
    return al


class Plan:
    def __init__(self, pdir):
        self.pdir = pdir
        al = ensure_align(pdir)
        self.words, self.duration = al["words"], al["duration"]
        self.nw = [norm(w["word"]) for w in self.words]
        self.cursor = 0
        self.shots = []
        self.cap_y = 1610
        self.style = "pencil"   # or "flat" (« Pourquoi c'est horrible de naître… » series)
        self.sfx_offset = -4.0  # global trim: SFX stay ~20 dB under the voice

    def find(self, phrase, start=0):
        toks = [norm(t) for t in phrase.split()]
        for i in range(start, len(self.nw) - len(toks) + 1):
            if all(self.nw[i + k] == toks[k] for k in range(len(toks))):
                return i
        raise ValueError(f"cue not found after word {start}: {phrase!r}")

    def shot(self, start, bg, **kw):
        s = Shot(self, start, bg, **kw)
        self.shots.append(s)
        return s

    # ------------------------------------------------------------------------------------------
    def autofix(self):
        """Apply the sync rules automatically where it is safe; returns French log lines.
        - an exit (out/until/clear) never happens before its word is said + AFTER_WORD, and an
          image always stays MIN_HOLD seconds;
        - a text cued on the last words of a shot is pulled forward (max 1.2 s) so that it can be
          read for at least TEXT_HOLD seconds before the cut."""
        log, W = [], self.words
        nm = lambda it: str(it.get("text") or it.get("name") or it["type"]).replace("\n", " ")
        for k, s in enumerate(self.shots):
            t1 = self.shots[k + 1].t0 if k + 1 < len(self.shots) else self.duration + 0.4
            dur = t1 - s.t0
            # 1) exits never before the word is said
            for it in s.items:
                ci = it.get("_cue")
                floor = it["at"] + MIN_HOLD
                if ci is not None:
                    floor = max(floor, W[ci]["end"] - s.t0 + AFTER_WORD)
                for key in ("out", "until"):
                    v = it.get(key)
                    if v is not None and v < floor:
                        nv = min(floor, dur)
                        log.append(f"plan {k + 1}: sortie de « {nm(it)} » repoussée {v:.2f} -> {nv:.2f} s")
                        it[key] = nv
            # 2) after a clear, the next group waits until the screen is really empty
            floor_at = [0.0] * len(s.items)
            for (ct, n) in s.clears:
                gone = max([it["out"] for it in s.items[:n] if it.get("out") is not None and it["out"] >= ct - 0.01] + [ct])
                for j in range(n, len(s.items)):
                    it = s.items[j]
                    if it["type"] == "char" and it.get("anim") == "none":
                        continue  # a character swapping expression stays in place
                    if it["at"] >= ct - 0.05:
                        floor_at[j] = max(floor_at[j], gone + 0.12 if gone > ct + 0.01 else ct)
                        if it["at"] < floor_at[j] - 0.01:
                            na = min(floor_at[j], dur - 0.3)
                            log.append(f"plan {k + 1}: « {nm(it)} » attend la fin du nettoyage {it['at']:.2f} -> {na:.2f} s")
                            it["at"] = na
            # 3) texts cued at the very end of a shot are pulled forward so they can be read
            for j, it in enumerate(s.items):
                if it["type"] in TEXT_ITEMS and it.get("pull", True):
                    end = min([dur] + [it[x] for x in ("out", "until") if it.get(x) is not None])
                    if end == dur and end - it["at"] < TEXT_HOLD:
                        na = max(0.0, floor_at[j], it["at"] - 1.2, dur - TEXT_HOLD)
                        if na < it["at"] - 0.01:
                            log.append(f"plan {k + 1}: « {nm(it)} » avancé {it['at']:.2f} -> {na:.2f} s (lisible avant la coupe)")
                            it["at"] = na
        return log

    def timeline(self):
        self.fixlog = self.autofix()
        out = []
        for k, s in enumerate(self.shots):
            t1 = self.shots[k + 1].t0 if k + 1 < len(self.shots) else self.duration + 0.4
            d = t1 - s.t0
            cam = s.kw.get("cam")
            if cam is None:
                z0, z1 = s.kw.get("zoom", (1.0, 1.0))  # reference: static camera
                cx, cy = s.kw.get("center", (540, 960))
                cam = [{"t": 0, "x": cx, "y": cy, "z": z0}, {"t": d, "x": cx, "y": cy, "z": z1, "ease": "linear"}]
            else:
                cam = [dict(c, t=(d if c["t"] == "end" else s.at(c["t"]))) for c in cam]
            out.append({"t0": s.t0, "t1": t1, "bg": s.bg, "bgOpts": s.kw.get("bgOpts", {}), "cam": cam, "items": s.items,
                        "flash": s.kw.get("flash", False), "capY": s.kw.get("capY"),
                        "fade": s.kw.get("fade", 0), "confetti": s.kw.get("confetti", False)})
        caps = []
        def cap_ok(t0):
            sh = next((x for x in reversed(out) if x["t0"] <= t0), out[0])
            k = out.index(sh)
            nc = self.shots[k].kw.get("nocap")
            hidden = nc is True or (nc is not None and nc is not False and t0 - sh["t0"] < self.shots[k].at(nc))
            return (not hidden), sh
        clean = lambda w: re.sub(r"[.,;:!?…«»\"“”()]", "", w.get("display") or w["word"]).upper()
        if self.style == "flat":
            # 2 words at a time, never across a sentence end; one yellow word per chunk
            chunks, cur = [], []
            for i, w in enumerate(self.words):
                cur.append(i)
                if len(cur) == 2 or re.search(r"[.!?…:]", w["punct"]) or i == len(self.words) - 1:
                    chunks.append(cur)
                    cur = []
            for n, ch in enumerate(chunks):
                t0 = self.words[ch[0]]["start"]
                nxt = self.words[chunks[n + 1][0]]["start"] if n + 1 < len(chunks) else self.words[ch[-1]]["end"] + 0.5
                t1 = min(nxt, self.words[ch[-1]]["end"] + 0.6)
                ok, sh = cap_ok(t0)
                if not ok:
                    continue
                keys = [is_key(self.words[i]["word"]) for i in ch]
                y = ch[-1] if len(ch) == 1 or keys.count(True) != 1 else ch[keys.index(True)]
                if len(ch) == 2 and keys.count(True) == 0:
                    y = ch[-1]
                caps.append({"t0": t0, "t1": t1, "y": sh.get("capY") or self.cap_y,
                             "words": [{"text": clean(self.words[i]), "key": i == y} for i in ch]})
            return {"duration": self.duration + 0.4, "shots": out, "captions": caps, "style": self.style}
        for i, w in enumerate(self.words):
            t0 = w["start"]
            t1 = self.words[i + 1]["start"] if i + 1 < len(self.words) else w["end"] + 0.4
            t1 = min(t1, w["end"] + 0.5)
            ok, sh = cap_ok(t0)
            if not ok:
                continue
            caps.append({"t0": t0, "t1": t1, "text": clean(w), "key": is_key(w["word"]), "y": sh.get("capY") or self.cap_y})
        return {"duration": self.duration + 0.4, "shots": out, "captions": caps}

    def check_sync(self, tl):
        """Voice/picture sync rules. Returns (errors, warnings) as readable French lines."""
        errs, warns = [], []
        W = self.words
        for k, s in enumerate(self.shots):
            sh = tl["shots"][k]
            dur = sh["t1"] - sh["t0"]
            i1 = self.shots[k + 1].i0 if k + 1 < len(self.shots) else len(W)
            said = " ".join(w["word"] for w in W[s.i0:i1])
            tag = f"plan {k + 1} « {said[:48]}… »"
            for it in s.items:
                name = it.get("text") or it.get("name") or it["type"]
                name = str(name).replace("\n", " ")
                ci = it.get("_cue")
                if ci is not None and ci >= i1:
                    errs.append(f"{tag}: « {name} » est calé sur « {W[ci]['word']} », prononcé APRÈS la coupe -> jamais vu")
                    continue
                t_in = it["at"]
                ends = [dur]
                for key in ("out", "until"):
                    if it.get(key) is not None:
                        ends.append(it[key])
                t_out = min(ends)
                if t_in >= dur - 0.05:
                    errs.append(f"{tag}: « {name} » apparaît à la toute fin du plan -> invisible")
                    continue
                if t_out - t_in < MIN_HOLD - 0.02 and t_out < dur:
                    errs.append(f"{tag}: « {name} » ne reste que {t_out - t_in:.2f} s (min {MIN_HOLD} s)")
                elif t_out - t_in < 0.6:
                    warns.append(f"{tag}: « {name} » visible seulement {t_out - t_in:.2f} s (coupe du plan)")
                if ci is not None and t_out < dur:
                    w_end = W[ci]["end"] - s.t0
                    if t_out < w_end + AFTER_WORD - 0.02:
                        errs.append(f"{tag}: « {name} » disparaît à {t_out:.2f} s avant la fin de son mot « {W[ci]['word']} » ({w_end:.2f} s)")
                if ci is None and it["at"] > 0.3 and it.get("anim", "pop") != "none":
                    warns.append(f"{tag}: « {name} » apparaît à {it['at']:.2f} s sans être calé sur un mot")
                for key in ("_out_cue", "_until_cue"):
                    oc = it.get(key)
                    if oc is not None and oc >= i1:
                        warns.append(f"{tag}: la sortie de « {name} » est calée sur « {W[oc]['word']} », après la coupe")
            if dur < 1.2:
                warns.append(f"{tag}: plan très court ({dur:.2f} s)")
        return errs, warns

    def sfx_events(self, tl):
        ev, last = [], -9.0
        for k, s in enumerate(tl["shots"]):
            if k and s.get("whoosh", True):
                ev.append({"name": "whoosh", "t": s["t0"] - 0.08, "gain": -30})
            for it in s["items"]:
                t = s["t0"] + it.get("at", 0)
                name = it.get("sfx")
                if name == "none":
                    continue
                if name is None:
                    if it["type"] == "banner":
                        name, g = "bloop", -24
                    elif it["type"] in ("title", "badge", "ftitle"):
                        name, g = "ding", -30
                    elif it["type"] == "stamp":
                        name, g = "thud", -20
                    elif it["type"] == "button":
                        ev.append({"name": "click", "t": s["t0"] + it.get("click", it["at"] + 0.9), "gain": -20})
                        name, g = "bloop", -24
                    elif it.get("anim", "pop") != "none" and it.get("at", 0) > 0.05:
                        name, g = "blip", -28
                    else:
                        continue
                else:
                    g = it.get("gain", -24)
                if name == "blip" and t - last < 0.12:
                    continue
                if name == "blip":
                    last = t
                ev.append({"name": name, "t": t, "gain": g + self.sfx_offset})
        return ev


def run(cmd):
    print("$", " ".join(cmd)[:200])
    subprocess.run(cmd, check=True)


def qc_sheets(tlp, tl, work):
    """One still 0.3 s after every cued appearance (the caption shows the word being said then),
    tiled 6 x 2 per sheet: work/qc_01.jpg ... Check that each image matches its word."""
    ts = []
    for sh in tl["shots"]:
        cand = [sh["t0"] + 0.35] + [sh["t0"] + it["at"] + 0.3 for it in sh["items"] if it.get("at", 0) > 0.05]
        for t in sorted(cand):
            if t < sh["t1"] - 0.03 and (not ts or t - ts[-1] > 0.45):
                ts.append(round(t, 2))
    qdir = os.path.join(work, "qc")
    os.makedirs(qdir, exist_ok=True)
    for f in os.listdir(qdir):
        os.remove(os.path.join(qdir, f))
    run(["node", os.path.join(HERE, "render.js"), tlp, os.path.join(qdir, "q"), "--stills", ",".join(map(str, ts))])
    files = sorted((f for f in os.listdir(qdir) if f.endswith(".jpg")), key=lambda f: float(f[2:-4]))
    for n in range(0, len(files), 12):
        grp = files[n:n + 12]
        out = os.path.join(work, f"qc_{n // 12 + 1:02d}.jpg")
        inputs = sum([["-i", os.path.join(qdir, f)] for f in grp], [])
        fc = "".join(f"[{i}]scale=300:-1,drawtext=text='{float(grp[i][2:-4]):.1f}s':x=8:y=8:fontsize=28:fontcolor=white:box=1:boxcolor=black@0.6[v{i}];" for i in range(len(grp)))
        fc += "".join(f"[v{i}]" for i in range(len(grp))) + f"xstack=inputs={len(grp)}:layout=" + "|".join(f"{(i % 6) * 300}_{(i // 6) * 534}" for i in range(len(grp)))
        if len(grp) == 1:
            fc = "[0]scale=300:-1"
        run(["ffmpeg", "-y", "-loglevel", "error"] + inputs + ["-filter_complex", fc, "-frames:v", "1", out])
        print("[build2d] qc ->", out)


def main():
    pdir = sys.argv[1].rstrip("/")
    args = sys.argv[2:]
    spec = importlib.util.spec_from_file_location("plan", os.path.join(pdir, "plan.py"))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    plan = Plan(pdir)
    mod.build(plan)
    tl = plan.timeline()
    work = os.path.join(pdir, "work")
    os.makedirs(work, exist_ok=True)
    tlp = os.path.join(work, "timeline.json")
    json.dump(tl, open(tlp, "w"), ensure_ascii=False)
    print(f"[build2d] {len(tl['shots'])} shots, {len(tl['captions'])} captions, {tl['duration']:.1f} s")
    for line in plan.fixlog:
        print("  ~", line)
    errs, warns = plan.check_sync(tl)
    with open(os.path.join(work, "sync_report.txt"), "w") as f:
        f.write("\n".join(["ERREURS"] + errs + ["", "AVERTISSEMENTS"] + warns) + "\n")
    for e in errs:
        print("  ✗", e)
    for w in warns:
        print("  !", w)
    print(f"[build2d] synchro: {len(errs)} erreur(s), {len(warns)} avertissement(s) -> work/sync_report.txt")
    if "--check" in args:
        return
    if "--qc" in args:
        qc_sheets(tlp, tl, work)
        return
    if errs and "--force" not in args:
        sys.exit("[build2d] rendu bloqué : corrige les erreurs de synchro du plan (ou --force)")
    if "--stills" in args:
        ts = args[args.index("--stills") + 1]
        run(["node", os.path.join(HERE, "render.js"), tlp, os.path.join(work, "still"), "--stills", ts])
        return
    import sfx2d
    bed = os.path.join(work, "sfx.wav")
    sfx2d.render_bed(plan.sfx_events(tl), tl["duration"], bed)
    vid = os.path.join(work, "video.mp4")
    if "--no-render" not in args:
        run(["node", os.path.join(HERE, "render.js"), tlp, vid])
    voice = os.path.join(pdir, "input", "voiceover.mp3")
    mix = os.path.join(work, "mix.wav")
    run(["ffmpeg", "-y", "-loglevel", "error", "-i", voice, "-i", bed, "-filter_complex",
         "[0:a]aresample=48000,loudnorm=I=-16:TP=-1.5:LRA=11,apad[v];[1:a]aresample=48000[s];[v][s]amix=inputs=2:duration=longest:normalize=0,"
         f"atrim=0:{tl['duration']:.3f},loudnorm=I=-14:TP=-1:LRA=11,aresample=48000[a]", "-map", "[a]", "-ac", "2", mix])
    odir = os.path.join(pdir, "output")
    os.makedirs(odir, exist_ok=True)
    final = os.path.join(odir, "final_tiktok_video.mp4")
    run(["ffmpeg", "-y", "-loglevel", "error", "-i", vid, "-i", mix, "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-preset", "medium",
         "-crf", "18", "-profile:v", "high", "-pix_fmt", "yuv420p", "-r", "30", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", final])
    print("[build2d] ->", final)


if __name__ == "__main__":
    main()
