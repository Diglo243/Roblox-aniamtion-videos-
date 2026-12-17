"""Build « Kevin le mytho »: python3 projects/kevin2d/make.py [--preview]"""
import os, subprocess, sys, time
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, ROOT)
import numpy as np
from animator2d import render as R, music
from animator2d.core import FPS
from animator2d.preview import load, sheet
from director import sfx

film_path = os.path.join(HERE, "film.py")
film = load(film_path)
work = os.path.join(HERE, "work")
out_dir = os.path.join(HERE, "output")
os.makedirs(work, exist_ok=True)
os.makedirs(out_dir, exist_ok=True)
vo = os.path.join(HERE, "input", "voiceover.mp3")
dur = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", vo]))
n_frames = int(round(dur * FPS))
print(f"voice-over {dur:.3f}s -> {n_frames} frames @ {FPS} fps, {len(film.SHOTS)} shots")

t = time.time()
silent = os.path.join(work, "video_silent.mp4")
if "--audio-only" not in sys.argv or not os.path.exists(silent):
    silent = R.render_video(film_path, n_frames, work, workers=os.cpu_count() or 4)
print(f"video rendered in {time.time() - t:.1f}s")

# sound design bed + music, both kept well under the narration
bed = os.path.join(work, "sfx.wav")
sfx.render_bed(film.SFX, dur, bed)
mus = music.generate(dur, film.MUSIC)
fade = np.ones_like(mus)
fl = int(0.6 * music.SR)
fade[-fl:] = np.linspace(1, 0, fl)
mus_path = os.path.join(work, "music.wav")
sfx.write_wav(mus_path, mus * fade * 0.85)

MUSIC_ON = False   # background music disabled
SFX_DB = -8   # global sound-effects level (0 = as designed in film.SFX)
final = os.path.join(out_dir, "kevin_le_mytho_tiktok.mp4")
subprocess.run([
    "ffmpeg", "-v", "error", "-y", "-i", silent, "-i", vo, "-i", bed, "-i", mus_path,
    "-filter_complex",
    ("[1:a]aresample=48000,aformat=channel_layouts=stereo,asplit=2[vo][vok];"
    f"[2:a]volume={SFX_DB}dB[fx];")
    + ("[3:a]volume=-21dB[mu];"
       "[mu][vok]sidechaincompress=threshold=0.05:ratio=4:attack=20:release=300[mud];"
       "[vo][fx][mud]amix=inputs=3:duration=first:normalize=0,alimiter=limit=0.95[a]" if MUSIC_ON else
       "[vok]anullsink;[vo][fx]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.95[a]"),
    "-map", "0:v:0", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
    "-t", f"{dur:.3f}", "-movflags", "+faststart", final], check=True)
os.makedirs(os.path.join(ROOT, "output", "kevin2d"), exist_ok=True)
subprocess.run(["cp", final, os.path.join(ROOT, "output", "kevin2d", "kevin_le_mytho_tiktok.mp4")], check=True)
sheet(film, [(s["t0"] + min(s["t1"], dur)) / 2 for s in film.SHOTS], os.path.join(work, "contact_sheet.png"), cols=7, sc=0.2)
print("->", final)
