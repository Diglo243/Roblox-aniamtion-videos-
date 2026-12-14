#!/usr/bin/env python3
"""2D flat-cartoon storytelling video director (style of the reference shorts).

    python3 director2d/build.py projects2d/<name> [--from voice|align|timeline|render|mux] [--workers 4]

projects2d/<name>/input/script.txt          one sentence per line (the narration)
projects2d/<name>/input/voiceover.(wav|mp3) optional — synthesised with a local French voice when absent
projects2d/<name>/direction.py              the shot list: for every sentence, its shots, actions, props,
                                            camera, effects, cued on spoken words ("@word")
-> projects2d/<name>/output/final_tiktok_video.mp4   1080x1920, 30 fps, H.264 + AAC
"""
import argparse, glob, importlib.util, json, os, re, shutil, subprocess, sys, time

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(ROOT, "director"))
import align as alignmod  # noqa: E402

STAGES = ["voice", "align", "timeline", "render", "mux"]
FPS = 30


def log(*a):
    print("[2d]", *a, flush=True)


# ---------------------------------------------------------------- word cues
def wnorm(w):
    return alignmod.norm(w)


def wmatch(w, target):
    """word w matches the cue target (prefix match, with or without an elided article: l'encre ~ encre)"""
    target = wnorm(target)
    return wnorm(w).startswith(target) or wnorm(re.split(r"['’]", w)[-1]).startswith(target)


class Cues:
    """Resolves '@word', '@word#2', '@word.end', '@word+0.3', '@end', '@start' inside one sentence."""

    def __init__(self, sent, shot_start, shot_end, from_idx):
        self.s, self.t0, self.t1, self.i0 = sent, shot_start, shot_end, from_idx

    def __call__(self, cue):
        m = re.match(r"^@([^#.+\-]+)(?:#(\d+))?(\.end)?([+\-]\d*\.?\d+)?$", cue)
        if not m:
            raise ValueError(f"bad cue {cue}")
        word, nth, end, off = m.group(1), int(m.group(2) or 1), bool(m.group(3)), float(m.group(4) or 0)
        if word == "end":
            return round(self.t1 - self.t0 + off, 3)
        if word == "start":
            return round(off, 3)
        words = self.s["words"]
        hits = [k for k, w in enumerate(words) if wmatch(w["w"], word)]
        later = [k for k in hits if k >= self.i0]
        cand = later if len(later) >= nth else hits
        if len(cand) < nth:
            raise ValueError(f"cue '{cue}' not found in: {self.s['text']}")
        w = words[cand[nth - 1]]
        return round((w["end"] if end else w["start"]) - self.t0 + off, 3)


def resolve(obj, cues):
    if isinstance(obj, str) and obj.startswith("@"):
        return cues(obj)
    if isinstance(obj, list):
        return [resolve(x, cues) for x in obj]
    if isinstance(obj, dict):
        return {k: (v if k in ("text", "label", "name", "stamp") else resolve(v, cues)) for k, v in obj.items()}
    return obj


def word_index(sent, cut, nth=1):
    hits = [k for k, w in enumerate(sent["words"]) if wmatch(w["w"], cut)]
    if len(hits) < nth:
        raise ValueError(f"cut word '{cut}' not in: {sent['text']}")
    return hits[nth - 1]


# ---------------------------------------------------------------- subtitles
STOP = set("le la les un une des de du d l à au aux et ou en dans sur sous ce ces ça ta ton tes ma mon mes sa son ses te tu il elle on qu que qui ne pas se s y je j me m lui leur avec pour par plus est c t".split())


def subtitle_groups(sentences, style):
    maxw, maxc = style.get("max_words", 2), style.get("max_chars", 15)
    groups = []
    for s in sentences:
        cur = []
        for k, w in enumerate(s["words"]):
            txt = w["w"]
            if not style.get("punct", True):
                txt = re.sub(r"[«».,!?;:…]", "", txt).strip()
            item = {"w": txt, "start": w["start"], "end": w["end"], "hl": len(wnorm(w["w"])) >= 5 and wnorm(w["w"]) not in STOP}
            if cur and (len(cur) >= maxw or sum(len(x["w"]) + 1 for x in cur) + len(txt) > maxc):
                groups.append(cur); cur = []
            cur.append(item)
            if re.search(r"[.,!?;:…]$", w["w"]):
                groups.append(cur); cur = []
        if cur:
            groups.append(cur)
    out = []
    for i, g in enumerate(groups):
        nxt = groups[i + 1][0]["start"] if i + 1 < len(groups) else g[-1]["end"] + .6
        end = min(nxt, g[-1]["end"] + .45)
        out.append({"start": round(g[0]["start"] - .03, 3), "end": round(max(end, g[-1]["end"]), 3), "words": g})
    return out


