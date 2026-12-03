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
    s=f'{n}/4'; d.text((W-L-d.textlength(s,font=K(26)),H-88),s,font=K(26),fill=NAVY)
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
for i,ln in enumerate(['LA CREMONESE','ELIMINA','IL COMO.']): d.text((L,300+i*124),ln,font=T(132),fill=CREAM)
d.text((L-8,650),'0–2',font=T(220),fill=NAVY)
para(d,895,size=34,gap=46,t="Al Sinigaglia la decima della Serie B passa con un gol di Fellipe Jack da oltre metà campo e uno di Berti.")
foot(d,1); im.save(f'{OUT}/coppa-1.jpg',quality=92)
# 2 risultati
im,d=coppe_base()
d.text((L,240),'OTTAVI · MARTEDÌ E MERCOLEDÌ',font=K(30),fill=NAVY)
for i,ln in enumerate(['DUE PARTITE,','DUE STORIE.']): d.text((L,300+i*124),ln,font=T(132),fill=CREAM)
y=596
for h,m,a in (('INTER','1–0','GENOA'),('COMO','0–2','CREMONESE')): row(d,y,h,m,a); y+=118
y=para(d,y+20,size=34,gap=46,t="Inter: decide Pavard di testa al 33', Provedel para un rigore a Messias nel recupero.")
para(d,y+14,size=34,gap=46,t="Cremonese: tutto negli ultimi venti minuti. Fellipe Jack è in prestito proprio dal Como.")
foot(d,2); im.save(f'{OUT}/coppa-2.jpg',quality=92)
# 3 quarti
im,d=coppe_base()
d.text((L,240),'I QUARTI GIÀ DECISI A METÀ',font=K(30),fill=NAVY)
for i,ln in enumerate(['CHI ASPETTA','CHI.']): d.text((L,300+i*124),ln,font=T(132),fill=CREAM)
y=600
for h,a,quando in (('INTER','BOLOGNA O PALERMO','Bologna-Palermo martedì 15 dicembre'),('CREMONESE','MILAN O MONZA','Milan-Monza a gennaio')):
    d.rounded_rectangle([L,y,W-L,y+200],radius=14,fill=NAVY)
    d.text((L+30,y+22),h,font=T(64),fill=MINT)
    d.text((L+30,y+100),'contro '+a,font=T(46),fill=CREAM)
    d.text((W-L-30-d.textlength(quando,font=B(26)),y+160),quando,font=B(26),fill=CREAM)
    y+=226
foot(d,3); im.save(f'{OUT}/coppa-3.jpg',quality=92)
# 4 prossime
im,d=coppe_base()
d.text((L,240),'OTTAVI · LE PROSSIME',font=K(30),fill=NAVY)
for i,ln in enumerate(['STASERA','TOCCA','ALLA JUVE.']): d.text((L,300+i*118),ln,font=T(124),fill=CREAM)
y=690
for h,m,a in (('JUVENTUS','GIO 3 · 21:00','SASSUOLO'),('BOLOGNA','MAR 15 · 21:00','PALERMO'),('NAPOLI','MER 16 · 21:00','FIORENTINA')):
    row(d,y,h,m,a,hh=80,f=40); y+=92
para(d,y+8,"Il risultato di Juventus-Sassuolo stasera, dopo la partita.",size=30,gap=40)
foot(d,4); im.save(f'{OUT}/coppa-4.jpg',quality=92)
