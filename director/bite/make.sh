#!/usr/bin/env bash
# make.sh <projet> [en|fr] → output/<nom>/<nom>_<langue>.mp4   (PY=python avec numpy+scipy)
set -euo pipefail; D=$(cd "$(dirname "$0")" && pwd); P=${1%/}; L=${2:-en}; N=$(basename "$P"); WK="$P/work/$L"; O="$D/../../output/$N"; mkdir -p "$O" "$WK"
node "$D/render.js" "$P" "$WK" --lang "$L" --jobs "${JOBS:-4}" --engine "${ENGINE:-bite}"; PYTHONPATH="$D" ${PY:-python3} "$D/../${ENGINE:-bite}/sfx.py" "$WK/events.json" "$WK/sfx.wav"
ffmpeg -v error -y -f concat -safe 0 -i "$WK/segs.txt" -i "$WK/sfx.wav" -c:v copy -af loudnorm=I=-15:TP=-1.5 -ar 44100 -c:a aac -b:a 192k -shortest -movflags +faststart "$O/${N}_$L.mp4"; echo "$O/${N}_$L.mp4"
