import os,sys
# Coppa Italia, ottavi (1-2/12/2026). Uso: python3 make.py <cartella-uscita>
PROMO=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','tools','promo')
OUT=os.path.abspath(sys.argv[1] if len(sys.argv)>1 else '.'); os.makedirs(OUT,exist_ok=True)
sys.path.insert(0,PROMO); os.chdir(PROMO)
__file__=os.path.join(PROMO,'rubriche.py')
src=open('rubriche.py').read(); exec(src[:src.index("# ---------- CAMPIONATO")])
exec(src[src.index("def coppe_base():"):src.index("im, d = coppe_base()")].replace("'CHAMPIONS LEAGUE', W - L - 300","'COPPA ITALIA', W - L - 236"))
def foot(d,n):
    d.text((L, H - 90), 'calcioallday.it', font=K(28), fill=CREAM)
    s=f'{n}/3'; d.text((W-L-d.textlength(s,font=K(26)),H-88),s,font=K(26),fill=NAVY)
def row(d,y,h,mid,a,hh=104,midcol=MINT,f=54):
    d.rounded_rectangle([L,y,W-L,y+hh],radius=14,fill=NAVY)
    d.text((L+30,y+(hh-f)/2-4),h,font=T(f),fill=CREAM); d.text((W-L-30-d.textlength(a,font=T(f)),y+(hh-f)/2-4),a,font=T(f),fill=CREAM)
    d.text((540-d.textlength(mid,font=T(f))/2,y+(hh-f)/2-4),mid,font=T(f),fill=midcol)
def para(d,y,t='',size=38,gap=52):
    for ln in wrap(d,t,B(size),W-2*L): d.text((L,y),ln,font=B(size),fill=CREAM); y+=gap
    return y
# 1 gancio
im,d=coppe_base()
d.text((L,240),'COPPA ITALIA · OTTAVI DI FINALE',font=K(30),fill=NAVY)
for i,ln in enumerate(['LA JUVE','AI QUARTI.']): d.text((L,300+i*124),ln,font=T(132),fill=CREAM)
d.text((L-8,560),'2–1',font=T(260),fill=NAVY)
para(d,880,size=34,gap=46,t="Al Sassuolo non basta l'autogol di Cabal: Douglas Luiz da fuori area, poi il rigore di Kolo Muani prima dell'intervallo.")
foot(d,1); im.save(f'{OUT}/juve-1.jpg',quality=92)
# 2 quarti
im,d=coppe_base()
d.text((L,240),'I QUARTI DOPO TRE OTTAVI',font=K(30),fill=NAVY)
for i,ln in enumerate(['CHI ASPETTA','CHI.']): d.text((L,300+i*124),ln,font=T(132),fill=CREAM)
y=596
for h,a,quando in (('INTER','BOLOGNA O PALERMO','martedì 15 dicembre'),('CREMONESE','MILAN O MONZA','mercoledì 13 gennaio'),('JUVENTUS','ROMA O VERONA','martedì 12 gennaio')):
    d.rounded_rectangle([L,y,W-L,y+140],radius=14,fill=NAVY)
    d.text((L+30,y+18),h,font=T(56),fill=MINT)
    d.text((L+30,y+82),'contro '+a,font=T(40),fill=CREAM)
    d.text((W-L-30-d.textlength(quando,font=B(26)),y+30),quando,font=B(26),fill=CREAM)
    y+=152
foot(d,2); im.save(f'{OUT}/juve-2.jpg',quality=92)
# 3 prossime
im,d=coppe_base()
d.text((L,240),'COPPA ITALIA · IN CALENDARIO',font=K(30),fill=NAVY)
for i,ln in enumerate(['I PROSSIMI','OTTAVI.']): d.text((L,300+i*124),ln,font=T(132),fill=CREAM)
y=600
for h,m,a in (('BOLOGNA','MAR 15/12','PALERMO'),('NAPOLI','MER 16/12','FIORENTINA'),('ROMA','MAR 12/1','VERONA'),('MILAN','MER 13/1','MONZA')):
    row(d,y,h,m,a,hh=80,f=40); y+=92
para(d,y+8,"Tutte alle 21. Ogni risultato, la sera stessa, sui nostri canali.",size=30,gap=40)
foot(d,3); im.save(f'{OUT}/juve-3.jpg',quality=92)
