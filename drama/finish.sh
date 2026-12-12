#!/usr/bin/env bash
# Usage: finish.sh NAME "HOOK LINE 1" "HOOK LINE 2" clip1 clip2 clip3 clip4
# 1) joins clips + hook text -> final/NAME.mp4
# 2) transcribes dialogue -> subs/NAME.ass
# 3) burns small subtitles + moving @kharunestudios watermark -> final/watermarked/NAME.mp4
set -euo pipefail
cd "$(dirname "$0")"
name="$1"; shift
./assemble.sh "final/$name.mp4" "$@"
HF_HUB_DISABLE_XET=1 python3 subs.py "final/$name.mp4" "subs/$name.ass" 2>/dev/null | tail -1
./burn.sh "$name"
