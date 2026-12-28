"""Serie A, casa e trasferta: le due classifiche dopo 16 giornate (rubrica campionato), martedì 29 dicembre 2026.
Dati: punteggi delle 160 partite da sito/src/data/real/serie-a.json (28/12, 02:19 UTC), calcolo nostro;
confermati da SoccerStats (tabelle casa/trasferta 2026/27) e Football Web Pages (aggiornata al 20/12/2026).
FORMATO=916 -> versione TikTok 1080x1920 nativa (contenuti 1080x1380 incollati a y=130)."""
import os, sys
H0 = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'tools', 'promo')
sys.path.insert(0, H0)
from PIL import Image, ImageDraw, ImageFont
import verticale as V
F = lambda n, s: ImageFont.truetype(os.path.join(H0, n), s)
T = lambda s: F('barlow-condensed-800.ttf', s); B = lambda s: F('inter-400.ttf', s); K = lambda s: F('inter-600.ttf', s)
NAVY = (20, 38, 56); MINT = (69, 213, 165); CREAM = (247, 242, 232); GREEN = (36, 75, 61)
VERT = os.environ.get('FORMATO') == '916'
W, H, L = 1080, (1380 if VERT else 1350), 90
RX = 930 if VERT else W - L
LOGO = Image.open(os.path.join(H0, 'logo-cream.png'))
N = 4
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, 'tiktok') if VERT else HERE
os.makedirs(OUT, exist_ok=True)

def wrap(d, text, font, maxw):
    out, cur = [], ''
    for w in text.split():
        t = (cur + ' ' + w).strip()
        if d.textlength(t, font=font) <= maxw: cur = t
        else: out.append(cur); cur = w
    return out + [cur]

def base(i, kicker):
    im = Image.new('RGB', (W, H), NAVY); d = ImageDraw.Draw(im, 'RGBA'); k = .32
    c = (247, 242, 232, 28); mid = 760
    d.rectangle([-40, 150, W + 40, H + 40], outline=c, width=3)
    d.line([(-40, mid), (W + 40, mid)], fill=c, width=3)
    d.ellipse([540 - 190, mid - 190, 540 + 190, mid + 190], outline=c, width=3)
    d.ellipse([540 - 7, mid - 7, 540 + 7, mid + 7], fill=c)
    d.rectangle([540 - 330, H - 230, 540 + 330, H + 40], outline=c, width=3)
    d.arc([540 - 190, H - 350, 540 + 190, H - 110], 180, 360, fill=c, width=3)
    if not VERT:
        for x, w, col in ((930, 8, (69, 213, 165, 90)), (968, 34, (69, 213, 165, 235)), (1016, 34, (247, 242, 232, 215))):
            d.polygon([(x, H), (x + w, H), (x + w + k * 520, H - 520), (x + k * 520, H - 520)], fill=col)
    lg = LOGO.resize((280, int(280 * LOGO.height / LOGO.width)), Image.LANCZOS); im.paste(lg, (L, 92), lg)
    f = K(26); t = 'SERIE A'; tw = d.textlength(t, font=f)
    d.rounded_rectangle([RX - tw - 36, 96, RX, 146], radius=25, fill=MINT); d.text((RX - tw - 18, 105), t, font=f, fill=NAVY)
    d.text((L, 240), kicker, font=K(30), fill=MINT)
    d.line([(L, H - 112), (RX, H - 112)], fill=CREAM + (70,), width=2); d.rectangle([L, H - 113, L + 60, H - 110], fill=MINT)
    d.text((L, H - 90), 'calcioallday.it/classifiche', font=K(28), fill=CREAM)
    n = f'{i}/{N}'; d.text((RX - d.textlength(n, font=K(26)), H - 88), n, font=K(26), fill=MINT)
    return im, d

def save(im, name):
    if VERT:
        full = V.fondo('campionato'); full.paste(im, (0, 130)); im = full
        name = name.replace('.jpg', '-916.jpg')
    im.save(os.path.join(OUT, name), quality=92)

def fit(d, t, maxw, s):
    while d.textlength(t, font=T(s)) > maxw: s -= 2
    return s
def title(d, txt, y=300, s=124):
    for ln in wrap(d, txt, T(s), RX - L): d.text((L, y), ln, font=T(s), fill=CREAM); y += int(s * .94)
    return y
def para(d, y, txt, size=38, col=CREAM):
    for ln in wrap(d, txt, B(size), RX - L):
        d.text((L, y), ln, font=B(size), fill=col); y += int(size * 1.45)
    return y
def row(d, y, h, t, a, hgt=120, s0=60):
    d.rounded_rectangle([L, y, RX, y + hgt], radius=16, fill=GREEN)
    ts = 52 if len(t) <= 5 else 44
    tw = d.textlength(t, font=T(ts)); cx = (L + RX) / 2
    mw = (RX - L - 60 - tw - 50) / 2
    s = min(fit(d, h, mw, s0), fit(d, a, mw, s0)); f = T(s)
    d.text((L + 30, y + (hgt - s) / 2 - 4), h, font=f, fill=CREAM)
    d.text((RX - 30 - d.textlength(a, font=f), y + (hgt - s) / 2 - 4), a, font=f, fill=CREAM)
    d.text((cx - tw / 2, y + (hgt - ts) / 2 - 4), t, font=T(ts), fill=MINT)


