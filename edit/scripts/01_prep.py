# Stage 1: 1080p CFR working copy + word-level transcript
import subprocess, json, os, sys
E='/workspace/Final/edit'; W=E+'/work'
SRC='/tmp/claude-0/s/415571694880/scratchpad/raw/IMG_3636.MOV'
os.makedirs(W,exist_ok=True)
if not os.path.exists(W+'/src.mp4'):
    subprocess.run(['ffmpeg','-v','error','-y','-i',SRC,'-map','0:v:0','-map','0:a:0',
      '-vf','scale=1920:1080:flags=lanczos,fps=30,format=yuv420p','-c:v','libx264','-preset','medium','-crf','14',
      '-g','30','-c:a','pcm_s16le','-ar','48000',W+'/src.mov'],check=True)
    os.rename(W+'/src.mov',W+'/src.mp4') if False else None
subprocess.run(['ffmpeg','-v','error','-y','-i',W+'/src.mov','-vn','-ac','1','-ar','16000',W+'/a16.wav'],check=True)
from faster_whisper import WhisperModel
m=WhisperModel('/tmp/claude-0/s/415571694880/scratchpad/whisper-small',device='cpu',compute_type='int8')
import numpy as np, wave
wf=wave.open(W+'/a16.wav');aud=np.frombuffer(wf.readframes(wf.getnframes()),np.int16).astype(np.float32)/32768
segs,_=m.transcribe(aud,language='en',word_timestamps=True,beam_size=5,vad_filter=False,condition_on_previous_text=False)
words=[];lines=[]
for s in segs:
    for w in s.words: words.append({'w':w.word.strip(),'s':round(w.start,3),'e':round(w.end,3),'p':round(w.probability,2)})
    lines.append(f"[{s.start:6.2f}-{s.end:6.2f}] {s.text.strip()}")
json.dump(words,open(W+'/words.json','w'))
open(W+'/sentences.txt','w').write('\n'.join(lines))
print(len(words),'words,',len(lines),'segments')
