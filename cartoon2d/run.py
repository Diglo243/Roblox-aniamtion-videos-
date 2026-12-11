#!/usr/bin/env python3
"""2D cartoon video pipeline:  voice-over  ->  complete animated 9:16 video.

    python3 cartoon2d/run.py projects2d/<name>                 # full run
    python3 cartoon2d/run.py projects2d/<name> --keep-storyboard   # re-render after editing storyboard.json
    python3 cartoon2d/run.py projects2d/<name> --preview 12.5  # one PNG frame at t=12.5 s

projects2d/<name>/input/   voiceover.(mp3|wav|m4a|ogg|flac)   [+ script.txt optional]
projects2d/<name>/         cast.json (optional overrides)  style.json (optional)
projects2d/<name>/work/    words.json, storyboard.json (EDITABLE), storyboard.txt, scenes/*.mp4 (cache)
projects2d/<name>/output/  final.mp4, scenes/scene_XX.mp4 (with audio), assets/ (characters, decors),
                           contact_sheet.jpg, qc.json
"""
import argparse
import glob
import json
import multiprocessing as mp
import os
import shutil
import subprocess
import sys
import time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)

from cartoon2d import cast as castmod  # noqa: E402
from cartoon2d import planner, render, transcribe  # noqa: E402
from cartoon2d.engine import gfx  # noqa: E402

sys.path.insert(0, os.path.join(ROOT, "director"))
import sfx as sfxmod  # noqa: E402

AUDIO_EXT = (".mp3", ".wav", ".m4a", ".ogg", ".flac", ".aac", ".mp4", ".mov")


def log(*a):
    print("[cartoon2d]", *a, flush=True)


def load_json(path, default):
    if os.path.exists(path):
        with open(path, encoding="utf-8") as f:
            return json.load(f)
    return default


def find_audio(inp):
    for f in sorted(os.listdir(inp)):
        if f.lower().endswith(AUDIO_EXT) and not f.startswith("."):
            return os.path.join(inp, f)
    raise SystemExit(f"Aucune voix off trouvée dans {inp} (formats: {', '.join(AUDIO_EXT)})")


def apply_corrections(words, corr):
    """projects2d/<p>/corrections.json: {"bottes": "bots", "se rend dort": "se rendort", "France": "France ?"}
    fixes mis-heard words (subtitles + understanding). Several words can be merged or split: the
    timing of the original span is shared between the new words. Punctuation in the value is kept."""
    import re as _re
    if not corr:
        return words
    from cartoon2d.planner import norm as _n
    out = list(words)
    for src, dst in corr.items():
        key = [_n(x) for x in src.split()]
        i = 0
        while i <= len(out) - len(key):
            if [_n(w["word"]) for w in out[i:i + len(key)]] == key:
                s0, e0 = out[i]["start"], out[i + len(key) - 1]["end"]
                toks = dst.split()
                merged_toks = []
                for tk in toks:
                    if _re.fullmatch(r"[?!.,:;…]+", tk) and merged_toks:
                        merged_toks[-1] += tk
                    else:
                        merged_toks.append(tk)
                new = []
                for k, tk in enumerate(merged_toks):
                    m = _re.search(r"([.!?…,;:]+)$", tk)
                    core = tk[:m.start()] if m else tk
                    punct = (m.group(1) if m else "") or (out[i + len(key) - 1].get("punct", "") if k == len(merged_toks) - 1 else "")
                    d = (e0 - s0) / len(merged_toks)
                    nw = dict(out[i], word=core, display=core, punct=punct, start=s0 + k * d, end=s0 + (k + 1) * d)
                    nw.pop("pos", None)
                    new.append(nw)
                out[i:i + len(key)] = new
                i += len(new)
            else:
                i += 1
    return out


def default_style():
    return load_json(os.path.join(ROOT, "cartoon2d", "style_default.json"), {})


