# Stage 5: one QA pass - transcribe final, flag repeats / clipped words at joins, contact sheet of every overlay
import json, subprocess, wave, numpy as np, re
E='/workspace/Final/edit'; W=E+'/work'
subprocess.run(['ffmpeg','-v','error','-y','-i',E+'/final.mp4','-ac','1','-ar','16000','-c:a','pcm_s16le',W+'/final16.wav'],check=True)
from faster_whisper import WhisperModel
m=WhisperModel('/tmp/claude-0/s/415571694880/scratchpad/whisper-small',device='cpu',compute_type='int8')
wf=wave.open(W+'/final16.wav'); a=np.frombuffer(wf.readframes(wf.getnframes()),np.int16).astype(np.float32)/32768
segs,_=m.transcribe(a,language='en',word_timestamps=True,beam_size=5,condition_on_previous_text=False)
lines=[];words=[]
for s in segs:
    lines.append(f"[{int(s.start//60)}:{s.start%60:05.2f}] {s.text.strip()}")
    words+= [(w.word.strip(),w.start,w.end,w.probability) for w in s.words]
open(E+'/transcript.txt','w').write('\n'.join(lines)+'\n')
toks=[re.sub(r'[^a-z0-9$]','',w[0].lower()) for w in words]
rep=set()
for n in (3,4,5):
    for i in range(len(toks)-n):
        g=toks[i:i+n]
        for j in range(i+1,min(i+15,len(toks)-n+1)):
            if toks[j:j+n]==g: rep.add(f"{' '.join(g)} @{words[i][1]:.1f}/{words[j][1]:.1f}")
print('repeats:',sorted(rep) or 'none')
ed=json.load(open(W+'/edl.json')); joins=[o for _,_,o in ed['segs'][1:]]
low=[f"{w[0]}@{w[1]:.2f}(p{w[3]:.2f})" for w in words if w[3]<0.5]
print('low-confidence words:',low)
near=[f"{j:.2f}: "+' '.join(w[0] for w in words if j-0.8<w[1]<j+0.8) for j in joins]
print('joins:',' | '.join(near))
r=subprocess.run(['ffmpeg','-hide_banner','-i',E+'/final.mp4','-af','loudnorm=print_format=json','-f','null','-'],capture_output=True,text=True).stderr
j=json.loads(r[r.rindex('{'):r.rindex('}')+1]); print('loudness',j['input_i'],'LUFS, true peak',j['input_tp'],'dBTP')
# contact sheet: two frames per overlay (just after entry, near end of hold)
items=json.load(open(W+'/visuals.json')); ts=[]
for it in items: ts+=[it['start']+min(1.0,it['dur']*0.3), it['start']+it['dur']-0.6]
sel='+'.join(f"eq(n,{round(t*30)})" for t in ts)
subprocess.run(['ffmpeg','-v','error','-y','-i',E+'/final.mp4','-vf',f"select='{sel}',scale=480:-1,drawtext=text='%{{pts\\:hms}}':x=8:y=8:fontsize=22:fontcolor=red,tile=4x{(len(ts)+3)//4}",'-fps_mode','vfr','-frames:v','1',W+'/qa/overlays_sheet.jpg'],check=True)
print('sheet frames',len(ts))
