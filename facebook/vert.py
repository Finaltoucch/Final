import cv2,numpy as np,subprocess as sp,json,sys
# usage: vert.py src.mp4 shots.json out_video.mp4   (shots: [{"a":t0,"b":t1,"mode":"track|pan|center","hint":x,"x0":..,"x1":..}])
src,shp,out=sys.argv[1:4]; S=json.load(open(shp))
cap=cv2.VideoCapture(src); FPS=cap.get(cv2.CAP_PROP_FPS)
det=cv2.FaceDetectorYN.create('/home/user/fb/yunet.onnx','',(960,540),0.6)
CW=608
p=sp.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r','24','-i','-','-c:v','libx264','-preset','medium','-crf','18','-pix_fmt','yuv420p',out],stdin=sp.PIPE)
for sh in S:
  a,b=sh['a'],sh['b']; n0=int(round(a*FPS)); n1=int(round(b*FPS))
  cap.set(cv2.CAP_PROP_POS_FRAMES,n0); fr=[]
  for i in range(n1-n0):
    ok,f=cap.read()
    if not ok: break
    fr.append(f)
  N=len(fr); xs=np.full(N,np.nan)
  if sh['mode']=='track':
    cur=sh['hint']
    for i in range(0,N,2):
      s=cv2.resize(fr[i],(960,540)); _,F=det.detect(s)
      if F is not None and len(F):
        c=[(f[0]+f[2]/2)*2 for f in F]; w=[f[2] for f in F]
        j=int(np.argmin([abs(x-cur)-0.3*ww for x,ww in zip(c,w)]))
        if abs(c[j]-cur)<450: cur=c[j]; xs[i]=cur
    idx=np.arange(N); good=~np.isnan(xs)
    xs=np.interp(idx,idx[good],xs[good]) if good.any() else np.full(N,sh['hint'])
    k=int(FPS*1.2)|1; pad=np.pad(xs,(k//2,k//2),mode='edge'); xs=np.convolve(pad,np.ones(k)/k,'valid')
    # keep crop calm: limit drift to what the face needs
  elif sh['mode']=='pan':
    t=np.linspace(0,1,N); t=t*t*(3-2*t); xs=sh['x0']+(sh['x1']-sh['x0'])*t
  else: xs=np.full(N,sh.get('hint',960))
  for f,x in zip(fr,xs):
    x0=int(np.clip(x-CW/2,0,1920-CW)); c=f[:,x0:x0+CW]
    p.stdin.write(cv2.resize(c,(1080,1920),interpolation=cv2.INTER_LANCZOS4).tobytes())
  print('shot',a,b,sh['mode'],int(np.nanmin(xs)),int(np.nanmax(xs)),flush=True)
p.stdin.close(); p.wait()
