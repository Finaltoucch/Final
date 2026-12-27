#!/usr/bin/env python3
"""No Walls v2 (client corrections) — builds out/NoWalls_v2_16x9.mp4 and out/NoWalls_v2_9x16.mp4.
Run from production/v2.  Narration timing comes from audio/list.txt (narration_preview.wav)."""
import os, subprocess, textwrap, sys
from concurrent.futures import ThreadPoolExecutor

FPS = 24
END = 105.0
FONT_B = '/usr/share/fonts/opentype/inter/Inter-Bold.otf'
FONT_S = '/usr/share/fonts/opentype/inter/Inter-SemiBold.otf'
FONT_M = '/usr/share/fonts/opentype/inter/Inter-Medium.otf'
FONT_I = '/usr/share/fonts/truetype/liberation/LiberationSerif-Italic.ttf'
CREAM = '0xF4EEE3'; OCHRE = '0xD9A35A'
TMP = 'build'; os.makedirs(TMP, exist_ok=True); os.makedirs('out', exist_ok=True)

def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode: print(r.stderr[-3000:]); raise SystemExit(cmd[-1])

# (source, cut time on timeline, dissolve INTO this shot, source in-point, speed, 9:16 crop centre 0-1)
EDL = [
    ('clips/c01.mp4',   0.0, 0.0, 0.0, 0.80, .62),  # ocean / ship
    ('clips/c02.mp4',   6.6, 1.2, 0.0, 0.90, .55),  # seeds braided into hair
    ('clips/c03.mp4',  11.6, 1.2, 0.0, 0.90, .55),  # seed into earth
    ('clips/c04.mp4',  17.0, 1.4, 0.0, 1.00, .50),  # office
    ('clips/c05.mp4',  21.2, 0.8, 0.3, 0.85, .50),  # wall dissolves into horizon
    ('clips/c06.mp4',  27.0, 1.2, 0.0, 0.75, .66),  # horizon
    ('clips/c08.mp4',  31.6, 1.2, 0.5, 1.00, .50),  # woman, hand on heart — truly well
    ('clips/c07.mp4',  34.6, 1.4, 0.0, 0.90, .50),  # thread — relationship
    ('../clips/s15.mp4', 40.2, 0.6, 1.0, 1.00, .42),  # body — massage
    ('clips/c22.mp4',  41.5, 0.5, 7.0, 1.00, .50),  # community — elders + children
    ('../clips/s08.mp4', 42.7, 0.5, 1.0, 1.00, .55),  # land — libation on red earth
    ('clips/c10.mp4',  43.9, 0.5, 0.5, 1.00, .50),  # ancestors
    ('clips/c09.mp4',  45.7, 0.6, 1.0, 1.00, .50),  # spirit — women in white in the river
    ('clips/c14.mp4',  48.5, 1.2, 0.0, 0.85, .50),  # web frays
    ('clips/c15.mp4',  52.6, 1.0, 0.0, 1.00, .50),  # healer
    ('clips/c16.mp4',  57.6, 0.8, 0.3, 1.00, .50),  # tea
    ('clips/c17.mp4',  59.9, 0.6, 0.3, 1.00, .50),  # kanna + bitter melon
    ('clips/c18.mp4',  62.1, 0.5, 0.5, 1.00, .50),  # kora
    ('clips/c19.mp4',  63.4, 0.5, 0.5, 1.00, .50),  # mbira
    ('clips/c20.mp4',  64.5, 0.5, 0.5, 1.00, .50),  # marula
    ('img:../frames/n7.png', 65.9, 0.5, 0.0, 1.00, .50),  # red ochre (still, slow push)
    ('clips/c21.mp4',  67.0, 0.5, 0.5, 1.00, .50),  # ritual
    ('clips/c22.mp4',  68.3, 0.6, 0.0, 1.00, .50),  # around the fire
    ('clips/c23.mp4',  74.6, 1.0, 0.0, 0.87, .50),  # Ewe village (Kwaku audio)
    ('kw/kwaku_talk.mp4', 80.7, 0.6, 0.02, 1.00, .47),  # Kwaku, real interview
    ('rev:clips/c14.mp4', 86.9, 0.8, 0.0, 1.00, .50),  # not carried alone — threads mend (reversed)
    ('clips/c24.mp4',  90.9, 1.2, 0.0, 0.95, .50),  # sea meditation
    ('clips/c25.mp4',  97.2, 1.2, 0.0, 0.75, .50),  # open door
]

def span(i):
    s = EDL[i][1] - EDL[i][2]/2
    e = END if i == len(EDL)-1 else EDL[i+1][1] + EDL[i+1][2]/2
    return s, e

