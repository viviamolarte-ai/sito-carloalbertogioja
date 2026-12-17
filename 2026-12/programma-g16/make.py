"""Serie A, 16ª giornata: il programma (rubrica campionato), venerdì 18 dicembre 2026.
Dati: calendario, orari e classifica da sito/src/data/real/serie-a.json (17/12, 02:43 UTC);
date e orari delle 10 partite confermati da FantaMaster (17/12); Supercoppa da inter.it e Sportmediaset (piano, 14/12).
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
N = 6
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


def lab(d, y, t): d.text((L, y), t, font=K(26), fill=MINT)

# 1 apertura
im, d = base(1, '16ª GIORNATA · DA VENERDÌ 18 A DOMENICA 20 DICEMBRE' if not VERT else '16ª GIORNATA · 18-20 DICEMBRE')
y = title(d, 'SABATO SERA C’È ROMA-JUVENTUS.', s=124 if not VERT else 120)
y = para(d, y + 44, 'Prima si gioca Milan-Como. È l’ultimo turno del 2026: si parte venerdì da Frosinone, si finisce domenica a Bergamo.')
lab(d, y + 34, 'TERZA CONTRO QUINTA')
row(d, y + 74, 'MILAN', 'SAB 18:00', 'COMO')
lab(d, y + 236, 'QUARTA CONTRO SETTIMA')
row(d, y + 276, 'ROMA', 'SAB 20:45', 'JUVENTUS')
save(im, 'programma-1.jpg')

# 2 la vetta
im, d = base(2, 'LE PRIME CINQUE E I LORO AVVERSARI')
y = title(d, 'LAZIO A +5 SU INTER E MILAN.', s=118 if not VERT else 112) + 44
for nm, p, m in (('LAZIO', 39, 'Venerdì alle 18:30 a Frosinone'), ('INTER', 34, 'Venerdì alle 20:45 a Lecce'),
                 ('MILAN', 34, 'Sabato alle 18 in casa con il Como'), ('ROMA', 33, 'Sabato alle 20:45 in casa con la Juventus'),
                 ('COMO', 32, 'Sabato alle 18 sul campo del Milan')):
    d.rounded_rectangle([L, y, RX, y + 112], radius=16, fill=CREAM)
    d.text((L + 30, y + 10), nm, font=T(56), fill=NAVY)
    d.text((L + 30, y + 72), m, font=K(25), fill=GREEN)
    pt = f'{p} PUNTI'; d.text((RX - 30 - d.textlength(pt, font=T(52)), y + 26), pt, font=T(52), fill=NAVY)
    y += 128
save(im, 'programma-2.jpg')

# 3 venerdì
im, d = base(3, 'VENERDÌ 18 DICEMBRE')
y = title(d, 'PRIMA CONTRO SESTA ALLO STIRPE.', s=120 if not VERT else 112) + 44
row(d, y, 'FROSINONE', '18:30', 'LAZIO', 130)
y = para(d, y + 152, 'La Lazio non ha ancora perso. Il Frosinone in casa ha perso una partita su otto, la prima, con la Juventus.', 36) + 40
row(d, y, 'LECCE', '20:45', 'INTER', 130)
para(d, y + 152, 'L’Inter ha il miglior attacco, 43 gol. Il Lecce ne ha segnati 14.', 36)
save(im, 'programma-3.jpg')

def day(i, kicker, tit, ms, extra, s, hgt, step, es=36):
    im, d = base(i, kicker); y = title(d, tit, s=s) + 46
    for h, t, a in ms: row(d, y, h, t, a, hgt); y += step
    para(d, y + 14, extra, es); return im
save(day(4, 'SABATO 19 DICEMBRE', 'MILAN E COMO A DUE PUNTI.', [('SASSUOLO', '15:00', 'PARMA'), ('MILAN', '18:00', 'COMO'), ('ROMA', '20:45', 'JUVENTUS')],
  'Il Sassuolo è diciassettesimo, il Parma è diciottesimo con un punto in meno.', 126 if not VERT else 120, 140, 164, 38), 'programma-4.jpg')
save(day(5, 'DOMENICA 20 DICEMBRE', 'CINQUE PARTITE DA PRANZO A SERA.', [('FIORENTINA', '12:30', 'BOLOGNA'), ('TORINO', '15:00', 'CAGLIARI'), ('VENEZIA', '15:00', 'MONZA'), ('GENOA', '18:00', 'UDINESE'), ('ATALANTA', '20:45', 'NAPOLI')],
  'L’Udinese è ultima con 9 punti.', 104, 108, 122), 'programma-5.jpg')

# 6 dopo e invito
im, d = base(6, 'DOPO LA 16ª GIORNATA')
y = title(d, 'LA SERIE A RIPARTE IL 2 GENNAIO.', s=120 if not VERT else 112) + 40
lab(d, y, 'PRIMA, LA SUPERCOPPA A SAN SIRO')
row(d, y + 42, 'INTER', 'MAR 22 · 21:00', 'LAZIO', 120)
lab(d, y + 200, 'POI LA 17ª GIORNATA, SI COMINCIA CON')
row(d, y + 242, 'CAGLIARI', '2 GENNAIO', 'GENOA', 120)
y += 410
d.text((L, y), 'TROVI TUTTO SUL SITO', font=T(64), fill=CREAM)
if VERT:
    d.text((L, y + 76), 'calcioallday.it', font=K(36), fill=MINT)
    f = T(44); t = 'LINK IN BIO'; tw = d.textlength(t, font=f)
    d.rounded_rectangle([RX - tw - 72, y + 22, RX, y + 102], radius=40, fill=MINT); d.text((RX - tw - 36, y + 36), t, font=f, fill=NAVY)
else:
    d.text((L, y + 80), 'Risultati, classifica e pagelle di tutte le partite', font=B(32), fill=CREAM)
save(im, 'programma-6.jpg')
print('ok', OUT)
