import os, sys
sys.path.insert(0, 'tools/amarcord'); import make as M
out = sys.argv[1]; os.makedirs(out, exist_ok=True)
W,H,L,R,T,I,IB = M.W,M.H,M.L,M.R,M.T,M.I,M.IB
# 1
im, d = M.film(H)
d.text((L, 96), 'CALCIOALLDAY PRESENTA', font=IB(30), fill=M.MINT)
d.text((L - 6, 170), 'AMARCORD', font=M.fit(d,'AMARCORD',T(230),W-L-R+10), fill=M.SEP)
d.text((L, 430), 'La storia della Serie A,', font=I(48), fill=M.CREAM)
d.text((L, 495), 'raccontata partita per partita.', font=I(48), fill=M.CREAM)
d.text((L - 4, 600), '20:30', font=T(300), fill=M.GHOST)
y = 960
for t, f, c in (('Da martedì 8 dicembre', T(84), M.SEP), ('ogni martedì alle 20:30', T(84), M.SEP)):
    d.text((L, y), t, font=M.fit(d,t,f,W-L-R), fill=c); y += 100
M.foot(d, 1, 2); M.save(im, f'{out}/annuncio-1.jpg')
# 2
im, d = M.film(H)
d.text((L, 96), 'AMARCORD', font=T(58), fill=M.MINT)
d.text((W - R - 330, H - 560), '?', font=T(520), fill=M.GHOST)
d.text((L, 190), 'E VOI, COSA', font=M.fit(d,'E VOI, COSA',T(150),W-L-R), fill=M.SEP)
d.text((L, 350), 'RICORDATE?', font=M.fit(d,'RICORDATE?',T(150),W-L-R), fill=M.SEP)
y = 560
for t in ('Una partita, un gol, un giocatore', 'che volete ritrovare: scriveteci', 'nei commenti o in un messaggio.', '', 'Le storie più belle diventano', 'un Amarcord.'):
    d.text((L, y), t, font=I(44), fill=M.CREAM); y += 62
if M.VERT:
    d.rounded_rectangle([L, 1040, L + 300, 1110], radius=35, fill=M.MINT); M.ctext(d, 1054, 'LINK IN BIO', IB(32), M.BG, L, L + 300)
M.foot(d, 2, 2); M.save(im, f'{out}/annuncio-2.jpg')
