#!/usr/bin/env bash
# First-10-seconds sample: 16:9 (1920x1080) and 9:16 (1080x1920, captions)
set -euo pipefail
cd "$(dirname "$0")"
C1=clips/s01_ocean.mp4; C2=clips/s02_seeds.mp4; VO=${VO:-audio/vo_01_naomi.mp3}
FONT=/usr/share/fonts/opentype/inter/Inter-SemiBold.otf
VOD=${VOD:-0.9}   # narration starts at 0.9s
GRADE="eq=contrast=1.05:saturation=1.08:gamma=1.12,colorbalance=rm=0.03:gm=0.0:bm=-0.03,noise=alls=6:allf=t"

# shared picture chain at source res -> two shots joined with a crossfade
PIC="[0:v]setpts=PTS-STARTPTS,fps=24,format=yuv420p[a];\
[1:v]setpts=PTS-STARTPTS,fps=24,format=yuv420p,tpad=stop_mode=clone:stop_duration=0.8[b];\
[a][b]xfade=transition=fade:duration=0.6:offset=4.4,trim=0:10,fade=t=in:st=0:d=1.2,${GRADE}[pic]"

# audio: shot ambience low, narration on top
AUD="[0:a]asetpts=PTS-STARTPTS,volume=0.35[aa];\
[1:a]asetpts=PTS-STARTPTS,volume=0.25[ab];\
[aa][ab]acrossfade=d=0.6,apad=pad_dur=2[amb];\
[2:a]adelay=${VOD}s:all=1,volume=1.0[vo];\
[amb][vo]amix=inputs=2:normalize=0:duration=longest,afade=t=in:d=1,afade=t=out:st=9.3:d=0.7,atrim=0:10,loudnorm=I=-16:TP=-1.5[aout]"

# 16:9
ffmpeg -y -v error -i $C1 -i $C2 -i $VO -filter_complex \
"${PIC};[pic]scale=1920:1080:flags=lanczos,unsharp=5:5:0.5[v];${AUD}" \
-map "[v]" -map "[aout]" -c:v libx264 -crf 17 -preset slow -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart out/sample_16x9${TAG:-}.mp4

# 9:16: centre crop + captions
mkdir -p caps
cap(){ # n text start end
  printf '%s' "$2" > caps/$1.txt
  echo "drawtext=fontfile=${FONT}:textfile=caps/$1.txt:fontcolor=0xF4EEE3:fontsize=52:x=(w-text_w)/2:y=h*0.74:shadowcolor=black@0.55:shadowx=0:shadowy=2:enable='between(t,$3,$4)':alpha='if(lt(t,$3+0.2),(t-$3)/0.2,if(gt(t,$4-0.2),($4-t)/0.2,1))'"; }
CAPS="$(cap c1 "It’s fascinating to consider…" ${C1S:-0.9} ${C1E:-2.9}),$(cap c2 "what survives…" ${C2S:-3.4} ${C2E:-4.7}),$(cap c3 "when everything is designed" ${C3S:-4.95} ${C3E:-6.1}),$(cap c4 "to destroy it." ${C4S:-6.1} ${C4E:-7.35}),$(cap c5 "Packed into ships." ${C5S:-7.8} ${C5E:-9.4})"
ffmpeg -y -v error -i $C1 -i $C2 -i $VO -filter_complex \
"${PIC};[pic]crop=ih*9/16:ih,scale=1080:1920:flags=lanczos,unsharp=5:5:0.6,${CAPS}[v];${AUD}" \
-map "[v]" -map "[aout]" -c:v libx264 -crf 17 -preset slow -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart out/sample_9x16${TAG:-}.mp4
echo done
