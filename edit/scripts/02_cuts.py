# Stage 2: retake/false-start removal + silence shortening -> frame-accurate cut video + audio
import json, wave, subprocess, numpy as np
E='/workspace/Final/edit'; W=E+'/work'; FPS=30; SR=48000
words=json.load(open(W+'/words.json'))
subprocess.run(['ffmpeg','-v','error','-y','-i',W+'/src.mov','-vn','-ac','1','-ar',str(SR),'-c:a','pcm_s16le',W+'/a48.wav'],check=True)
# stereo original kept for output
subprocess.run(['ffmpeg','-v','error','-y','-i',W+'/src.mov','-vn','-ar',str(SR),'-c:a','pcm_s16le',W+'/a48st.wav'],check=True)
wf=wave.open(W+'/a48.wav'); a=np.frombuffer(wf.readframes(wf.getnframes()),np.int16).astype(np.float32)/32768
H=480  # 10 ms
rms=np.sqrt(np.convolve(a**2,np.ones(H)/H,'same'))[::H]; db=20*np.log10(rms+1e-7)
db=np.array([np.median(db[max(0,i-2):i+3]) for i in range(len(db))])
def snap(lo,hi):  # time of quietest 30ms point in [lo,hi]
    i0,i1=int(lo*100),int(hi*100)+1; seg=np.convolve(db[i0:i1],np.ones(3)/3,'same')
    return (i0+int(np.argmin(seg)))/100
# --- content cuts: (first_removed_word_idx, last_removed_word_idx, reason)
# exact cut points chosen from the audio energy (word-onset closures), source seconds
CUTS=[(71.06,74.05,'retake: "over $10,000. Okay, just let\'s say" -> keeps last take "$10,000 on the platform"'),
      (100.96,101.56,'repeat: "I show you everything," -> keeps "as I share my screen, I show you everything I did"')]
start=words[0]['s']-0.30; end=words[-1]['e']+0.40
removed=[(ca,cb,why) for ca,cb,why in CUTS]
# --- silences >0.45 s -> ~0.2 s
TH=-50; sil=db<TH; core=np.zeros(len(db),bool)
for w in words: core[int((w['s']+0.04)*100):int((w['e']-0.04)*100)]=True
i=int(start*100); nsil=0
while i<int(end*100):
    if sil[i]:
        j=i
        while j<len(sil) and sil[j]: j+=1
        if (j-i)>=45 and j/100<end-0.3 and not any(r[0]<=j/100 and i/100<=r[1] for r in removed):
            removed.append((i/100+0.10,j/100-0.12,'pause %.2fs'%((j-i)/100))); nsil+=1
        i=j
    else: i+=1
removed.sort()
keep=[];t=start
for ca,cb,_ in removed:
    if ca>t: keep.append([t,ca])
    t=max(t,cb)
keep.append([t,end])
keep=[[round(x*FPS)/FPS,round(y*FPS)/FPS] for x,y in keep if y-x>0.05]
# --- audio (stereo original, 4 ms fades at joins, frame-exact lengths)
wf=wave.open(W+'/a48st.wav'); st=np.frombuffer(wf.readframes(wf.getnframes()),np.int16).reshape(-1,wf.getnchannels()).astype(np.float32)
F=int(0.004*SR); ramp=0.5-0.5*np.cos(np.linspace(0,np.pi,F))
parts=[]
for x,y in keep:
    c=st[round(x*SR):round(y*SR)].copy(); c[:F]*=ramp[:,None]; c[-F:]*=ramp[::-1,None]; parts.append(c)
out=np.concatenate(parts)
o=wave.open(W+'/cut.wav','wb'); o.setnchannels(st.shape[1]); o.setsampwidth(2); o.setframerate(SR); o.writeframes(np.clip(out,-32768,32767).astype(np.int16).tobytes()); o.close()
# --- video: frame-exact select
expr='+'.join(f'between(n,{round(x*FPS)},{round(y*FPS)-1})' for x,y in keep)
open(W+'/select.txt','w').write(f"select='{expr}',setpts=N/{FPS}/TB")
subprocess.run(['ffmpeg','-v','error','-y','-i',W+'/src.mov','-filter_script:v',W+'/select.txt','-an','-c:v','libx264','-preset','medium','-crf','14','-pix_fmt','yuv420p','-r',str(FPS),W+'/cut_v.mp4'],check=True)
# --- map words to output time
segs=[];o_t=0
for x,y in keep: segs.append((x,y,o_t)); o_t+=y-x
wo=[]
for w in words:
    for x,y,ot in segs:
        if x-0.06<=w['s']<y: wo.append({**w,'os':round(ot+w['s']-x,3),'oe':round(ot+min(w['e'],y)-x,3)}); break
json.dump({'keep':keep,'segs':segs,'removed':removed},open(W+'/edl.json','w'))
json.dump(wo,open(W+'/words_out.json','w'))
nc=len(CUTS)
print(f'raw {start:.2f}-{end:.2f}; kept {len(keep)} segs = {o_t:.2f}s; content cuts {nc}; pauses shortened {nsil}; words kept {len(wo)}/{len(words)}')
for ca,cb,why in removed:
    if not why.startswith('pause'): print(f'  cut {ca:.2f}-{cb:.2f} {why}')
