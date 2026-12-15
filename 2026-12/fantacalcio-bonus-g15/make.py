"""Fantacalcio, bonus della 15ª e chi arriva in forma alla 16ª (rubrica fantacalcio).
Gol e assist della 15ª: articoli del sito, SOS Fanta, Tutto Fantacalcio, Calcio d'Angolo (manca giornata-15.json).
Gol della 13ª e 14ª: scripts/eventi/input. Ruoli, totali e calendario: serie-a.json.
FORMATO=916 -> versione TikTok 1080x1920 nativa."""
import os, sys
H0 = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'tools', 'promo')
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
def card(d, y, nome, sotto, num, cosa, hgt=140):
    d.rounded_rectangle([L, y, RX, y + hgt], radius=18, fill=CREAM)
    bw = 190; bx = RX - 24 - bw
    d.rounded_rectangle([bx, y + 18, RX - 24, y + hgt - 18], radius=20, fill=NAVY)
    fb = T(64); d.text((bx + bw / 2 - d.textlength(num, font=fb) / 2, y + 22), num, font=fb, fill=MINT)
    fc = fit(d, cosa, bw - 20, 22, K); d.text((bx + bw / 2 - d.textlength(cosa, font=fc) / 2, y + hgt - 52), cosa, font=fc, fill=CREAM)
    mw = bx - L - 50
    d.text((L + 28, y + 18), nome, font=fit(d, nome, mw, 58), fill=NAVY)
    d.text((L + 28, y + 90), sotto, font=fit(d, sotto, mw, 26, K), fill=GREEN)
    return y + hgt + 18

def slide(i, kick, tit, righe, nota=None, s=100):
    im, d = base(i, kick)
    y = title(d, tit, s=s)
    y += 40
    for r in righe: y = card(d, y, *r)
    if nota: para(d, y + 20, nota, 36)
    return im

# 1 copertina
save(slide(1, 'BONUS DELLA 15ª GIORNATA', 'LAUTARO +6, POI BARELLA E GHEDJEMIS.', [
    ('LAUTARO MARTÍNEZ', 'Attaccante · Inter-Torino 3-3', '+6', '2 GOL'),
    ('NICOLÒ BARELLA', 'Centrocampista · Inter-Torino 3-3', '+4', 'GOL E ASSIST'),
    ('FARÈS GHEDJEMIS', 'Attaccante · Udinese-Frosinone 2-3', '+4', 'GOL E ASSIST')],
    'Regolamento base: +3 a gol, +1 ad assist.', s=112), 'bonus-1.jpg')

# 2 difesa
save(slide(2, 'DIFESA', 'QUATTRO DIFENSORI IN GOL.', [
    ('JACOBO RAMÓN', 'Como · Como-Bologna 2-1', '+3', '1 GOL'),
    ('ÁLEX VALLE', 'Como · entrato dalla panchina', '+3', '1 GOL'),
    ('ILARIO MONTERISI', 'Frosinone · squalificato per la 16ª', '+3', '1 GOL'),
    ('JAMES ABANKWAH', 'Udinese · Udinese-Frosinone 2-3', '+3', '1 GOL')],
    'Tra gli altri difensori, un assist a testa per Valeri, Vojvoda e Miranda.', s=(82 if VERT else 87)), 'bonus-2.jpg')

# 3 centrocampo
save(slide(3, 'CENTROCAMPO', 'GINEITIS, DUE ASSIST.', [
    ('GVIDAS GINEITIS', 'Torino · per Mandragora e Simeone', '+2', '2 ASSIST'),
    ('IDRISSA TOURÉ', 'Monza · Juventus-Monza 1-2', '+3', '1 GOL'),
    ('ELJIF ELMAS', 'Atalanta · Atalanta-Genoa 3-0', '+3', '1 GOL'),
    ('SCOTT MCTOMINAY', 'Napoli · Napoli-Milan 1-1', '+3', '1 GOL')],
    'A Napoli l’assist è di De Bruyne, uscito per un colpo alla caviglia: è in dubbio per Bergamo.', s=(98 if VERT else 108)), 'bonus-3.jpg')

# 4 in forma
save(slide(4, 'VERSO LA 16ª · GOL NELLE ULTIME TRE GIORNATE', 'CHI ARRIVA IN FORMA.', [
    ('TOMÁŠ BOBČEK', 'Frosinone · venerdì con la Lazio', '4', 'GOL'),
    ('NIKOLA KRSTOVIĆ', 'Atalanta · domenica con il Napoli', '3', 'GOL'),
    ('LAUTARO MARTÍNEZ', 'Inter · venerdì a Lecce', '3', 'GOL'),
    ('MARCUS THURAM', 'Inter · flessori da valutare', '3', 'GOL')],
    'Krstović ha segnato in tutte e tre le partite. I gol di Bobček: tre al Parma, uno all’Inter.', s=(102 if VERT else 112)), 'bonus-4.jpg')

# 5 calendario e invito al sito
im, d = base(5, 'IL CALENDARIO DELLA 16ª GIORNATA')
y = title(d, 'SI PARTE VENERDÌ ALLE 18:30.', s=(73 if VERT else 79))
y += 24
CAL = [('VEN 18', [('18:30', 'FROSINONE', 'LAZIO'), ('20:45', 'LECCE', 'INTER')]),
       ('SAB 19', [('15:00', 'SASSUOLO', 'PARMA'), ('18:00', 'MILAN', 'COMO'), ('20:45', 'ROMA', 'JUVENTUS')]),
       ('DOM 20', [('12:30', 'FIORENTINA', 'BOLOGNA'), ('15:00', 'TORINO', 'CAGLIARI'), ('15:00', 'VENEZIA', 'MONZA'), ('18:00', 'GENOA', 'UDINESE'), ('20:45', 'ATALANTA', 'NAPOLI')])]
rh = 66 if VERT else 72
for day, rows in CAL:
    top = y
    for t, h, a in rows:
        d.rounded_rectangle([L + 130, y, RX, y + rh - 8], radius=12, fill=CREAM)
        cy = y + (rh - 8) / 2
        d.text((L + 150, cy), t, font=T(38), fill=GREEN, anchor='lm')
        d.text((L + 270, cy), f'{h} – {a}', font=fit(d, f'{h} – {a}', RX - L - 300, 40), fill=NAVY, anchor='lm')
        y += rh
    d.text((L, top + (rh - 8) / 2), day, font=T(38), fill=MINT, anchor='lm')
    y += 12
if VERT:
    y = para(d, y + 4, 'Trovi tutto sul sito: calcioallday.it', 34)
    f = K(28); t = 'LINK IN BIO'; tw = d.textlength(t, font=f)
    d.rounded_rectangle([L, y + 4, L + tw + 48, y + 60], radius=28, fill=MINT); d.text((L + 24, y + 15), t, font=f, fill=NAVY)
else:
    para(d, y + 10, 'Pagelle della 15ª e fantamedie sul sito.', 34)
save(im, 'bonus-5.jpg')
print('ok', OUT)
