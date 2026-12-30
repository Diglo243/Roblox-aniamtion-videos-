#!/usr/bin/env bash
# make.sh projects/<nom> [--son] — rendu complet ; --son : refait seulement le son (images déjà rendues)
set -e; D=$(cd "$(dirname "$0")" && pwd); P=$(cd "$1" && pwd); N=$(basename "$P"); W="$P/work"; O="$D/../../output/$N"; mkdir -p "$W" "$O"
[ "$2" = --son ] || { node "$D/render.js" "$P" "$W"; ffmpeg -v error -y -f concat -i "$W/segs.txt" -c copy "$W/images.mp4"; }
L=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$W/images.mp4"); F="$O/final_tiktok_video.mp4"; [ -f "$P/input/voiceover.mp3" ] || F="$O/apercu_sans_voix.mp4"
python3 "$D/audio.py" "$P/input/voiceover.mp3" "$W/events.json" "$L" "$W/mix.wav"
ffmpeg -v error -y -i "$W/images.mp4" -i "$W/mix.wav" -c:v libx264 -preset veryfast -crf 20 -profile:v high -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:a aac -b:a 192k -movflags +faststart "$F"
ffprobe -v error -show_entries stream=codec_name,width,height,r_frame_rate,duration -of compact "$F"; ls -la "$F"
