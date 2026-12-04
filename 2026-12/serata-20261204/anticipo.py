"""L'anticipo del venerdì: una slide 9:16 (rubrica campionato). Uso: python3 anticipo.py spec.json"""
import json,sys,os,math
from PIL import Image, ImageDraw, ImageFont
F='/home/claude/sito-carloalbertogioja/tools/post-giornata/'
NAVY=(20,38,56); MINT=(69,213,165); CREAM=(247,242,232); GREEN=(36,75,61)
T=lambda s: ImageFont.truetype(F+'barlow-condensed-800.ttf',s)
B=lambda s: ImageFont.truetype(F+'inter-400.ttf',s)
K=lambda s: ImageFont.truetype(F+'inter-600.ttf',s)
W,H=1080,1380; L=90; XR=930; Y0=130
sp=json.load(open(sys.argv[1]))
def wrap(d,text,font,maxw):
    words=text.split(); lines=[]; cur=''
    for w in words:
        t=(cur+' '+w).strip()
        if d.textlength(t,font=font)<=maxw: cur=t
        else: lines.append(cur); cur=w
    lines.append(cur); return lines
def dots(d,h,start,off):
    for gy in range(start,h,28):
        for gx in range(0,W,28):
            a=int(55*max(0,1-math.hypot(gx-W,gy+off)/1500))+8
            d.ellipse([gx+11,gy+11,gx+17,gy+17],fill=(69,213,165,a))
im=Image.new('RGB',(W,H),NAVY); d=ImageDraw.Draw(im,'RGBA')
dots(d,H,(-Y0)%28,Y0)
d.line([(L,H-112),(XR,H-112)],fill=(69,213,165,90),width=2); d.rectangle([L,H-113,L+60,H-110],fill=MINT)
d.text((L,H-90),"@calcioallday",font=K(26),fill=CREAM)
d.rectangle([L,110,L+60,115],fill=MINT)
y=138; d.text((L,y),sp['kicker'],font=K(30),fill=MINT); y+=58
for ln in sp['title']: d.text((L,y),ln,font=T(132),fill=CREAM); y+=124
y+=64
# riga del risultato
RH=130; d.rounded_rectangle([L,y,XR,y+RH],radius=16,fill=MINT)
h,gh,ga,a=sp['result']; f=T(68); sc=f"{gh}–{ga}"
d.text((L+34,y+(RH-68)/2-4),h.upper(),font=f,fill=NAVY)
tw=d.textlength(a.upper(),font=f); d.text((XR-34-tw,y+(RH-68)/2-4),a.upper(),font=f,fill=NAVY)
sw=d.textlength(sc,font=T(88)); d.text(((L+XR-sw)/2,y+(RH-88)/2-8),sc,font=T(88),fill=NAVY)
y+=RH+44
for ln in wrap(d,sp['body'],B(40),XR-L): d.text((L,y),ln,font=B(40),fill=CREAM); y+=58
# invito al sito
by=H-112-60-190
d.rectangle([L,by,XR,by+190],fill=GREEN)
d.rectangle([L,by,L+8,by+190],fill=MINT)
d.text((L+36,by+26),"Trovi tutto sul sito",font=K(40),fill=CREAM)
d.text((L+36,by+80),"calcioallday.it",font=T(64),fill=MINT)
s="Link in bio"; d.text((XR-30-d.textlength(s,font=K(32)),by+100),s,font=K(32),fill=CREAM)
full=Image.new('RGB',(W,1920),NAVY); dots(ImageDraw.Draw(full,'RGBA'),1920,0,0); full.paste(im,(0,Y0))
full.save(sp.get('out','anticipo-1.jpg'),quality=92); print('ok',y,by)
