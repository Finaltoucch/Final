#!/usr/bin/env python3
"""Storied Global, 'No Walls' mini-doc: full edit.
Builds out/NoWalls_16x9.mp4 (1920x1080) and out/NoWalls_9x16.mp4 (1080x1920, captions)
from clips/, audio/vo_full_onyx.mp3, audio/score.mp3.  Run from this folder."""
import os, subprocess, textwrap
os.chdir(os.path.dirname(os.path.abspath(__file__)))
import numpy as _np
_g={}; exec(open('layout_old.py').read().replace("__name__=='__main__'","0"), _g)
exec(open('layout.py').read().replace("__name__=='__main__'","0"))
# map times from the old (sped-up) layout to the natural-pace layout, anchored on phrase starts/ends
_ot={q[4]:(q[3],q[3]+(q[2]-q[1])/_g['TEMPO']) for q in _g['place']}
_nt={q[4]:(q[3],q[3]+(q[2]-q[1])) for q in place}
_nt['With your body. Your community.']=(_nt['With your body.'][0],_nt['Your community.'][1])
_nt['where elders, music and recipes gather the village.']=(_nt['where elders,'][0],_nt['music and recipes gather the village.'][1])
_old=[0.0]; _new=[0.0]
for k,(o0,o1) in _ot.items():
    n0,n1=_nt[k]; _old+=[o0,o1]; _new+=[n0,n1]
_old+=list(_g['kw']); _new+=list(kw)
_o=_np.array(_old); _n=_np.array(_new); _i=_np.argsort(_o); _o,_n=_o[_i],_n[_i]
def M(t):
    if t>=_o[-1]: return float(_n[-1]+(t-_o[-1]))
    return round(float(_np.interp(t,_o,_n)),3)

FPS = 24
FONT_B = '/usr/share/fonts/opentype/inter/Inter-Bold.otf'
FONT_S = '/usr/share/fonts/opentype/inter/Inter-SemiBold.otf'
FONT_M = '/usr/share/fonts/opentype/inter/Inter-Medium.otf'
FONT_I = '/usr/share/fonts/truetype/liberation/LiberationSerif-Italic.ttf'
CREAM = '0xF4EEE3'; OCHRE = '0xD9A35A'
TMP = 'build'; os.makedirs(TMP, exist_ok=True); os.makedirs('out', exist_ok=True)
FILM_END = round(M(88.4)+1.6,2)

def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode: raise SystemExit(' '.join(cmd)[:400] + '\n' + r.stderr[-2500:])

def vdur(f):
    return int(subprocess.check_output(['ffprobe','-v','error','-select_streams','v','-count_packets',
        '-show_entries','stream=nb_read_packets','-of','csv=p=0',f]))/FPS

def dur(f):
    return float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f]))

# ---- edit decision list: (clip, cut_in, cut_out, transition_into_next, ambience_vol, 9:16 crop centre 0-1)
D, C = 0.5, 1/FPS          # dissolve / hard cut
EDL = [
 ('s01_ocean', 0.0,  4.6, D,   0.30, .55),
 ('s02_seeds', 4.6,  9.1, D,   0.22, .62),
 ('s03',       9.1, 14.4, 0.35,0.22, .62),
 ('s04',      14.4, 19.4, 0.9,   0.30, .50),
 ('s05',      19.4, 29.0, D,   0.25, .50),
 ('s07',      29.0, 33.7, 0.3, 0.18, .52),
 ('s06',      33.7, 36.0, C,   0.20, .50),
 ('s08',      36.0, 36.95,C,   0.25, .42),
 ('s09',      36.95,38.3, C,   0.15, .55),
 ('s10',      38.3, 40.2, 0.4, 0.20, .50),
 ('s11',      40.2, 47.6, 0.3, 0.18, .50),
 ('s12',      47.6, 52.35,C,   0.18, .50),
 ('s13',      52.35,54.2, C,   0.30, .45),
 ('s14',      54.2, 57.1, C,   0.30, .50),
 ('s15',      57.1, 58.2, C,   0.15, .40),
 ('s16',      58.2, 59.35,C,   0.00, .45),
 ('s17',      59.35,60.2, C,   0.20, .50),
 ('s18',      60.2, 63.2, C,   0.25, .55),
 ('s19',      63.2, 65.0, 0.6, 0.00, .55),
 ('s20',      65.0, 73.9, 0.6, 0.35, .42),
 ('s21',      73.9, 78.6, D,   0.22, .50),
 ('s22',      78.6, 88.4, 1.0, 0.30, .42),
 ('logo',     88.4, FILM_END, 0, 0.0, .50),
]

