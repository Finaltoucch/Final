# Analyze the finished movie for micro-drama cutting: shot cuts, black title cards, words, and the speaker's face per shot.
# usage: python3 md_analyze.py full.mp4 OUTDIR
# writes OUTDIR/shots.json, cards.json, words.json, faces.json
import json,sys,os,re,subprocess as sp
SRC,OUT=sys.argv[1],sys.argv[2];os.makedirs(OUT,exist_ok=True)
def ff(args):return sp.run(['ffmpeg','-hide_banner','-nostats']+args,capture_output=True,text=True).stderr
dur=float(sp.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',SRC],capture_output=True,text=True).stdout)
if not os.path.exists(f'{OUT}/shots.json'):
  log=ff(['-i',SRC,'-an','-vf','scale=320:-2,select=gt(scene\\,0.28),showinfo','-f','null','-'])
  cuts=[0.0]+[float(m) for m in re.findall(r'pts_time:([0-9.]+)',log)]
  json.dump(dict(duration=dur,cuts=cuts),open(f'{OUT}/shots.json','w'));print('shots',len(cuts),flush=True)
if not os.path.exists(f'{OUT}/cards.json'):
  log=ff(['-i',SRC,'-an','-vf','scale=320:-2,blackdetect=d=0.8:pic_th=0.97:pix_th=0.10','-f','null','-'])
  cards=[(float(a),float(b)) for a,b in re.findall(r'black_start:([0-9.]+) black_end:([0-9.]+)',log)]
  json.dump(cards,open(f'{OUT}/cards.json','w'));print('cards',len(cards),flush=True)
if not os.path.exists(f'{OUT}/words.json'):
  sp.run(['ffmpeg','-v','error','-y','-i',SRC,'-vn','-ac','1','-ar','16000',f'{OUT}/aud.wav'],check=True)
  from faster_whisper import WhisperModel
  m=WhisperModel('small.en',device='cpu',compute_type='int8',cpu_threads=4)
  segs,_=m.transcribe(f'{OUT}/aud.wav',language='en',word_timestamps=True,vad_filter=True,condition_on_previous_text=False)
  W=[]
  for s in segs:
    for w in (s.words or []):W.append([w.word.strip(),round(w.start,2),round(w.end,2)])
  json.dump(W,open(f'{OUT}/words.json','w'));print('words',len(W),flush=True)
if not os.path.exists(f'{OUT}/faces.json'):
  import cv2,numpy as np
  cuts=json.load(open(f'{OUT}/shots.json'))['cuts']+[dur]
  casc=cv2.CascadeClassifier(cv2.data.haarcascades+'haarcascade_frontalface_default.xml')
  prof=cv2.CascadeClassifier(cv2.data.haarcascades+'haarcascade_profileface.xml')
  cap=cv2.VideoCapture(SRC);F=[]
  for a,b in zip(cuts,cuts[1:]):
    xs=[]
    for f in (0.3,0.5,0.7):
      cap.set(cv2.CAP_PROP_POS_MSEC,(a+(b-a)*f)*1000);ok,img=cap.read()
      if not ok:continue
      g=cv2.cvtColor(cv2.resize(img,(960,540)),cv2.COLOR_BGR2GRAY)
      fs=list(casc.detectMultiScale(g,1.1,6,minSize=(40,40)))
      if not fs:fs=list(prof.detectMultiScale(g,1.1,6,minSize=(40,40)))+[(960-x-w,y,w,h) for (x,y,w,h) in prof.detectMultiScale(cv2.flip(g,1),1.1,6,minSize=(40,40))]
      if fs:
        x,y,w,h=max(fs,key=lambda r:r[2]*r[3]);xs.append((x+w/2)*2)
    F.append(round(float(np.median(xs)),1) if xs else None)
  json.dump(F,open(f'{OUT}/faces.json','w'));print('faces',sum(x is not None for x in F),'of',len(F),flush=True)
print('ANALYZED')
