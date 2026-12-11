"""Automatic direction: script analysis + word timing -> scenes -> shots (3D scene spec, camera move,
transition, slow motion), info boxes, sound-effect cues and ambience segments.

Editing grammar (from the reference style):
  * one sentence = one new piece of information = one new visual situation (scene); long sentences get
    several shots, cut on word boundaries (clauses first);
  * every shot moves (push, pull/reveal, truck, orbit, crane, tracking, crash zoom...), never the same
    move twice in a row, and the shot size alternates (wide / medium / close / extreme close);
  * scene changes get a dynamic transition (whip pan or zoom punch with motion blur, flash for twists),
    shots inside a scene are hard cuts;
  * key actions get a slow-motion ramp, emphasis words a crash zoom, facts a demonstration + info box.
"""
import math
import re

from lexicon import AQUATIC, BIRDS, DEFAULT_HABITAT, HEAVY, PREDATORS, PREY_FOR, norm

FPS = 30

# camera grammar: candidates per shot purpose: (move, size, angle, elev, extra)
GRAMMAR = {
    "hook": [("slow_push", "close", "three_quarter", "low", {}), ("crash_zoom", "medium", "front", "eye", {"crashAt": 0.35, "crashTo": 0.45})],
    "reveal": [("pull_out", "close", "three_quarter", "eye", {"toSize": "extreme_wide", "toElev": 30}), ("crane_up", "wide", "three_quarter", "eye", {}),
               ("top_down", "wide", "three_quarter", "top", {}), ("truck", "wide", "side", "eye", {})],
    "establish": [("crane_up", "wide", "three_quarter", "eye", {}), ("truck", "wide", "side", "eye", {}), ("pull_out", "medium", "three_quarter", "eye", {"toSize": "extreme_wide"}),
                  ("orbit", "wide", "three_quarter", "high", {"orbitDeg": 60}), ("drift", "extreme_wide", "three_quarter", "high", {})],
    "body": [("slow_push", "close", "three_quarter", "eye", {}), ("orbit", "medium_close", "three_quarter", "eye", {"orbitDeg": 50}), ("push_in", "xclose", "front", "eye", {}),
             ("truck", "close", "side", "eye", {})],
    "generic": [("push_in", "medium", "three_quarter", "eye", {}), ("truck", "medium", "side", "eye", {}), ("orbit", "medium", "three_quarter", "eye", {"orbitDeg": 45}),
                ("low_angle", "medium", "three_quarter", "low", {}), ("slow_push", "medium_close", "front", "eye", {}), ("crane_down", "wide", "three_quarter", "high", {}),
                ("drift", "wide", "side", "eye", {})],
    "run": [("tracking", "medium", "side", "eye", {}), ("tracking", "wide", "three_quarter", "low", {}), ("follow_behind", "medium", "back", "eye", {}), ("tracking", "medium_close", "three_quarter", "low", {})],
    "pounce": [("orbit", "medium", "side", "low", {"orbitDeg": 35}), ("low_angle", "medium", "front", "low", {})],
    "roar": [("slow_push", "close", "three_quarter", "low", {}), ("crash_zoom", "medium_close", "front", "eye", {"crashAt": 0.2, "crashTo": 0.5})],
    "eat": [("truck", "medium_close", "side", "eye", {}), ("slow_push", "close", "three_quarter", "eye", {})],
    "sleep": [("crane_down", "medium", "three_quarter", "high", {}), ("slow_push", "medium_close", "three_quarter", "eye", {})],
    "swim": [("tracking", "medium", "side", "eye", {}), ("orbit", "medium", "three_quarter", "eye", {"orbitDeg": 50}), ("push_in", "medium_close", "front", "eye", {})],
    "fly": [("tracking", "medium", "side", "eye", {}), ("follow_behind", "medium", "back", "high", {}), ("orbit", "wide", "three_quarter", "low", {"orbitDeg": 40})],
    "walk": [("truck", "medium", "side", "eye", {}), ("tracking", "medium", "three_quarter", "eye", {}), ("low_angle", "medium", "front", "low", {}), ("follow_behind", "wide", "back", "eye", {})],
    "weight": [("low_angle", "medium", "front", "ground", {}), ("tilt_up", "medium_close", "three_quarter", "low", {})],
    "size": [("truck", "wide", "side", "eye", {}), ("tilt_up", "medium", "three_quarter", "low", {})],
    "twist": [("crash_zoom", "medium", "front", "eye", {"crashAt": 0.25, "crashTo": 0.42}), ("dolly_zoom", "close", "front", "eye", {})],
    "conclusion": [("low_angle", "medium", "three_quarter", "low", {}), ("pull_out", "medium", "three_quarter", "eye", {"toSize": "extreme_wide", "toElev": 35})],
    "herd": [("drift", "wide", "three_quarter", "high", {}), ("crane_up", "wide", "three_quarter", "eye", {}), ("truck", "wide", "side", "eye", {})],
}
SIZE_RANK = {"xclose": 0, "close": 1, "medium_close": 2, "medium": 3, "wide": 4, "extreme_wide": 5}
VOCAL = {"roar": "roar", "howl": "howl", "trumpet": "trumpet"}
SPECIES_VOICE = {"lion": "roar", "lioness": "roar", "tiger": "roar", "cheetah": "growl", "leopard": "growl", "panther": "growl", "jaguar": "growl", "wolf": "howl",
                 "bear": "growl", "polar_bear": "growl", "elephant": "trumpet", "eagle": "screech", "whale": "whale", "orca": "whale", "dolphin": "dolphin",
                 "crocodile": "hiss", "snake": "hiss", "hippo": "grunt", "rhino": "grunt", "horse": "neigh", "zebra": "neigh",
                 "trex": "roar", "velociraptor": "screech", "triceratops": "grunt", "stegosaurus": "grunt", "apatosaurus": "trumpet", "dog": "howl", "cow": "grunt", "bull": "snort", "donkey": "neigh", "stag": "snort"}


