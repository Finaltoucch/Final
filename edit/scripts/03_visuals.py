# Stage 3: build every on-screen element as its own HyperFrames composition and render it at 1080p30
import os, shutil, subprocess, json, sys
E='/workspace/Final/edit'; V=E+'/visuals'; OUT=E+'/work/vis'; os.makedirs(OUT,exist_ok=True)
CLI=V+'/node_modules/.bin/hyperframes'; GSAP=V+'/node_modules/gsap/dist/gsap.min.js'
FONT='/usr/share/fonts/opentype/inter/'
INK='#141414'; SUB='#55565a'; ACC='#3FA34D'; DARK='#0E0F11'; PAPER='#F3F2EE'
# out_start = time in final video, dur, kind (side = transparent over footage, full = cutaway)
ITEMS=[
 dict(id='v1_timeline',start=9.20,dur=5.90,kind='side'),
 dict(id='p1_hard',start=20.20,dur=3.20,kind='side'),
 dict(id='p2_1000',start=39.00,dur=3.00,kind='side'),
 dict(id='p3_strategy',start=45.20,dur=3.00,kind='side'),
 dict(id='v2_before_after',start=52.85,dur=5.60,kind='full'),
 dict(id='v3_steps',start=65.90,dur=5.60,kind='side'),
 dict(id='p4_payoff',start=85.20,dur=3.70,kind='side'),
]
X=1320  # left edge of the free wall area right of the face
def ent(sel,t,dy=18,d=0.5): return f'tl.fromTo("{sel}",{{opacity:0,y:{dy}}},{{opacity:1,y:0,duration:{d},ease:"power2.out"}},{t});'
def ex(sel,t,d=0.35): return f'tl.to("{sel}",{{opacity:0,duration:{d},ease:"power2.in"}},{t});'
def bar(sel,t,d=0.5): return f'tl.fromTo("{sel}",{{scaleX:0}},{{scaleX:1,duration:{d},ease:"power2.inOut"}},{t});'
B={}
# --- side timeline: Upwork (3 yrs) -> Contra 2025
B['v1_timeline']=(f'''
<div class="abs" id="ln" style="left:{X+11}px;top:372px;width:3px;height:202px;background:{INK};transform-origin:top"></div>
<div class="abs dot" id="d1" style="left:{X}px;top:350px;border:5px solid {INK};background:transparent"></div>
<div class="abs" id="t1" style="left:{X+52}px;top:326px"><div class="h">Upwork</div><div class="s">3 years · top freelancer</div></div>
<div class="abs dot" id="d2" style="left:{X}px;top:564px;background:{ACC}"></div>
<div class="abs" id="t2" style="left:{X+52}px;top:540px"><div class="h">Contra</div><div class="s" id="y25">2025</div></div>
''','\n'.join([ent('#d1',0.05,8),ent('#t1',0.15),
  'tl.fromTo("#ln",{scaleY:0},{scaleY:1,duration:1.4,ease:"power1.inOut"},0.75);',
  ent('#d2',2.05,8),ent('#t2 .h',2.15),ent('#y25',3.45,10),ex('.abs',5.5,0.4)]))
def pop(lines):  # 2-5 word bold pop-up: list of (text,cls)
    h=''.join(f'<div class="{c}" id="l{i}">{t}</div>' for i,(t,c) in enumerate(lines))
    return f'<div class="abs" style="left:{X}px;top:330px">{h}<div class="acc" id="ab"></div></div>'
B['p1_hard']=(pop([('Hard to','big'),('get jobs','big')]),
  '\n'.join([ent('#l0',0.0),ent('#l1',0.12),bar('#ab',0.35),ex('.abs',2.85)]))
B['p2_1000']=(pop([('Just','mid'),('$1,000','big')]),
  '\n'.join([ent('#l0',0.0),ent('#l1',0.4),bar('#ab',0.7),ex('.abs',2.65)]))
B['p3_strategy']=(pop([('One','big'),('strategy.','big')]),
  '\n'.join([ent('#l0',0.0),ent('#l1',0.2),bar('#ab',0.5),ex('.abs',2.65)]))
B['p4_payoff']=(pop([('$1,000 →','big'),('$10,000','big')]),
  '\n'.join([ent('#l0',0.55),ent('#l1',2.2),bar('#ab',2.45),ex('.abs',3.35)]))
