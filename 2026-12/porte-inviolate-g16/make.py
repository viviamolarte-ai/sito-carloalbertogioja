"""Serie A, le porte inviolate dopo 16 giornate (rubrica campionato), lunedì 28 dicembre 2026.
Dati: punteggi delle 160 partite e classifica da sito/src/data/real/serie-a.json (27/12, 12:32 UTC), calcolo nostro;
confermati da Corriere dello Sport e Football Italia (25/12, Vicario 8, Roma 7), Sky Sport (25/12, gol subiti), Tutto Fantacalcio (26/12, clean sheet per portiere).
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

TS = 108 if not VERT else 100

# 1 copertina
im, d = base(1, 'PORTE INVIOLATE DOPO 16 GIORNATE')
y = title(d, 'LA JUVENTUS NON HA PRESO GOL IN OTTO PARTITE SU SEDICI.', s=TS)
y = para(d, y + 40, 'Nessuna squadra ha fatto meglio. In porta c\u2019era sempre Vicario, titolare in tutte e 16 le giornate.', 36) + 36
y = card2(d, y, 'JUVENTUS', '8', 'PARTITE')
y = card2(d, y, 'ROMA', '7', 'PARTITE')
y = card2(d, y, 'ALTRE SEI SQUADRE', '5', 'PARTITE', 'Como, Lazio, Milan, Napoli, Cagliari, Inter')
save(im, 'porte-1.jpg')

# 2 difese meno battute
im, d = base(2, 'GOL SUBITI')
y = title(d, 'IL COMO HA LA DIFESA MENO BATTUTA.', s=TS)
y = para(d, y + 40, 'Como e Lazio sono le sole squadre che in questa stagione non hanno mai preso più di due gol nella stessa partita.', 36) + 36
y = card2(d, y, 'COMO', '14', 'GOL SUBITI')
y = card2(d, y, 'LAZIO', '15', 'GOL SUBITI')
y = card2(d, y, 'MILAN', '16', 'GOL SUBITI')
save(im, 'porte-2.jpg')

# 3 Fiorentina
im, d = base(3, 'L\u2019ECCEZIONE')
y = title(d, 'LA FIORENTINA HA SEMPRE SUBITO ALMENO UN GOL.', s=TS)
y = para(d, y + 40, 'È l\u2019unica squadra della Serie A senza una partita a porta inviolata. L\u2019Inter, seconda in classifica, ha preso dieci gol più della Lazio capolista.', 36) + 36
y = card2(d, y, 'FIORENTINA', '34', 'GOL SUBITI', '0 partite senza gol subiti')
y = card2(d, y, 'INTER', '25', 'GOL SUBITI', '5 partite senza gol subiti')
save(im, 'porte-3.jpg')

# 4 invito
im, d = base(4, 'SEGUICI')
y = title(d, 'PUNTI E GOL DI TUTTE LE VENTI SQUADRE.', s=120 if not VERT else 112) + 60
y = para(d, y, 'La classifica completa, con gol fatti e subiti, si aggiorna dopo ogni giornata. Si torna in campo sabato 2 gennaio.') + 70
d.text((L, y), 'TROVI TUTTO SUL SITO', font=T(64), fill=CREAM)
if VERT:
    d.text((L, y + 76), 'calcioallday.it', font=K(36), fill=MINT)
    f = T(44); t = 'LINK IN BIO'; tw = d.textlength(t, font=f)
    d.rounded_rectangle([RX - tw - 72, y + 22, RX, y + 102], radius=40, fill=MINT); d.text((RX - tw - 36, y + 36), t, font=f, fill=NAVY)
else:
    d.text((L, y + 80), 'Classifica della Serie A 2026/27', font=B(32), fill=CREAM)
save(im, 'porte-4.jpg')
print('ok', OUT)
