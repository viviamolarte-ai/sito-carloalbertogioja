"""Fantacalcio, i bonus della 13ª giornata (rubrica fantacalcio).
Dati: sito/src/data/editorial/eventi/giornata-13.json (gol e assist) e ruoli da serie-a.json.
FORMATO=916 -> versione TikTok 1080x1920 nativa (contenuti 1080x1380 incollati a y=130)."""
import os, sys
H0 = '/home/claude/scs/tools/promo'
sys.path.insert(0, H0)
from PIL import Image, ImageDraw, ImageFont
import verticale as V
F = lambda n, s: ImageFont.truetype(os.path.join(H0, n), s)
T = lambda s: F('barlow-condensed-800.ttf', s); B = lambda s: F('inter-400.ttf', s); K = lambda s: F('inter-600.ttf', s)
NAVY = (20, 38, 56); MINT = (69, 213, 165); CREAM = (247, 242, 232); GREEN = (36, 75, 61); TERRA = (174, 81, 69)
VERT = os.environ.get('FORMATO') == '916'
W, H, L = 1080, (1380 if VERT else 1350), 90
RX = 930 if VERT else W - L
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
    im = Image.new('RGB', (W, H), GREEN); d = ImageDraw.Draw(im, 'RGBA')
    for x in range(0, W, 54): d.line([(x, 0), (x, H)], fill=(247, 242, 232, 14), width=1)
    for y in range(0, H, 54): d.line([(0, y), (W, y)], fill=(247, 242, 232, 14), width=1)
    d.rectangle([0, 0, 22, H], fill=MINT)
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); ld = ImageDraw.Draw(lay)
    for txt, x, y, sz in (('+3', 700, 150, 420), ('+1', 40, H - 420, 300)):
        ld.text((x, y), txt, font=T(sz), fill=(0, 0, 0, 0), stroke_width=3, stroke_fill=(247, 242, 232, 34))
    im.paste(lay, (0, 0), lay); d = ImageDraw.Draw(im, 'RGBA')
    lg = LOGO.resize((280, int(280 * LOGO.height / LOGO.width)), Image.LANCZOS); im.paste(lg, (L, 92), lg)
    f = K(26); t = 'FANTACALCIO'; tw = d.textlength(t, font=f)
    d.rounded_rectangle([RX - tw - 36, 96, RX, 146], radius=25, fill=MINT); d.text((RX - tw - 18, 105), t, font=f, fill=NAVY)
    d.text((L, 240), kicker, font=K(30), fill=MINT)
    d.line([(L, H - 112), (RX, H - 112)], fill=CREAM + (70,), width=2); d.rectangle([L, H - 113, L + 60, H - 110], fill=MINT)
    d.text((L, H - 90), 'calcioallday.it/fantacalcio', font=K(28), fill=CREAM)
    n = f'{i}/{N}'; d.text((RX - d.textlength(n, font=K(26)), H - 88), n, font=K(26), fill=MINT)
    return im, d

def save(im, name):
    if VERT:
        full = V.fondo('fantacalcio'); full.paste(im, (0, 130)); im = full
        name = name.replace('.jpg', '-916.jpg')
    im.save(os.path.join(OUT, name), quality=92)

def title(d, txt, y=300, s=112):
    for ln in wrap(d, txt, T(s), RX - L): d.text((L, y), ln, font=T(s), fill=CREAM); y += int(s * .97)
    return y
def para(d, y, txt, size=38, col=CREAM):
    for ln in wrap(d, txt, B(size), RX - L):
        d.text((L, y), ln, font=B(size), fill=col); y += int(size * 1.45)
    return y
def fit(d, t, maxw, s, fn=T):
    while d.textlength(t, font=fn(s)) > maxw: s -= 2
    return fn(s)
def card(d, y, nome, sotto, bonus, cosa, hgt=140):
    d.rounded_rectangle([L, y, RX, y + hgt], radius=18, fill=CREAM)
    bw = 190; bx = RX - 24 - bw
    d.rounded_rectangle([bx, y + 18, RX - 24, y + hgt - 18], radius=20, fill=NAVY)
    fb = T(64); d.text((bx + bw / 2 - d.textlength(bonus, font=fb) / 2, y + 22), bonus, font=fb, fill=MINT)
    fc = fit(d, cosa, bw - 20, 22, K); d.text((bx + bw / 2 - d.textlength(cosa, font=fc) / 2, y + hgt - 52), cosa, font=fc, fill=CREAM)
    mw = bx - L - 50
    d.text((L + 28, y + 18), nome, font=fit(d, nome, mw, 58), fill=NAVY)
    d.text((L + 28, y + 90), sotto, font=fit(d, sotto, mw, 26, K), fill=GREEN)
    return y + hgt + 18

