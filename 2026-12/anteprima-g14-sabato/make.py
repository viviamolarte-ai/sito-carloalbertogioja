"""Anteprima sabato 5/12 (rubrica campionato). FORMATO=916 -> versione TikTok 1080x1920 nativa."""
import os, sys
sys.path.insert(0, '/home/claude/sito-carloalbertogioja/tools/promo')
from PIL import Image, ImageDraw
import verticale as V
H0 = '/home/claude/sito-carloalbertogioja/tools/promo'
from PIL import ImageFont
F = lambda n, s: ImageFont.truetype(os.path.join(H0, n), s)
T = lambda s: F('barlow-condensed-800.ttf', s); B = lambda s: F('inter-400.ttf', s); K = lambda s: F('inter-600.ttf', s)
NAVY = (20, 38, 56); MINT = (69, 213, 165); CREAM = (247, 242, 232); GREEN = (36, 75, 61)
VERT = os.environ.get('FORMATO') == '916'
W, H, L = 1080, (1380 if VERT else 1350), 90
R = 150 if VERT else 90
RX = W - R
LOGO = Image.open(os.path.join(H0, 'logo-cream.png'))
N = 5
OUT = 'tiktok' if VERT else '.'
os.makedirs(OUT, exist_ok=True)

def wrap(d, text, font, maxw):
    out, cur = [], ''
    for w in text.split():
        t = (cur + ' ' + w).strip()
        if d.textlength(t, font=font) <= maxw: cur = t
        else: out.append(cur); cur = w
    return out + [cur]

def base(i, kicker):
    im = Image.new('RGB', (W, H), NAVY); d = ImageDraw.Draw(im, 'RGBA'); k = .32; c = (247, 242, 232, 28)
    cy = 150 + (H - 150) * 0.505
    d.rectangle([-40, 150, W + 40, H + 40], outline=c, width=3)
    d.line([(-40, cy), (W + 40, cy)], fill=c, width=3)
    d.ellipse([540 - 190, cy - 190, 540 + 190, cy + 190], outline=c, width=3)
    d.ellipse([540 - 7, cy - 7, 540 + 7, cy + 7], fill=c)
    if not VERT:
        d.rectangle([540 - 330, H - 230, 540 + 330, H + 40], outline=c, width=3)
        d.arc([540 - 190, H - 350, 540 + 190, H - 110], 180, 360, fill=c, width=3)
    for x, w, col in ((930, 8, (69, 213, 165, 90)), (968, 34, (69, 213, 165, 235)), (1016, 34, (247, 242, 232, 215))):
        d.polygon([(x, H), (x + w, H), (x + w + k * 520, H - 520), (x + k * 520, H - 520)], fill=col)
    lg = LOGO.resize((280, int(280 * LOGO.height / LOGO.width)), Image.LANCZOS); im.paste(lg, (L, 92), lg)
    f = K(26); t = 'SERIE A'; tw = d.textlength(t, font=f)
    d.rounded_rectangle([RX - tw - 36, 96, RX, 146], radius=25, fill=MINT); d.text((RX - tw - 18, 105), t, font=f, fill=NAVY)
    d.text((L, 240), kicker, font=K(30), fill=MINT)
    d.line([(L, H - 112), (RX, H - 112)], fill=CREAM + (70,), width=2); d.rectangle([L, H - 113, L + 60, H - 110], fill=MINT)
    d.text((L, H - 90), 'calcioallday.it/risultati', font=K(28), fill=CREAM)
    n = f'{i}/{N}'; NX = RX if VERT else 880; d.text((NX - d.textlength(n, font=K(26)), H - 88), n, font=K(26), fill=MINT)
    return im, d

def save(im, name):
    if VERT:
        full = V.fondo('campionato'); full.paste(im, (0, 130)); im = full
        name = name.replace('.jpg', '-916.jpg')
    im.save(os.path.join(OUT, name), quality=92)

def fit(d, t, maxw, s=60):
    while d.textlength(t, font=T(s)) > maxw: s -= 2
    return T(s)
def row(d, y, h, t, a, hgt=120, s0=60):
    d.rounded_rectangle([L, y, RX, y + hgt], radius=16, fill=GREEN)
    mw = (RX - L - 60 - 170) / 2
    s = min(fit(d, h, mw, s0).size, fit(d, a, mw, s0).size); f = T(s)
    cx = (L + RX) / 2
    d.text((L + 30, y + (hgt - s) / 2 - 4), h, font=f, fill=CREAM)
    d.text((RX - 30 - d.textlength(a, font=f), y + (hgt - s) / 2 - 4), a, font=f, fill=CREAM)
    d.text((cx - d.textlength(t, font=T(52)) / 2, y + (hgt - 52) / 2 - 4), t, font=T(52), fill=MINT)