EDL=[(n,M(a) if n!='logo' else M(a),(M(b) if n!='logo' else FILM_END),d,v,c) for n,a,b,d,v,c in EDL]

def segment(i):
    """Render one shot to exact timeline length (incl. half-transitions) for both formats."""
    name, a, b, dout, vol, cx = EDL[i]
    din = EDL[i-1][3] if i else 0
    L = (b - a) + din/2 + dout/2
    out169, out916 = f'{TMP}/{i:02d}_169.mp4', f'{TMP}/{i:02d}_916.mp4'
    if name == 'logo':
        for o, s in ((out169, '1280x720'), (out916, '406x720')):
            run(['ffmpeg','-y','-v','error','-f','lavfi','-i',f'color=c=0x2B2118:s={s}:r={FPS}:d={L}',
                 '-f','lavfi','-i','anullsrc=r=48000:cl=stereo','-t',str(L),'-c:v','libx264','-crf','14',
                 '-pix_fmt','yuv420p','-c:a','aac','-shortest',o])
        return
    src = f'clips/{name}.mp4'; cd = dur(src)
    speed = 1.0 if cd >= L else cd / L                       # slow a shot down only when needed
    hold = 0
    if name == 's20':                                       # Kwaku: slow push, then hold & drift
        speed = 0.78; hold = max(0, L - cd/speed)
    rev = 'reverse,' if name == 's04' else ''      # s04 plays as a pull-back so it lands on s05's wide frame
    v = f"{rev}setpts=PTS/{speed},fps={FPS},scale=1280:720:flags=lanczos,format=yuv420p"
    if hold: v += f",tpad=stop_mode=clone:stop_duration={hold+0.1}"
    if name == 's20':
        v += ",scale=w='1280*(1+0.05*t/9)':h='720*(1+0.05*t/9)':eval=frame:flags=bicubic,crop=1280:720"
    v += f",trim=0:{L},setpts=PTS-STARTPTS"
    crop_x = int(max(0, min(1280-406, 1280*cx-203)))
    au = f"[0:a]{'areverse,' if rev else ''}volume={vol},apad,atrim=0:{L},asetpts=PTS-STARTPTS,afade=t=in:d=0.15,afade=t=out:st={max(0,L-0.2)}:d=0.2[a]"
    for o, vf in ((out169, v), (out916, v + f",crop=406:720:{crop_x}:0")):
        run(['ffmpeg','-y','-v','error','-i',src,'-filter_complex',f"[0:v]{vf}[v];{au}",
             '-map','[v]','-map','[a]','-c:v','libx264','-crf','14','-preset','fast','-c:a','aac','-b:a','192k',o])

def chain(fmt):
    """xfade every segment into one picture + ambience track."""
    n = len(EDL); ins = []
    for i in range(n): ins += ['-i', f'{TMP}/{i:02d}_{fmt}.mp4']
    fc = []; vprev, aprev = '[0:v]', '[0:a]'; offset = 0.0
    for i in range(1, n):
        d = EDL[i-1][3]; Lprev = vdur(f'{TMP}/{i-1:02d}_{fmt}.mp4') if i == 1 else None
        if i == 1: offset = Lprev - d
        else: offset += vdur(f'{TMP}/{i-1:02d}_{fmt}.mp4') - d
        vo_, ao_ = f'[v{i}]', f'[a{i}]'
        fc.append(f"{vprev}[{i}:v]xfade=transition=fade:duration={d:.4f}:offset={offset:.4f}{vo_}")
        fc.append(f"{aprev}[{i}:a]acrossfade=d={max(d,0.02):.4f}:c1=tri:c2=tri{ao_}")
        vprev, aprev = vo_, ao_
    out = f'{TMP}/chain_{fmt}.mp4'
    run(['ffmpeg','-y','-v','error',*ins,'-filter_complex',';'.join(fc),'-map',vprev,'-map',aprev,
         '-t',str(FILM_END),'-c:v','libx264','-crf','14','-preset','fast','-c:a','aac','-b:a','192k',out])
    return out

