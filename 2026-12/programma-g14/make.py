"""Serie A, 14ª giornata: il programma (rubrica campionato), venerdì 4 dicembre 2026.
Dati: calendario, orari e classifica da sito/src/data/real/serie-a.json (3/12, 16:11 UTC);
orari confermati da Quotidiano Sportivo (3/12, «Serie A, 14ª giornata: probabili formazioni, orari»).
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
N = 5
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
    d.text((L, H - 90), 'calcioallday.it/risultati', font=K(28), fill=CREAM)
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

# 1 apertura
im, d = base(1, '14ª GIORNATA · DA VENERDÌ 4 A LUNEDÌ 7 DICEMBRE')
y = title(d, 'LA ROMA APRE A BOLOGNA.', s=132 if not VERT else 120)
y = para(d, y + 64, 'La seconda in classifica gioca per prima: venerdì sera al Dall’Ara, due giorni prima della capolista.')
d.text((L, y + 40), 'APRE LA GIORNATA', font=K(26), fill=MINT)
row(d, y + 80, 'BOLOGNA', 'VEN 20:45', 'ROMA')
d.text((L, y + 250), 'LA PARTITA DI DOMENICA POMERIGGIO', font=K(26), fill=MINT)
row(d, y + 290, 'LAZIO', 'DOM 15:00', 'ATALANTA')
save(im, 'programma-1.jpg')

# 2 la vetta
im, d = base(2, 'LE PRIME QUATTRO E I LORO AVVERSARI')
y = title(d, 'LA VETTA, PARTITA PER PARTITA.', s=112)
y += 40
for nm, p, m in (('LAZIO', 35, 'Domenica in casa con l’Atalanta'), ('ROMA', 33, 'Venerdì sul campo del Bologna'),
                 ('INTER', 32, 'Sabato a Frosinone, contro la sesta'), ('MILAN', 30, 'Domenica sera in casa con il Parma')):
    d.rounded_rectangle([L, y, RX, y + 112], radius=16, fill=CREAM)
    d.text((L + 30, y + 14), nm, font=T(56), fill=NAVY)
    d.text((L + 30, y + 74), m, font=K(25), fill=GREEN)
    pt = f'{p} PUNTI'; d.text((RX - 30 - d.textlength(pt, font=T(52)), y + 30), pt, font=T(52), fill=NAVY)
    y += 128
para(d, y + 14, 'Il Como, quinto, va a Monza sabato alle 15.', 36)
save(im, 'programma-2.jpg')

def day(i, kicker, tit, ms, extra=None, s=120):
    im, d = base(i, kicker)
    y = title(d, tit, s=s)
    y += 50
    hgt, step = (140, 164) if len(ms) <= 3 else (120, 140)
    for h, t, a in ms: row(d, y, h, t, a, hgt); y += step
    if extra: para(d, y + 20, extra, 38)
    return im
save(day(3, 'SABATO 5 DICEMBRE', 'L’INTER SUL CAMPO DELLA SESTA.', [('MONZA', '15:00', 'COMO'), ('FROSINONE', '18:00', 'INTER'), ('NAPOLI', '20:45', 'LECCE')]), 'programma-3.jpg')
save(day(4, 'DOMENICA 6 DICEMBRE', 'DOMENICA, QUATTRO PARTITE.', [('GENOA', '12:30', 'TORINO'), ('LAZIO', '15:00', 'ATALANTA'), ('JUVENTUS', '18:00', 'UDINESE'), ('MILAN', '20:45', 'PARMA')]), 'programma-4.jpg')
if not VERT:
    save(day(5, 'LUNEDÌ 7 DICEMBRE', 'LUNEDÌ SI GIOCA IN CODA.', [('VENEZIA', '18:30', 'SASSUOLO'), ('FIORENTINA', '20:45', 'CAGLIARI')],
            'Il Venezia è ultimo, Sassuolo e Fiorentina sono a quota 9. Risultati e classifica aggiornati partita dopo partita su calcioallday.it.'), 'programma-5.jpg')
else:   # TikTok: link non cliccabili, si rimanda al sito e al link in bio
    im = day(5, 'LUNEDÌ 7 DICEMBRE', 'LUNEDÌ SI GIOCA IN CODA.', [('VENEZIA', '18:30', 'SASSUOLO'), ('FIORENTINA', '20:45', 'CAGLIARI')],
             'Il Venezia è ultimo, Sassuolo e Fiorentina sono a quota 9.')
    d = ImageDraw.Draw(im, 'RGBA'); y = 1040
    d.text((L, y), 'TROVI TUTTO SUL SITO', font=T(64), fill=CREAM)
    d.text((L, y + 72), 'calcioallday.it', font=K(36), fill=MINT)
    f = T(44); t = 'LINK IN BIO'; tw = d.textlength(t, font=f)
    d.rounded_rectangle([RX - tw - 72, y + 48, RX, y + 128], radius=40, fill=MINT); d.text((RX - tw - 36, y + 62), t, font=f, fill=NAVY)
    save(im, 'programma-5.jpg')
print('ok', OUT)
