#!/usr/bin/env bash
# Usage: assemble.sh OUTPUT.mp4 "HOOK TEXT LINE 1" "HOOK TEXT LINE 2" clip1.mp4 clip2.mp4 clip3.mp4 clip4.mp4
# Joins the clips into one 9:16 video and burns the hook text into the first 3 seconds.
set -euo pipefail
out="$1"; l1="$2"; l2="$3"; shift 3
font=/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf
inputs=(); filt=""; n=0
for c in "$@"; do
  inputs+=(-i "$c")
  filt+="[$n:v]scale=720:1280:force_original_aspect_ratio=decrease,pad=720:1280:(ow-iw)/2:(oh-ih)/2,setsar=1,fps=30[v$n];"
  filt+="[$n:a]aresample=44100,aformat=channel_layouts=stereo[a$n];"
  n=$((n+1))
done
for i in $(seq 0 $((n-1))); do filt+="[v$i][a$i]"; done
filt+="concat=n=$n:v=1:a=1[cv][ca];"
tmp=$(mktemp -d); printf "%s" "$l1" > "$tmp/l1.txt"; printf "%s" "$l2" > "$tmp/l2.txt"
box="fontfile=$font:fontsize=38:fontcolor=white:borderw=5:bordercolor=black:x=(w-text_w)/2:enable='lt(t,3.5)'"
filt+="[cv]drawtext=textfile=$tmp/l1.txt:y=h*0.16:$box,drawtext=textfile=$tmp/l2.txt:y=h*0.16+52:$box[outv]"
ffmpeg -loglevel error -y "${inputs[@]}" -filter_complex "$filt" -map "[outv]" -map "[ca]" \
  -c:v libx264 -preset medium -crf 20 -pix_fmt yuv420p -c:a aac -b:a 160k -movflags +faststart "$out"
echo "wrote $out ($(ffprobe -v error -show_entries format=duration -of csv=p=0 "$out")s)"
