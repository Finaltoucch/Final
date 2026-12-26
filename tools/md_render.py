# Render one vertical (1080x1920, Facebook Reels) micro-drama episode from the movie.
# usage: python3 md_render.py full.mp4 ANALYSIS_DIR episodes.json N OUTDIR score.py
# Layout: [Previously recap (ep 2+)] + [~1 min of story with the episode title] + "TO BE CONTINUED" on the last 1.6 s.
import json,sys,os,re,subprocess as sp,numpy as np
SRC,D,EPS,N,OUT,SCORE=sys.argv[1],sys.argv[2],sys.argv[3],int(sys.argv[4]),sys.argv[5],sys.argv[6]
os.makedirs(OUT,exist_ok=True)
E=json.load(open(EPS));ep=E[N-1];LAST=N==len(E)
sh=json.load(open(f'{D}/shots.json'));cuts=sh['cuts']+[sh['duration']];faces=json.load(open(f'{D}/faces.json'))
W=json.load(open(f'{D}/words.json'))
# glue transcript fragments ("ma" + "'am", "in" + "-nailer", "a" + ".m.") into one word; drop stray dashes
_m=[]
for w in W:
  if w[0]=='-':continue
  if _m and w[0][:1] in "'-." and len(w[0])>1 and _m[-1][0][-1:].isalnum():_m[-1]=[_m[-1][0]+w[0],_m[-1][1],w[2]]+list(_m[-1][3:])
  else:_m.append(list(w))
W=_m
CW,SW=608,1920
import os
CARDS=json.load(open(f'{D}/cards_ext.json')) if os.path.exists(f'{D}/cards_ext.json') else []
def xfor(fx):return 656 if fx is None else int(max(0,min(SW-CW,fx-CW/2)))
def crop_expr(a,b):
  # piecewise crop x in segment time for source span [a,b]
  parts=[]
  for i in range(len(cuts)-1):
    s,e=cuts[i],cuts[i+1]
    if e<=a or s>=b:continue
    parts.append((max(s,a)-a,xfor(faces[i] if i<len(faces) else None)))
  if not parts:return '656'
  ex=str(parts[-1][1])
  for t,x in reversed(parts[1:]):pass
  ex=str(parts[-1][1])
  for k in range(len(parts)-2,-1,-1):ex=f"if(lt(t,{parts[k+1][0]:.3f}),{parts[k][1]},{ex})"
  return ex
segs=[]
if 'recap' in ep:segs.append(('recap',ep['recap'][0],ep['recap'][1]))
segs.append(('story',ep['start'],ep['end']))
TOT=sum(b-a for _,a,b in segs);RL=segs[0][2]-segs[0][1] if segs[0][0]=='recap' else 0.0
# subtitles (ASS), re-timed into episode time
FIX=[(r"(\w) ([-'.]\w)",r'\1\2'),(r'— - ','— '),(r'Belmede|Bellmeade|Bel Meade','Belle Meade'),(r'Isomonic|Ischemonic','Ischemic'),(r'\bPiers\b','Pierce'),(r'in-nailer|inhailer','inhaler'),(r'started at 942','started at 9:42'),(r'Cauldwell|Coldwell','Caldwell'),(r'Grace and Miller','Grace Ann Miller'),(r'\bPlaya\b','Play it')]
def fx(t):
  for p,v in FIX:t=re.sub(p,v,t)
  return t
def ts(t):
  cs=int(round(t*100));return f"{cs//360000}:{cs//6000%60:02d}:{cs//100%60:02d}.{cs%100:02d}"
CAPS=[(r'\bi\b','I'),(r"\bi'",  "I'"),(r'\bmr\.','Mr.'),(r'\bmrs\.','Mrs.'),(r'\bms\.','Ms.'),(r'\bdr\.','Dr.'),(r'\bthank thank\b','thank, thank,')]
def tidy(t):
  t=fx(t)
  for p,v in CAPS:t=re.sub(p,v,t)
  return t[:1].upper()+t[1:]
