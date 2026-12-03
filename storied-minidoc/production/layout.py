# Natural-pace narration layout: no speed-up, pauses follow the punctuation.
exec(open('vo_segments.py').read())
# split two run-on phrases at their internal breath
SEC[3]=[x for x in SEC[3] if not x[2].startswith('With your body')]
SEC[3].insert(2,(40.04,40.9,'Your community.')); SEC[3].insert(2,(38.84,39.71,'With your body.'))
SEC[5]=[x for x in SEC[5] if not x[2].startswith('where elders')]
SEC[5]+= [(71.43,72.22,'where elders,'),(72.26,74.65,'music and recipes gather the village.')]
TEMPO=1.0
def pause(txt):
    t=txt.strip()
    if t.endswith('…'): return 0.6
    if t.endswith(','): return 0.3
    return 0.5                              # . ? and run-on breaks
SECGAP=0.85; KWAKU=8.5
place=[]; t=0.8; secspan={}
for s in range(1,8):
    if s==6: kw=(t+0.1, t+0.1+KWAKU); t=kw[1]+0.6
    st=t
    for i,(a,b,txt) in enumerate(SEC[s]):
        if i: t+=pause(SEC[s][i-1][2])+(0.3 if txt.startswith('And still') else 0)
        place.append((s,a,b,t,txt)); t+=(b-a)/TEMPO
    secspan[s]=(st,t); t+=SECGAP
END=t-SECGAP
if __name__=='__main__':
    for s,(a,b) in secspan.items(): print(s,round(a,2),round(b,2))
    print('kwaku',[round(x,2) for x in kw],'vo end',round(END,2))