# ---------------------------------------------------------------- timeline
def build_timeline(proj, timing):
    spec = importlib.util.spec_from_file_location("direction", os.path.join(proj, "direction.py"))
    D = importlib.util.module_from_spec(spec); spec.loader.exec_module(D)
    sents = timing["sentences"]
    plan = D.direction()  # list (one entry per sentence) of lists of shots
    if len(plan) != len(sents):
        raise SystemExit(f"direction has {len(plan)} sentences, script has {len(sents)}")
    # absolute shot starts
    raw = []
    for si, (s, shots) in enumerate(zip(sents, plan)):
        for k, sh in enumerate(shots):
            if k == 0 and "cut" not in sh:
                idx, t = 0, s["start"]
            elif "at" in sh:  # explicit absolute offset from sentence start
                idx, t = 0, s["start"] + sh["at"]
            else:
                cut = sh["cut"]; nth = 1
                if "#" in cut:
                    cut, nth = cut.split("#"); nth = int(nth)
                idx = word_index(s, cut, nth); t = s["words"][idx]["start"]
            t += sh.get("lead", -0.04)
            raw.append((si, idx, max(0.0, t), sh))
    raw[0] = (raw[0][0], raw[0][1], 0.0, raw[0][3])
    dur = timing["duration"]
    shots = []
    for j, (si, idx, t, sh) in enumerate(raw):
        t1 = raw[j + 1][2] if j + 1 < len(raw) else dur
        if t1 - t < 0.25:
            log(f"WARNING very short shot {j} ({t1 - t:.2f}s) in sentence {si}")
        cues = Cues(sents[si], t, t1, idx)
        body = {k: v for k, v in sh.items() if k not in ("cut", "lead", "at")}
        body = resolve(body, cues)
        body.update({"start": round(t, 4), "end": round(t1, 4), "sentence": si, "seed": j + 1})
        shots.append(body)
    style = dict(D.SUBS) if hasattr(D, "SUBS") else {}
    tl = {"fps": FPS, "duration": dur, "cast": D.CAST, "shots": shots,
          "subs": {"style": style, "groups": subtitle_groups(sents, style)}}
    sfx = []
    for sh in shots:
        for e in sh.get("sfx", []):
            e = dict(e); e["t"] = sh["start"] + e.get("t", 0)
            e["gain"] = e.get("gain", -22) + getattr(D, "SFX_GAIN", 0); sfx.append(e)
    tl["sfx"] = sfx
    tl["sfx_duck"] = bool(getattr(D, "SFX_DUCK", False))
    return tl


def _fmt(t):
    return f"{int(t // 60)}:{t % 60:05.2f}"