def vo_track():
    """Place each narration phrase on the timeline (tempo 1.04)."""
    fc = []; labels = []
    for k, (s, a, b, t, txt) in enumerate(place):
        fc.append(f"[0:a]atrim={a}:{b},asetpts=PTS-STARTPTS,atempo={TEMPO},afade=t=in:d=0.02,"
                  f"afade=t=out:st={max(0,(b-a)/TEMPO-0.04)}:d=0.04,adelay={int(t*1000)}:all=1[p{k}]")
        labels.append(f'[p{k}]')
    fc.append(''.join(labels) + f"amix=inputs={len(labels)}:normalize=0,apad,atrim=0:{FILM_END}[vo]")
    out = f'{TMP}/vo.wav'
    run(['ffmpeg','-y','-v','error','-i','audio/vo_full_onyx.mp3','-filter_complex',';'.join(fc),
         '-map','[vo]','-ar','48000','-ac','2',out])
    return out

# ---- typography ---------------------------------------------------------------
def esc(s): return s.replace('\\','\\\\').replace(':','\\:').replace("'", "’").replace('%','\\%')
_tf = [0]
def txt(text, t0, t1, font, size, color, x, y, fade=0.35, spacing=0, box=False):
    _tf[0] += 1; p = f'{TMP}/t{_tf[0]:03d}.txt'
    open(p, 'w').write(text)
    a = (f"if(lt(t,{t0}+{fade}),(t-{t0})/{fade},if(gt(t,{t1}-{fade}),({t1}-t)/{fade},1))")
    return (f"drawtext=fontfile={font}:textfile={p}:fontsize={size}:fontcolor={color}:x={x}:y={y}"
            f":line_spacing={spacing}:shadowcolor=black@0.55:shadowx=0:shadowy=2"
            f":enable='between(t,{t0},{t1})':alpha='{a}'")

BOLD1 = (30.3, 33.6, "OPTIMAL WELLBEING IS CREATED\nTHROUGH RELATIONSHIP")
BOLD2 = [(40.4, 43.3, "ILLNESS ISN’T MERELY\nA BIOLOGICAL GLITCH."),
         (43.55, 47.4, "IT’S A DISRUPTION IN THE WIDER\nRELATIONSHIPS THAT SUSTAIN LIFE.")]
LABELS = [(50.45,52.3,"KANNA  ·  BITTER MELON"),(52.45,54.15,"KORA  ·  MBIRA"),(54.3,57.05,"SWAG SURF"),
          (57.2,58.15,"MARULA OIL"),(58.25,59.3,"RED OCHRE"),(59.4,60.15,"RITUAL"),
          (60.3,63.15,"THE COOKOUT"),(63.25,64.95,"AGBADZA  ·  EWE, GHANA")]
QUOTE = (67.3, 73.4, "“There are no walls…\nwe are each his brother’s keeper.”")
LOWER = (66.0, 72.8, "KWAKU PASSAH", "Ewe elder, Ghana")
BOLD1=(M(BOLD1[0]),M(BOLD1[1]),BOLD1[2]); BOLD2=[(M(a),M(b),t) for a,b,t in BOLD2]
LABELS=[(M(a),M(b),t) for a,b,t in LABELS]; QUOTE=(M(QUOTE[0]),M(QUOTE[1]),QUOTE[2]); LOWER=(M(LOWER[0]),M(LOWER[1]),LOWER[2],LOWER[3])
BOLD_WIN = [(BOLD1[0]-0.2, BOLD1[1]+0.2), (BOLD2[0][0]-0.2, BOLD2[-1][1]+0.1)]

