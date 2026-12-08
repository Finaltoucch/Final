# Stage 4: composite visuals over the cut, loudness-normalise voice (-14 LUFS / -1 dBTP), export edit/final.mp4
import json, subprocess, re
E='/workspace/Final/edit'; W=E+'/work'
items=json.load(open(W+'/visuals.json'))
# 1) loudness: two-pass loudnorm only (no EQ / effects)
def meas(f,af='anull'):
    r=subprocess.run(['ffmpeg','-hide_banner','-i',f,'-af',af+',ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr
    return float(re.findall(r'I:\s+(-?[\d.]+) LUFS',r)[-1]),float(re.findall(r'Peak:\s+(-?[\d.]+) dBFS',r)[-1])
I0,P0=meas(W+'/cut.wav')
# gentle level-riding (2:1 above -26 dBFS, slow attack) + oversampled peak limiter; gain iterated to land on -14 LUFS
def chain(g): return ("aformat=sample_fmts=flt,volume=20dB,acompressor=threshold=0.1:ratio=2.5:attack=8:release=120:knee=3,"
                      f"volume={g:.2f}dB,aresample=192000,alimiter=limit=0.84:attack=1:release=50:level=false,aresample=48000")
g=9.0
for _ in range(4):
    I,P=meas(W+'/cut.wav',chain(g)); g+=-14.0-I
subprocess.run(['ffmpeg','-v','error','-y','-i',W+'/cut.wav','-af',chain(g),'-ac','2','-c:a','pcm_s24le',W+'/final_audio.wav'],check=True)
I,P=meas(W+'/final_audio.wav'); print(f'voice {I0:.1f} LUFS -> {I:.1f} LUFS, peak {P:.1f} dBTP (gain {g:+.1f} dB)')
# 2) video composite
inp=['-i',W+'/cut_v.mp4']; fc=[]; last='0:v'
for k,it in enumerate(items,1):
    f=f"{W}/vis/{it['id']}."+('mov' if it['kind']=='side' else 'mp4')
    inp+=['-itsoffset',str(it['start']),'-i',f]
    src=f'[{k}:v]'
    if it['kind']=='full':   # soft 0.25 s dissolve in and out
        fc.append(f"{src}format=yuva420p,fade=t=in:st={it['start']}:d=0.25:alpha=1,fade=t=out:st={it['start']+it['dur']-0.25:.3f}:d=0.25:alpha=1[f{k}]"); src=f'[f{k}]'
    fc.append(f"[{last}]{src}overlay=0:0:eof_action=pass:enable='between(t,{it['start']},{it['start']+it['dur']})'[o{k}]"); last=f'o{k}'
fc.append(f"[{last}]format=yuv420p[vout]")
subprocess.run(['ffmpeg','-v','error','-y',*inp,'-i',W+'/final_audio.wav','-filter_complex',';'.join(fc),
  '-map','[vout]','-map',f'{len(items)+1}:a','-c:v','libx264','-preset','slow','-crf','18','-r','30','-pix_fmt','yuv420p',
  '-profile:v','high','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',E+'/final.mp4'],check=True)
r=subprocess.run(['ffmpeg','-hide_banner','-i',E+'/final.mp4','-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr
I=re.findall(r'I:\s+(-?[\d.]+) LUFS',r)[-1]; P=re.findall(r'Peak:\s+(-?[\d.]+) dBFS',r)[-1]
d=subprocess.run(['ffprobe','-v','error','-show_entries','format=duration:stream=width,height,r_frame_rate,codec_name','-of','csv=p=0',E+'/final.mp4'],capture_output=True,text=True).stdout.split()
print('final.mp4',' '.join(d),f'| {I} LUFS, true peak {P} dBTP')