def write_storyboard(tl, timing, path):
    """Readable shot-by-shot storyboard (generated from the direction, so it always matches the video)."""
    sents = timing["sentences"]
    L = ["# Storyboard\n", f"Durée : {tl['duration']:.2f} s — {len(tl['shots'])} plans — "
         f"plan moyen {sum(s['end'] - s['start'] for s in tl['shots']) / len(tl['shots']):.2f} s\n"]
    cur = -1
    for i, sh in enumerate(tl["shots"]):
        si = sh["sentence"]
        if si != cur:
            cur = si
            L.append(f"\n## {si + 1}. « {sents[si]['text']} »  ({_fmt(sents[si]['start'])} → {_fmt(sents[si]['end'])})\n")
        spoken = " ".join(w["w"] for w in sents[si]["words"] if sh["start"] - .05 <= w["start"] < sh["end"])
        actors = [it for it in sh.get("items", []) if it["kind"] == "actor"]
        props = sorted({it["name"] for it in sh.get("items", []) if it["kind"] == "prop"})
        cam = sh.get("cam") or []
        z0, z1 = (cam[0]["z"], cam[-1]["z"]) if cam else (1, 1)
        camtxt = ("zoom avant" if z1 > z0 * 1.02 else "zoom arrière" if z1 < z0 * .98 else "fixe") + f" (×{z0:.2f} → ×{z1:.2f})"
        if sh.get("punch"): camtxt += ", zoom-punch"
        if sh.get("shake"): camtxt += ", tremblement"
        L.append(f"**Plan {i + 1}** — {_fmt(sh['start'])} → {_fmt(sh['end'])} ({sh['end'] - sh['start']:.2f} s) — *{spoken}*  ")
        L.append(f"Décor : {sh['set']['name']}" + (f" (tableau « {sh['set'].get('board')} »)" if sh['set'].get('board') else "") + f" · Caméra : {camtxt}" + (f" · flou d'arrière-plan {sh['dof']}" if sh.get('dof') else "") + "  ")
        for a in actors:
            acts = []
            for e in a.get("track", []):
                bits = []
                if "act" in e: bits.append(e["act"] + (f"({e['side']})" if e.get("side") else ""))
                if "to" in e: bits.append(f"{e.get('gait', 'walk')}→x{e['to'] if not isinstance(e['to'], list) else e['to'][0]}")
                if "expr" in e: bits.append("visage " + e["expr"])
                if "hold" in e: bits.append("tient " + ", ".join(f"{k}:{(v['name'] if isinstance(v, dict) else v) if v else '∅'}" for k, v in e["hold"].items()))
                if "sym" in e: bits.append("symbole " + e["sym"])
                if e.get("sit") is not None and "act" not in e: bits.append("s'assoit" if e["sit"] else "se lève")
                if e.get("back"): bits.append("se retourne")
                if e.get("talk"): bits.append("parle")
                if e.get("hop"): bits.append("sursaute")
                if bits: acts.append(f"{e['t']:.2f}s " + " + ".join(bits))
            L.append(f"- {a['id']} : " + "; ".join(acts) + "  ")
        if props: L.append(f"- objets : {', '.join(props)}  ")
        ui = [f"{u['kind']} « {u.get('text') or u.get('name') or u.get('sym', '')} »" for u in sh.get("ui", [])]
        fx = [f['kind'] for f in sh.get("fx", [])]
        if ui or fx: L.append(f"- graphismes/effets : {', '.join(ui + fx)}  ")
        if sh.get("trans") and sh["trans"].get("type") != "cut": L.append(f"- transition : {sh['trans']['type']}  ")
        L.append("")
    open(path, "w", encoding="utf-8").write("\n".join(L))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("project")
    ap.add_argument("--from", dest="start", default="voice", choices=STAGES)
    ap.add_argument("--to", dest="stop", default="mux", choices=STAGES)
    ap.add_argument("--workers", type=int, default=4)
    ap.add_argument("--preview", action="store_true", help="also write one still per shot to work/preview")
    a = ap.parse_args()
    proj = os.path.abspath(a.project); name = os.path.basename(proj)
    work = os.path.join(proj, "work"); out = os.path.join(proj, "output")
    os.makedirs(work, exist_ok=True); os.makedirs(out, exist_ok=True)
    stages = STAGES[STAGES.index(a.start): STAGES.index(a.stop) + 1]
    script = open(os.path.join(proj, "input", "script.txt"), encoding="utf-8").read()
    t0 = time.time()

    def voice_path():
        c = [f for f in glob.glob(os.path.join(proj, "input", "*")) if f.lower().endswith((".wav", ".mp3", ".m4a", ".aac", ".ogg", ".flac"))]
        return c[0] if c else None

    if "voice" in stages and not voice_path():
        import voice
        voice.synth(proj)
    vo = voice_path()
    timing_p = os.path.join(work, "timing.json")
    if "align" in stages or not os.path.exists(timing_p):
        log("aligning script on voice-over…")
        r = alignmod.align(script, vo)
        json.dump(r, open(timing_p, "w"), ensure_ascii=False, indent=1)
        log(f"alignment: {r['match']*100:.0f}% words recognised, {r['duration']:.2f}s")
    timing = json.load(open(timing_p))
    tl_p = os.path.join(work, "timeline.json")
    if "timeline" in stages:
        tl = build_timeline(proj, timing)
        json.dump(tl, open(tl_p, "w"), ensure_ascii=False)
        write_storyboard(tl, timing, os.path.join(proj, "storyboard.md"))
        lens = [s["end"] - s["start"] for s in tl["shots"]]
        log(f"timeline: {len(tl['shots'])} shots, mean {sum(lens)/len(lens):.2f}s, min {min(lens):.2f}s, max {max(lens):.2f}s")
        if a.preview:
            pv = os.path.join(work, "preview"); shutil.rmtree(pv, ignore_errors=True)
            subprocess.run(["node", os.path.join(HERE, "preview.js"), tl_p, pv], check=True)
    if "render" in stages:
        subprocess.run(["node", os.path.join(HERE, "render2d.js"), tl_p, os.path.join(work, "video_noaudio.mp4"), "--workers", str(a.workers)], check=True)
    if "mux" in stages:
        tl = json.load(open(tl_p))
        import sfx as sfxmod
        bed = os.path.join(work, "sfx_bed.wav")
        sfxmod.render_bed(tl.get("sfx", []), tl["duration"], bed, default_gain_db=-22)
        final = os.path.join(out, "final_tiktok_video.mp4")
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", os.path.join(work, "video_noaudio.mp4"), "-i", vo, "-i", bed,
                        "-filter_complex", ("[1:a]aresample=48000,aformat=sample_fmts=fltp:channel_layouts=stereo,asplit=2[v][vk];"
                                            "[2:a]aresample=48000,aformat=sample_fmts=fltp:channel_layouts=stereo[s0];"
                                            "[s0][vk]sidechaincompress=threshold=0.015:ratio=10:attack=5:release=300:makeup=1[s];"
                                            "[v][s]amix=inputs=2:normalize=0:duration=first,alimiter=limit=0.95[a]") if tl.get("sfx_duck") else
                        "[1:a]aresample=48000,aformat=channel_layouts=stereo,volume=1.0[v];[2:a]volume=1.0[s];[v][s]amix=inputs=2:normalize=0:duration=first,alimiter=limit=0.95[a]",
                        "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", final], check=True)
        dst = os.path.join(ROOT, "output", name); os.makedirs(dst, exist_ok=True)
        shutil.copy(final, os.path.join(dst, "final_tiktok_video.mp4"))
        log(f"done -> {final}  ({time.time()-t0:.0f}s)")


if __name__ == "__main__":
    main()