ev=[];off=0.0
for kind,a,b in segs:
  ws=[w for w in W if w[1]>=a-0.05 and w[2]<=b+0.05]
  # sentences: split at end punctuation or a pause
  sents=[];cur=[]
  for i,w in enumerate(ws):
    cur.append(w);nx=ws[i+1] if i+1<len(ws) else None
    if (re.search(r'[.?!—]["\']?$',w[0]) and not re.match(r'^(Mr|Mrs|Ms|Dr)\.$',w[0])) or not nx or nx[1]-w[2]>0.6:sents.append(cur);cur=[]
  for s in sents:
    txt=' '.join(w[0] for w in s);k=max(1,-(-len(txt)//32))
    per=len(txt)/k;chunks=[[]];acc=0
    for w in s:                        # balanced chunks, never a lone trailing word
      if chunks[-1] and acc+len(w[0])>per*len(chunks)+4 and len(chunks)<k:chunks.append([])
      chunks[-1].append(w);acc+=len(w[0])+1
    if len(chunks)>1 and len(chunks[-1])==1:chunks[-2]+=chunks.pop()
    for j,c in enumerate(chunks):
      t=' '.join(w[0] for w in c);t=tidy(t) if j==0 else fx(t)
      for p,v in CAPS:t=re.sub(p,v,t)
      ev.append((c[0][1]-a+off,min(c[-1][2]-a+off+0.25,b-a+off),t))
  off+=b-a
ev=[(s,min(e,ev[i+1][0]) if i+1<len(ev) else e,t) for i,(s,e,t) in enumerate(ev)]
ass=f"""[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 0
[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Sub,Montserrat ExtraBold,66,&H00FFFFFF,&H00FFFFFF,&H00000000,&H64000000,0,0,0,0,100,100,0,0,1,6,2,2,90,90,600,1
[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""+''.join(f"Dialogue: 0,{ts(s)},{ts(e)},Sub,,0,0,0,,{t}\n" for s,e,t in ev if e-s>0.15)
open(f'{OUT}/ep{N:02d}.ass','w').write(ass)
# text cards
def tf(name,s):p=f'{OUT}/ep{N:02d}_{name}.txt';open(p,'w').write(s);return p
CIN='/root/.fonts/Cinzel_700Bold.ttf'
def alpha(a,b,fi=0.35,fo=0.35):return f"if(lt(t,{a}),0,if(lt(t,{a+fi}),(t-{a})/{fi},if(lt(t,{b-fo}),1,if(lt(t,{b}),({b}-t)/{fo},0))))"
dt=[]
# channel watermark, like the Kharune Studios shorts: white handle centred under the subtitles
WM="drawtext=fontfile=/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf:text='@kharunestudios':fontsize=54:fontcolor=white@0.85:x=(w-tw)/2:y=1435:shadowcolor=black@0.55:shadowx=2:shadowy=2"
if RL:
  dt.append(f"drawtext=fontfile={CIN}:textfile={tf('prev','PREVIOUSLY...')}:fontsize=64:fontcolor=0xF2D88F:x=(w-tw)/2:y=330:alpha='{alpha(0.1,RL-0.05)}':shadowcolor=black@0.7:shadowx=3:shadowy=3")
t0=RL+0.2
dt.append(f"drawtext=fontfile={CIN}:textfile={tf('title','THE MAID WHO STAYED')}:fontsize=50:fontcolor=white:x=(w-tw)/2:y=300:alpha='{alpha(t0,t0+3.2)}':shadowcolor=black@0.8:shadowx=3:shadowy=3")
dt.append(f"drawtext=fontfile={CIN}:textfile={tf('epn',f'EPISODE {N}')}:fontsize=82:fontcolor=0xF2D88F:x=(w-tw)/2:y=370:alpha='{alpha(t0,t0+3.2)}':shadowcolor=black@0.8:shadowx=3:shadowy=3")
endtxt='THE END' if LAST else 'TO BE CONTINUED...'
ce=1.8;cs=TOT-ce
if not LAST:dt.append(f"drawtext=fontfile={CIN}:textfile={tf('end',endtxt)}:fontsize=72:fontcolor=0xF2D88F:x=(w-tw)/2:y=400:alpha='{alpha(cs,TOT+1,0.3,0.01)}':shadowcolor=black@0.9:shadowx=3:shadowy=3")
# filter graph
fc=[];ins=[]
for i,(kind,a,b) in enumerate(segs):
  ins+=['-ss',f'{a:.3f}','-t',f'{b-a:.3f}','-i',SRC]
  grade=',eq=saturation=0.55:brightness=-0.03,vignette=PI/4' if kind=='recap' else ''
  # the film's time cards are text on black and wider than the vertical crop: show each as large as its text allows, centred on black
  ks=[(max(ca,a)-a,min(cb,b)-a,lo,hi) for ca,cb,lo,hi in CARDS if ca<b and cb>a and hi>lo]
  base=f"crop={CW}:1080:x='{crop_expr(a,b)}':y=0,scale=1080:1920:flags=lanczos,setsar=1,fps=24{grade},format=yuv420p"
  if not ks:fc.append(f"[{i}:v]{base}[v{i}]")
  else:
    fc.append(f"[{i}:v]split={len(ks)+1}"+''.join(f'[s{i}_{k}]' for k in range(len(ks)+1)))
    fc.append(f"[s{i}_0]{base}[n{i}_0]")
    for k,(ta,tb,lo,hi) in enumerate(ks,1):
      cw=int(min(SW,max(CW,hi-lo+160)))//2*2;cx=int(max(0,min(SW-cw,(lo+hi)/2-cw/2)))
      fc.append(f"[s{i}_{k}]trim=start={ta:.3f}:end={tb:.3f},crop={cw}:1080:{cx}:0,scale=1080:-2:flags=lanczos,pad=1080:1920:(ow-iw)/2:(oh-ih)/2:black,setsar=1,fps=24{grade},format=yuv420p[k{i}_{k}]")
      fc.append(f"[n{i}_{k-1}][k{i}_{k}]overlay=eof_action=pass:repeatlast=0[{'v'+str(i) if k==len(ks) else f'n{i}_{k}'}]")
  fc.append(f"[{i}:a]aresample=48000,afade=t=in:d=0.12,afade=t=out:st={b-a-0.25:.3f}:d=0.25[a{i}]")
n=len(segs)
fc.append(''.join(f'[v{i}][a{i}]' for i in range(n))+f'concat=n={n}:v=1:a=1[vc][ac]')
dark=f"eq=brightness='if(gte(t,{cs}),-0.18*min(1,(t-{cs})/0.4),0)':eval=frame"
assp=f'{OUT}/ep{N:02d}.ass'.replace(':','\\:')
fc.append(f"[vc]{dark},"+','.join(dt)+f",subtitles='{assp}':fontsdir=/root/.fonts,"+WM+"[vo]")
# sting: one impact at the end card, from our own synth
src=open(SCORE).read();head,rest=src.split('# ---- cues ----');head=head.replace("TL=json.load(open(sys.argv[1]));CU=json.load(open(sys.argv[2]))","")
G={};exec(head,G)
SR=G['SR'];st=np.zeros((int((TOT+1)*SR),2))
x=G['impact'](1.0);x=x/np.abs(x).max()*10**(-10/20);G['place'](st,x,cs)
if RL:
  y=G['whoosh'](0.5,1.0);y=y/np.abs(y).max()*10**(-20/20);G['place'](st,y,max(0,RL-0.45))
sp.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','2','-i','-',f'{OUT}/sting{N:02d}.wav'],input=st.astype(np.float32).tobytes(),check=True)
ins+=['-i',f'{OUT}/sting{N:02d}.wav']
fc.append(f"[ac]volume='if(gte(t,{cs}),0.6,1)':eval=frame[acd];[acd][{n}:a]amix=inputs=2:duration=first:normalize=0,loudnorm=I=-14:TP=-1.0:LRA=11,aresample=48000[ao]")
cmd=['ffmpeg','-v','error','-y']+ins+['-filter_complex',';'.join(fc),'-map','[vo]','-map','[ao]','-t',f'{TOT:.3f}','-c:v','libx264','-preset','medium','-crf','20','-profile:v','high','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-movflags','+faststart',f'{OUT}/ep{N:02d}.mp4']
sp.run(cmd,check=True)
print('RENDERED',N,round(TOT,2),'recap',round(RL,2))
