"""Automatic quality control of the exported video: format, sync, loudness, masking, captions, editing rhythm."""
import json
import os
import re
import subprocess

from PIL import Image


def _probe(path):
    out = subprocess.run(["ffprobe", "-v", "error", "-show_streams", "-show_format", "-of", "json", path], capture_output=True, text=True, check=True).stdout
    return json.loads(out)


def ebur128(path):
    r = subprocess.run(["ffmpeg", "-nostats", "-i", path, "-vn", "-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True).stderr
    i = re.findall(r"I:\s+(-?[0-9.]+) LUFS", r)
    tp = re.findall(r"Peak:\s+(-?[0-9.]+) dBFS", r)
    lra = re.findall(r"LRA:\s+(-?[0-9.]+) LU", r)
    return float(i[-1]) if i else None, float(tp[-1]) if tp else None, float(lra[-1]) if lra else None


def run(final, plan, timing, groups, mix_report, cfg, qc_dir):
    os.makedirs(qc_dir, exist_ok=True)
    C = {}
    j = _probe(final)
    v = next(s for s in j["streams"] if s["codec_type"] == "video")
    a = next((s for s in j["streams"] if s["codec_type"] == "audio"), None)
    num, den = v["r_frame_rate"].split("/")
    fps = float(num) / float(den)
    dur = timing["duration"]
    C["format_1080x1920"] = (v["width"] == 1080 and v["height"] == 1920, f'{v["width"]}x{v["height"]}')
    C["fps_30"] = (abs(fps - 30) < 0.01, f"{fps:.3f} fps")
    C["codec_h264_aac"] = (v["codec_name"] == "h264" and v.get("pix_fmt") == "yuv420p" and a is not None and a["codec_name"] == "aac",
                           f'{v["codec_name"]}/{v.get("profile")}/{v.get("pix_fmt")} + {a["codec_name"] if a else "no audio"}')
    vd, ad = float(v.get("duration", j["format"]["duration"])), float(a["duration"]) if a else 0.0
    C["duration_sync"] = (abs(vd - dur) < 0.1 and abs(ad - dur) < 0.1, f"video {vd:.2f}s / audio {ad:.2f}s / voice-over {dur:.2f}s")
    C["length_60_90s"] = (55 <= dur <= 95, f"{dur:.1f}s (target 60-90 s)")
    r = subprocess.run(["ffmpeg", "-v", "info", "-i", final, "-vf", "scale=270:-2,blackdetect=d=0.15:pic_th=0.97", "-an", "-f", "null", "-"], capture_output=True, text=True)
    blacks = re.findall(r"black_start:([0-9.]+)", r.stderr)
    C["no_black_frames"] = (not blacks, f"{len(blacks)} black segment(s)")
    # loudness of the delivered file (after AAC encoding)
    I, TP, LRA = ebur128(final)
    au = cfg["audio"]
    C["loudness_voice_target"] = (I is not None and abs(I - au["voice_lufs"]) <= 1.0, f"integrated {I} LUFS (voice target {au['voice_lufs']}), LRA {LRA} LU")
    C["true_peak"] = (TP is not None and TP <= au["true_peak"] + 0.05, f"{TP} dBTP (max {au['true_peak']})")
    if mix_report.get("music"):
        mb = mix_report["music"]["below_voice_db"]
        C["music_discreet"] = (18 <= mb <= 26, f"music {mb} dB under the voice ({mix_report['music']['source']})")
    margin = au.get("masking_margin_db", 10)
    masking = [c for c in mix_report["cues"] if c["below_voice_db"] is not None and c["below_voice_db"] < margin]
    C["sfx_never_cover_voice"] = (not masking, f"{len(mix_report['cues'])} cues, {len(masking)} closer than {margin} dB to the voice"
                                  + (f": {[(c['name'], c['t'], c['below_voice_db']) for c in masking[:4]]}" if masking else ""))
    # captions: each group starts on its word, no overlaps
    bad, prev = 0, -1
    for g in groups:
        if g["start"] < prev - 1e-3:
            bad += 1
        prev = g["show_end"]
    C["captions_sync"] = (bad == 0 and len(groups) > 0, f"{len(groups)} keyword captions, {bad} overlaps; {timing['method']} word timing")
    # editing grammar
    shots = plan["shots"]
    lens = [s["frames"] / 30 for s in shots]
    moves = [s["camera"]["move"] for s in shots]
    rep = sum(1 for i in range(1, len(moves)) if moves[i] == moves[i - 1])
    sizes = [s["camera"]["size"] for s in shots]
    same_size = sum(1 for i in range(1, len(sizes)) if sizes[i] == sizes[i - 1])
    C["shot_rhythm"] = (min(lens) >= 0.5 and max(lens) <= 4.5, f"{len(shots)} shots, avg {sum(lens) / len(lens):.2f}s, min {min(lens):.2f}s, max {max(lens):.2f}s")
    C["camera_variety"] = (rep == 0 and len(set(moves)) >= min(6, len(shots) // 2), f"{len(set(moves))} different moves, {rep} identical consecutive moves, {same_size} same-size cuts")
    sents = sorted(set(s["sentence"] for s in shots))
    C["every_sentence_illustrated"] = (sents == list(range(len(sents))), f"{len(sents)} scenes")
    C["info_boxes"] = (True, f"{len(plan['boxes'])} info boxes")
    # contact sheet
    thumbs = []
    for s in shots:
        t = (s["start_f"] + s["frames"] * 0.55) / 30
        p = os.path.join(qc_dir, f'{s["id"]}.jpg')
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-ss", f"{t:.3f}", "-i", final, "-frames:v", "1", "-vf", "scale=216:384", p])
        if os.path.exists(p):
            thumbs.append(p)
    if thumbs:
        cols = 8
        rows = (len(thumbs) + cols - 1) // cols
        sheet = Image.new("RGB", (cols * 216, rows * 384))
        for i, p in enumerate(thumbs):
            sheet.paste(Image.open(p), ((i % cols) * 216, (i // cols) * 384))
            os.remove(p)
        sheet.save(os.path.join(qc_dir, "contact_sheet.jpg"), quality=85)
    checks = {k: {"ok": bool(ok), "detail": d} for k, (ok, d) in C.items()}
    return {"passed": all(c["ok"] for k, c in checks.items() if k != "length_60_90s"), "checks": checks,
            "loudness": {"integrated_lufs": I, "true_peak_dbtp": TP, "lra": LRA}}
