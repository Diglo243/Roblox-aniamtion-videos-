#!/usr/bin/env python3
"""3D educational shorts — automatic editor.

    python3 edu3d/run.py projects/<name> [--from STAGE] [--to STAGE] [--keep-plan] [--workers N] [--preview]

projects/<name>/input/
    script.txt            narration (optional inline tags, see script_analysis.py)
    voiceover.(mp3|wav|m4a...)
    music.(mp3|wav...)    optional background music (else a discreet procedural underscore)
    assets/               optional 3D renders / clips (*.mp4...) and 3D models (*.glb), see assets.py
    sfx/<name>/*.wav      optional recordings that replace built-in sound effects (roar, whoosh, impact...)
projects/<name>/config.json  optional overrides of edu3d/config/default.json

Stages: align -> plan -> render -> audio -> assemble -> qc
Output: projects/<name>/output/final.mp4 (1080x1920, 30 fps, H.264 High + AAC 48 kHz) + copy in output/<name>/
"""
import argparse
import copy
import glob
import json
import os
import shutil
import subprocess
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
sys.path.insert(1, os.path.join(ROOT, "director"))

import audio_align  # noqa: E402  (shared with the story pipeline: VAD + DP alignment, Whisper if available)
import captions  # noqa: E402
import planner  # noqa: E402
import script_analysis  # noqa: E402

STAGES = ["align", "plan", "render", "audio", "assemble", "qc"]
AUDIO_EXT = (".mp3", ".wav", ".m4a", ".aac", ".ogg", ".flac", ".opus")


def log(*a):
    print("[edu3d]", *a, flush=True)


def deep_merge(a, b):
    out = copy.deepcopy(a)
    for k, v in (b or {}).items():
        if k.startswith("_"):
            continue
        if isinstance(v, dict) and isinstance(out.get(k), dict):
            out[k] = deep_merge(out[k], v)
        else:
            out[k] = v
    return out


def load_config(proj):
    cfg = json.load(open(os.path.join(HERE, "config", "default.json")))
    for p in (os.path.join(ROOT, "assets", "edu_style_profile.json"), os.path.join(proj, "work", "reference", "style_profile.json"), os.path.join(proj, "config.json")):
        if os.path.exists(p):
            cfg = deep_merge(cfg, json.load(open(p)).get("config", {}) if p.endswith("style_profile.json") else json.load(open(p)))
    return cfg


def find_inputs(proj):
    inp = os.path.join(proj, "input")
    files = sorted(glob.glob(os.path.join(inp, "*")))
    script = next((f for f in files if f.lower().endswith((".txt", ".md"))), None)
    audios = [f for f in files if f.lower().endswith(AUDIO_EXT)]
    music = next((f for f in audios if os.path.basename(f).lower().startswith(("music", "musique"))), None)
    voice = next((f for f in audios if f != music), None)
    if not script or not voice:
        sys.exit(f"Missing input in {inp}: need script.txt and a voice-over audio file")
    return script, voice, music


