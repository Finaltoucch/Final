import json,subprocess,sys,re
SRC=sys.argv[1]; TX=json.load(open(sys.argv[2])); OUT='/workspace/Final/drama/benin'
EPS=[(1,0.0,109.0,"They didn't come to trade...","they came for Benin's treasures"),
     (2,109.0,206.4,"They expected a village...","they found a kingdom"),
     (3,206.4,290.6,"\"You require permission.\"","the day Benin said NO"),
     (4,290.6,421.0,"FIRE!","the attack on Benin begins"),
     (5,421.0,554.1,"\"Benin does not run.\"","the fight for the Oba"),
     (6,554.1,631.0,"They took the treasures...","but not the memory")]
FIX={"Bingen does not run.":"Benin does not run.","O-BOLB!":"Oba!"}
DROP={"Oh","You"}
words=[]
for s in TX:
  t=s['t']
  if t.strip(' .!') in DROP: continue
  for a,b,w in s['w']:
    w=w.strip()
    if w in ('Bingen',): w='Benin'
    if 'O-BOLB' in w: w='Oba!'
    words.append([a,b,w])
def ts(x):
  h=int(x//3600);m=int(x%3600//60);s=x%60;return f"{h}:{m:02d}:{s:05.2f}"
def chunks(ws):
  out=[];cur=[]
  for w in ws:
    if cur and (len(cur)>=5 or len(' '.join(x[2] for x in cur+[w]))>30 or w[0]-cur[-1][1]>0.7):
      out.append(cur);cur=[]
    cur.append(w)
    if re.search(r'[.!?]$',w[2]): out.append(cur);cur=[]
  if cur: out.append(cur)
  return out
HDR="""[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Sub,Inter,46,&H00FFFFFF,&H00FFFFFF,&H00000000,&H64000000,-1,0,0,0,100,100,0,0,1,2.5,1,8,60,60,1330,1
[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
for n,a,b,h1,h2 in EPS:
  ws=[w for w in words if w[0]>=a-0.05 and w[1]<=b+0.3]
  L=[]
  for c in chunks(ws):
    st=max(0,c[0][0]-a); en=min(b-a,c[-1][1]-a+0.25)
    L.append(f"Dialogue: 0,{ts(st)},{ts(en)},Sub,,0,0,0,,{' '.join(x[2] for x in c)}")
  open(f'{OUT}/subs/ep{n}.ass','w').write(HDR+'\n'.join(L)+'\n')
  dur=b-a
  esc=lambda s:s.replace("\\","\\\\").replace("'","\u2019").replace(":","\\:").replace(",","\\,")
  F='/usr/share/fonts/opentype/inter/Inter-Bold.otf'; FB='/usr/share/fonts/opentype/inter/Inter-Black.otf'
  import os
  if not os.path.exists(FB): FB=F
  vf=(f"[0:v]split[a][b];[a]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,boxblur=28:2,eq=brightness=-0.18[bg];"
      f"[b]scale=1080:-2[fg];[bg][fg]overlay=0:(H-h)/2-40,"
      f"drawbox=x=300:y=250:w=480:h=64:color=0xE0FB23@1:t=fill,"
      f"drawtext=fontfile={F}:text='BENIN 1897 · PART {n}/6':fontsize=34:fontcolor=black:x=(w-tw)/2:y=263,"
      f"drawtext=fontfile={FB}:text='{esc(h1)}':fontsize=60:fontcolor=white:borderw=3:bordercolor=black:x=(w-tw)/2:y=380:enable='lt(t,4)',"
      f"drawtext=fontfile={F}:text='{esc(h2)}':fontsize=46:fontcolor=0xE0FB23:borderw=3:bordercolor=black:x=(w-tw)/2:y=470:enable='lt(t,4)',"
      f"subtitles={OUT}/subs/ep{n}.ass,"
      f"drawtext=fontfile={F}:text='@kharunestudios':fontsize=40:fontcolor=white@0.8:shadowcolor=black@0.55:shadowx=2:shadowy=2:x='(w-tw)/2+30*sin(2*PI*t/8)':y='1560+6*sin(2*PI*t/5)',"
      f"fade=t=in:st=0:d=0.3,fade=t=out:st={dur-0.6:.2f}:d=0.6[v]")
  cmd=['ffmpeg','-nostdin','-loglevel','error','-y','-ss',str(a),'-t',str(dur),'-i',SRC,'-filter_complex',vf,'-map','[v]','-map','0:a',
       '-af',f'afade=t=out:st={dur-0.6:.2f}:d=0.6','-c:v','libx264','-preset','veryfast','-crf','21','-pix_fmt','yuv420p','-c:a','aac','-b:a','160k','-movflags','+faststart',f'{OUT}/eps/Benin_Part{n}.mp4']
  subprocess.run(cmd,check=True); print('done',n,round(dur,1),len(L),flush=True)
