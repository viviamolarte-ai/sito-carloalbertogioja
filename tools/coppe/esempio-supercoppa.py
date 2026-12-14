import os,sys
# ESEMPIO Supercoppa italiana (Inter-Lazio, martedì 22/12/2026 ore 21:00, San Siro, gara secca).
# Preparato dal caporedattore il 14/12/2026 per il piano 21-27/12. Copia questo file e cambia solo i testi:
# i numeri di classifica qui sotto sono quelli del 14/12 (dopo la 15ª) e vanno aggiornati dopo la 16ª.
# Uso: python3 tools/coppe/esempio-supercoppa.py <cartella-uscita>
# TikTok 9:16: python3 tools/promo/verticale.py coppe <cartella>/supercoppa-*.jpg <cartella>/tiktok
# Fatti confermati il 14/12 da inter.it e Sportmediaset: Inter-Lazio, 22 dicembre, ore 21, San Siro,
# gara secca (supplementari e rigori se serve). Nessuno stemma, nessuna foto, niente quote.
PROMO=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','promo')
OUT=os.path.abspath(sys.argv[1] if len(sys.argv)>1 else '.'); os.makedirs(OUT,exist_ok=True)
sys.path.insert(0,PROMO); os.chdir(PROMO)
__file__=os.path.join(PROMO,'rubriche.py')
src=open('rubriche.py').read(); exec(src[:src.index("# ---------- CAMPIONATO")])
exec(src[src.index("def coppe_base():"):src.index("im, d = coppe_base()")].replace("'CHAMPIONS LEAGUE', W - L - 300","'SUPERCOPPA', W - L - 196"))
N=3
def foot(d,n):
    d.text((L, H - 90), 'calcioallday.it', font=K(28), fill=CREAM)
    s=f'{n}/{N}'; d.text((W-L-d.textlength(s,font=K(26)),H-88),s,font=K(26),fill=NAVY)
def row(d,y,h,mid,a,hh=104,midcol=MINT,f=54):
    d.rounded_rectangle([L,y,W-L,y+hh],radius=14,fill=NAVY)
    d.text((L+30,y+(hh-f)/2-4),h,font=T(f),fill=CREAM); d.text((W-L-30-d.textlength(a,font=T(f)),y+(hh-f)/2-4),a,font=T(f),fill=CREAM)
    d.text((540-d.textlength(mid,font=T(f))/2,y+(hh-f)/2-4),mid,font=T(f),fill=midcol)
def para(d,y,t='',size=38,gap=52):
    for ln in wrap(d,t,B(size),W-2*L): d.text((L,y),ln,font=B(size),fill=CREAM); y+=gap
    return y
# 1 gancio
im,d=coppe_base()
d.text((L,240),'SUPERCOPPA ITALIANA · MARTEDÌ 22 DICEMBRE',font=K(30),fill=NAVY)
for i,ln in enumerate(['UN TROFEO','IN NOVANTA','MINUTI.']): d.text((L,300+i*124),ln,font=T(132),fill=CREAM)
row(d,724,'INTER','21:00','LAZIO')
para(d,884,size=36,gap=50,t="A San Siro, gara secca: se finisce pari si va ai supplementari e poi ai rigori.")
foot(d,1); im.save(f'{OUT}/supercoppa-1.jpg',quality=92)
# 2 perché loro
im,d=coppe_base()
d.text((L,240),'PERCHÉ INTER E LAZIO',font=K(30),fill=NAVY)
for i,ln in enumerate(['LA RIVINCITA','DI MAGGIO.']): d.text((L,300+i*124),ln,font=T(132),fill=CREAM)
y=para(d,590,size=38,gap=54,t="L'Inter ha vinto scudetto e Coppa Italia 2025/26. Quando una squadra fa il doppio, in Supercoppa trova la finalista di Coppa: la Lazio.")
y+=20
for pos,tm,pt in (('1ª','LAZIO','39 PT'),('2ª','INTER','34 PT')):
    d.rounded_rectangle([L,y,W-L,y+104],radius=14,fill=NAVY)
    d.text((L+30,y+22),pos,font=T(54),fill=MINT); d.text((L+150,y+22),tm,font=T(54),fill=CREAM)
    d.text((W-L-30-d.textlength(pt,font=T(54)),y+22),pt,font=T(54),fill=CREAM); y+=112
foot(d,2); im.save(f'{OUT}/supercoppa-2.jpg',quality=92)
# 3 invito
im,d=coppe_base()
d.text((L,240),'STASERA ALLE 21:00',font=K(30),fill=NAVY)
for i,ln in enumerate(['RISULTATO','E RACCONTO','SUL SITO.']): d.text((L,300+i*118),ln,font=T(124),fill=CREAM)
para(d,700,size=38,gap=54,t="Seguici: il risultato esce a fine partita, il racconto domattina su calcioallday.it.")
foot(d,3); im.save(f'{OUT}/supercoppa-3.jpg',quality=92)
print('ok', OUT)
