"""Shared build: render a film.py + voice-over -> final TikTok MP4 (optionally sfx + music)."""
import os, subprocess, sys, time
import numpy as np
from . import render as R, music
from .core import FPS
from .preview import load, sheet

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
from director import sfx  # noqa: E402


def build(project_dir, out_name, music_on=False, sfx_db=-8.0, audio_only=False):
    film_path = os.path.join(project_dir, "film.py")
    film = load(film_path)
    work = os.path.join(project_dir, "work")
    out_dir = os.path.join(project_dir, "output")
    os.makedirs(work, exist_ok=True)
    os.makedirs(out_dir, exist_ok=True)
    vo = os.path.join(project_dir, "input", "voiceover.mp3")
    dur = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                                         "-of", "csv=p=0", vo]))
    n_frames = int(round(dur * FPS))
    print(f"voice-over {dur:.3f}s -> {n_frames} frames @ {FPS} fps, {len(film.SHOTS)} shots")
    silent = os.path.join(work, "video_silent.mp4")
    if not audio_only or not os.path.exists(silent):
        t = time.time()
        silent = R.render_video(film_path, n_frames, work, workers=os.cpu_count() or 4)
        print(f"video rendered in {time.time() - t:.1f}s")
    bed = os.path.join(work, "sfx.wav")
    sfx.render_bed(getattr(film, "SFX", []), dur, bed)
    inputs = ["-i", silent, "-i", vo, "-i", bed]
    fc = ("[1:a]aresample=48000,aformat=channel_layouts=stereo,asplit=2[vo][vok];"
          f"[2:a]volume={sfx_db}dB[fx];")
    if music_on:
        mus = music.generate(dur, film.MUSIC)
        fl = int(0.6 * music.SR)
        mus[-fl:] *= np.linspace(1, 0, fl)
        mus_path = os.path.join(work, "music.wav")
        sfx.write_wav(mus_path, mus * 0.85)
        inputs += ["-i", mus_path]
        fc += ("[3:a]volume=-21dB[mu];[mu][vok]sidechaincompress=threshold=0.05:ratio=4:attack=20:release=300[mud];"
               "[vo][fx][mud]amix=inputs=3:duration=first:normalize=0,alimiter=limit=0.95[a]")
    else:
        fc += "[vok]anullsink;[vo][fx]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.95[a]"
    final = os.path.join(out_dir, out_name)
    subprocess.run(["ffmpeg", "-v", "error", "-y", *inputs, "-filter_complex", fc,
                    "-map", "0:v:0", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
                    "-t", f"{dur:.3f}", "-movflags", "+faststart", final], check=True)
    sheet(film, [(s["t0"] + min(s["t1"], dur)) / 2 for s in film.SHOTS], os.path.join(work, "contact_sheet.png"),
          cols=7, sc=0.2)
    print("->", final)
    return final
