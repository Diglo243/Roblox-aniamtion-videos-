#!/usr/bin/env bash
# Build WHO MAKES THE JUMP? (MindPulse style, 9:16 native 4K 2160x3840 @ 60 fps, music + sound effects).
set -e
cd "$(dirname "$0")"
mkdir -p work ../output/jump
SCALE=2 OUT_FPS=60 CRF=16 PRESET=slow PROJECT=jump python3 render.py work/jump_silent.mp4
python3 audio_jump.py ../assets/music/electrosouls_slowed.mp3 work/jump_raw.wav
ffmpeg -y -loglevel error -i work/jump_raw.wav \
  -af "acompressor=threshold=-24dB:ratio=3:attack=5:release=150:makeup=4,alimiter=limit=0.85:level=false:asc=1,loudnorm=I=-10:TP=-1:LRA=9" \
  -ar 48000 work/jump_master.wav
ffmpeg -y -loglevel error -i work/jump_silent.mp4 -i work/jump_master.wav -c:v copy -c:a aac -b:a 320k -shortest \
  -movflags +faststart ../output/jump/who_makes_the_jump_4k_9x16.mp4
echo "-> output/jump/who_makes_the_jump_4k_9x16.mp4"
