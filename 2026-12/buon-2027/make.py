"""Buon 2027 da CalcioAllDay (rubrica campionato), giovedì 31 dicembre 2026.
Dati: serie-a.json (17ª il 2-3 gennaio, Cagliari-Genoa sab 2/1 11:30 UTC = 12:30). Niente numeri (piano, p119).
Foto: archivio social/foto del repo calcioallday, prima squadra citata (Cagliari): Unipol Domus, credito sulla slide.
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
N = 3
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
    d.text((L, H - 90), 'calcioallday.it', font=K(28), fill=CREAM)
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
    pt = f'{p} PUNTI'; d.text((RX - 30 - d.textlength(pt, font=T(52)), y + (hgt - 52) / 2 - 4), pt, font=T(52), fill=NAVY)
    return y + hgt + 22


def num(d, y, n, txt, hgt=124):
    d.rounded_rectangle([L, y, RX, y + hgt], radius=16, fill=CREAM)
    d.text((L + 30, y + (hgt - 76) / 2 - 6), n, font=T(76), fill=NAVY)
    nx = L + 60 + d.textlength(n, font=T(76))
    ls = wrap(d, txt, K(30), RX - 30 - nx)
    ty = y + (hgt - len(ls) * 40) / 2
    for ln in ls: d.text((nx, ty), ln, font=K(30), fill=GREEN); ty += 40
    return y + hgt + 22


# foto (regola di Carlo del 30/12): prima squadra citata nel post = Cagliari -> Unipol Domus
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'calcioallday', 'social', 'foto', 'tools'))
import json, foto_post
FH = 560
FOTO_JSON = os.path.join(HERE, 'foto.json')
if os.path.exists(FOTO_JSON):   # stessa foto e stesso filtro nelle due versioni (4:5 e 9:16)
    fi = json.load(open(FOTO_JSON)); FILTRO = fi['filtro']
else:
    FILTRO = 'auto'
fimg, cred, finfo = foto_post.foto_per_post([], ['cagliari'], W, FH, NAVY, filtro=FILTRO, sfumatura=0.5, nota='buon 2027 31/12')
json.dump(dict(finfo, credito=cred), open(FOTO_JSON, 'w'), ensure_ascii=False, indent=1)
from PIL import ImageFont as _IF
csz = 18
while csz > 12 and _IF.load_default(size=csz).getlength(cred) + 10 > FH - 40: csz -= 1
fimg = foto_post.credito_verticale(fimg, cred, x=(925 - (csz + 10)) if VERT else None, y=20, colore=(247, 242, 232, 210), size=csz)

# 1 auguri
im, d = base(1, '')
im.paste(fimg, (0, 170)); d = ImageDraw.Draw(im, 'RGBA')
lg = LOGO.resize((280, int(280 * LOGO.height / LOGO.width)), Image.LANCZOS)
d.rectangle([0, 60, W, 170], fill=NAVY); im.paste(lg, (L, 92), lg)
f = K(26); t = 'SERIE A'; tw = d.textlength(t, font=f)
d.rounded_rectangle([RX - tw - 36, 96, RX, 146], radius=25, fill=MINT); d.text((RX - tw - 18, 105), t, font=f, fill=NAVY)
y0 = 170 + FH - 70
d.text((L, y0), 'GIOVEDÌ 31 DICEMBRE', font=K(30), fill=MINT)
y = title(d, 'BUON 2027 DA CALCIOALLDAY.', y=y0 + 56, s=128 if not VERT else 116)
y = para(d, y + 34, 'Grazie a chi ci ha letto nel 2026. Sabato la Serie A torna in campo.', 38)
save(im, 'auguri-1.jpg')

# 2 le rubriche
im, d = base(2, 'NEL 2027 SU CALCIOALLDAY')
y = title(d, 'COSA TROVI OGNI SETTIMANA.', s=100 if not VERT else 92) + 40
def rub(d, y, quando, cosa, hgt=140):
    d.rounded_rectangle([L, y, RX, y + hgt], radius=16, fill=CREAM)
    d.text((L + 30, y + 22), quando, font=T(52), fill=NAVY)
    ty = y + 84
    for ln in wrap(d, cosa, K(29), RX - L - 60)[:2]: d.text((L + 30, ty), ln, font=K(29), fill=GREEN); ty += 38
    return y + hgt + 18
y = rub(d, y, 'OGNI MATTINA', 'Un articolo nuovo sul sito')
y = rub(d, y, 'DOPO OGNI GIORNATA', 'Le pagelle di tutte le partite e la Top 11')
y = rub(d, y, 'IL MARTEDÌ SERA', 'Amarcord: una partita del passato legata a quelle della settimana', 172)
y = rub(d, y, 'A METÀ SETTIMANA', 'Fantacalcio: bonus, squalificati e chi arriva in forma')
save(im, 'auguri-2.jpg')

# 3 appuntamento
im, d = base(3, 'SABATO 2 GENNAIO · 17ª GIORNATA')
y = title(d, 'SI RIPARTE DA CAGLIARI.', s=124 if not VERT else 112) + 50
row(d, y, 'CAGLIARI', '12:30', 'GENOA', hgt=130)
y += 130 + 50
y = para(d, y, 'La 17ª giornata va avanti fino a domenica sera, con risultato e pagelle dopo ogni partita.', 38)
y += 80
d.text((L, y), 'TROVI TUTTO SUL SITO', font=T(64), fill=CREAM)
if VERT:
    d.text((L, y + 76), 'calcioallday.it', font=K(36), fill=MINT)
    f = T(44); t = 'LINK IN BIO'; tw = d.textlength(t, font=f)
    d.rounded_rectangle([RX - tw - 72, y + 22, RX, y + 102], radius=40, fill=MINT); d.text((RX - tw - 36, y + 36), t, font=f, fill=NAVY)
else:
    d.text((L, y + 80), 'Risultati, pagelle e articoli', font=B(32), fill=CREAM)
save(im, 'auguri-3.jpg')
print('ok', OUT, finfo.get('filtro'), cred)
