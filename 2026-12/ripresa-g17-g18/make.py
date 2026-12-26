"""La Serie A riparte il 2 gennaio: 17ª e 18ª in sei giorni (rubrica campionato), domenica 27 dicembre 2026.
Dati: calendario e classifica da sito/src/data/real/serie-a.json (26/12, 12:18 UTC); orari confermati da selectra.net (17ª e 18ª, 10/12) e TuttoMercatoWeb (23/12).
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


def card(d, y, nm, p, sub=None, hgt=112):
    d.rounded_rectangle([L, y, RX, y + hgt], radius=16, fill=CREAM)
    ns = fit(d, nm, RX - L - 300, 56)
    d.text((L + 30, y + (10 if sub else (hgt - ns) / 2 - 4)), nm, font=T(ns), fill=NAVY)
    if sub: d.text((L + 30, y + 72), sub, font=K(25), fill=GREEN)
    pt = f'{p} GOL'; d.text((RX - 30 - d.textlength(pt, font=T(52)), y + (hgt - 52) / 2 - 4), pt, font=T(52), fill=NAVY)
    return y + hgt + 22


TS = 112 if not VERT else 104
ROWH = 100

# 1 copertina: le date
im, d = base(1, 'DOPO LA SOSTA DI NATALE')
y = title(d, 'LA SERIE A RIPARTE IL 2 GENNAIO: DUE GIORNATE IN SEI GIORNI.', s=TS)
y = para(d, y + 50, 'Venti partite tra sabato 2 e giovedì 7 gennaio: un turno nel fine settimana, l\u2019altro infrasettimanale.') + 40
for g, dd, sub in (('17ª', 'SAB 2 · DOM 3 GENNAIO', 'cinque partite al giorno'), ('18ª', 'MAR 5 · MER 6 · GIO 7', 'si chiude giovedì sera')):
    d.rounded_rectangle([L, y, RX, y + 130], radius=16, fill=CREAM)
    d.text((L + 30, y + 22), g, font=T(84), fill=NAVY)
    d.text((L + 190, y + 20), dd, font=T(54), fill=NAVY)
    d.text((L + 190, y + 82), sub, font=K(26), fill=GREEN)
    y += 152
save(im, 'ripresa-1.jpg')

# 2 la 17ª
im, d = base(2, '17ª GIORNATA')
y = title(d, 'LA LAZIO CAPOLISTA VA A FIRENZE.', s=TS)
y = para(d, y + 40, 'Lazio 42 punti, Inter 37, Milan 35: le prime tre giocano tutte contro squadre della metà bassa.', 36) + 34
for h, t, a in (('FIORENTINA', 'SAB 15:00', 'LAZIO'), ('MONZA', 'SAB 20:45', 'MILAN'), ('INTER', 'DOM 12:30', 'SASSUOLO'), ('BOLOGNA', 'DOM 20:45', 'JUVENTUS')):
    row(d, y, h, t, a, ROWH, 54); y += ROWH + 18
save(im, 'ripresa-2.jpg')

# 3 la 18ª
im, d = base(3, '18ª GIORNATA')
y = title(d, 'IL 6 GENNAIO C\u2019È LAZIO-INTER.', s=TS)
y = para(d, y + 40, 'Prima contro seconda all\u2019Olimpico, con cinque punti tra le due. Alle 12:30 c\u2019è il derby di Torino.', 36) + 34
for h, t, a in (('MILAN', 'MAR 20:45', 'FIORENTINA'), ('JUVENTUS', 'MER 12:30', 'TORINO'), ('LAZIO', 'MER 20:45', 'INTER'), ('NAPOLI', 'GIO 20:45', 'CAGLIARI')):
    row(d, y, h, t, a, ROWH, 54); y += ROWH + 18
save(im, 'ripresa-3.jpg')

# 4 invito
im, d = base(4, 'SEGUICI')
y = title(d, 'RISULTATI E PAGELLE DOPO OGNI PARTITA.', s=120 if not VERT else 112) + 60
y = para(d, y, 'Dal 2 gennaio sul sito il risultato a fine partita e le pagelle di ogni squadra. Il calendario completo è già online.') + 70
d.text((L, y), 'TROVI TUTTO SUL SITO', font=T(64), fill=CREAM)
if VERT:
    d.text((L, y + 76), 'calcioallday.it', font=K(36), fill=MINT)
    f = T(44); t = 'LINK IN BIO'; tw = d.textlength(t, font=f)
    d.rounded_rectangle([RX - tw - 72, y + 22, RX, y + 102], radius=40, fill=MINT); d.text((RX - tw - 36, y + 36), t, font=f, fill=NAVY)
else:
    d.text((L, y + 80), 'Calendario e classifica della Serie A', font=B(32), fill=CREAM)
save(im, 'ripresa-4.jpg')
print('ok', OUT)
