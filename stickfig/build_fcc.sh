#!/usr/bin/env bash
# Build FEAR vs COURAGE vs CONFIDENCE (9:16, 36 s, sound effects only).
set -e
cd "$(dirname "$0")"
mkdir -p work ../output/fcc
PROJECT=fcc python3 render.py work/fcc_silent.mp4
python3 audio_fcc.py work/fcc_raw.wav
ffmpeg -y -loglevel error -i work/fcc_raw.wav \
  -af "acompressor=threshold=-30dB:ratio=6:attack=3:release=120:makeup=7.5,alimiter=limit=0.7:level=false:asc=1" -ar 48000 work/fcc_master.wav
ffmpeg -y -loglevel error -i work/fcc_silent.mp4 -i work/fcc_master.wav -c:v copy -c:a aac -b:a 192k -shortest \
  -movflags +faststart ../output/fcc/fear_courage_confidence_9x16.mp4
echo "-> output/fcc/fear_courage_confidence_9x16.mp4"
