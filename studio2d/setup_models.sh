#!/usr/bin/env bash
# studio2d — one-time setup: system libs, Python packages, speech models (official sherpa-onnx GitHub releases).
# Models go to $STUDIO2D_MODELS (default /home/user/models); they are not stored in git.
set -euo pipefail
M="${STUDIO2D_MODELS:-/home/user/models}"
R=https://github.com/k2-fsa/sherpa-onnx/releases/download
mkdir -p "$M"

if command -v apt-get >/dev/null; then
  (apt-get install -y libegl1 libgl1 ffmpeg >/dev/null 2>&1 || sudo apt-get install -y libegl1 libgl1 ffmpeg) || true
fi
pip install -q skia-python numpy scipy pillow fonttools sherpa-onnx piper-tts

get() {  # get <url> <name-to-check>
  if [ -e "$M/$2" ]; then echo "ok  $2"; return; fi
  echo "dl  $2"
  case "$1" in
    *.tar.bz2) curl -fsSL "$1" | tar -xj -C "$M" ;;
    *) curl -fsSL -o "$M/$2" "$1" ;;
  esac
}
get "$R/asr-models/silero_vad.onnx" silero_vad.onnx
get "$R/asr-models/sherpa-onnx-nemo-parakeet-tdt-0.6b-v3-int8.tar.bz2" sherpa-onnx-nemo-parakeet-tdt-0.6b-v3-int8
get "$R/asr-models/sherpa-onnx-whisper-turbo.tar.bz2" sherpa-onnx-whisper-turbo
# test narrator voice only (real productions use the user's own voice-over)
get "$R/tts-models/vits-piper-fr_FR-tom-medium.tar.bz2" vits-piper-fr_FR-tom-medium
echo "models ready in $M"
