# Build the micro-drama posting kit page (micro-kit/index.html) from the episode plan, upload links and written copy.
# usage: python3 md_kit_build.py episodes.json micro-kit/media_ids.txt micro-kit/index.html
import json,sys,html
E=json.load(open(sys.argv[1]));S={i+1:'https://d2ol7oe51mr4n9.cloudfront.net/user_38yEef9WJwcxPX1OrTnJynSTZhY/'+l.strip()+'.mp4' for i,l in enumerate(open(sys.argv[2]).read().split())}
import os;_cf=os.path.join(os.path.dirname(sys.argv[2]),'cover_urls.txt');CV={i+1:l for i,l in enumerate(open(_cf).read().split())}
# n: (episode title, what happens, tease line, question)
import importlib.util as _iu
_sp=_iu.spec_from_file_location('kt','/home/user/Final/tools/md_kit_titles.py');_kt=_iu.module_from_spec(_sp);_sp.loader.exec_module(_kt);C=_kt.C
N=len(E)
P=[]
for e in E:
  n=e['n'];t,what,tease,q=C[n]
  rl=(e['recap'][1]-e['recap'][0]) if 'recap' in e else 0
  down=' 👇' if q.endswith('?') else ''
  dur=round(e['end']-e['start']+rl)
  nxt=f"Episode {n+1} drops next 👉 follow so you don't miss it." if n<N else "That's the final episode. Thank you for watching all 37 💛"
  yt=f"{t} | The Maid Who Stayed Ep {n}/{N} #Shorts"
  if len(yt)>100:yt=f"{t} | Ep {n}/{N} #Shorts"
  ytd=f"{tease}\n{what}\n\n{q}{down}\nWatch every episode in order in the playlist \"The Maid Who Stayed\". New episodes every day at 5, 7 and 9 PM.\n\n#Shorts #TheMaidWhoStayed #ShortDrama #MicroDrama #DramaSeries #LoveStory"
  tt=f"Ep {n}/{N} 💔 {tease} {q} #TheMaidWhoStayed #shortdrama #microdrama #fyp #drama #lovestory #ceo"
  fb=f"The Maid Who Stayed · Episode {n} of {N} 💔\n\n{what}\n\n{q}{down}\n{nxt}\n\n#TheMaidWhoStayed #MicroDrama #ShortDrama #DramaSeries #LoveStory #Reels"
  xp=f"The Maid Who Stayed · Ep {n}/{N} 💔\n\n{tease}\n\n{q}{down}\n\n#TheMaidWhoStayed #ShortDrama #MicroDrama"
  if len(xp)+4>280:xp=f"Ep {n}/{N} 💔 {tease}\n\n{q}{down}\n\n#TheMaidWhoStayed #ShortDrama"
  assert len(xp)+4<=280,(n,len(xp))
  tags=f"the maid who stayed, short drama, micro drama, drama series, love story, ceo drama, maid story, episode {n}, {t.lower()}, kharune studios"
  P.append(dict(n=n,title=t,what=what,tease=tease,q=q,dur=dur,url=S[n],cover=CV[n],yt=yt,ytd=ytd,tt=tt,fb=fb,x=xp,tags=tags))
page=open('/home/user/Final/tools/md_kit_template.html').read().replace('/*DATA*/',json.dumps(P,ensure_ascii=False))
open(sys.argv[3],'w').write(page);print('KIT',len(P))
# the same copy as a markdown posting guide for the repo
if len(sys.argv)>4:
  L=["# The Maid Who Stayed: micro-drama content sheet","",
  f"{N} vertical episodes (1080×1920, about 1 minute each), cut from the full movie. Every episode after the first opens with a \"PREVIOUSLY…\" recap and ends on \"TO BE CONTINUED…\" (Episode 37 ends on the film's own \"THE END\"). Subtitles are burned in, and every video carries the @kharunestudios watermark under the subtitles.","",
  "Open the visual kit (video previews, covers and copy buttons) from `micro-kit/index.html`.","",
  "## How it was made",
  "- `tools/md_analyze.py` finds shots, title cards and faces; `tools/md_plan.py` picks cliffhanger cut points (`tools/md_episodes.json`); `tools/md_render.py` renders the face-tracked vertical crop, recap, titles, time cards shown full-width on black, subtitles aligned to the screenplay (`tools/md_words.json`), the @kharunestudios watermark and the original sting from `tools/score.py`.",
  "- Covers: one scene per episode generated from the locked character images (references in `making-of/assets.json`), then lettered by `tools/md_cover_compose.py` (series title, gold episode number, episode name, @kharunestudios). Files: `micro-kit/covers/epNN.jpg`.",
  "- This sheet and the kit page are built by `tools/md_kit_build.py` from `tools/md_kit_titles.py`.","",
  "## Posting plan",
  "- **3 episodes a day, in order,** at 5:00, 7:00 and 9:00 PM WAT (GMT+1), starting Sunday, December 27, 2026: 13 days in all.",
  "- **Same episode on all four platforms in the same slot:** YouTube Shorts, TikTok, Facebook Reels and X (upload the video to the post).",
  "- **Series playlists:** a YouTube playlist, a TikTok playlist and a Facebook Reels series, each called \"The Maid Who Stayed\".",
  "- **Cover:** upload the episode's cover on TikTok and Facebook; on YouTube Shorts pick the cover frame in the app.",
  "- **Pinned comment** on every post; when the next episode is up, reply to it with \"Episode N is up 👉\".",
  "- **AI label on:** TikTok \"AI-generated content\", Facebook \"AI info\", YouTube \"Altered or synthetic content\" = Yes, X \"Made with AI\" if offered. No #AIMovie hashtag.","",
  "## Hashtags",
  "- YouTube Shorts: #Shorts #TheMaidWhoStayed #ShortDrama #MicroDrama #DramaSeries #LoveStory",
  "- TikTok: #TheMaidWhoStayed #shortdrama #microdrama #fyp #drama #lovestory #ceo",
  "- X: #TheMaidWhoStayed #ShortDrama #MicroDrama",
  "- Facebook Reels: #TheMaidWhoStayed #MicroDrama #ShortDrama #DramaSeries #LoveStory #Reels","",
  "## Episodes"]
  import datetime
  d0=datetime.date(2026,12,27);slots=["5:00 PM","7:00 PM","9:00 PM"]
  for i,p in enumerate(P):
    n=p['n'];day=d0+datetime.timedelta(days=i//3)
    pin=(f"{p['q']} 👇\nEpisode {n+1} drops next. Follow Kharune Studios so you don't miss it 🔥" if n<N else f"{p['q']}\nThank you for watching all {N} episodes. Follow Kharune Studios for the next series 🔥")
    L+=["",f"### Episode {n}: {p['title']}",
    f"Day {i//3+1} · {day.strftime('%a, %b')} {day.day} · {slots[i%3]} WAT · {p['dur']} s · [video]({p['url']}) · [cover]({p['cover']})","",
    f"{p['what']}","","**YouTube Shorts title**","```",p['yt'],"```","**YouTube description**","```",p['ytd'],"```","**YouTube tags**","```",p['tags'],"```",
    "**TikTok caption**","```",p['tt'],"```","**Facebook Reels caption**","```",p['fb'],"```","**X post**","```",p['x'],"```","**Pinned comment**","```",pin,"```"]
  open(sys.argv[4],'w').write('\n'.join(L)+'\n');print('MD',sys.argv[4])