def para(d, y, txt, size=40, col=CREAM):
    for ln in wrap(d, txt, B(size), RX - L):
        d.text((L, y), ln, font=B(size), fill=col); y += int(size * 1.45)
    return y
def title(d, txt, y=300, s=120):
    for ln in wrap(d, txt, T(s), RX - L): d.text((L, y), ln, font=T(s), fill=CREAM); y += int(s * .97)
    return y
def stat(d, y, big, small, bw=250):
    d.rounded_rectangle([L, y, RX, y + 132], radius=16, fill=CREAM)
    d.text((L + 30, y + 24), big, font=fit(d, big, bw, 80), fill=NAVY)
    x = L + bw + 50
    ls = wrap(d, small, K(28), RX - 30 - x)
    yy = y + 66 - len(ls) * 19
    for ln in ls: d.text((x, yy), ln, font=K(28), fill=GREEN); yy += 38
    return y + 154

# 1 apertura
im, d = base(1, 'SABATO 5 DICEMBRE')
y = title(d, 'IL SABATO DELLA 14ª GIORNATA.', s=104)
y += 60
row(d, y, 'MONZA', '15:00', 'COMO', 130); y += 152
row(d, y, 'FROSINONE', '18:00', 'INTER', 130); y += 152
row(d, y, 'NAPOLI', '20:45', 'LECCE', 130); y += 152
para(d, y + 20, 'In classifica: Inter 32, Como 29, Frosinone 23, Napoli 19, Monza e Lecce 10.', 36, MINT)
save(im, 'anteprima-1.jpg')

def match(i, ora, citta, h, a, tit, stats, chiusa=None):
    im, d = base(i, f'ORE {ora} · {citta}')
    row(d, 300, h, 'OGGI', a, 128)
    y = title(d, tit, 490, 88)
    y += 45
    for b, s in stats: y = stat(d, y, b, s, 290)
    if chiusa: para(d, y + 6, chiusa, 34)
    return im
save(match(2, '15:00', 'MONZA', 'MONZA', 'COMO',
      'A MONZA ARRIVA LA DIFESA MENO BATTUTA.',
      [('10 GOL', 'Subiti dal Como in 13 giornate, come la Lazio: nessuno ne ha presi meno'),
       ('3 V · 3 P', 'Le sei partite del Monza in casa'),
       ('11 GOL', 'Gustavo Varela: più della metà dei 20 segnati dal Monza')]), 'anteprima-2.jpg')
save(match(3, '18:00', 'FROSINONE', 'FROSINONE', 'INTER',
      'SEI VITTORIE SU SETTE ALLO STIRPE.',
      [('19 GOL', 'Segnati dal Frosinone in casa; l’unica sconfitta con la Juventus, alla prima giornata'),
       ('1 SU 6', 'Le sconfitte dell’Inter in trasferta: solo il derby, 3-1 con il Milan'),
       ('8 GOL', 'Antonio Raimondo, il miglior marcatore del Frosinone')]), 'anteprima-3.jpg')
save(match(4, '20:45', 'NAPOLI', 'NAPOLI', 'LECCE',
      'IL LECCE NON VINCE DA SEI GIORNATE.',
      [('3 V · 2 N', 'Il Napoli in casa: una sola sconfitta, 1-2 con il Como'),
       ('1 GOL', 'Segnato dal Napoli nelle ultime due giornate, con Torino e Sassuolo'),
       ('3-0', 'L’ultima vittoria del Lecce, a Udine, alla settima giornata')]), 'anteprima-4.jpg')

# 5 invito al sito
im, d = base(5, 'DOPO IL SABATO')
y = title(d, 'IL RESTO È SUL SITO.', s=110)
y = para(d, y + 30, 'Dalle 15 a fine serata, partita dopo partita.')
y += 50
rows = (('RISULTATI', 'Tabellini e marcatori delle tre partite del sabato'),
        ('CLASSIFICA', 'Aggiornata dopo ogni partita del sabato'),
        ('DOMENICA', 'Quattro partite, alle 15 Lazio-Atalanta'))
if VERT: rows = rows[:2]
for big, small in rows: y = stat(d, y, big, small, 290)
if VERT:   # TikTok: link non cliccabili, si rimanda al sito e al link in bio
    y += 40
    d.text((L, y), 'TROVI TUTTO SUL SITO', font=T(64), fill=CREAM)
    d.text((L, y + 72), 'calcioallday.it', font=K(36), fill=MINT)
    f = T(44); t = 'LINK IN BIO'; tw = d.textlength(t, font=f)
    d.rounded_rectangle([RX - tw - 72, y + 48, RX, y + 128], radius=40, fill=MINT); d.text((RX - tw - 36, y + 62), t, font=f, fill=NAVY)
save(im, 'anteprima-5.jpg')
print('ok', OUT)
