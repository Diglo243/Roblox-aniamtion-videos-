#!/usr/bin/env bash
# make.sh projects/<nom> — rendu complet : images + audio + export TikTok
set -e; D=$(cd "$(dirname "$0")" && pwd); P=$(cd "$1" && pwd); N=$(basename "$P"); W="$P/work"; O="$D/../../output/$N"; mkdir -p "$W" "$O"
node "$D/render.js" "$P" "$W"
python3 "$D/audio.py" "$P/input/voiceover.mp3" "$W/events.json" "$W/mix.wav" "$(cat "$P/mood" 2>/dev/null || true)"
ffmpeg -v error -y -f concat -i "$W/segs.txt" -i "$W/mix.wav" -c:v libx264 -preset veryfast -crf 17 -profile:v high -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:a aac -b:a 192k -ar 44100 -movflags +faststart -shortest "$O/final_tiktok_video.mp4"
ffprobe -v error -show_entries stream=codec_name,width,height,r_frame_rate,duration -of compact "$O/final_tiktok_video.mp4"
