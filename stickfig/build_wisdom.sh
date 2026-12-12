#!/usr/bin/env bash
# Build WHO CROSSES SAFELY? (MindPulse style, 9:16 1080x1920 30 fps, drawn at 2x then downscaled, music + sound effects).
set -e
cd "$(dirname "$0")"
mkdir -p work ../output/wisdom
SCALE=2 SUPERSAMPLE=1 GRAIN=0.05 CRF=15 PRESET=slow PROJECT=wisdom python3 render.py work/wisdom_silent.mp4
python3 audio_wisdom.py ../assets/music/s0n6f0rmyd34th_ultra_slowed.mp3 work/wisdom_raw.wav
ffmpeg -y -loglevel error -i work/wisdom_raw.wav \
  -af "acompressor=threshold=-24dB:ratio=3:attack=5:release=150:makeup=4,alimiter=limit=0.85:level=false:asc=1,loudnorm=I=-10:TP=-1:LRA=9" \
  -ar 48000 work/wisdom_master.wav
ffmpeg -y -loglevel error -i work/wisdom_silent.mp4 -i work/wisdom_master.wav -c:v copy -c:a aac -b:a 192k -shortest \
  -movflags +faststart ../output/wisdom/who_crosses_safely_9x16.mp4
echo "-> output/wisdom/who_crosses_safely_9x16.mp4"
