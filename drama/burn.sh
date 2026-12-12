#!/usr/bin/env bash
# Usage: burn.sh NAME  -> final/watermarked/NAME.mp4 (subs/NAME.ass + moving @kharunestudios watermark)
set -euo pipefail
cd "$(dirname "$0")"
F=/usr/share/fonts/opentype/inter/Inter-Bold.otf
ffmpeg -loglevel error -y -i "final/$1.mp4" -vf "subtitles=subs/$1.ass,drawtext=fontfile=$F:text='@kharunestudios':fontsize=36:fontcolor=white@0.8:shadowcolor=black@0.55:shadowx=2:shadowy=2:x='(w-tw)/2+30*sin(2*PI*t/8)':y='h*0.75+6*sin(2*PI*t/5)'" \
  -c:v libx264 -preset veryfast -crf 20 -pix_fmt yuv420p -c:a copy -movflags +faststart "final/watermarked/$1.mp4"
echo "done final/watermarked/$1.mp4"