def jdump(o, p):
    with open(p, "w", encoding="utf-8") as f:
        json.dump(o, f, indent=1, ensure_ascii=False)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("project")
    ap.add_argument("--from", dest="start", default="align", choices=STAGES)
    ap.add_argument("--to", dest="stop", default="qc", choices=STAGES)
    ap.add_argument("--keep-plan", action="store_true", help="reuse an existing (hand-edited) work/plan.json")
    ap.add_argument("--workers", type=int, default=None)
    ap.add_argument("--preview", action="store_true", help="half-resolution 3D render (fast drafts)")
    args = ap.parse_args()
    proj = os.path.abspath(args.project)
    name = os.path.basename(proj.rstrip("/"))
    work, out_dir = os.path.join(proj, "work"), os.path.join(proj, "output")
    os.makedirs(work, exist_ok=True)
    os.makedirs(out_dir, exist_ok=True)
    cfg = load_config(proj)
    script_p, voice_p, music_p = find_inputs(proj)
    stages = STAGES[STAGES.index(args.start): STAGES.index(args.stop) + 1]
    t_start = time.time()
    P = lambda *a: os.path.join(work, *a)  # noqa: E731
    final = os.path.join(out_dir, "final.mp4")

    raw = open(script_p, encoding="utf-8").read()
    clean, tags = script_analysis.parse_markup(raw)

    # ---------------------------------------------------------------- align
    if "align" in stages:
        log("1/6 voice-over analysis + word alignment:", os.path.basename(voice_p))
        timing = audio_align.analyze(voice_p, clean)
        jdump(timing, P("timing.json"))
        log(f"    {timing['duration']:.2f}s, {len(timing['words'])} words, {len(timing['pauses'])} pauses, method={timing['method']}")
    timing = json.load(open(P("timing.json")))
    analysis = script_analysis.analyze(timing["words"], tags)
    jdump(analysis, P("analysis.json"))

    # ----------------------------------------------------------------- plan
    if "plan" in stages and not (args.keep_plan and os.path.exists(P("plan.json"))):
        log("2/6 direction: scenes, shots, camera, transitions, info boxes, sound cues")
        import assets as assets_mod
        lib = assets_mod.AssetLibrary([os.path.join(proj, "input", "assets"), os.path.join(ROOT, "assets", "library")], cfg["assets"].get("allow_stills", False))
        plan = planner.plan(analysis, timing, {**cfg["rhythm"], "box_hold": cfg["infobox"]["hold"], "box_min": cfg["infobox"]["min"]}, lib)
        plan["assets"] = {"library": lib.summary(), "used": lib.report}
        jdump(plan, P("plan.json"))
        with open(P("plan.txt"), "w", encoding="utf-8") as f:
            for s in plan["shots"]:
                sub = ", ".join(f'{x["species"]}:{x.get("action")}' for x in s["subjects"]) + (f' +herd {s["herd"]["species"]}x{s["herd"]["count"]}' if s.get("herd") else "")
                c = s["camera"]
                f.write(f'{s["id"]} {s["start_f"] / 30:6.2f}s {s["frames"] / 30:4.2f}s  [{s["purpose"]:<10}] {s["env"]["biome"]:<10} {s["env"]["time"]:<6} '
                        f'{c["move"]:<13} {c["size"]:<12} {c.get("angle", ""):<13} {sub}'
                        f'{"  SLOWMO" if s.get("timewarp") else ""}{"  " + s.get("source", "") if s.get("source") else ""}'
                        f'{"  in:" + s["trans_in"]["kind"] if s.get("trans_in") else ""}  fx={",".join(s["fx"])}\n      « {s["text"]} »\n')
            for b in plan["boxes"]:
                f.write(f'BOX {b["t0"]:6.2f}-{b["t1"]:6.2f}  {b["label"]} | {b["value"]}  {b.get("icon") or ""}\n')
            for c in plan["sfx"]:
                f.write(f'SFX {c["t"]:6.2f}  {c["name"]} ({c["category"]})\n')
        log(f"    {len(plan['shots'])} shots, {len(set(s['sentence'] for s in plan['shots']))} scenes, {len(plan['boxes'])} info boxes, {len(plan['sfx'])} sound cues"
            f" | main subject: {plan['main_species']} | external assets used: {len(lib.report)}")
        missing = [s for s in plan["shots"] if s.get("source") != "clip"]
        with open(P("asset_requests.md"), "w", encoding="utf-8") as f:
            f.write("# Shots rendered by the procedural 3D engine\n\nDrop a matching render in `input/assets/` (e.g. `lion_run_savanna.mp4`) or a model\n"
                    "(`lion.glb` with animations) to replace them, then re-run from `plan`.\n\n| shot | time | species / action | biome | framing | text |\n|---|---|---|---|---|---|\n")
            for s in missing:
                f.write(f'| {s["id"]} | {s["start_f"] / 30:.1f}s ({s["frames"] / 30:.1f}s) | {s["subjects"][0]["species"]} / {s["subjects"][0].get("action")} | {s["env"]["biome"]} | '
                        f'{s["camera"]["size"]} {s["camera"]["move"]} | {s["text"][:60]} |\n')
    plan = json.load(open(P("plan.json")))

    # --------------------------------------------------------------- render
    seg_dir = P("shots")
    if "render" in stages:
        n3d = sum(1 for s in plan["shots"] if s.get("source", "engine") == "engine")
        log(f"3/6 rendering {n3d} 3D shots + {len(plan['shots']) - n3d} footage shots")
        workers = args.workers or cfg["video"].get("render_workers", 4)
        cmd = ["node", os.path.join(HERE, "render.js"), P("plan.json"), seg_dir, "--workers", str(workers)] + (["--scale", "0.5"] if args.preview else [])
        if subprocess.run(cmd, cwd=ROOT).returncode:
            sys.exit("3D render failed")
        import clips
        for s in plan["shots"]:
            if s.get("source") == "clip":
                clips.render_clip_shot(s, os.path.join(seg_dir, f'{s["id"]}.mp4'))

    # ---------------------------------------------------------------- audio
    if "audio" in stages:
        log("4/6 sound design + mix (voice -> %s LUFS, true peak <= %s dBTP)" % (cfg["audio"]["voice_lufs"], cfg["audio"]["true_peak"]))
        import mix as mixmod
        import sound
        bank = sound.SoundBank([os.path.join(proj, "input", "sfx"), os.path.join(ROOT, "assets", "sfx")])
        master, rep = mixmod.mix(voice_p, timing["duration"], plan, cfg, bank, music_p)
        master.tofile(P("mix.f32"))
        rep["sound_sources"] = bank.used
        jdump(rep, P("mix_report.json"))
        m = rep["master"]
        log(f"    voice {rep['voice']['lufs']} LUFS | music {rep.get('music', {}).get('below_voice_db')} dB under | {len(rep['cues'])} cues | "
            f"master {m['lufs']} LUFS, {m['true_peak_dbtp']} dBTP")

    # ------------------------------------------------------------- assemble
    if "assemble" in stages:
        log("5/6 assembling: shots + grade + captions + info boxes + mix -> H.264/AAC")
        font_file = os.path.join(ROOT, cfg["captions"]["font_file"])
        tracker = captions.make_tracker(plan, seg_dir)
        ass, groups = captions.build_ass(timing["words"], analysis["sentences"], plan["boxes"], cfg, timing["duration"], font_file,
                                         overlays=plan.get("overlays", []), tracker=tracker)
        open(P("captions.ass"), "w", encoding="utf-8").write(ass)
        jdump(groups, P("caption_groups.json"))
        lst = P("concat.txt")
        with open(lst, "w") as f:
            for s in plan["shots"]:
                seg = os.path.join(seg_dir, f'{s["id"]}.mp4')
                if not os.path.exists(seg):
                    sys.exit(f"missing shot {seg}")
                f.write(f"file '{seg}'\n")
        raw_v = P("video_raw.mp4")
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", raw_v], check=True)
        g = cfg["grade"]
        vf = (f"eq=saturation={g['saturation']}:contrast={g['contrast']},"
              f"ass=captions.ass:fontsdir={os.path.dirname(font_file)},format=yuv420p")
        v = cfg["video"]
        cmd = ["ffmpeg", "-y", "-v", "error", "-i", raw_v, "-f", "f32le", "-ar", "48000", "-ac", "2", "-i", P("mix.f32"),
               "-filter_complex", f"[0:v]{vf}[v]", "-map", "[v]", "-map", "1:a",
               "-c:v", "libx264", "-preset", v["preset"], "-crf", str(v["crf"]), "-profile:v", "high", "-level", "4.2", "-r", "30", "-g", "60",
               "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-movflags", "+faststart", "-t", f"{timing['duration']:.3f}", final]
        subprocess.run(cmd, check=True, cwd=work)
        dst = os.path.join(ROOT, "output", name)
        os.makedirs(dst, exist_ok=True)
        shutil.copy2(final, os.path.join(dst, "final.mp4"))
        log("    ->", os.path.relpath(final, ROOT))

    # ------------------------------------------------------------------- qc
    if "qc" in stages:
        import qc
        groups = json.load(open(P("caption_groups.json")))
        rep = qc.run(final, plan, timing, groups, json.load(open(P("mix_report.json"))), cfg, P("qc"))
        jdump(rep, P("qc", "qc_report.json"))
        for k, c in rep["checks"].items():
            log(f"    QC {'OK  ' if c['ok'] else 'FAIL'} {k}: {c['detail']}")
        log("QC", "PASSED" if rep["passed"] else "FAILED")
    log(f"done in {time.time() - t_start:.0f}s")


if __name__ == "__main__":
    main()
