from PIL import Image,ImageDraw,ImageFont,ImageFilter
import sys
F='/tmp/claude-0/-workspace-Final/4e75c1fa-f3df-5ffe-ba44-4086a49ee79b/scratchpad/mont.ttf'
def font(sz):
  f=ImageFont.truetype(F,sz)
  try: f.set_variation_by_axes([800])
  except Exception: pass
  return f
T={1:("HE ASKED HER OUT IN FRONT OF","EVERYONE"),2:("ONLY ONE BOY","NOTICED"),3:("HE REMEMBERED","EVERYTHING"),4:("THE RICH BOY'S","RIDE"),
5:("GRANDMA","KNEW..."),6:("HIS SECRET","JOB"),7:("\"CAN I THINK","ABOUT IT?\""),8:("60 DAYS","TO LEAVE"),9:("\"NOT","MINE.\""),
10:("HE GAVE UP","EVERYTHING"),11:("PROM NIGHT","SECRET"),12:("SHE","CHOSE..."),13:("HE WAITED","4 YEARS")}
GOLD=(255,200,50); MAR=(90,10,25)
def wrap(d,text,f,maxw):
  words=text.split(); lines=[]; cur=''
  for w in words:
    t=(cur+' '+w).strip()
    if d.textlength(t,font=f)<=maxw: cur=t
    else: lines.append(cur); cur=w
  lines.append(cur); return lines
for n,(a,b) in T.items():
  im=Image.open('raw/%02d.png'%n).convert('RGB').resize((1080,1920),Image.LANCZOS)
  # bottom gradient for text
  g=Image.new('L',(1,1920)); 
  for y in range(1920): g.putpixel((0,y),int(max(0,(y-1050)/870)**1.3*215) if y>1050 else 0)
  dark=Image.new('RGB',(1080,1920),(0,0,0)); im=Image.composite(dark,im,g.resize((1080,1920)))
  tg=Image.new('L',(1,1920))
  for y in range(1920): tg.putpixel((0,y),int(max(0,(330-y)/330)*150))
  im=Image.composite(dark,im,tg.resize((1080,1920)))
  d=ImageDraw.Draw(im)
  # PART pill
  pf=font(58); txt='PART %d'%n; w=d.textlength(txt,font=pf)
  x0=540-w/2-36; d.rounded_rectangle([x0,150,x0+w+72,236],radius=43,fill=GOLD); d.text((540,193),txt,font=pf,fill=MAR,anchor='mm')
  d.text((540,282),'TWO BOYS, ONE HEART',font=font(40),fill=(255,255,255),anchor='mm',stroke_width=3,stroke_fill=(0,0,0))
  # hook: white line(s) + gold line(s), bottom area (above FB UI)
  sz=118
  while True:
    f=font(sz); L1=wrap(d,a,f,960); L2=wrap(d,b,f,960)
    if len(L1)+len(L2)<=3 or sz<80: break
    sz-=6
  lines=[(l,(255,255,255)) for l in L1]+[(l,GOLD) for l in L2]
  lh=int(sz*1.08); y=1560-lh*len(lines)
  for l,c in lines:
    d.text((540,y+lh/2),l,font=f,fill=c,anchor='mm',stroke_width=8,stroke_fill=(0,0,0)); y+=lh
  im.save('cover_part%02d.jpg'%n,quality=90)
print('ok')