def segment(i):
    src, C, X, ss, sp, cx = EDL[i]
    s, e = span(i); D = e - s
    o169, o916 = f'{TMP}/s{i:02d}_169.mp4', f'{TMP}/s{i:02d}_916.mp4'
    if src.startswith('img:'):
        n = int(D*FPS)+2
        inp = ['-loop','1','-framerate',str(FPS),'-t',f'{D+0.2:.3f}','-i',src[4:]]
        v = (f"scale=3840:2160,zoompan=z='1+0.06*on/{n}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)'"
             f":d=1:s=1920x1080:fps={FPS}")
    else:
        rev = src.startswith('rev:'); src = src[4:] if rev else src
        inp = ['-ss', f'{ss:.3f}', '-i', src]
        v = ("reverse," if rev else "") + f"setpts=PTS/{sp},fps={FPS},scale=1920:1080:flags=lanczos"
        if sp < 0.97: v = f"setpts=PTS/{sp},minterpolate=fps={FPS}:mi_mode=mci:mc_mode=aobmc:vsbmc=1,scale=1920:1080:flags=lanczos"
    v += f",tpad=stop_mode=clone:stop_duration=4,trim=duration={D:.3f},setpts=PTS-STARTPTS,format=yuv420p"
    x = int(max(0, min(1920-608, 1920*cx-304)))
    run(['ffmpeg','-y','-v','error',*inp,'-vf',v,'-an','-c:v','libx264','-crf','14','-preset','fast','-r',str(FPS),o169])
    run(['ffmpeg','-y','-v','error','-i',o169,'-vf',f"crop=608:1080:{x}:0,scale=1080:1920:flags=lanczos",
         '-an','-c:v','libx264','-crf','14','-preset','fast','-r',str(FPS),o916])

def chain(fmt):
    ins, fc, last = [], [], '0:v'
    for i in range(len(EDL)): ins += ['-i', f'{TMP}/s{i:02d}_{fmt}.mp4']
    for i in range(1, len(EDL)):
        X = EDL[i][2]; off = EDL[i][1] - X/2
        lab = f'x{i}'
        fc.append(f"[{last}][{i}:v]xfade=transition=fade:duration={X:.3f}:offset={off:.3f}[{lab}]")
        last = lab
    out = f'{TMP}/chain_{fmt}.mp4'
    run(['ffmpeg','-y','-v','error',*ins,'-filter_complex',';'.join(fc),'-map',f'[{last}]',
         '-c:v','libx264','-crf','14','-preset','fast','-pix_fmt','yuv420p',out])
    return out

def music():
    """Breath structure: sparse -> swell -> stillness (under Kwaku) -> full (swell reprise to the end)."""
    out = f'{TMP}/score.wav'
    run(['ffmpeg','-y','-v','error','-i','audio/music.mp3','-i','audio/music.mp3','-filter_complex',
         "[0:a]atrim=0:89,asetpts=PTS-STARTPTS[a];"
         "[1:a]atrim=50:68,asetpts=PTS-STARTPTS,afade=t=in:d=2.5[b];"
         f"[a][b]acrossfade=d=2.5:c1=tri:c2=tri,atrim=0:{END},afade=t=out:st={END-3.5}:d=3.5[m]",
         '-map','[m]','-ar','48000','-ac','2',out])
    return out

# ---- typography ---------------------------------------------------------------
_tf = [0]
def txt(text, t0, t1, font, size, color, x, y, fade=0.35, spacing=0, box=False):
    _tf[0] += 1; p = f'{TMP}/t{_tf[0]:03d}.txt'
    open(p, 'w').write(text)
    a = f"if(lt(t,{t0}+{fade}),(t-{t0})/{fade},if(gt(t,{t1}-{fade}),({t1}-t)/{fade},1))"
    return (f"drawtext=fontfile={font}:textfile={p}:fontsize={size}:fontcolor={color}:x={x}:y={y}"
            f":line_spacing={spacing}:shadowcolor=black@0.55:shadowx=0:shadowy=2"
            + (":box=1:boxcolor=black@0.5:boxborderw=14" if box else "")
            + f":enable='between(t,{t0},{t1})':alpha='{a}'")

BOLD = [(37.0, 40.2, "OPTIMAL WELLBEING IS CREATED\nTHROUGH RELATIONSHIP"),
        (48.8, 51.8, "ILLNESS ISN’T MERELY\nA BIOLOGICAL GLITCH."),
        (52.0, 56.1, "IT’S A DISRUPTION IN THE WIDER\nRELATIONSHIPS THAT SUSTAIN LIFE.")]
LABELS = [(60.0, 62.0, "KANNA  ·  BITTER MELON"), (62.2, 64.4, "KORA  ·  MBIRA"),
          (64.6, 65.8, "MARULA OIL"), (66.0, 67.0, "RED OCHRE"), (67.1, 68.2, "RITUAL"),
          (75.0, 79.8, "EWE COMMUNITY  ·  GHANA")]
KWAKU = [(74.85, 80.3, "“There are no walls, so from here I can see\nthe next five, six, ten houses.”"),
         (80.85, 86.4, "“So if something happens to you,\nwe are each his brother’s keeper.”")]
