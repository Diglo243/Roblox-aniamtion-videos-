"""External visual resources: real 3D renders / animation clips and 3D models supplied by the user.

Looked up (project first, then the shared library):
    projects/<p>/input/assets/            assets/library/
        clips:  *.mp4 *.mov *.webm *.mkv   (e.g. lion_run_savanna.mp4, renders from Blender / Unreal / a game engine)
        models: *.glb *.gltf               (e.g. lion.glb with animations "Walk", "Run", "Idle", "Eat", "Attack")
Optional `assets.json` next to them:  {"file.mp4": {"species": "lion", "action": "run", "biome": "savanna", "in": 0.0, "out": 6.5}}
Otherwise species / action / biome are read from the file name.

A clip is used for a shot when it shows the same species doing the same kind of action; its camera move is
then applied as a reframing (zoom / pan) of the real footage, and slow motion uses motion interpolation.
A GLB model replaces the procedural animal of its species inside the 3D engine (real 3D, any camera).
Still images are NOT turned into fake 3D animations: they are ignored unless `allow_stills` is set,
in which case they are only used as flat backdrops with a slow reframe, and reported as such.
"""
import glob
import json
import os
import re
import subprocess

from lexicon import ACTIONS, HABITAT, SPECIES, norm

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CLIP_EXT = (".mp4", ".mov", ".webm", ".mkv", ".m4v", ".avi")
MODEL_EXT = (".glb", ".gltf")
IMG_EXT = (".png", ".jpg", ".jpeg", ".webp")
ACTION_FAMILY = {"run": {"run", "chase"}, "chase": {"chase", "run"}, "walk": {"walk", "stalk"}, "stalk": {"stalk", "walk"}, "pounce": {"pounce", "fight"},
                 "roar": {"roar", "howl", "trumpet"}, "eat": {"eat", "drink"}, "drink": {"drink", "eat"}, "swim": {"swim", "chase"}, "fly": {"fly"}, "idle": {"idle", "look", "sit"}}


def _probe_dur(p):
    try:
        out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p], capture_output=True, text=True).stdout
        return float(out.strip())
    except Exception:
        return 0.0


def _tags_from_name(path):
    toks = [norm(t) for t in re.split(r"[_\-. ]+", os.path.splitext(os.path.basename(path))[0]) if t]
    info = {"species": None, "action": None, "biome": None}
    for t in toks:
        for k, stems in SPECIES.items():
            if t == k or t in stems:
                info["species"] = info["species"] or k
        for k, stems in ACTIONS.items():
            if t == k or any(t == s or (len(s) >= 4 and t.startswith(s)) for s in stems):
                info["action"] = info["action"] or k
        for k, stems in HABITAT.items():
            if t == k or t in stems:
                info["biome"] = info["biome"] or k
    if "polar" in toks and info["species"] == "bear":
        info["species"] = "polar_bear"
    return info


class AssetLibrary:
    def __init__(self, dirs, allow_stills=False):
        self.clips, self.models, self.stills = [], {}, []
        self.usage = {}
        self.report = []
        for d in dirs:
            if not d or not os.path.isdir(d):
                continue
            # every assets.json in the tree describes the files below it (keys relative to its own folder)
            meta = {}
            for mp in sorted(glob.glob(os.path.join(d, "**", "assets.json"), recursive=True)):
                base = os.path.dirname(mp)
                for k, v in json.load(open(mp, encoding="utf-8")).items():
                    meta[os.path.relpath(os.path.join(base, k), d).replace(os.sep, "/")] = v
                    meta.setdefault(os.path.basename(k), v)
            for f in sorted(glob.glob(os.path.join(d, "**", "*"), recursive=True)):
                ext = os.path.splitext(f)[1].lower()
                info = _tags_from_name(f)
                rel = os.path.relpath(f, d).replace(os.sep, "/")
                info.update(meta.get(rel, meta.get(os.path.basename(f), {})))
                info["path"] = f
                if ext in CLIP_EXT:
                    info["duration"] = _probe_dur(f)
                    self.clips.append(info)
                elif ext in MODEL_EXT and info.get("species"):
                    self.models.setdefault(info["species"], info)
                elif ext in IMG_EXT and allow_stills:
                    self.stills.append(info)

    def summary(self):
        return {"clips": [os.path.relpath(c["path"], ROOT) for c in self.clips], "models": {k: os.path.relpath(v["path"], ROOT) for k, v in self.models.items()}}

    def model_for(self, species):
        m = self.models.get(species)
        if not m:
            return None
        out = {"model": "/" + os.path.relpath(m["path"], ROOT).replace(os.sep, "/")}
        for k in ("height", "length", "kind", "yaw"):
            if m.get(k) is not None:
                out["modelYaw" if k == "yaw" else k] = m[k]
        return out

    def apply(self, shot):
        subj = shot["subjects"][0] if shot.get("subjects") else None
        if not subj:
            return
        sp, act = subj["species"], subj.get("action") or "idle"
        best, bs = None, 0
        for c in self.clips:
            if c.get("species") != sp:
                continue
            sc = 3
            if c.get("action") in ACTION_FAMILY.get(act, {act}):
                sc += 2
            elif c.get("action") is None:
                sc += 1
            if c.get("biome") == shot["env"]["biome"]:
                sc += 1
            sc -= 0.5 * self.usage.get(c["path"], 0)
            if sc > bs:
                best, bs = c, sc
        if best and bs >= 4:
            need = shot["frames"] / 30 * (shot["timewarp"]["rate"] if shot.get("timewarp") else 1.0)
            t_in = float(best.get("in", 0.0))
            t_out = float(best.get("out", best.get("duration") or 0) or 0)
            used = self.usage.get(best["path"], 0)
            start = t_in + (used * need) % max(0.01, max(0.0, t_out - t_in - need) + 0.01)
            self.usage[best["path"]] = used + 1
            shot["source"] = "clip"
            shot["clip"] = {"path": best["path"], "in": round(start, 3), "speed": shot["timewarp"]["rate"] if shot.get("timewarp") else 1.0}
            self.report.append({"shot": shot["id"], "clip": os.path.relpath(best["path"], ROOT), "in": round(start, 2)})
            return
        used = []
        for s in shot["subjects"]:
            m = self.model_for(s["species"])
            if m and not s.get("model"):
                s.update(m)
                used.append(m["model"])
        if shot.get("herd"):
            m = self.model_for(shot["herd"]["species"])
            if m:
                shot["herd"].update(m)
                used.append(m["model"])
        if used:
            self.report.append({"shot": shot["id"], "model": sorted(set(used))})
