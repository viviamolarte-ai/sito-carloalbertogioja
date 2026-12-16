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
for i,ln in enumerate(['IL BOLOGNA','AI QUARTI.']): d.text((L,300+i*124),ln,font=T(132),fill=CREAM)
d.text((L-8,560),'1–1',font=T(260),fill=NAVY)
para(d,880,size=34,gap=46,t="Al Dall'Ara segnano Mbangula e Gabrielloni. Ai rigori il Palermo ne trasforma uno su cinque.")
foot(d,1); im.save(f'{OUT}/bp-1.jpg',quality=92)
# 2 rigori
im,d=coppe_base()
d.text((L,240),'BOLOGNA-PALERMO 1-1',font=K(30),fill=NAVY)
for i,ln in enumerate(['DECIDE','IL DISCHETTO.']): d.text((L,300+i*124),ln,font=T(132),fill=CREAM)
y=596
for h,m,a in (('MBANGULA','35′','BOLOGNA'),('GABRIELLONI','62′','PALERMO')):
    row(d,y,h,m,a); y+=118
y=para(d,y+20,size=34,gap=46,t="Ai rigori finisce 2-1. Per il Bologna segnano ancora Mbangula e poi Heggem, per il Palermo solo Magnani.")
foot(d,2); im.save(f'{OUT}/bp-2.jpg',quality=92)
# 3 quarti
im,d=coppe_base()
d.text((L,240),'I QUARTI DOPO QUATTRO OTTAVI',font=K(30),fill=NAVY)
for i,ln in enumerate(['CHI ASPETTA','CHI.']): d.text((L,300+i*124),ln,font=T(132),fill=CREAM)
y=596
for h,a in (('INTER','contro il BOLOGNA'),('CREMONESE','contro MILAN O MONZA'),('JUVENTUS','contro ROMA O VERONA')):
    d.rounded_rectangle([L,y,W-L,y+120],radius=14,fill=NAVY)
    d.text((L+30,y+16),h,font=T(52),fill=MINT)
    d.text((L+30,y+72),a,font=T(36),fill=CREAM)
    y+=132
para(d,y+8,"Stasera alle 21 Napoli-Fiorentina.",size=30,gap=40)
foot(d,3); im.save(f'{OUT}/bp-3.jpg',quality=92)