LOWER = (81.3, 86.2, "KWAKU PASSAH", "Ewe elder, Ghana")
CAPS = [(1.0,3.2,"It’s fascinating to consider…"),(3.4,7.9,"what survives… when everything is designed to destroy it."),
        (8.2,9.8,"Packed into ships."),(10.0,11.9,"Written off as superstition."),(12.0,13.4,"Called primitive."),
        (13.6,16.2,"And still… it survived."),(17.2,20.6,"Today, we have every tool to be well…"),
        (20.8,23.6,"yet we’re still unravelling."),(23.8,27.1,"What might traditions across the African diaspora show us…"),
        (27.2,31.6,"about thriving against all odds, unshakable joy,"),(31.7,34.0,"and what it means to be truly well?"),
        (34.8,36.8,"At its core…"),(40.3,42.7,"With your body. Your community."),(42.8,45.8,"The land. Your ancestors."),
        (45.9,48.1,"Spirit… and meaning."),(56.6,59.9,"So the medicine lives in everyday life."),
        (60.0,62.1,"In kanna… and bitter melon."),(62.2,64.5,"In the kora, and the mbira."),
        (64.6,67.0,"In marula oil, and red ochre."),(67.1,68.3,"In ritual…"),(68.4,69.7,"and around the fire,"),
        (69.8,73.9,"where elders, music and recipes gather the village."),
        (87.2,90.1,"Wellness was never meant to be carried alone."),
        (91.2,95.4,"Maybe the real mystery isn’t how these traditions survived."),
        (95.6,100.4,"Maybe it’s how a modern world, so obsessed with living longer…"),
        (100.5,103.3,"forgot how to actually be alive.")]

def overlays(fmt):
    v = fmt == '169'; f = []
    big = 54 if v else 50; yb = "h*0.70" if v else "h*0.58"
    for t0, t1, s in BOLD: f.append(txt(s, t0, t1, FONT_B, big, CREAM, "(w-text_w)/2", yb, 0.4, 14))
    for t0, t1, s in LABELS:
        f.append(txt(s, t0, t1, FONT_S, 26 if v else 30, OCHRE, "w*0.06" if v else "(w-text_w)/2", "h*0.86" if v else "h*0.16", 0.15))
    for t0, t1, s in KWAKU:
        if not v: s = '\n'.join(textwrap.wrap(s.replace('\n', ' '), 28))
        f.append(txt(s, t0, t1, FONT_I, 46 if v else 50, CREAM, "(w-text_w)/2", "h*0.84-text_h/2" if v else "h*0.74", 0.3, 10))
    lx = "w*0.06" if v else "w*0.08"; ly = "h*0.08" if v else "h*0.12"
    f.append(txt(LOWER[2], LOWER[0], LOWER[1], FONT_B, 34, CREAM, lx, ly, 0.4, box=True))
    f.append(txt(LOWER[3], LOWER[0]+0.2, LOWER[1], FONT_M, 26, OCHRE, lx, f"{ly}+56", 0.4, box=True))
    f.append(txt("STORIED", END-1.6, END-0.1, FONT_B, 64 if v else 72, CREAM, "(w-text_w)/2", "(h-text_h)/2", 0.6))
    if not v:
        for t0, t1, s in CAPS:
            f.append(txt('\n'.join(textwrap.wrap(s, 26)), t0, t1+0.15, FONT_S, 50, CREAM, "(w-text_w)/2", "h*0.74", 0.12, 10))
    return ','.join(f)

def final(fmt, ch, score):
    W, H = (1920, 1080) if fmt == '169' else (1080, 1920)
    grade = "eq=contrast=1.04:saturation=1.03:gamma=1.04,colorbalance=rm=0.02:bm=-0.02"
    vf = (f"[0:v]{grade},unsharp=5:5:0.35,noise=alls=5:allf=t,fade=t=in:st=0:d=1.5,"
          f"fade=t=out:st={END-2.2}:d=2.2:color=black,{overlays(fmt)}[v]")
    af = (f"[2:a]volume=0.30[mus];[1:a]apad,atrim=0:{END},volume=1.3,asplit=2[vo][vok];"
          f"[mus][vok]sidechaincompress=threshold=0.02:ratio=8:attack=40:release=600[musd];"
          f"[musd][vo]amix=inputs=2:normalize=0,atrim=0:{END},loudnorm=I=-14:TP=-1.5:LRA=11[a]")
    out = f'out/NoWalls_v2_{"16x9" if fmt=="169" else "9x16"}.mp4'
    run(['ffmpeg','-y','-v','error','-i',ch,'-i','audio/narration_preview.wav','-i',score,
         '-filter_complex',vf+';'+af,'-map','[v]','-map','[a]','-t',str(END),
         '-c:v','libx264','-crf','17','-preset','slow','-pix_fmt','yuv420p','-r',str(FPS),
         '-c:a','aac','-b:a','256k','-ar','48000','-movflags','+faststart',out])
    return out

if __name__ == '__main__':
    only = sys.argv[1:]
    if not only or 'seg' in only:
        with ThreadPoolExecutor(4) as ex: list(ex.map(segment, range(len(EDL))))
    sc = music()
    for fmt in ('169', '916'):
        print(final(fmt, chain(fmt), sc))
