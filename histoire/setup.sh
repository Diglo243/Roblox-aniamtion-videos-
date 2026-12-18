#!/usr/bin/env bash
# One-time setup of the 2D history pipeline (histoire/).
set -e
cd "$(dirname "$0")/.."
command -v ffmpeg >/dev/null || { echo "ffmpeg is required"; exit 1; }
npm install --no-audit --no-fund
node -e "require('playwright')" 2>/dev/null || { npm install --no-save playwright && npx playwright install chromium; }
pip3 install --quiet numpy scipy faster-whisper piper-tts
mkdir -p histoire/voices
for e in onnx onnx.json; do
  f=histoire/voices/fr_FR-tom-medium.$e
  [ -f "$f" ] || curl -sSfL -o "$f" "https://huggingface.co/rhasspy/piper-voices/resolve/main/fr/fr_FR/tom/medium/fr_FR-tom-medium.$e"
done
echo "OK. Run: python3 histoire/make.py histoire/projets/<name>"
