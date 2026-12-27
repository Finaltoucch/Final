import os, build_v2 as b
from concurrent.futures import ThreadPoolExecutor
idx=[i for i,e in enumerate(b.EDL) if (e[0].startswith('img:') or os.path.exists(e[0].replace('rev:',''))) and not os.path.exists(f'build/s{i:02d}_916.mp4')]
print(idx, flush=True)
with ThreadPoolExecutor(4) as ex: list(ex.map(b.segment, idx))
print('done')
