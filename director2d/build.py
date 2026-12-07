#!/usr/bin/env python3
"""2D pencil-style video builder.

A project's plan.py describes shots whose cuts and element appearances are tied to WORDS of the
voice-over (aligned with director/audio_align.py). This module resolves those cues to times, adds
one-word captions (keywords yellow, others white), a low-level SFX bed, renders with Chromium and
mixes everything to a TikTok-ready MP4 (1080x1920, 30 fps, -14 LUFS).

usage: python3 director2d/build.py projects/<p> [--stills t1,t2,...] [--no-render]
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


class Shot:
    def __init__(self, plan, start, bg, **kw):
        self.plan, self.bg = plan, bg
        self.i0 = plan.find(start, plan.cursor)
        plan.cursor = self.i0 + 1
        self.t0 = max(0.0, plan.words[self.i0]["start"] - 0.06) if self.i0 > 0 else 0.0
        self.kw = kw
        self.items = []

    def at(self, cue):
        if cue is None:
            return 0.0
        if isinstance(cue, (int, float)):
            return float(cue)
        if isinstance(cue, tuple):
            return self.at(cue[0]) + cue[1]
        i = self.plan.find(cue, self.i0)
        return max(0.0, self.plan.words[i]["start"] - self.t0 - 0.02)

    def add(self, type, at=None, **kw):
        it = dict(type=type, **kw)
        it["at"] = self.at(at)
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
        for it in self.items:
            if it in keep or it.get("out") is not None or it.get("until") is not None or it["at"] >= t:
                continue
            it["out"] = t
        return t

    # shorthands
    def char(self, x, y, s=1.0, at=None, **kw):
        kw.setdefault("anim", "none" if at is None else "pop")
        return self.add("char", at, x=x, y=y, s=s, **kw)

    def prop(self, name, x, y, s=1.0, at=None, **kw):
        kw.setdefault("anim", "none" if at is None else "pop")
        return self.add("prop", at, name=name, x=x, y=y, s=s, **kw)


class Plan:
    def __init__(self, pdir):
        self.pdir = pdir
        al = json.load(open(os.path.join(pdir, "work", "align.json")))
        self.words, self.duration = al["words"], al["duration"]
        self.nw = [norm(w["word"]) for w in self.words]
        self.cursor = 0
        self.shots = []
        self.cap_y = 1610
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
    def timeline(self):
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
                        "flash": s.kw.get("flash", False), "capY": s.kw.get("capY")})
        caps = []
        for i, w in enumerate(self.words):
            t0 = w["start"]
            t1 = self.words[i + 1]["start"] if i + 1 < len(self.words) else w["end"] + 0.4
            t1 = min(t1, w["end"] + 0.5)
            txt = re.sub(r"[.,;:!?…«»\"“”()]", "", w.get("display") or w["word"]).upper()
            sh = next((s for s in reversed(out) if s["t0"] <= t0), out[0])
            k = out.index(sh)
            nc = self.shots[k].kw.get("nocap")
            if nc is True or (nc is not None and nc is not False and t0 - sh["t0"] < self.shots[k].at(nc)):
                continue
            caps.append({"t0": t0, "t1": t1, "text": txt, "key": is_key(w["word"]), "y": sh.get("capY") or self.cap_y})
        return {"duration": self.duration + 0.4, "shots": out, "captions": caps}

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
                    elif it["type"] in ("title", "badge"):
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
