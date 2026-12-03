exec(open('vo_segments.py').read())
TEMPO=1.04
GAP={1:0.42,2:0.34,3:0.32,4:0.4,5:0.28,6:0,7:0.38}
SECGAP=0.55       # breath between sections
KWAKU=8.5         # real-voice block after section 5
place=[]          # (section, src_a, src_b, dst_start, text)
t=0.9; secspan={}
for s in range(1,8):
    if s==6: kw=(t+0.2, t+0.2+KWAKU); t=kw[1]+0.45
    st=t
    for i,(a,b,txt) in enumerate(SEC[s]):
        if i: t+=GAP[s]+(0.25 if (s==1 and txt.startswith('And still')) else 0)
        place.append((s,a,b,t,txt)); t+=(b-a)/TEMPO
    secspan[s]=(st,t); t+=SECGAP
END=t-SECGAP
if __name__=='__main__':
    for s,(a,b) in secspan.items(): print(s,round(a,2),round(b,2))
    print('kwaku',[round(x,2) for x in kw],'vo end',round(END,2))
