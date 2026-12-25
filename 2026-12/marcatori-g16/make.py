"""Serie A, i marcatori dopo 16 giornate (rubrica campionato), sabato 26 dicembre 2026.
Dati: scorers, matches e calendario della 17ª da sito/src/data/real/serie-a.json (25/12, 02:44 UTC, 16 giornate complete);
gol confermati da Virgilio Sport (22/12) e Lifestyleblog/API-Football; rigori di Varela da serie-a.json e Lifestyleblog.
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
    d.text((L, H - 90), 'calcioallday.it/statistiche', font=K(28), fill=CREAM)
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


TS = 112 if not VERT else 104
# 1 capocannoniere
im, d = base(1, 'I MARCATORI DOPO 16 GIORNATE' if not VERT else 'MARCATORI DOPO 16 GIORNATE')
y = title(d, 'MALEN DAVANTI A TUTTI, VARELA A UN GOL.', s=TS)
y = para(d, y + 64, 'Il capocannoniere della Serie A gioca nella Roma: 14 gol in 15 partite.') + 40
y = card(d, y, 'MALEN', 14, 'Roma')
y = card(d, y, 'VARELA', 13, 'Monza')
card(d, y, 'KRSTOVIĆ', 11, 'Atalanta')
save(im, 'marcatori-1.jpg')

# 2 Varela e il Monza
im, d = base(2, 'IL CASO MONZA')
y = title(d, 'METÀ DEI GOL DEL MONZA LI HA FATTI VARELA.', s=TS) + 10
f = T(250); t = '13 SU 26'
d.text((L, y), t, font=f, fill=MINT); y += 300
y = para(d, y, 'In sedici partite il Monza ha segnato 26 gol. Varela ne ha messi dentro 13, tre su rigore.') + 20
para(d, y, 'In Serie A nessun altro giocatore pesa così tanto sui gol della sua squadra.', 36)
save(im, 'marcatori-2.jpg')

# 3 Inter
im, d = base(3, 'INTER')
y = title(d, 'L\u2019INTER SEGNA CON TUTTE E TRE LE PUNTE.', s=TS) + (60 if VERT else 40)
y = card(d, y, 'THURAM', 10, 'Inter')
y = card(d, y, 'PIO ESPOSITO', 9, 'Inter')
y = card(d, y, 'LAUTARO MARTÍNEZ', 7, 'Inter')
para(d, y + 30, 'Nessun\u2019altra squadra ha due giocatori con più di sette gol.', 36)
save(im, 'marcatori-3.jpg')

# 4 ripresa e invito
im, d = base(4, 'DOPO LE FESTE')
y = title(d, 'SABATO 2 GENNAIO SI RIPARTE.', s=120 if not VERT else 112) + 70
lab(d, y, 'MALEN CONTRO RAIMONDO (9 GOL)')
row(d, y + 42, 'ROMA', '18:00', 'FROSINONE', 120)
lab(d, y + 200, 'IN SERATA VARELA CONTRO IL MILAN')
row(d, y + 242, 'MONZA', '20:45', 'MILAN', 120)
y += 440
d.text((L, y), 'TROVI TUTTO SUL SITO', font=T(64), fill=CREAM)
if VERT:
    d.text((L, y + 76), 'calcioallday.it', font=K(36), fill=MINT)
    f = T(44); t = 'LINK IN BIO'; tw = d.textlength(t, font=f)
    d.rounded_rectangle([RX - tw - 72, y + 22, RX, y + 102], radius=40, fill=MINT); d.text((RX - tw - 36, y + 36), t, font=f, fill=NAVY)
else:
    d.text((L, y + 80), 'Classifica marcatori completa e statistiche', font=B(32), fill=CREAM)
save(im, 'marcatori-4.jpg')
print('ok', OUT)