def overlays(fmt):
    W, H = (1920, 1080) if fmt == '169' else (1080, 1920)
    f = []
    big = 54 if fmt == '169' else 50
    yb = f"h*0.70" if fmt == '169' else "h*0.60"
    f.append(txt(BOLD1[2], *BOLD1[:2], FONT_B, big, CREAM, "(w-text_w)/2", yb, 0.4, 14))
    for t0, t1, s in BOLD2: f.append(txt(s, t0, t1, FONT_B, big, CREAM, "(w-text_w)/2", yb, 0.35, 14))
    ly = "h*0.86" if fmt == '169' else "h*0.16"
    lx = "w*0.06" if fmt == '169' else "(w-text_w)/2"
    for t0, t1, s in LABELS: f.append(txt(s, t0, t1, FONT_S, 26 if fmt=='169' else 30, OCHRE, lx, ly, 0.15))
    qs = 50 if fmt == '169' else 48
    f.append(txt(QUOTE[2], *QUOTE[:2], FONT_I, qs, CREAM, "(w-text_w)/2", "h*0.36" if fmt=='169' else "h*0.40", 0.5, 12))
    lx2 = "w*0.06" if fmt == '169' else "w*0.08"
    f.append(txt(LOWER[2], LOWER[0], LOWER[1], FONT_B, 34, CREAM, lx2, "h*0.80" if fmt=='169' else "h*0.70", 0.4))
    f.append(txt(LOWER[3], LOWER[0]+0.2, LOWER[1], FONT_M, 26, OCHRE, lx2, "h*0.80+46" if fmt=='169' else "h*0.70+46", 0.4))
    f.append(txt("STORIED", FILM_END-1.1, FILM_END, FONT_B, 64 if fmt=='169' else 72, CREAM, "(w-text_w)/2", "(h-text_h)/2", 0.6))
    if fmt == '916':                                         # burned-in captions
        for s, a, b, t, t_ in place:
            e = t + (b-a)/TEMPO
            if any(t < w1 and e > w0 for w0, w1 in BOLD_WIN): continue
            line = '\n'.join(textwrap.wrap(t_, 26))
            f.append(txt(line, round(t,2), round(e+0.15,2), FONT_S, 50, CREAM, "(w-text_w)/2", "h*0.74", 0.12, 10))
    return ','.join(f)

def final(fmt, chain_file, vo):
    W, H = (1920, 1080) if fmt == '169' else (1080, 1920)
    grade = "eq=contrast=1.05:saturation=1.07:gamma=1.06,colorbalance=rm=0.025:bm=-0.025"
    vf = (f"[0:v]scale={W}:{H}:flags=lanczos,unsharp=5:5:{0.45 if fmt=='169' else 0.6},{grade},"
          f"noise=alls=5:allf=t,fade=t=in:st=0:d=1.2,{overlays(fmt)}[v]")
    # audio: ambience + score (ducked under narration) + narration
    af = (f"[2:a]atempo={90.04/FILM_END:.4f},volume=0.22,afade=t=in:d=2,afade=t=out:st={FILM_END-2.5}:d=2.5[mus];"
          f"[1:a]volume=1.35,asplit=2[vo][vok];"
          f"[mus][vok]sidechaincompress=threshold=0.02:ratio=8:attack=40:release=500[musd];"
          f"[0:a]volume=1.0[amb];"
          f"[amb][musd][vo]amix=inputs=3:normalize=0,atrim=0:{FILM_END},loudnorm=I=-14:TP=-1.5:LRA=11[a]")
    out = f'out/NoWalls_{"16x9" if fmt=="169" else "9x16"}.mp4'
    run(['ffmpeg','-y','-v','error','-i',chain_file,'-i',vo,'-i','audio/score.mp3',
         '-filter_complex',vf+';'+af,'-map','[v]','-map','[a]','-t',str(FILM_END),
         '-c:v','libx264','-crf','17','-preset','slow','-pix_fmt','yuv420p','-r',str(FPS),
         '-c:a','aac','-b:a','256k','-ar','48000','-movflags','+faststart',out])
    return out

if __name__ == '__main__':
    import sys
    only = sys.argv[1:]
    if not only or 'seg' in only:
        for i in range(len(EDL)): segment(i)
    vo = vo_track()
    for fmt in ('169', '916'):
        c = chain(fmt); print(final(fmt, c, vo), round(dur(f'out/NoWalls_{"16x9" if fmt=="169" else "9x16"}.mp4'),2))
