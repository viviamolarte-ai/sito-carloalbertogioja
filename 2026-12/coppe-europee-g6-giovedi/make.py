"""Europa League (6ª giornata) e Conference League (5ª giornata), giovedì 10/12 (rubrica coppe). FORMATO=916 -> versione TikTok 1080x1920 nativa."""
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

def base(i, kicker, label='EUROPA LEAGUE', url='calcioallday.it/europa-league'):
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


KD = 'GIOVEDÌ 10 DICEMBRE'
# 1 copertina
im, d = base(1, KD, 'COPPE EUROPEE', 'calcioallday.it')
y = title(d, 'JUVENTUS, MILAN E ATALANTA IN CAMPO.', s=112 if not VERT else 100)
y = para(d, y + 36, 'Europa League alla sesta giornata, Conference League alla quinta. Due italiane alle 18:45, il Milan alle 21:00.', 37)
y += 30
row(d, y, 'HAPOEL BEER SHEVA', '18:45', 'JUVENTUS', 100); row(d, y + 114, 'RIGA', '18:45', 'ATALANTA', 100); row(d, y + 228, 'MILAN', '21:00', 'SUNDERLAND', 100)
save(im, 'coppe-1.jpg')

def card(d, y, a, pa, b, pb, note):
    hh = 272
    d.rounded_rectangle([L, y, RX, y + hh], radius=18, fill=CREAM)
    for x0, nm, p, al in ((L + 36, a, pa, 'l'), (RX - 36, b, pb, 'r')):
        f = fit(d, nm, (RX - L) / 2 - 70, 68); w = d.textlength(nm, font=f); xx = x0 if al == 'l' else x0 - w
        d.text((xx, y + 28), nm, font=f, fill=NAVY)
        pt = f'{p} PUNT' + ('O' if p == 1 else 'I'); w2 = d.textlength(pt, font=T(46)); xx = x0 if al == 'l' else x0 - w2
        d.text((xx, y + 108), pt, font=T(46), fill=TERRA)
    d.line([(L + 36, y + 178), (RX - 36, y + 178)], fill=(23, 33, 43, 50), width=2)
    yy = y + 190
    for ln in wrap(d, note, K(27), RX - L - 72): d.text((L + 36, yy), ln, font=K(27), fill=INK); yy += 36
    return y + hh + 26

# 2 Europa League, le italiane
im, d = base(2, 'EUROPA LEAGUE · PUNTI DOPO 5 GIORNATE')
y = title(d, 'JUVE PER GLI OTTAVI, MILAN PER RISALIRE.', s=96 if not VERT else 88)
y = card(d, y + 30, 'HAPOEL B. SHEVA', 1, 'JUVENTUS', 13, "La Juventus è seconda e ancora imbattuta. L'Hapoel è penultimo.")
card(d, y, 'MILAN', 6, 'SUNDERLAND', 8, 'Il Milan è ventesimo, in zona spareggi, dopo il 4-2 in rimonta al Pireo.')
save(im, 'coppe-2.jpg')

# 3 Conference League
im, d = base(3, 'CONFERENCE LEAGUE · 5ª GIORNATA', 'CONFERENCE LEAGUE', 'calcioallday.it')
y = title(d, "ATALANTA, TRASFERTA A RIGA.", s=110 if not VERT else 100)
y = card(d, y + 30, 'RIGA', 3, 'ATALANTA', 7, "L'Atalanta di Sarri è quattordicesima, a due punti dall'ottavo posto. Il Riga non ha ancora vinto.")
row(d, y + 4, 'RIGA', '18:45', 'ATALANTA', 100)
y = para(d, y + 134, 'Si gioca allo Skonto Stadium. Dopo questa resta solo l’ultima giornata della fase campionato.', 34)
save(im, 'coppe-3.jpg')

# 4 altre partite e invito
im, d = base(4, 'EUROPA LEAGUE · 6ª GIORNATA')
y = title(d, 'LE ALTRE PARTITE.', s=120)
y += 26
for ora, h, a in (('18:45', 'MARSIGLIA', 'CELTA VIGO'), ('18:45', 'ANDERLECHT', 'HOFFENHEIM'), ('21:00', 'BOURNEMOUTH', 'PLZEN'), ('21:00', 'LEVERKUSEN', 'BESIKTAS')):
    row(d, y, h, ora, a, 86); y += 98
y = para(d, y + 10, 'Il Bournemouth è primo, unico a punteggio pieno.', 34)
y += 18
if VERT:
    d.text((L, y), 'TROVI TUTTO SUL SITO', font=T(64), fill=CREAM)
    d.text((L, y + 72), 'calcioallday.it', font=K(36), fill=NAVY)
    f = T(44); t = 'LINK IN BIO'; tw = d.textlength(t, font=f)
    d.rounded_rectangle([RX - tw - 72, y + 48, RX, y + 128], radius=40, fill=NAVY); d.text((RX - tw - 36, y + 62), t, font=f, fill=MINT)
else:
    d.text((L, y), 'PROGRAMMA COMPLETO SUL SITO', font=fit(d, 'PROGRAMMA COMPLETO SUL SITO', RX - L, 64), fill=NAVY)
save(im, 'coppe-4.jpg')
print('ok', OUT)
