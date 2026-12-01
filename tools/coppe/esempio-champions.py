import os,sys
# ESEMPIO (post 6, Champions 5a giornata): copia questo file e cambia solo i testi.
# Uso: python3 tools/coppe/esempio-champions.py <cartella-uscita>
PROMO=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','promo')
OUT=os.path.abspath(sys.argv[1] if len(sys.argv)>1 else '.'); os.makedirs(OUT,exist_ok=True)
sys.path.insert(0,PROMO); os.chdir(PROMO)
__file__=os.path.join(PROMO,'rubriche.py')
src=open('rubriche.py').read(); exec(src[:src.index("# ---------- CAMPIONATO")])
exec(src[src.index("def coppe_base():"):src.index("im, d = coppe_base()")])
def foot(d,n): 
    d.text((L, H - 90), 'calcioallday.it/champions-league', font=K(28), fill=CREAM)
    s=f'{n}/4'; d.text((W-L-d.textlength(s,font=K(26)),H-88),s,font=K(26),fill=NAVY)
def row(d,y,h,mid,a,hh=104,midcol=MINT,f=54):
    d.rounded_rectangle([L,y,W-L,y+hh],radius=14,fill=NAVY)
    d.text((L+30,y+(hh-f)/2-4),h,font=T(f),fill=CREAM); d.text((W-L-30-d.textlength(a,font=T(f)),y+(hh-f)/2-4),a,font=T(f),fill=CREAM)
    d.text((540-d.textlength(mid,font=T(f))/2,y+(hh-f)/2-4),mid,font=T(f),fill=midcol)
# 1 gancio
im,d=coppe_base()
d.text((L,240),'CHAMPIONS LEAGUE · 5ª GIORNATA',font=K(30),fill=NAVY)
for i,ln in enumerate(['IL COMO','È TERZO','IN EUROPA.']): d.text((L,300+i*124),ln,font=T(132),fill=CREAM)
d.text((L-8,640),'1–0',font=T(250),fill=NAVY)
yy=925
for ln in wrap(d,"All'AEK Atene basta un gol: 12 punti, dietro solo a Real Madrid e PSG.",B(38),W-2*L):
    d.text((L,yy),ln,font=B(38),fill=CREAM); yy+=52
foot(d,1); im.save(f'{OUT}/slide-1.jpg',quality=92)
# 2 risultati
im,d=coppe_base()
d.text((L,240),'LE ITALIANE · MARTEDÌ E MERCOLEDÌ',font=K(30),fill=NAVY)
for i,ln in enumerate(['QUATTRO','PARTITE.']): d.text((L,300+i*124),ln,font=T(132),fill=CREAM)
y=590
for h,m,a in (('MAN CITY','2–2','NAPOLI'),('COMO','1–0','AEK ATENE'),('INTER','2–0','STOCCARDA'),('PSG','2–2','ROMA')):
    row(d,y,h,m,a); y+=118
foot(d,2); im.save(f'{OUT}/slide-2.jpg',quality=92)
# 3 classifica
im,d=coppe_base()
d.text((L,240),'CLASSIFICA DOPO 5 GIORNATE SU 8',font=K(30),fill=NAVY)
for i,ln in enumerate(['DOVE SONO','LE ITALIANE.']): d.text((L,300+i*124),ln,font=T(132),fill=CREAM)
y=570
for pos,tm,pt,zona,col in (('3ª','COMO','12 PT','OTTAVI',MINT),('12ª','INTER','9 PT','SPAREGGI',CREAM),('25ª','ROMA','5 PT','FUORI',(236,170,160)),('28ª','NAPOLI','4 PT','FUORI',(236,170,160))):
    d.rounded_rectangle([L,y,W-L,y+104],radius=14,fill=NAVY)
    d.text((L+30,y+22),pos,font=T(54),fill=MINT); d.text((L+150,y+22),tm,font=T(54),fill=CREAM)
    d.text((560,y+22),pt,font=T(54),fill=CREAM); d.text((W-L-30-d.textlength(zona,font=T(54)),y+22),zona,font=T(54),fill=col)
    y+=112
d.text((L,y+6),'Ottavi diretti dal 1° all\'8° posto, spareggi dal 9° al 24°.',font=B(32),fill=CREAM)
foot(d,3); im.save(f'{OUT}/slide-3.jpg',quality=92)
# 4 invito
im,d=coppe_base()
d.text((L,240),'6ª GIORNATA · 8 E 9 DICEMBRE',font=K(30),fill=NAVY)
for i,ln in enumerate(['CLASSIFICA','E CALENDARIO','SUL SITO.']): d.text((L,300+i*118),ln,font=T(124),fill=CREAM)
y=684
for h,m,a in (('NAPOLI','MAR 21:00','CLUB BRUGGE'),('ROMA','MAR 21:00','SPORTING'),('BETIS','MER 18:45','COMO'),('DORTMUND','MER 21:00','INTER')):
    row(d,y,h,m,a,hh=80,f=44); y+=92
foot(d,4); im.save(f'{OUT}/slide-4.jpg',quality=92)
from PIL import Image
s=Image.new('RGB',(4*370+10,470),(235,235,235))
for i in range(4): s.paste(Image.open(f'{OUT}/slide-{i+1}.jpg').resize((360,450)),(10+i*370,10))
s.save('/tmp/post06-anteprima.jpg',quality=90)