def lab(d, y, t): d.text((L, y), t, font=K(26), fill=MINT)


def card(d, y, nm, p, sub=None, hgt=112):
    d.rounded_rectangle([L, y, RX, y + hgt], radius=16, fill=CREAM)
    ns = fit(d, nm, RX - L - 300, 56)
    d.text((L + 30, y + (10 if sub else (hgt - ns) / 2 - 4)), nm, font=T(ns), fill=NAVY)
    if sub: d.text((L + 30, y + 72), sub, font=K(25), fill=GREEN)
    pt = f'{p} GOL'; d.text((RX - 30 - d.textlength(pt, font=T(52)), y + (hgt - 52) / 2 - 4), pt, font=T(52), fill=NAVY)
    return y + hgt + 22



def card2(d, y, nm, val, unit, sub=None, hgt=112):
    d.rounded_rectangle([L, y, RX, y + hgt], radius=16, fill=CREAM)
    uw = d.textlength(unit, font=K(24)); vw = d.textlength(val, font=T(64))
    ns = fit(d, nm, RX - L - 90 - vw - uw - 40, 56)
    d.text((L + 30, y + (12 if sub else (hgt - ns) / 2 - 4)), nm, font=T(ns), fill=NAVY)
    if sub: d.text((L + 30, y + 72), sub, font=K(24), fill=GREEN)
    d.text((RX - 30 - uw - 14 - vw, y + (hgt - 64) / 2 - 6), val, font=T(64), fill=NAVY)
    d.text((RX - 30 - uw, y + (hgt - 24) / 2 + 8), unit, font=K(24), fill=GREEN)
    return y + hgt + 20

TS = 104 if not VERT else 96

def pts(d, y, nm, val, sub=None, hgt=112): return card2(d, y, nm, val, 'PUNTO' if val == '1' else 'PUNTI', sub, hgt)

# 1 copertina
im, d = base(1, 'CASA E TRASFERTA DOPO 16 GIORNATE')
y = title(d, 'L\u2019INTER È LA PIÙ FORTE IN CASA, LA LAZIO LONTANO DA ROMA.', s=TS)
y = para(d, y + 40, 'Tutte e due hanno 22 punti su 24 nel loro campo migliore. La Lazio capolista non ha ancora perso né in casa né fuori.', 36) + 36
y = pts(d, y, 'INTER IN CASA', '22', '7 vittorie e 1 pareggio')
y = pts(d, y, 'LAZIO IN TRASFERTA', '22', '7 vittorie e 1 pareggio')
save(im, 'casa-trasferta-1.jpg')

# 2 in casa
im, d = base(2, 'LA CLASSIFICA IN CASA')
y = title(d, 'IL COMO HA PRESO DUE GOL IN SETTE PARTITE CASALINGHE.', s=TS - 10)
y = para(d, y + 40, 'Davanti Inter e Lazio, poi quattro squadre a 19 punti. Il Lecce in casa ha vinto una volta.', 36) + 30
y = pts(d, y, 'INTER', '22', hgt=104)
y = pts(d, y, 'LAZIO', '20', hgt=104)
y = pts(d, y, 'COMO', '19', '7 partite, 2 gol subiti', hgt=104)
y = pts(d, y, 'LECCE', '3', 'ultima in casa', hgt=104)
save(im, 'casa-trasferta-2.jpg')

# 3 in trasferta
im, d = base(3, 'LA CLASSIFICA IN TRASFERTA')
y = title(d, 'IL BOLOGNA FA PIÙ PUNTI FUORI CHE AL DALL\u2019ARA.', s=TS)
y = para(d, y + 40, 'In trasferta il Bologna ne ha raccolti 16, in casa 9. Il Venezia lontano da casa non ha ancora vinto.', 36) + 36
y = pts(d, y, 'LAZIO', '22', '8 partite, nessuna sconfitta')
y = pts(d, y, 'BOLOGNA', '16', '9 punti in casa')
y = pts(d, y, 'VENEZIA', '1', '7 partite, ultimo fuori casa')
save(im, 'casa-trasferta-3.jpg')

# 4 invito
im, d = base(4, 'SEGUICI')
y = title(d, 'LA CLASSIFICA COMPLETA DELLA SERIE A.', s=120 if not VERT else 112) + 60
y = para(d, y, 'Punti, gol fatti e subiti di tutte le venti squadre, aggiornati dopo ogni giornata. Si torna in campo sabato 2 gennaio.') + 70
d.text((L, y), 'TROVI TUTTO SUL SITO', font=T(64), fill=CREAM)
if VERT:
    d.text((L, y + 76), 'calcioallday.it', font=K(36), fill=MINT)
    f = T(44); t = 'LINK IN BIO'; tw = d.textlength(t, font=f)
    d.rounded_rectangle([RX - tw - 72, y + 22, RX, y + 102], radius=40, fill=MINT); d.text((RX - tw - 36, y + 36), t, font=f, fill=NAVY)
else:
    d.text((L, y + 80), 'Classifica della Serie A 2026/27', font=B(32), fill=CREAM)
save(im, 'casa-trasferta-4.jpg')
print('ok', OUT)
