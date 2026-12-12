#!/usr/bin/env bash
# Build NOW vs LATER (9:16, 33 s). Needs: python3 + pycairo, numpy, scipy; ffmpeg; Poppins Bold font installed.
set -e
cd "$(dirname "$0")"
mkdir -p work ../output/now_vs_later
python3 render.py work/video_silent.mp4
python3 audio.py work/audio_raw.wav
ffmpeg -y -loglevel error -i work/audio_raw.wav -af "loudnorm=I=-13.6:TP=-2:LRA=11,alimiter=limit=0.75:level=false" -ar 48000 work/audio_master.wav
ffmpeg -y -loglevel error -i work/video_silent.mp4 -i work/audio_master.wav -c:v copy -c:a aac -b:a 192k -shortest \
  -movflags +faststart ../output/now_vs_later/now_vs_later_9x16.mp4
echo "-> output/now_vs_later/now_vs_later_9x16.mp4"