def storyboard_txt(sb):
    lines = []
    for k, s in enumerate(sb["scenes"]):
        lines.append(f"=== SCÈNE {k + 1:02d}  {s['start']:6.2f}-{s['end']:6.2f}s  décor={s['decor']} {s['decor_opts']}")
        lines.append("    acteurs: " + ", ".join(f"{a['id']}@x{a['x']}" for a in s["actors"]))
        for b in sb["beats"]:
            if s["start"] <= b["s"] < s["end"]:
                lines.append(f"    {b['s']:6.2f}  [{b['subject']}] {b['text']}")
        for o in s["overlays"]:
            if o["type"] != "sunburst":
                lines.append(f"      + {o['t_in']:6.2f} {o['type']:7s} {o.get('text', o.get('header', o.get('kind', '')))}")
        for a in s["actors"]:
            acts = " ".join(f"{t:.1f}:{x}" for t, x, _ in a["track"][1:])
            if acts:
                lines.append(f"      ~ {a['id']}: {acts}")
        cams = " ".join(f"{c['t']:.1f}:z{c['zoom']:.2f}" for c in s["camera"])
        lines.append(f"      cam {cams}")
    return "\n".join(lines)


def mix_audio(voice, duration, sb, style, out_wav):
    """voice-over untouched + low SFX bed (+ optional very quiet music pad)."""
    events = []
    if style.get("sfx", True):
        for s in sb["scenes"]:
            for e in s.get("sfx", []):
                ev = dict(e)
                ev.setdefault("gain", style.get("sfx_gain_db", -27.0))
                events.append(ev)
    if style.get("music", True):
        t = 0.0
        chords = [(220.0, 277.18, 329.63), (196.0, 246.94, 293.66), (174.61, 220.0, 261.63), (196.0, 246.94, 329.63)]
        k = 0
        while t < duration:
            events.append({"name": "pad", "t": t, "dur": 4.2, "chord": list(chords[k % 4]),
                           "gain": style.get("music_gain_db", -40.0)})
            t += 4.0
            k += 1
    bed = out_wav.replace(".wav", "_bed.wav")
    sfxmod.render_bed(events, duration, bed, style.get("sfx_gain_db", -27.0))
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", voice, "-i", bed, "-filter_complex",
                    "[0:a]aresample=48000,aformat=channel_layouts=stereo[v];[1:a]aresample=48000[b];"
                    "[v][b]amix=inputs=2:duration=first:normalize=0[m]", "-map", "[m]", "-t", f"{duration:.3f}",
                    out_wav], check=True)


def export_assets(sb, cast, out_dir):
    import skia
    from cartoon2d.engine import actions, character, decor
    os.makedirs(os.path.join(out_dir, "characters"), exist_ok=True)
    os.makedirs(os.path.join(out_dir, "decors"), exist_ok=True)
    # character turnaround card: 4 poses per character
    for cid, c in cast.items():
        surf = skia.Surface(1600, 900)
        cv = surf.getCanvas()
        cv.clear(gfx.C("#f3e6c8"))
        for i, a in enumerate(["idle", "talk", "wave", "shock"]):
            p = actions.base_pose(a, 0.5, c["seed"])
            p["expr"] = actions.ACTION_EXPR[a]
            character.draw(cv, c["look"], p, 200 + i * 400, 860, 1.12)
        gfx.draw_text(cv, c["name"].upper(), 800, 70, gfx.font(60), "#ffffff", gfx.INK, 10)
        surf.makeImageSnapshot().save(os.path.join(out_dir, "characters", f"{cid}.png"), skia.kPNG)
    done = set()
    for s in sb["scenes"]:
        key = (s["decor"], json.dumps(s["decor_opts"], sort_keys=True))
        if key in done:
            continue
        done.add(key)
        surf = skia.Surface(1080, 1920)
        cv = surf.getCanvas()
        decor.draw_decor(cv, s["decor"], 0.0, s["decor_opts"])
        for fp in decor.DECOR_FRONT.get(s["decor"], []):
            decor.draw_prop(cv, fp["kind"], **dict(fp.get("args", {}), x=fp["x"], y=fp["y"]))
        surf.makeImageSnapshot().save(os.path.join(out_dir, "decors", f"{s['decor']}_{len(done):02d}.png"), skia.kPNG)
    with open(os.path.join(out_dir, "cast.json"), "w", encoding="utf-8") as f:
        json.dump(cast, f, ensure_ascii=False, indent=1)


