"""Conference League, 6ª giornata, giovedì 17/12: Atalanta-Mjällby (rubrica coppe). FORMATO=916 -> versione TikTok 1080x1920 nativa."""
import os, sys, math
H0 = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../tools/promo')
sys.path.insert(0, H0)
from PIL import Image, ImageDraw, ImageFont
import verticale as V
F = lambda n, s: ImageFont.truetype(os.path.join(H0, n), s)
T = lambda s: F('barlow-condensed-800.ttf', s); B = lambda s: F('inter-400.ttf', s); K = lambda s: F('inter-600.ttf', s)
NAVY = (20, 38, 56); MINT = (69, 213, 165); CREAM = (247, 242, 232); TERRA = (174, 81, 69); INK = (23, 33, 43); GREY = (89, 103, 117)
VERT = os.environ.get('FORMATO') == '916'
W, H, L = 1080, (1380 if VERT else 1350), 90
RX = W - (150 if VERT else 90)
LOGO = Image.open(os.path.join(H0, 'logo-cream.png'))
N = 4
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'tiktok' if VERT else '.')
os.makedirs(OUT, exist_ok=True)

def wrap(d, text, font, maxw):
    out, cur = [], ''
    for w in text.split():
        t = (cur + ' ' + w).strip()
        if d.textlength(t, font=font) <= maxw: cur = t
        else: out.append(cur); cur = w
    return out + [cur]

def base(i, kicker, label='CONFERENCE LEAGUE', url='calcioallday.it'):
    im = V.fondo('coppe').crop((0, 130, W, 130 + H)) if VERT else Image.new('RGB', (W, H), TERRA)
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); ld = ImageDraw.Draw(lay)
    if not VERT:
        for ox, oy, b0 in ((W + 60, -60, 200), (-60, -60, 340)):
            for k in range(7):
                a = math.radians(b0 + k * 6); b = math.radians(b0 + k * 6 + 2.2)
                ld.polygon([(ox, oy), (ox + 2600 * math.cos(a), oy - 2600 * math.sin(a)), (ox + 2600 * math.cos(b), oy - 2600 * math.sin(b))], fill=(247, 242, 232, 22))
        for r in (40, 70): ld.ellipse([W - 60 - r, -60 - r, W - 60 + r, -60 + r], fill=(247, 242, 232, 30))
    im.paste(lay, (0, 0), lay); d = ImageDraw.Draw(im, 'RGBA')
    y0 = H - 130
    for k, col in enumerate([NAVY, CREAM, NAVY, CREAM, NAVY]):
        d.rectangle([0, y0 - 150 + k * 30, W, y0 - 150 + (k + 1) * 30], fill=col)
    d.rectangle([0, y0, W, H], fill=TERRA)
    lg = LOGO.resize((280, int(280 * LOGO.height / LOGO.width)), Image.LANCZOS); im.paste(lg, (L, 92), lg)
    f = K(26); t = label; tw = d.textlength(t, font=f)
    d.rounded_rectangle([RX - tw - 36, 96, RX, 146], radius=25, fill=NAVY); d.text((RX - tw - 18, 105), t, font=f, fill=CREAM)
    d.text((L, 240), kicker, font=K(30), fill=NAVY)
    d.text((L, H - 90), url, font=K(28), fill=CREAM)
    n = f'{i}/{N}'; d.text((RX - d.textlength(n, font=K(26)), H - 88), n, font=K(26), fill=NAVY)
    return im, d

def save(im, name):
    if VERT:
        full = V.fondo('coppe'); full.paste(im, (0, 130)); im = full
        name = name.replace('.jpg', '-916.jpg')
    im.save(os.path.join(OUT, name), quality=92)

def fit(d, t, maxw, s=54):
    while d.textlength(t, font=T(s)) > maxw: s -= 2
    return T(s)
def row(d, y, h, t, a, hgt=100, s0=54):
    d.rounded_rectangle([L, y, RX, y + hgt], radius=14, fill=NAVY)
    mw = (RX - L - 60 - 150) / 2
    s = min(fit(d, h, mw, s0).size, fit(d, a, mw, s0).size); f = T(s)
    cx = (L + RX) / 2
    d.text((L + 30, y + (hgt - s) / 2 - 4), h, font=f, fill=CREAM)
    d.text((RX - 30 - d.textlength(a, font=f), y + (hgt - s) / 2 - 4), a, font=f, fill=CREAM)
    d.text((cx - d.textlength(t, font=T(48)) / 2, y + (hgt - 48) / 2 - 4), t, font=T(48), fill=MINT)
def title(d, txt, y=300, s=120, col=CREAM):
    for ln in wrap(d, txt, T(s), RX - L): d.text((L, y), ln, font=T(s), fill=col); y += int(s * .97)
    return y
def para(d, y, txt, size=38, col=CREAM):
    for ln in wrap(d, txt, B(size), RX - L): d.text((L, y), ln, font=B(size), fill=col); y += int(size * 1.4)
    return y