def _cut_times(word_slice, t0, t1, cfg):
    """split [t0,t1] into shots at word boundaries; clause punctuation preferred."""
    span = t1 - t0
    tgt, mn, mx = cfg["shot_target"], cfg["shot_min"], cfg["shot_max"]
    n = max(1, round(span / tgt))
    while n > 1 and span / n < mn:
        n -= 1
    while span / n > mx:
        n += 1
    if n == 1:
        return [t0, t1]
    cands = []
    for k, w in enumerate(word_slice[1:], 1):
        prev = word_slice[k - 1]
        bonus = 0.5 if re.search(r"[,;:—–]", prev["punct"]) else 0.0
        cands.append((w["start"] - 0.05, bonus))
    cuts = [t0]
    for j in range(1, n):
        ideal = t0 + span * j / n
        best = min((c for c in cands if c[0] - cuts[-1] >= mn * 0.8 and t1 - c[0] >= mn * 0.8),
                   key=lambda c: abs(c[0] - ideal) / tgt - c[1] * 0.35, default=None)
        if best:
            cuts.append(best[0])
    cuts.append(t1)
    return cuts


class Planner:
    def __init__(self, analysis, timing, cfg, assets=None, seed=7):
        self.A, self.T, self.cfg = analysis, timing, cfg
        self.words = timing["words"]
        self.assets = assets
        self.hist = []  # (move, size)
        self.n = 0
        self.seed = seed
        self.sfx, self.boxes, self.shots = [], [], []
        self.last_crash = -99

    # ---------------------------------------------------------------- helpers
    def pick(self, purpose, avoid_size=None):
        cands = GRAMMAR.get(purpose) or GRAMMAR["generic"]
        last_moves = [h[0] for h in self.hist[-2:]]
        last_size = self.hist[-1][1] if self.hist else None
        scored = []
        for i, c in enumerate(cands):
            sc = i * 0.3 + (self.n * 0.37 + i * 0.71) % 1.0 * 0.4
            if c[0] in last_moves:
                sc += 3 if c[0] == (last_moves[-1] if last_moves else None) else 1.2
            if last_size and c[1] == last_size:
                sc += 1.0
            if avoid_size and c[1] == avoid_size:
                sc += 2
            scored.append((sc, c))
        return min(scored, key=lambda x: x[0])[1]

    def side(self):
        return 1 if (self.n * 7 + 3) % 4 < 2 else -1

    def heading(self):
        return round(((self.n * 2.399) % (2 * math.pi)) - math.pi, 3)

    # ------------------------------------------------------------- main plan
    def plan(self):
        A, words, cfg = self.A, self.words, self.cfg
        dur = self.T["duration"]
        sents = A["sentences"]
        current_sp, current_env = A["main_species"], A["default_habitat"]
        env_explicit = False
        time_of_day = "day"
        for si, s in enumerate(sents):
            tag_scene = {}
            for t in s["tags"]:
                if t["kind"] == "SCENE":
                    tag_scene.update(t["value"])
            # continuity of subject / habitat
            first = norm(words[s["word_idx"][0]]["word"]) if s["word_idx"] else ""
            if s["species"]:
                new_sp = next((k for k in s["species"] if k != "human"), s["species"][0])
            elif first in ("ils", "elles", "leurs", "they", "their") or si == 0:
                new_sp = current_sp
            else:  # no animal named: "il / le dinosaure / son..." -> back to the main character of the story
                new_sp = A["main_species"]
            if True:
                if new_sp != current_sp and not env_explicit:
                    current_env = DEFAULT_HABITAT.get(new_sp, current_env)
                current_sp = new_sp
            if s["habitat"]:
                h = s["habitat"][0]
                if current_sp in AQUATIC and h not in ("ocean", "underwater"):
                    h = DEFAULT_HABITAT.get(current_sp, "ocean")
                if current_sp not in AQUATIC and h == "underwater":
                    h = current_env
                current_env, env_explicit = h, True
            current_sp = tag_scene.get("species", current_sp)
            current_env = tag_scene.get("biome", current_env)
            if s["night"]:
                time_of_day = "night"
            elif s["golden"]:
                time_of_day = "golden"
            elif time_of_day == "night" and not s["night"]:
                time_of_day = "day"
            tod = tag_scene.get("time", "golden" if (s["conclusion"] or si == len(sents) - 1) and time_of_day == "day" and cfg.get("golden_ending", True) else time_of_day)
            # sentence span (the cut happens just before the next sentence starts)
            t0 = 0.0 if si == 0 else self.shots[-1]["end"]
            t1 = dur if si == len(sents) - 1 else max(t0 + 0.5, sents[si + 1]["start"] - cfg.get("cut_lead", 0.06))
            wslice = [words[i] for i in s["word_idx"]]
            cuts = _cut_times(wslice, t0, t1, cfg)
            # force a cut right before a fact so its demonstration starts with the number
            for f in s["facts"]:
                tf = wslice[f["i0"]]["start"] - 0.25
                if all(abs(tf - c) > cfg["shot_min"] * 0.8 for c in cuts) and tf - t0 > cfg["shot_min"] * 0.8 and t1 - tf > cfg["shot_min"]:
                    cuts = sorted(cuts + [tf])
            for k in range(len(cuts) - 1):
                a, b = cuts[k], cuts[k + 1]
                local = [j for j, w in enumerate(wslice) if w["start"] < b - 0.05 and w["end"] > a + 0.05] or [0]
                self.design(s, si, k, len(cuts) - 1, a, b, local, current_sp, current_env, tod, tag_scene)
        self.finish()
        return self.result()

    # --------------------------------------------------------------- a shot
    def design(self, s, si, k, nk, a, b, local, sp, env, tod, tag):
        cfg = self.cfg
        lw = set(local)
        acts = [x for j, x in s["actions"] if j in lw] or [x for _, x in s["actions"]]
        bodies = [x for j, x in s["body"] if j in lw]
        facts = [f for f in s["facts"] if f["i0"] in lw]
        emph = [j for j in s["emphasis"] if j in lw]
        sp_local = [kk for j, kk in s["species_pos"] if j in lw and kk != "human"]
        if sp_local and not tag.get("species"):
            sp = sp_local[0]
            if DEFAULT_HABITAT.get(sp) and env not in (DEFAULT_HABITAT.get(sp),) and not s["habitat"] and sp in AQUATIC:
                env = DEFAULT_HABITAT[sp]
        action = tag.get("action") or (acts[0] if acts else None)
        if sp in AQUATIC and action in (None, "walk", "run", "chase"):
            action = "swim" if action != "chase" else "chase"
        if sp in BIRDS and action in (None, "walk", "run"):
            action = "fly"
        # ---- purpose
        purpose, fact = "generic", facts[0] if facts else None
        last_scene = si == len(self.A["sentences"]) - 1
        if si == 0 and k == 0:
            purpose = "hook"
        elif si == 0 and k == 1:
            purpose = "reveal"
        elif last_scene and k == nk - 1:
            purpose = "conclusion"
        elif s["twist"] and k == 0:
            purpose = "twist"
        elif fact and fact["kind"] == "size" and (bodies or s["body"]):
            purpose = "body"
            bodies = bodies or [s["body"][0][1]]
        elif fact:
            purpose = {"speed": "run", "weight": "weight", "size": "size", "count": "herd"}.get(fact["kind"], "generic")
        elif bodies:
            purpose = "body"
        elif s["habitat"] and k == 0:
            purpose = "establish"
        elif s["group"] and k == 0:
            purpose = "herd"
        elif action in ("run", "chase"):
            purpose = "run"
        elif action in ("pounce", "fight"):
            purpose = "pounce"
        elif action in ("roar", "howl", "trumpet"):
            purpose = "roar"
        elif action in ("eat", "drink"):
            purpose = "eat"
        elif action == "sleep":
            purpose = "sleep"
        elif action in ("swim",):
            purpose = "swim"
        elif action in ("fly", "dive"):
            purpose = "fly"
        elif action == "walk":
            purpose = "walk"
        if sp in AQUATIC and purpose in ("walk", "run", "weight"):
            purpose = "swim"
        if sp in BIRDS and purpose in ("walk", "run"):
            purpose = "fly"
        # ---- subject action defaults by purpose
        if not action:
            action = {"hook": "roar" if sp in PREDATORS and sp not in AQUATIC | BIRDS else "look", "reveal": "walk", "establish": "walk", "body": "idle",
                      "run": "run", "weight": "walk", "size": "walk", "twist": "look", "conclusion": "idle" if sp not in AQUATIC | BIRDS else None,
                      "herd": "walk", "generic": "walk" if (self.n % 3) else "idle"}.get(purpose, "idle")
            if sp in AQUATIC:
                action = "swim"
            if sp in BIRDS:
                action = "fly" if purpose not in ("body",) else "perch"
        if fact and fact["kind"] == "time" and any(x in ("sleep",) for x in acts):
            action = "sleep"
        if action == "breach" and sp not in AQUATIC:
            action = "pounce"
        if action == "roar" and sp in SPECIES_VOICE and SPECIES_VOICE[sp] == "howl":
            action = "howl"
        if action == "roar" and sp == "elephant":
            action = "trumpet"
        if purpose == "body" and bodies and bodies[0] == "mouth" and sp not in AQUATIC | BIRDS:
            action = "roar"
        mv, size, angle, elev, extra = tag_cam(tag) or self.pick(purpose)
        if purpose == "body" and bodies:
            target = {"eye": "eye", "head": "head", "mouth": "mouth", "feet": "feet", "body": "body"}[bodies[0]]
            if target == "feet":
                size, elev, mv = "medium_close", "ground", "truck"
            elif target == "body":
                size = "medium_close" if size in ("xclose", "close") else size
        else:
            target = None
        cam = {"move": mv, "size": size, "angle": angle, "elev": elev, "side": self.side(), **extra}
        if target:
            cam["target"] = target
        # emphasis -> crash zoom on the stressed word (rate limited)
        dur = b - a
        if emph and purpose not in ("run", "hook", "conclusion", "reveal") and a - self.last_crash > cfg.get("crash_min_gap", 7.0) and dur > 1.0 and cam["move"] not in ("tracking",):
            wt = self.words[s["word_idx"][emph[0]]]["start"]
            at = (wt - a) / dur
            if 0.12 < at < 0.8:
                cam.update({"move": "crash_zoom", "crashAt": round(at, 3), "crashTo": 0.5, "size": "medium" if SIZE_RANK.get(cam["size"], 3) < 3 else cam["size"]})
                cam.pop("target", None)
                self.last_crash = a
                self.cue("zoom_hit", wt - 0.12, "whoosh")
        if purpose == "twist":
            self.last_crash = a
            self.cue("riser", max(0.0, a - 1.3), "riser", dur=1.4)
            self.cue("zoom_hit", a + dur * cam.get("crashAt", 0.25) - 0.1, "whoosh")
        # ---- world + subjects
        heading = self.heading()
        subj = {"species": sp, "action": action, "heading": heading}
        if purpose in ("body", "hook") and size in ("close", "xclose", "medium_close") and action in ("idle", "look"):
            subj["lookAtCam"] = True
        subjects = [subj]
        herd = None
        fx = []
        if purpose == "run" or action in ("run", "chase", "charge"):
            if sp not in AQUATIC | BIRDS:
                fx.append("dust")
            if fact and fact["kind"] == "speed" or "rapide" in s["text"].lower() or emph:
                fx.append("speedlines")
        if action == "chase" or (purpose == "run" and sp in PREY_FOR and sp in PREDATORS and k % 2 == 1):
            others = [x for x in s["species"] if x not in (sp, "human")]
            prey = others[0] if others and others[0] not in PREDATORS - {"fox"} else PREY_FOR.get(sp)
            if prey:
                subj["action"] = "run" if sp not in AQUATIC else "chase"
                dist = 4.5 if sp not in AQUATIC else 3.0
                subjects.append({"species": prey, "action": "run" if prey not in AQUATIC else "chase", "heading": heading,
                                 "pos": [math.sin(heading) * dist, math.cos(heading) * dist], "speedMul": 0.97})
                cam["size"] = "wide" if cam["size"] in ("medium_close", "close") else cam["size"]
        if purpose == "size":
            subjects.append({"species": "human", "action": "look", "heading": heading + math.pi / 2,
                             "pos": [math.cos(heading) * 2.2 * (1 if sp not in HEAVY else 2.2), -math.sin(heading) * 2.2 * (1 if sp not in HEAVY else 2.2)], "moving": False})
            subj["action"] = "idle" if subj["action"] == "walk" else subj["action"]
            cam["size"] = "wide" if sp in HEAVY or sp in ("giraffe",) else "medium"
            cam["move"] = "truck"
        if purpose == "herd" or (s["group"] and purpose in ("establish", "reveal")):
            herd = {"species": sp, "count": 7 if sp not in HEAVY else 5, "radius": 16, "minR": 5, "action": subj["action"], "heading": heading}
            if sp in AQUATIC:
                herd.update(count=9, radius=8, minR=2.5)
        if purpose in ("establish", "reveal") and not herd and sp in ("zebra", "deer", "elephant", "giraffe") and k % 2 == 0:
            herd = {"species": sp, "count": 4, "radius": 18, "minR": 7, "action": "eat", "heading": heading}
        if purpose == "weight" or (sp in HEAVY and action == "walk" and cam["elev"] in ("low", "ground")):
            fx.append("stomp")
        if action in ("breach", "dive") or (sp in ("whale", "dolphin", "orca") and purpose in ("twist", "hook", "conclusion")):
            if env == "ocean":
                subj["action"] = "breach"
                fx.append("splash")
                self.cue("splash", a + dur * 0.35, "foley")
        if subj["action"] in ("roar", "howl", "trumpet") and k > 0 and self.shots and self.shots[-1]["sentence"] == s["index"] and self.shots[-1]["subjects"][0].get("action") == subj["action"]:
            subj["action"] = "look" if purpose != "body" else subj["action"]  # don't repeat the same roar on every shot of a sentence
        if subj["action"] in ("roar", "howl", "trumpet"):
            voice = SPECIES_VOICE.get(sp)
            if voice and a - getattr(self, "last_vocal", -99) > cfg.get("vocal_min_gap", 9.0):
                self.cue(voice, a + 0.3, "animal", avoid_speech=True)
                self.last_vocal = a
        elif sp in SPECIES_VOICE and purpose in ("hook",) and sp in AQUATIC | BIRDS:
            self.cue(SPECIES_VOICE[sp], a + 0.25, "animal", avoid_speech=True)
        if subj["action"] in ("run", "chase", "charge") and sp not in AQUATIC | BIRDS:
            self.cue("gallop" if sp in ("horse", "zebra", "deer", "giraffe", "camel") else "run_steps", a, "foley", dur=min(dur, 3.0))
        if sp in HEAVY and subj["action"] == "walk" and sp not in AQUATIC:
            self.cue("heavy_steps", a, "foley", dur=min(dur, 3.0))
        if sp in BIRDS and subj["action"] in ("fly",) and SIZE_RANK.get(cam["size"], 3) <= 3:
            self.cue("wings", a, "foley", dur=min(dur, 2.5))
        # slow motion on key actions
        timewarp = None
        if subj["action"] in ("pounce", "breach", "attack", "fight") or (purpose == "run" and (emph or (fact and fact["kind"] == "speed")) and dur > 1.6):
            timewarp = {"rate": cfg.get("slowmo_rate", 0.35), "from": 0.3, "to": 0.9}
            self.cue("slowmo", a + dur * 0.3 - 0.15, "whoosh")
        if subj["action"] in ("pounce",) and subj["species"] in PREDATORS:
            cam["move"], cam["size"] = ("orbit", "medium") if cam["move"] not in ("orbit", "low_angle") else (cam["move"], cam["size"])
        if subj["action"] == "sleep":
            tod = "night" if purpose == "sleep" and "nuit" in s["text"].lower() else tod
        if sp in BIRDS and subj["action"] == "fly":
            subj["y"] = 14 if env == "mountain" else 9
        if sp in AQUATIC and env == "underwater":
            subj["y"] = 3.0 if sp not in ("whale",) else 6.0
        if sp in ("whale",) and env == "underwater":
            cam["size"] = "medium" if SIZE_RANK.get(cam["size"], 3) < 3 else cam["size"]
        if subj.get("action") == "breach" and SIZE_RANK.get(cam["size"], 3) < SIZE_RANK["medium"]:
            cam["size"] = "medium"  # a jump out of the water needs room above the surface
        # scene-level overrides from tags
        if tag.get("herd"):
            herd = {"species": tag.get("herd_species", sp), "count": int(tag["herd"]), "radius": 16, "minR": 5, "action": subj["action"], "heading": heading}
        if tag.get("size"):  # [SCENE: size=wide] forces the shot size of the whole sentence
            cam["size"] = tag["size"]
        if tag.get("camera"):
            cam["move"] = tag["camera"]
        weather = tag.get("weather") or ("snow" if env == "arctic" and self.n % 2 == 0 else None)
        shot = {
            "id": f"s{len(self.shots):03d}", "sentence": s["index"], "part": k, "purpose": purpose, "start": round(a, 3), "end": round(b, 3),
            "env": {"biome": env, "time": tod, "seed": f"{env}-{s['index'] // 3}", "weather": weather, "sunAz": 0.7 + 0.15 * (s["index"] % 3)},
            "subjects": subjects, "herd": herd, "camera": cam, "timewarp": timewarp, "fx": fx,
            "text": " ".join(self.words[s["word_idx"][j]]["display"] for j in local),
        }
        if fact and (purpose in ("run", "weight", "size", "generic", "sleep") or True):
            shot["fact"] = fact
        self.hist.append((cam["move"], cam["size"]))
        self.n += 1
        self.shots.append(shot)

    def cue(self, name, t, category, **kw):
        t = round(max(0.0, t), 3)
        if any(c["name"] == name and abs(c["t"] - t) < 0.4 for c in self.sfx):
            return
        self.sfx.append({"name": name, "t": t, "category": category, **kw})

    # ------------------------------------------------------------ finishing
    def finish(self):
        cfg, words = self.cfg, self.words
        shots = self.shots
        # frames: exact integer frame count that sums to the voice-over duration
        total = int(round(self.T["duration"] * FPS))
        acc = 0
        for i, s in enumerate(shots):
            end_f = total if i == len(shots) - 1 else int(round(s["end"] * FPS))
            s["frames"] = max(1, end_f - acc)
            s["start_f"] = acc
            acc += s["frames"]
            s["duration"] = round(s["frames"] / FPS, 4)
        # transitions at scene (sentence) boundaries
        whip_dir = 1
        for i in range(1, len(shots)):
            p, s = shots[i - 1], shots[i]
            if s["sentence"] == p["sentence"]:
                # inside a sentence: the references hide ~60% of cuts in a short motion-blurred camera move
                if (i * 7 + 3) % 10 < int(cfg.get("blur_cut_share", 0.6) * 10) - 2:
                    kind = "whip" if i % 2 else "zoom"
                    fr = max(3, cfg.get("transition_frames", 6) - 2)
                    p["trans_out"] = {"kind": kind, "frames": fr, "dir": whip_dir}
                    s["trans_in"] = {"kind": kind, "frames": fr, "dir": whip_dir}
                    whip_dir *= -1
                    self.cue("whoosh", s["start_f"] / FPS - 0.12, "whoosh", variant=(i + 1) % 3, gain_db=-4)
                continue
            kind = "flash" if s["purpose"] == "twist" else ("zoom" if s["purpose"] in ("body", "run", "weight", "size", "roar") or (i % 3 == 0) else "whip")
            fr = cfg.get("transition_frames", 6)
            p["trans_out"] = {"kind": kind, "frames": fr, "dir": whip_dir}
            s["trans_in"] = {"kind": kind, "frames": fr, "dir": whip_dir}
            whip_dir *= -1
            t_cut = s["start_f"] / FPS
            self.cue("whoosh" if kind != "flash" else "impact_whoosh", t_cut - 0.16, "whoosh" if kind != "zoom" else "whoosh", variant=i % 3)
        if shots:
            shots[0]["trans_in"] = {"kind": "zoom", "frames": 8}
        # info boxes
        for s_ in self.A["sentences"]:
            forced = [t for t in s_["tags"] if t["kind"] == "BOX"]
            nobox = any(t["kind"] == "NOBOX" for t in s_["tags"])
            items = []
            if forced:
                for t in forced:
                    items.append({"label": t["value"]["label"].upper(), "value": t["value"]["value"].upper(), "icon": "stopwatch" if re.search(r"(heure|minute|seconde|jour|h\b|min\b)", t["value"]["value"].lower()) else None,
                                  "t0": words[s_["word_idx"][0]]["start"] + 0.2, "i0": None})
            elif not nobox:
                for f in s_["facts"][:2]:
                    w0 = words[s_["word_idx"][f["i0"]]]
                    w1 = words[s_["word_idx"][f["i1"]]]
                    val = (f["value"] + (" " + f["unit"] if f["unit"] and f["unit"] not in ("%", "°C", "×") else f["unit"])).strip()
                    if f["unit"] == "×":
                        val = "×" + f["value"]
                    items.append({"label": f["label"], "value": val.upper(), "icon": f["icon"], "t0": w0["start"] - 0.04, "t1w": w1["end"],
                                  "words": [s_["word_idx"][j] for j in range(f["i0"], f["i1"] + 1)]})
            for it in items:
                t0 = max(0.0, it["t0"])
                t1 = max(t0 + cfg["box_min"], min(t0 + cfg["box_hold"], s_["end"] + 0.9))
                if self.boxes and self.boxes[-1]["t1"] > t0 - 0.1:
                    self.boxes[-1]["t1"] = max(self.boxes[-1]["t0"] + 0.8, t0 - 0.1)
                self.boxes.append({"t0": round(t0, 3), "t1": round(min(t1, self.T["duration"]), 3), "label": it["label"], "value": it["value"], "icon": it["icon"], "words": it.get("words", [])})
                self.cue("impact", t0, "impact")
                if it["icon"] == "stopwatch":
                    self.cue("tick", t0 + 0.12, "impact", dur=min(1.6, t1 - t0 - 0.2))
        # overlays of the reference style: gold highlight ring + label, red cross, green check (they follow the subject on screen)
        self.overlays = []
        words = self.T["words"]
        NEG = {"impossible", "jamais", "aucun", "aucune", "rien", "never", "cannot", "cant", "impossible", "echoue", "echouer", "rate", "fails", "fail", "inutile", "useless"}
        POS = {"parfait", "parfaite", "reussi", "reussit", "survit", "survivre", "gagne", "protege", "protegee", "immunise", "perfect", "survives", "wins", "safe", "works", "fonctionne", "victoire"}
        last_mark = -99.0
        for s_ in self.A["sentences"]:
            tg = [t for t in s_["tags"] if t["kind"] in ("CIRCLE", "X", "CHECK")]
            nomark = any(t["kind"] == "NOMARK" for t in s_["tags"])
            for t in tg:
                w = words[min(t.get("word", s_["word_idx"][0]), len(words) - 1)]
                kind = {"CIRCLE": "ring", "X": "x", "CHECK": "check"}[t["kind"]]
                val = (t.get("value") or "")
                m_ = re.search(r"@(head|body|top|feet)\b", val)  # [CIRCLE: EVENT @head] -> ring on that part of the animal
                anchor = m_.group(1) if m_ else ("body" if kind == "ring" else "top")
                val = re.sub(r"\s*@\w+", "", val).strip()
                self.overlays.append({"kind": kind, "t0": round(max(0, w["start"] - 0.04), 3), "t1": round(w["start"] + (2.0 if kind == "ring" else 1.4), 3),
                                      "label": val.upper(), "anchor": anchor})
            if not tg and not nomark and cfg.get("auto_marks", True):
                for j in s_["word_idx"]:
                    n = norm(words[j]["word"])
                    kind = "x" if n in NEG else ("check" if n in POS else None)
                    if kind and words[j]["start"] - last_mark > cfg.get("mark_min_gap", 6.0):
                        self.overlays.append({"kind": kind, "t0": round(words[j]["start"] - 0.04, 3), "t1": round(words[j]["start"] + 1.4, 3), "label": "", "anchor": "top", "auto": True})
                        last_mark = words[j]["start"]
                        break
        for o in self.overlays:
            self.cue("pop" if o["kind"] != "x" else "thump", o["t0"], "impact")
        # assets: external clips / 3D models
        if self.assets:
            for s in shots:
                self.assets.apply(s)

    def result(self):
        amb, cur = [], None
        for s in self.shots:
            key = (s["env"]["biome"], s["env"]["time"])
            t0, t1 = s["start_f"] / FPS, (s["start_f"] + s["frames"]) / FPS
            if cur and cur["key"] == key:
                cur["t1"] = t1
            else:
                cur = {"key": key, "biome": key[0], "time": key[1], "t0": t0, "t1": t1}
                amb.append(cur)
        for a in amb:
            a.pop("key")
        return {"shots": self.shots, "boxes": self.boxes, "overlays": getattr(self, "overlays", []), "sfx": sorted(self.sfx, key=lambda c: c["t"]), "ambience": amb,
                "main_species": self.A["main_species"], "duration": self.T["duration"]}


def tag_cam(tag):
    if not tag.get("camera_full"):
        return None
    m, sz, ang, el = (tag["camera_full"].split(",") + ["medium", "three_quarter", "eye"])[:4]
    return (m, sz, ang, el, {})


def plan(analysis, timing, cfg, assets=None):
    return Planner(analysis, timing, cfg, assets).plan()
