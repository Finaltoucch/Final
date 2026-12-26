# Episode covers: the generated scene (locked character refs) + series title, episode number, episode name, @kharunestudios.
# usage: python3 md_cover_compose.py <dir with c1.png..c37.png> <episodes kit json or md_kit_build.py C map> <out dir>
import sys,re,json,importlib.util
from PIL import Image,ImageDraw,ImageFont,ImageFilter
src,out=sys.argv[1],sys.argv[2];only=[int(x) for x in sys.argv[3:]]
spec=importlib.util.spec_from_file_location('kb','/home/user/Final/tools/md_kit_titles.py');kb=importlib.util.module_from_spec(spec);spec.loader.exec_module(kb)
CIN='/root/.fonts/Cinzel_700Bold.ttf';MON='/root/.fonts/Montserrat_800ExtraBold.ttf';LIB='/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf'
W,H=1080,1920;GOLD=(242,216,143)
def grad(h,top=True,a0=235):
  g=Image.new('L',(1,h))
  for y in range(h):
    t=y/(h-1);g.putpixel((0,y),int(a0*((1-t) if top else t)**1.6))
  return g.resize((W,h))
def ctext(d,y,s,f,fill,sh=6,spacing=0):
  w=d.textlength(s,font=f)+spacing*(len(s)-1);x=(W-w)/2
  for o in ((sh,sh),):
    xx=x
    for ch in s:d.text((xx+o[0],y+o[1]),ch,font=f,fill=(0,0,0,170));xx+=d.textlength(ch,font=f)+spacing
  xx=x
  for ch in s:d.text((xx,y),ch,font=f,fill=fill);xx+=d.textlength(ch,font=f)+spacing
def wrap(d,s,f,maxw):
  words=s.split();lines=[];cur=''
  for w in words:
    t=(cur+' '+w).strip()
    if d.textlength(t,font=f)<=maxw:cur=t
    else:lines.append(cur);cur=w
  lines.append(cur)
  if len(lines)>1 and len(lines[-1].split())==1:  # no lone last word
    a=lines[-2].split();lines[-2]=' '.join(a[:-1]);lines[-1]=a[-1]+' '+lines[-1]
  return lines
for n in range(1,38):
  if only and n not in only:continue
  im=Image.open(f'{src}/c{n}.png').convert('RGB')
  s=max(W/im.width,H/im.height);im=im.resize((round(im.width*s),round(im.height*s)),Image.LANCZOS)
  x=(im.width-W)//2;y=(im.height-H)//2;im=im.crop((x,y,x+W,y+H))
  black=Image.new('RGB',(W,H))
  im.paste(Image.new('RGB',(W,720)),(0,0),grad(720,True,225))
  im.paste(Image.new('RGB',(W,740)),(0,1180),grad(740,False,240))
  d=ImageDraw.Draw(im,'RGBA')
  ctext(d,282,'THE MAID WHO STAYED',ImageFont.truetype(CIN,62),(255,255,255),4,4)
  ctext(d,352,f'EPISODE {n}',ImageFont.truetype(CIN,150),GOLD,6,2)
  title=kb.C[n][0].upper();f=ImageFont.truetype(MON,84)
  ls=wrap(d,title,f,940);y0=1560-len(ls)*96
  for i,l in enumerate(ls):ctext(d,y0+i*96,l,f,(255,255,255),5)
  ctext(d,1592,'@kharunestudios',ImageFont.truetype(LIB,50),(255,255,255,225),2)
  im.save(f'{out}/ep{n:02d}.jpg',quality=92)
  print('cover',n,flush=True)