def contact_sheet(video, out, n=24):
    d = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", video],
                             capture_output=True, text=True).stdout)
    fps = n / d
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", video, "-vf", f"fps={fps:.5f},scale=216:384,tile=8x3",
                    "-frames:v", "1", out], check=True)


def qc(video, duration, sb):
    pr = json.loads(subprocess.run(["ffprobe", "-v", "error", "-show_entries",
                                    "stream=codec_name,width,height,r_frame_rate,profile:format=duration",
                                    "-of", "json", video], capture_output=True, text=True).stdout)
    v = [s for s in pr["streams"] if s.get("width")][0]
    a = [s for s in pr["streams"] if not s.get("width")][0]
    shots = [s["end"] - s["start"] for s in sb["scenes"]]
    cams = sum(len(s["camera"]) for s in sb["scenes"])
    ovs = sum(len(s["overlays"]) for s in sb["scenes"])
    res = {
        "resolution": f"{v['width']}x{v['height']}", "fps": v["r_frame_rate"], "video_codec": v["codec_name"],
        "profile": v.get("profile"), "audio_codec": a["codec_name"],
        "duration_video": float(pr["format"]["duration"]), "duration_voice": duration,
        "scenes": len(shots), "mean_scene_s": round(sum(shots) / len(shots), 2),
        "camera_moves": cams, "overlays": ovs,
        "visual_change_every_s": round(duration / max(1, cams + ovs), 2),
        "characters": len({a["id"] for s in sb["scenes"] for a in s["actors"]}),
    }
    res["ok"] = (res["resolution"] == "1080x1920" and res["fps"] == "30/1" and res["video_codec"] == "h264"
                 and abs(res["duration_video"] - duration) < 0.15)
    return res


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("project")
    ap.add_argument("--keep-storyboard", action="store_true", help="re-use work/storyboard.json (after manual edits)")
    ap.add_argument("--preview", type=float, nargs="*", help="only render PNG stills at these times")
    ap.add_argument("--jobs", type=int, default=max(1, os.cpu_count() or 1))
    ap.add_argument("--no-assets", action="store_true")
    args = ap.parse_args()

    proj = os.path.abspath(args.project)
    inp, work, out = (os.path.join(proj, d) for d in ("input", "work", "output"))
    for d in (work, out, os.path.join(work, "scenes"), os.path.join(out, "scenes")):
        os.makedirs(d, exist_ok=True)
    style = default_style()
    style.update(load_json(os.path.join(proj, "style.json"), {}))
    overrides = load_json(os.path.join(proj, "cast.json"), {})
    audio = find_audio(inp)
    T0 = time.time()

    # 1-2. audio analysis + transcription
    sb_path = os.path.join(work, "storyboard.json")
    if args.keep_storyboard and os.path.exists(sb_path):
        sb = load_json(sb_path, None)
        duration = sb["duration"]
        log("storyboard réutilisé:", sb_path)
    else:
        script_p = os.path.join(inp, "script.txt")
        script = open(script_p, encoding="utf-8").read() if os.path.exists(script_p) else None
        import hashlib
        key = hashlib.md5(open(audio, "rb").read() + (script or "").encode()).hexdigest()
        cache = load_json(os.path.join(work, "transcript_cache.json"), {})
        if cache.get("key") == key:
            words, duration, method, script = cache["words"], cache["duration"], cache["method"] + " (cache)", cache["script"]
        else:
            words, duration, method, script = transcribe.transcribe(audio, script)
            with open(os.path.join(work, "transcript_cache.json"), "w", encoding="utf-8") as f:
                json.dump({"key": key, "words": words, "duration": duration, "method": method, "script": script}, f,
                          ensure_ascii=False)
        log(f"transcription: {len(words)} mots, {duration:.2f}s, méthode={method}")
        words = apply_corrections(words, load_json(os.path.join(proj, "corrections.json"), {}))
        with open(os.path.join(work, "words.json"), "w", encoding="utf-8") as f:
            json.dump(words, f, ensure_ascii=False, indent=0)
        # 3. storyboard
        sb = planner.plan(words, duration, script or "", style, overrides, seed=os.path.basename(proj))
        sb["duration"] = duration
        sb["audio"] = os.path.relpath(audio, proj)
        sb["cast"] = castmod.build_cast(sb["chars"], overrides)
        with open(sb_path, "w", encoding="utf-8") as f:
            json.dump(sb, f, ensure_ascii=False, indent=1)
        log(f"storyboard: {len(sb['scenes'])} scènes, {len(sb['beats'])} temps forts, "
            f"{len(sb['cast'])} personnages -> {sb_path}")
    with open(os.path.join(work, "storyboard.txt"), "w", encoding="utf-8") as f:
        f.write(storyboard_txt(sb))
    cast = sb["cast"]

    if args.preview is not None:
        for t in args.preview or [s["start"] + 0.8 for s in sb["scenes"]]:
            sc = next(s for s in sb["scenes"] if s["start"] <= t < s["end"] or s is sb["scenes"][-1])
            p = os.path.join(work, f"preview_{t:07.2f}.png")
            render.still(sc, t, cast, sb["subs"], sb["words"], style, p)
            log("aperçu:", p)
        return

    # 4. render scenes (parallel, cached)
    jobs, paths = [], []
    for k, s in enumerate(sb["scenes"]):
        h = render.scene_hash(s, cast, sb["subs"], sb["words"], style)
        p = os.path.join(work, "scenes", f"scene_{k + 1:02d}_{h}.mp4")
        paths.append(p)
        if not os.path.exists(p):
            jobs.append((k, s, cast, sb["subs"], sb["words"], style, p))
    log(f"rendu: {len(jobs)}/{len(paths)} scènes à calculer ({args.jobs} processus)")
    if jobs:
        jobs.sort(key=lambda j: -(j[1]["end"] - j[1]["start"]))
        with mp.get_context("fork").Pool(args.jobs) as pool:
            for idx, n in pool.imap_unordered(render.render_scene, jobs):
                log(f"  scène {idx + 1:02d} : {n} images")
    # 5. audio mix + assembly
    lst = os.path.join(work, "concat.txt")
    with open(lst, "w") as f:
        for p in paths:
            f.write(f"file '{p}'\n")
    mix = os.path.join(work, "mix.wav")
    mix_audio(audio, duration, sb, style, mix)
    final = os.path.join(out, "final.mp4")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-i", mix,
                    "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
                    "-t", f"{duration:.3f}", "-movflags", "+faststart", final], check=True)
    log("vidéo finale:", final)
    # 6. per-scene clips with audio
    for f in glob.glob(os.path.join(out, "scenes", "*.mp4")):
        os.remove(f)
    for k, (s, p) in enumerate(zip(sb["scenes"], paths)):
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", p, "-ss", f"{s['start']:.3f}", "-t",
                        f"{s['end'] - s['start']:.3f}", "-i", mix, "-map", "0:v", "-map", "1:a", "-c:v", "copy",
                        "-c:a", "aac", "-b:a", "192k", "-shortest",
                        os.path.join(out, "scenes", f"scene_{k + 1:02d}_{s['decor']}.mp4")], check=True)
    # 7. assets, contact sheet, QC
    if not args.no_assets:
        export_assets(sb, cast, os.path.join(out, "assets"))
        shutil.copy(sb_path, os.path.join(out, "storyboard.json"))
    contact_sheet(final, os.path.join(out, "contact_sheet.jpg"))
    res = qc(final, duration, sb)
    with open(os.path.join(out, "qc.json"), "w") as f:
        json.dump(res, f, indent=1)
    log("contrôle qualité:", json.dumps(res, ensure_ascii=False))
    log(f"terminé en {time.time() - T0:.0f}s")


if __name__ == "__main__":
    main()