# 1 copertina: il migliore per reparto
im, d = base(1, 'BONUS DELLA 13ª GIORNATA')
y = title(d, 'IL BONUS PIÙ ALTO, REPARTO PER REPARTO.', s=104)
y = para(d, y + 24, 'Regolamento base: +3 a gol, +1 ad assist.', 36)
y += 40
y = card(d, y, 'OLIVER PROVSTGAARD', 'Difensore · Lazio · gol a Torino', '+3', '1 GOL')
y = card(d, y, 'NICO PAZ', 'Centrocampista · Como · contro la Juventus', '+4', 'GOL E ASSIST')
y = card(d, y, 'TOMÁŠ BOBČEK', 'Attaccante · Frosinone · contro il Parma', '+9', '3 GOL')
save(im, 'bonus-1.jpg')

def reparto(i, kick, tit, righe, nota=None):
    im, d = base(i, kick)
    y = title(d, tit, s=100)
    y += 40
    for r in righe: y = card(d, y, *r)
    if nota: para(d, y + 20, nota, 38)
    return im

save(reparto(2, 'DIFESA', 'SOLO DUE NOMI: UN GOL E UN ASSIST.', [
    ('OLIVER PROVSTGAARD', 'Lazio · Torino-Lazio 1-2', '+3', '1 GOL'),
    ('DANIELE GHILARDI', 'Roma · Roma-Monza 4-0', '+1', '1 ASSIST')],
    'Il gol di Provstgaard ha aperto la vittoria della Lazio a Torino; l’assist di Ghilardi è per il 4-0 di Castro nel recupero.'), 'bonus-2.jpg')
save(reparto(3, 'CENTROCAMPO', 'NICO PAZ SEGNA E FA SEGNARE.', [
    ('NICO PAZ', 'Como · Como-Juventus 3-0', '+4', 'GOL E ASSIST'),
    ('PETAR SUČIĆ', 'Inter · Inter-Genoa 4-0', '+3', 'GOL SU RIGORE'),
    ('ADRIEN RABIOT', 'Milan · Cagliari-Milan 0-1', '+3', '1 GOL'),
    ('NICOLA ZALEWSKI', 'Atalanta · Lecce-Atalanta 1-2', '+2', '2 ASSIST')]), 'bonus-3.jpg')
save(reparto(4, 'ATTACCO', 'BOBČEK DA SOLO VALE NOVE PUNTI.', [
    ('TOMÁŠ BOBČEK', 'Frosinone · Frosinone-Parma 3-0', '+9', '3 GOL'),
    ('MATÍAS SOULÉ', 'Roma · Roma-Monza 4-0', '+6', '2 GOL'),
    ('ANASTASIOS DOUVIKAS', 'Como · Como-Juventus 3-0', '+6', '2 GOL'),
    ('MARCUS THURAM', 'Inter · Inter-Genoa 4-0', '+6', '2 GOL')]), 'bonus-4.jpg')

# 5 numeri e invito al sito
im, d = base(5, 'LA 13ª IN NUMERI')
y = title(d, 'GLI ALTRI BONUS SONO SUL SITO.', s=104)
y += 40
def stat(y, big, small):
    d.rounded_rectangle([L, y, RX, y + 132], radius=16, fill=CREAM)
    d.text((L + 28, y + 24), big, font=fit(d, big, 240, 80), fill=NAVY)
    x = L + 290; ls = wrap(d, small, K(28), RX - 24 - x); yy = y + 66 - len(ls) * 19
    for ln in ls: d.text((x, yy), ln, font=K(28), fill=GREEN); yy += 38
    return y + 152
y = stat(y, '22 GOL', 'In dieci partite, con due 0-0: Venezia-Bologna e Sassuolo-Napoli')
y = stat(y, '14 ASSIST', 'Due a testa per Zalewski e Zaccagni')
y = stat(y, '−3', 'Il malus di Kessié (Atalanta): rigore sopra la traversa a Lecce')
para(d, y + 8, 'Venerdì 4 dicembre si riparte con Bologna-Roma.', 34)
save(im, 'bonus-5.jpg')
print('ok', OUT)
