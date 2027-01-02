"""Anteprima della domenica della 17ª giornata (rubrica campionato), domenica 3 gennaio 2027 (p127).
Dati: serie-a.json (2/1, 15:24 UTC, 16 giornate per le squadre di domenica); orari da Sky Sport (31/12), Calciomercato (2/1) e inter.it;
Calabro allenatore del Lecce da Corriere dello Sport e Italpress (26/12).
Foto: archivio social/foto, prima squadra citata nella copertina (Inter), credito sulla slide.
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
import random; random.seed('anteprima-g17-domenica')
fimg, cred, finfo = foto_post.foto_per_post([], ['inter'], W, FH, NAVY, filtro=FILTRO, sfumatura=0.5, nota='anteprima g17 domenica 3/1')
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
d.text((L, y0), 'DOMENICA 3 GENNAIO · 17ª GIORNATA', font=K(30), fill=MINT)
y = title(d, 'INTER E COMO, MAI BATTUTE IN CASA.', y=y0 + 56, s=104 if not VERT else 92)
y = para(d, y + 24, 'Giocano tutte e due davanti ai loro tifosi, contro Sassuolo e Lecce.', 36 if not VERT else 33)
y = para(d, y + 14, 'Cinque partite, dalle 12:30 alle 20:45.', 32 if not VERT else 30, MINT)
save(im, 'anteprima-1.jpg')


def match(i, ora, citta, h, a, tit, stats):
    im, d = base(i, f'ORE {ora} · {citta}')
    row(d, 300, h, ora, a, hgt=124, s0=58)
    y = title(d, tit, 470, 84 if not VERT else 80) + 40
    for b, s in stats: y = stat(d, y, b, s, 270, 124)
    return im

save(match(2, '12:30', 'MILANO', 'INTER', 'SASSUOLO', 'L’INTER HA SEGNATO 20 GOL NELLE ULTIME CINQUE.',
      [('7 V · 1 N', 'L’Inter a San Siro in campionato, con 26 gol fatti'),
       ('12 SUBITI', 'Nelle stesse partite: 4-4 a Bergamo e a Frosinone, 3-3 col Torino'),
       ('1 V · 6 P', 'Il Sassuolo in trasferta, con 8 gol segnati in otto partite')]), 'anteprima-2.jpg')

# 3 le due delle 15
im, d = base(3, 'ORE 15:00 · COMO E UDINE')
y = title(d, 'LE PARTITE DELLE 15.', s=100 if not VERT else 92) + 30
row(d, y, 'COMO', '15:00', 'LECCE', hgt=108, s0=54); y += 108 + 16
y = stat(d, y, '2 GOL', 'Quelli subiti dal Como nelle sette partite in casa', 270, 100)
y = stat(d, y, 'CALABRO', 'Esordio sulla panchina del Lecce per Antonio Calabro', 270, 100)
y += 18
row(d, y, 'UDINESE', '15:00', 'ATALANTA', hgt=108, s0=54); y += 108 + 16
y = stat(d, y, '1 VITTORIA', 'L’Udinese in casa: otto partite, sei sconfitte', 270, 100)
y = stat(d, y, '11 GOL', 'Nikola Krstović, più di un terzo dei 30 dell’Atalanta', 270, 100)
save(im, 'anteprima-3.jpg')

save(match(4, '18:00', 'PARMA', 'PARMA', 'NAPOLI', 'IL NAPOLI DI ALLEGRI HA PAREGGIATO SEI VOLTE.',
      [('21 PUNTI', 'Il Napoli dopo 16 partite: 5 vittorie, 6 pareggi, 5 sconfitte'),
       ('6 GOL', 'Quelli del Parma nelle otto partite giocate al Tardini'),
       ('5 GOL', 'Scott McTominay, il miglior marcatore del Napoli')]), 'anteprima-4.jpg')

save(match(5, '20:45', 'BOLOGNA', 'BOLOGNA', 'JUVENTUS', 'BOLOGNA-JUVENTUS CHIUDE LA 17ª GIORNATA.',
      [('2 PUNTI', 'La distanza in classifica: Juventus 27, Bologna 25'),
       ('5 V FUORI', 'Il Bologna vince più in trasferta: al Dall’Ara due vittorie in sette partite'),
       ('3 V · 3 P', 'La Juventus in trasferta, con due pareggi in otto partite')]), 'anteprima-5.jpg')

# 6 chiusura
im, d = base(6, 'DOPO LE PARTITE')
tt = 'SEGUI LA DOMENICA CON NOI.'
y = title(d, tt, s=fit(d, tt, RX - L, 104))
y = para(d, y + 30, 'Risultati in diretta dopo le partite e pagelle su calcioallday.it.')
y += 40
rows = (('RISULTATI', 'Marcatori e tabellini delle cinque partite'),
        ('PAGELLE', 'I voti della redazione a fine partita'),
        ('CLASSIFICA', 'Come si chiude la 17ª, prima del turno di martedì'))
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
