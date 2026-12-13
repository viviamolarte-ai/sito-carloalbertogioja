"""La domenica di Serie A: una slide 9:16 (rubrica campionato). Uso: python3 anticipo.py spec.json"""
import json,sys,os,math
from PIL import Image, ImageDraw, ImageFont
F=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../tools/post-giornata/')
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
TS=sp.get('tsize',132); TST=sp.get('tstep',124)
for ln in sp['title']: d.text((L,y),ln,font=T(TS),fill=CREAM); y+=TST
y+=sp.get('tgap',64)
# righe dei risultati
RH=96
for i,(h,gh,ga,a) in enumerate(sp['results']):
    hi=i==sp['highlight']; bg=MINT if hi else (29,58,82); fg=NAVY if hi else CREAM
    d.rounded_rectangle([L,y,XR,y+RH],radius=14,fill=bg); f=T(56); sc=f"{gh}–{ga}"
    d.text((L+30,y+(RH-56)/2-4),h.upper(),font=f,fill=fg)
    tw=d.textlength(a.upper(),font=f); d.text((XR-30-tw,y+(RH-56)/2-4),a.upper(),font=f,fill=fg)
    sw=d.textlength(sc,font=T(72)); d.text(((L+XR-sw)/2,y+(RH-72)/2-6),sc,font=T(72),fill=fg)
    y+=RH+12
y+=28
for ln in wrap(d,sp['body'],B(38),XR-L): d.text((L,y),ln,font=B(38),fill=CREAM); y+=54
# invito al sito
by=H-112-60-190
d.rectangle([L,by,XR,by+190],fill=GREEN)
d.rectangle([L,by,L+8,by+190],fill=MINT)
d.text((L+36,by+26),"Trovi tutto sul sito",font=K(40),fill=CREAM)
d.text((L+36,by+80),"calcioallday.it",font=T(64),fill=MINT)
s="Link in bio"; d.text((XR-30-d.textlength(s,font=K(32)),by+100),s,font=K(32),fill=CREAM)
full=Image.new('RGB',(W,1920),NAVY); dots(ImageDraw.Draw(full,'RGBA'),1920,0,0); full.paste(im,(0,Y0))
full.save(sp.get('out','anticipo-1.jpg'),quality=92); print('ok',y,by); assert y<=by-20, 'sovrapposizione'
