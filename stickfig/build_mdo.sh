#!/usr/bin/env bash
# Build MOTIVATION vs DISCIPLINE vs OBSESSION (9:16, 36 s, sound effects only).
set -e
cd "$(dirname "$0")"
mkdir -p work ../output/mdo
PROJECT=mdo python3 render.py work/mdo_silent.mp4
python3 audio_rope.py work/rope_raw.wav
python3 audio_mdo.py work/rope_raw.wav work/mdo_raw.wav
ffmpeg -y -loglevel error -i work/mdo_raw.wav \
  -af "acompressor=threshold=-30dB:ratio=6:attack=3:release=120:makeup=9,alimiter=limit=0.7:level=false:asc=1" -ar 48000 work/mdo_master.wav
ffmpeg -y -loglevel error -i work/mdo_silent.mp4 -i work/mdo_master.wav -c:v copy -c:a aac -b:a 192k -shortest \
  -movflags +faststart ../output/mdo/motivation_discipline_obsession_9x16.mp4
echo "-> output/mdo/motivation_discipline_obsession_9x16.mp4"
