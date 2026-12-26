# Covers for the kit: the brightest frame while the "EPISODE N" title shows, so no cover lands on a black card.
import json,sys,subprocess as sp,numpy as np
E=json.load(open(sys.argv[1]));src=sys.argv[2];dst=sys.argv[3];only=[int(x) for x in sys.argv[4:]]
for e in E:
  n=e['n']
  if only and n not in only:continue
  rl=(e['recap'][1]-e['recap'][0]) if 'recap' in e else 0
  best=None
  for k in range(12):
    t=rl+0.5+k*0.22
    raw=sp.run(['ffmpeg','-v','error','-ss',f'{t:.2f}','-i',f'{src}/ep{n:02d}.mp4','-frames:v','1','-vf','scale=108:192','-f','rawvideo','-pix_fmt','gray','-'],capture_output=True).stdout
    a=np.frombuffer(raw,np.uint8);m=a[len(a)//3:].mean()
    if best is None or m>best[0]:best=(m,t)
  sp.run(['ffmpeg','-v','error','-y','-ss',f'{best[1]:.2f}','-i',f'{src}/ep{n:02d}.mp4','-frames:v','1','-vf','scale=540:-2','-q:v','3',f'{dst}/ep{n:02d}.jpg'],check=True)
  print(n,round(best[0]),round(best[1],2),flush=True)