# 1 copertina
im, d = base(1, 'GIOVEDÌ 17 DICEMBRE · ORE 21:00')
y = title(d, 'ATALANTA, STASERA SI DECIDE PER GLI OTTAVI.', s=118 if not VERT else 108)
y = para(d, y + 34, 'A Bergamo arriva il Mjällby, campione di Svezia nel 2025. È l’ultima giornata della fase campionato.', 34)
row(d, y + 34, 'ATALANTA', '21:00', 'MJÄLLBY', 130, 66)
y += 34 + 130 + 22
f = K(30)
d.text((L + 30, y), '6ª con 10 punti', font=f, fill=CREAM); t = '20° con 7 punti'; d.text((RX - 30 - d.textlength(t, font=f), y), t, font=f, fill=CREAM)
save(im, 'conf-1.jpg')

# 2 classifica intorno alla soglia
im, d = base(2, 'LA CLASSIFICA DOPO 5 GIORNATE')
y = title(d, 'SESTA, MA DIETRO SPINGONO.', s=84 if not VERT else 78) + 24
TAB = [(5, 'Brighton', '+9', 11), (6, 'Atalanta', '+6', 10), (7, 'Lugano', '+5', 10), (8, 'Craiova', '+3', 10), (9, 'Brann', '+2', 10), (10, 'Ajax', '+8', 9), (11, 'Panathinaikos', '+4', 9)]
f = K(24)
xd, xp = RX - 200, RX - 36
d.text((L + 110, y), 'Squadra', font=f, fill=CREAM)
for x, t in ((xd, 'Diff. reti'), (xp, 'Punti')): d.text((x - d.textlength(t, font=f), y), t, font=f, fill=CREAM)
y += 40
for pos, nm, dr, pt in TAB:
    ev = nm == 'Atalanta'; bg = CREAM if ev else NAVY; fg = NAVY if ev else CREAM; ac = TERRA if ev else MINT
    d.rounded_rectangle([L, y, RX, y + 72], radius=12, fill=bg)
    d.text((L + 28, y + 10), str(pos), font=T(48), fill=ac)
    d.text((L + 110, y + 10), nm.upper(), font=T(48), fill=fg)
    d.text((xd - d.textlength(dr, font=T(42)), y + 13), dr, font=T(42), fill=fg)
    d.text((xp - d.textlength(str(pt), font=T(48)), y + 10), str(pt), font=T(48), fill=ac)
    y += 80
    if pos == 8:
        t = 'FIN QUI AGLI OTTAVI, SOTTO AGLI SPAREGGI'; f2 = K(24); tw = d.textlength(t, font=f2)
        d.text(((L + RX) / 2 - tw / 2, y + 2), t, font=f2, fill=NAVY)
        d.line([(L, y + 18), ((L + RX) / 2 - tw / 2 - 16, y + 18)], fill=NAVY, width=4); d.line([((L + RX) / 2 + tw / 2 + 16, y + 18), (RX, y + 18)], fill=NAVY, width=4)
        y += 44
save(im, 'conf-2.jpg')

# 3 cosa serve
im, d = base(3, 'ATALANTA-MJÄLLBY · I TRE RISULTATI')
y = title(d, 'VINCERE BASTA.', s=124 if not VERT else 116) + 30
for tt, note in (('VITTORIA', 'Sale a 13 punti ed è agli ottavi, qualunque cosa succeda altrove.'),
                 ('PAREGGIO', 'Va a 11 punti e aspetta gli altri campi: sei inseguitrici la superano se vincono.'),
                 ('SCONFITTA', 'Resta a 10 punti. Se esce dalle prime otto va agli spareggi di febbraio.')):
    ls = wrap(d, note, K(31), RX - L - 72); hh = 96 + len(ls) * 42 + 10
    d.rounded_rectangle([L, y, RX, y + hh], radius=18, fill=CREAM)
    d.text((L + 36, y + 20), tt, font=T(64), fill=TERRA)
    for i, ln in enumerate(ls): d.text((L + 36, y + 100 + i * 42), ln, font=K(31), fill=INK)
    y += hh + 16
save(im, 'conf-3.jpg')

# 4 gli altri campi
im, d = base(4, 'ORE 21:00 · 18 PARTITE INSIEME')
y = title(d, 'I CAMPI DA TENERE D’OCCHIO.', s=84 if not VERT else 78) + 26
for h, a in (('PANATHINAIKOS', 'BRIGHTON'), ('LUGANO', 'SINT-TRUIDEN'), ('CRAIOVA', 'COPENAGHEN'), ('GENT', 'BRANN'), ('AJAX', 'GETAFE'), ('TWENTE', 'KAIRAT ALMATY')):
    row(d, y, h, '21:00', a, 84 if not VERT else 76); y += 94 if not VERT else 84
y += 16
if VERT:
    d.text((L, y), 'TROVI TUTTO SUL SITO', font=T(64), fill=CREAM)
    d.text((L, y + 72), 'calcioallday.it', font=K(36), fill=NAVY)
    f = T(44); t = 'LINK IN BIO'; tw = d.textlength(t, font=f)
    d.rounded_rectangle([RX - tw - 72, y + 48, RX, y + 128], radius=40, fill=NAVY); d.text((RX - tw - 36, y + 62), t, font=f, fill=MINT)
else:
    para(d, y, 'Il risultato dell’Atalanta qui, dopo la partita.', 36)
save(im, 'conf-4.jpg')
print('ok', OUT)
