"""Anteprima del sabato della 17ª giornata (rubrica campionato), sabato 2 gennaio 2027 (p124).
Dati: serie-a.json (1/1, 3:05 UTC, 16 giornate); orari confermati (p121/p122); tre ko della Roma da TMW, TSZ e Calciomercato;
Milan imbattuto in 8 trasferte e 13 gol di Varela da Calciomercato e serie-a.json.
Foto: archivio social/foto, prima squadra citata nella copertina (Lazio): Olimpico, credito sulla slide.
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


# foto (regola di Carlo del 30/12): prima squadra citata nella copertina = Lazio -> Olimpico
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'calcioallday', 'social', 'foto', 'tools'))
import json, foto_post
FH = 560
FOTO_JSON = os.path.join(HERE, 'foto.json')
if os.path.exists(FOTO_JSON):
    fi = json.load(open(FOTO_JSON)); FILTRO = fi['filtro']
else:
    FILTRO = 'auto'
fimg, cred, finfo = foto_post.foto_per_post([], ['lazio'], W, FH, NAVY, filtro=FILTRO, sfumatura=0.5, nota='anteprima g17 sabato 2/1')
json.dump(dict(finfo, credito=cred), open(FOTO_JSON, 'w'), ensure_ascii=False, indent=1)
from PIL import ImageFont as _IF
csz = 18
while csz > 12 and _IF.load_default(size=csz).getlength(cred) + 10 > FH - 40: csz -= 1
fimg = foto_post.credito_verticale(fimg, cred, x=(925 - (csz + 10)) if VERT else None, y=20, colore=(247, 242, 232, 210), size=csz)


def stat(d, y, big, small, bw=250, hgt=116):
    d.rounded_rectangle([L, y, RX, y + hgt], radius=16, fill=CREAM)
    bs = fit(d, big, bw, 70)
    d.text((L + 30, y + (hgt - bs) / 2 - 6), big, font=T(bs), fill=NAVY)
    x = L + bw + 50
    ls = wrap(d, small, K(28), RX - 30 - x)
    yy = y + hgt / 2 - len(ls) * 19
    for ln in ls: d.text((x, yy), ln, font=K(28), fill=GREEN); yy += 38
    return y + hgt + 18


# 1 copertina
im, d = base(1, '')
im.paste(fimg, (0, 170)); d = ImageDraw.Draw(im, 'RGBA')
lg = LOGO.resize((280, int(280 * LOGO.height / LOGO.width)), Image.LANCZOS)
d.rectangle([0, 60, W, 170], fill=NAVY); im.paste(lg, (L, 92), lg)
f = K(26); t = 'SERIE A'; tw = d.textlength(t, font=f)
d.rounded_rectangle([RX - tw - 36, 96, RX, 146], radius=25, fill=MINT); d.text((RX - tw - 18, 105), t, font=f, fill=NAVY)
y0 = 170 + FH - 70
d.text((L, y0), 'SABATO 2 GENNAIO · 17ª GIORNATA', font=K(30), fill=MINT)
y = title(d, 'LAZIO E MILAN, OGGI IN TRASFERTA.', y=y0 + 56, s=104 if not VERT else 92)
y = para(d, y + 24, 'Sono le sole squadre della Serie A che fuori casa non hanno ancora perso.', 36 if not VERT else 33)
y = para(d, y + 14, 'Cinque partite, dalle 12:30 alle 20:45.', 32 if not VERT else 30, MINT)
save(im, 'anteprima-1.jpg')


def match(i, ora, citta, h, a, tit, stats):
    im, d = base(i, f'ORE {ora} · {citta}')
    row(d, 300, h, ora, a, hgt=124, s0=58)
    y = title(d, tit, 470, 84 if not VERT else 80) + 40
    for b, s in stats: y = stat(d, y, b, s, 270, 124)
    return im

save(match(2, '12:30', 'CAGLIARI', 'CAGLIARI', 'GENOA', 'APRONO LA GIORNATA DUE SQUADRE A 17 PUNTI.',
      [('3 GOL', 'Quelli del Cagliari nelle sette partite giocate in casa'),
       ('2 V · 5 P', 'Il Genoa in trasferta: l’ultima vittoria è il 2-0 a Reggio Emilia'),
       ('5 · 2 · 9', 'Vittorie, pareggi e sconfitte: lo stesso bilancio per tutte e due')]), 'anteprima-2.jpg')

# 3 le due delle 15
im, d = base(3, 'ORE 15:00 · FIRENZE E TORINO')
y = title(d, 'LE PARTITE DELLE 15.', s=100 if not VERT else 92) + 30
row(d, y, 'FIORENTINA', '15:00', 'LAZIO', hgt=108, s0=54); y += 108 + 16
y = stat(d, y, '1 VITTORIA', 'La Fiorentina al Franchi, in otto partite', 270, 100)
y = stat(d, y, '7 V · 1 N', 'La Lazio in trasferta, con 23 gol segnati', 270, 100)
y += 18
row(d, y, 'TORINO', '15:00', 'VENEZIA', hgt=108, s0=54); y += 108 + 16
y = stat(d, y, '0 VITTORIE', 'Il Venezia lontano da casa: un pareggio e sei sconfitte', 270, 100)
y = stat(d, y, '3 GOL', 'Quelli del Venezia nelle sette trasferte', 270, 100)
save(im, 'anteprima-3.jpg')

save(match(4, '18:00', 'ROMA', 'ROMA', 'FROSINONE', 'LA ROMA HA PERSO LE ULTIME TRE.',
      [('0-1 · 1-2 · 0-3', 'Con Bologna, Lazio e Juventus, prima della sosta'),
       ('6 SU 8', 'Le partite vinte dalla Roma all’Olimpico'),
       ('37 GOL', 'Quelli del Frosinone, settimo a sei punti dalla Roma')]), 'anteprima-4.jpg')

save(match(5, '20:45', 'MONZA', 'MONZA', 'MILAN', 'IL MILAN, TERZO CON 35 PUNTI, GIOCA A MONZA.',
      [('4 V · 4 N', 'Il Milan nelle otto trasferte di campionato'),
       ('13 GOL', 'Gustavo Varela, metà dei 26 segnati dal Monza'),
       ('4 V · 3 P', 'Il Monza in casa, dove non ha mai pareggiato')]), 'anteprima-5.jpg')

# 6 chiusura
im, d = base(6, 'DOPO LE PARTITE')
tt = 'SEGUI IL SABATO CON NOI.'
y = title(d, tt, s=fit(d, tt, RX - L, 104))
y = para(d, y + 30, 'Risultati in diretta dopo le partite e pagelle su calcioallday.it.')
y += 40
rows = (('RISULTATI', 'Marcatori e tabellini delle cinque partite'),
        ('PAGELLE', 'I voti della redazione a fine partita'),
        ('CLASSIFICA', 'Come cambia dopo il sabato, prima delle partite di domenica'))
if VERT: rows = rows[:2]
for big, small in rows: y = stat(d, y, big, small, 290, 124)
if VERT:
    y += 40
    d.text((L, y), 'TROVI TUTTO SUL SITO', font=T(64), fill=CREAM)
    d.text((L, y + 72), 'calcioallday.it', font=K(36), fill=MINT)
    f = T(44); t = 'LINK IN BIO'; tw = d.textlength(t, font=f)
    d.rounded_rectangle([RX - tw - 72, y + 48, RX, y + 128], radius=40, fill=MINT); d.text((RX - tw - 36, y + 62), t, font=f, fill=NAVY)
save(im, 'anteprima-6.jpg')
print('ok', OUT, finfo.get('filtro'), cred)