# --- side steps list
rows=[('01','Get clients',0.15),('02','Close deals',1.55),('03','Win clients',4.05)]
h=''.join(f'<div class="abs row" id="r{i}" style="left:{X}px;top:{318+i*104}px"><span class="n">{n}</span><span class="rt">{t}</span></div>' for i,(n,t,_) in enumerate(rows))
B['v3_steps']=(h,'\n'.join([ent(f'#r{i}',t) for i,(_,_,t) in enumerate(rows)]+[ex('.abs',5.25)]))
# --- full-screen before / after
B['v2_before_after']=(f'''
<div class="abs cap" id="cap" style="left:0;width:1920px;top:120px;text-align:center">Contra earnings · 2025</div>
<div class="abs base" id="base" style="left:500px;top:870px;width:920px;height:3px;background:#3a3b3f;transform-origin:left"></div>
<div class="abs col" style="left:540px"><div class="amt" id="a1">$1,000</div><div class="bar" id="b1" style="background:#8a8b8f"></div></div>
<div class="abs col" style="left:1000px"><div class="amt" id="a2">$<span id="cnt">1</span>,000</div><div class="bar" id="b2" style="background:{ACC}"></div></div>
<div class="abs mon" id="m1" style="left:540px;top:900px">January</div>
<div class="abs mon" id="m2" style="left:1000px;top:900px">December</div>
''','\n'.join([ent('#cap',0.15,10),bar('#base',0.25,0.6),
  'tl.fromTo("#b1",{height:0},{height:56,duration:0.6,ease:"power2.out"},0.85);',ent('#a1',0.95,12),ent('#m1',0.95,12),
  ent('#m2',3.75,12),ent('#a2',3.75,12),
  'tl.fromTo("#b2",{height:56},{height:560,duration:0.9,ease:"power2.inOut"},3.8);',
  'tl.fromTo("#b2",{opacity:0},{opacity:1,duration:0.25},3.75);',
  'tl.fromTo("#cnt",{innerText:1},{innerText:10,duration:0.9,ease:"power2.inOut",snap:{innerText:1}},3.8);']))
CSS=f'''@font-face{{font-family:ID;src:url(f/InterDisplay-Medium.otf);font-weight:500}}
@font-face{{font-family:ID;src:url(f/InterDisplay-Bold.otf);font-weight:700}}
@font-face{{font-family:ID;src:url(f/InterDisplay-ExtraBold.otf);font-weight:800}}
*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:1920px;height:1080px;overflow:hidden;background:BG}}
#root{{position:relative;width:1920px;height:1080px;font-family:ID,sans-serif;color:INKC}}
.abs{{position:absolute}} .dot{{width:26px;height:26px;border-radius:50%}}
.h{{font-weight:800;font-size:60px;letter-spacing:-0.02em;line-height:1.05;color:{INK}}}
.s{{font-weight:700;font-size:40px;color:#2b2c2f;margin-top:6px;letter-spacing:-0.01em}}
.big{{font-weight:800;font-size:96px;letter-spacing:-0.035em;line-height:1.0;color:{INK}}}
.mid{{font-weight:700;font-size:48px;letter-spacing:-0.02em;color:{SUB};margin-bottom:4px}}
.acc{{width:120px;height:8px;background:{ACC};margin-top:22px;transform-origin:left}}
.row{{display:flex;align-items:baseline;gap:22px}} .n{{font-weight:800;font-size:42px;color:{ACC};width:60px}}
.rt{{font-weight:800;font-size:64px;letter-spacing:-0.025em;color:{INK}}}
.cap{{font-weight:500;font-size:46px;color:#9a9ba0;letter-spacing:0.01em}}
.col{{top:170px;width:380px;height:700px;display:flex;flex-direction:column;justify-content:flex-end;align-items:center}}
.bar{{width:260px;height:0;border-radius:6px 6px 0 0}}
.amt{{width:380px;text-align:center;margin-bottom:18px;font-weight:800;font-size:96px;letter-spacing:-0.03em;color:{PAPER}}}
.mon{{width:380px;text-align:center;font-weight:500;font-size:44px;color:#9a9ba0}}'''
def html(it):
    body,js=B[it['id']]; full=it['kind']=='full'
    css=CSS.replace('BG',DARK if full else 'transparent').replace('INKC',PAPER if full else INK)
    return f'''<!doctype html><html><head><meta charset="UTF-8"><meta name="viewport" content="width=1920, height=1080">
<script src="gsap.min.js"></script><style>{css}</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{it['dur']}" data-width="1920" data-height="1080">
<div id="stage" class="clip" data-start="0" data-duration="{it['dur']}" style="position:absolute;inset:0">{body}</div></div>
<script>window.__timelines=window.__timelines||{{}};const tl=gsap.timeline({{paused:true}});
{js}
tl.set({{}},{{}},{it['dur']});window.__timelines["main"]=tl;tl.seek(0);</script></body></html>'''
only=sys.argv[1:]
for it in ITEMS:
    if only and it['id'] not in only: continue
    d=f"{V}/{it['id']}"; os.makedirs(d+'/f',exist_ok=True)
    shutil.copy(GSAP,d)
    for w in ('Medium','Bold','ExtraBold'): shutil.copy(FONT+f'InterDisplay-{w}.otf',d+'/f')
    open(d+'/index.html','w').write(html(it))
    ext='mov' if it['kind']=='side' else 'mp4'
    r=subprocess.run([CLI,'render',d,'-o',f"{OUT}/{it['id']}.{ext}",'--format',ext,'--fps','30','--resolution','landscape','--quiet'],capture_output=True,text=True)
    print(it['id'],'OK' if r.returncode==0 else 'FAIL '+(r.stderr or r.stdout)[-400:])
json.dump(ITEMS,open(E+'/work/visuals.json','w'))
