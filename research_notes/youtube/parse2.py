import json,re,glob
rows={}
for f in glob.glob('yt_*.html'):
    s=open(f,encoding='utf-8').read()
    m=re.search(r'var ytInitialData = (\{.*?\});</script>',s)
    d=json.loads(m.group(1))
    def walk(o):
        if isinstance(o,dict):
            if 'shortsLockupViewModel' in o:
                x=o['shortsLockupViewModel']
                a=x.get('accessibilityText','')
                rows[x.get('entityId','')]=a
            for k in o.values(): walk(k)
        elif isinstance(o,list):
            for k in o: walk(k)
    walk(d)
def n(a):
    m=re.search(r'([\d.,]+)\s*(thousand|million|billion|K|M|B)?\s*views',a)
    if not m: return 0
    x=float(m.group(1).replace(',',''));u=(m.group(2) or '').lower()
    return x*{'':1,'thousand':1e3,'k':1e3,'million':1e6,'m':1e6,'billion':1e9,'b':1e9}[u]
for k,a in sorted(rows.items(),key=lambda kv:-n(kv[1]))[:40]:
    print(f"{n(a):>12,.0f} | {a[:140]}")
