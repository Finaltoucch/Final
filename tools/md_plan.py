# Split the movie into ~1-minute micro-drama episodes that end on a cliffhanger, each later one opening with a "Previously" recap.
# usage: python3 md_plan.py ANALYSIS_DIR episodes.json [target_seconds]
import json,sys,re
D=sys.argv[1];OUT=sys.argv[2];TGT=float(sys.argv[3]) if len(sys.argv)>3 else 60.0
sh=json.load(open(f'{D}/shots.json'));DUR=sh['duration'];cuts=sh['cuts']
cards=json.load(open(f'{D}/cards.json'));W=json.load(open(f'{D}/words.json'))
LO,HI=TGT-14,TGT+14
def in_word(t,pad=0.12):return any(w[1]-pad<t<w[2]+pad for w in W)
def in_card(t):return any(a+0.05<t<b-0.05 for a,b in cards)
# sentences
S=[];cur=[]
for i,w in enumerate(W):
  cur.append(w);nxt=W[i+1] if i+1<len(W) else None
  if re.search(r'[.?!]["\']?$',w[0]) or not nxt or nxt[1]-w[2]>0.8:
    S.append(dict(s=cur[0][1],e=cur[-1][2],t=' '.join(x[0] for x in cur)));cur=[]
def last_sent_before(t):
  c=[x for x in S if x['e']<=t+0.05];return c[-1] if c else None
def next_word_after(t):
  c=[w for w in W if w[1]>=t];return c[0][1]-t if c else 99
cand=[]
for a,b in cards:cand.append((a,'card'))
for c in cuts:
  if not in_word(c) and not in_card(c):cand.append((c,'shot'))
cand.sort()
def score(s,e,kind):
  if e-s<LO or e-s>HI:return None
  sc=-abs(e-s-TGT)/5
  if kind=='card':sc+=3
  ls=last_sent_before(e)
  if ls:
    gap=e-ls['e']
    if ls['t'].rstrip().endswith(('?','!')):sc+=2
    if gap>3:sc-=1.5          # long silence before the cut: weak ending
    if ls['e']<s:sc-=3
  if next_word_after(e)<0.3:sc-=2
  return sc
eps=[];s=0.0
while DUR-s>LO+20:
  best=None
  for e,kind in cand:
    if e<=s+1:continue
    v=score(s,e,kind)
    if v is not None and (best is None or v>best[0]):best=(v,e,kind)
  if not best:break
  eps.append(dict(start=round(s,3),end=round(best[1],3),cut=best[2]));s=best[1]
eps.append(dict(start=round(s,3),end=round(DUR,3),cut='end'))
if len(eps)>1 and eps[-1]['end']-eps[-1]['start']<35:      # fold a short tail into the previous episode
  t=eps.pop();eps[-1]['end']=t['end'];eps[-1]['cut']='end'
# recap: the last line(s) of the previous episode, about 6-8 s, starting on a sentence
for i,ep in enumerate(eps):
  ep['n']=i+1;ls=last_sent_before(ep['end']-0.05);ep['last_line']=ls['t'] if ls and ls['e']>ep['start'] else ''
  if i==0:continue
  p=eps[i-1];pls=last_sent_before(p['end']-0.05)
  rend=min(p['end'],(pls['e']+0.5) if pls else p['end'])
  starts=[x['s'] for x in S if p['start']<=x['s']<=rend-4.0]
  rs=min(starts,key=lambda v:abs((rend-v)-7)) if starts else max(p['start'],rend-7)
  if rend-rs>11:rs=rend-9
  ep['recap']=[round(rs-0.15,3),round(rend,3)]
json.dump(eps,open(OUT,'w'),indent=1)
for ep in eps:print(ep['n'],round(ep['start'],1),round(ep['end'],1),round(ep['end']-ep['start'],1),ep['cut'],'|',ep['last_line'][-70:])
print('EPISODES',len(eps))
