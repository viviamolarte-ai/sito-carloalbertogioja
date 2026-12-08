"""Le italiane in Champions, sera di martedì 8/12 (rubrica coppe, risultati). FORMATO=916 -> versione TikTok 1080x1920 nativa."""
import os, sys, math
H0 = '/home/claude/sito-carloalbertogioja/tools/promo'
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
N = 3
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'tiktok' if VERT else '.')
os.makedirs(OUT, exist_ok=True)

def wrap(d, text, font, maxw):
    out, cur = [], ''
    for w in text.split():
        t = (cur + ' ' + w).strip()
        if d.textlength(t, font=font) <= maxw: cur = t
        else: out.append(cur); cur = w
    return out + [cur]

def base(i, kicker):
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
    f = K(26); t = 'CHAMPIONS LEAGUE'; tw = d.textlength(t, font=f)
    d.rounded_rectangle([RX - tw - 36, 96, RX, 146], radius=25, fill=NAVY); d.text((RX - tw - 18, 105), t, font=f, fill=CREAM)
    d.text((L, 240), kicker, font=K(30), fill=NAVY)
    d.text((L, H - 90), 'calcioallday.it/champions-league', font=K(28), fill=CREAM)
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


KD = '6ª GIORNATA · MARTEDÌ 8 DICEMBRE'
# 1 copertina
im, d = base(1, KD)
y = title(d, 'NAPOLI VINCE,', s=116 if not VERT else 106); y = title(d, 'LA ROMA SI FERMA.', y=y, s=116 if not VERT else 106)
y = para(d, y + 34, "Højlund e il rigore di De Bruyne battono il Club Brugge al Maradona. All'Olimpico nessun gol con lo Sporting.", 38)
y += 36
row(d, y, 'NAPOLI', '2–1', 'CLUB BRUGGE', 104); row(d, y + 120, 'ROMA', '0–0', 'SPORTING', 104)
save(im, 'cl-1.jpg')

# 2 le due partite
im, d = base(2, 'LE ITALIANE · COM\'È ANDATA')
y = title(d, 'LE DUE PARTITE.', s=110)
def card(y, score, lines, note, hh=300):
    d.rounded_rectangle([L, y, RX, y + hh], radius=18, fill=CREAM)
    f = fit(d, score, RX - L - 72, 64); d.text((L + 36, y + 26), score, font=f, fill=NAVY)
    yy = y + 110
    for t in lines: d.text((L + 36, yy), t, font=T(44), fill=TERRA); yy += 50
    yy += 8
    for ln in wrap(d, note, K(27), RX - L - 72): d.text((L + 36, yy), ln, font=K(27), fill=INK); yy += 36
    return y + hh + 26
y = card(y + 30, 'NAPOLI 2–1 CLUB BRUGGE', ["10' HØJLUND · 36' TRESOLDI", 'DE BRUYNE SU RIGORE'], 'Il rigore arriva nel finale, dopo la revisione al VAR.', 280)
card(y, 'ROMA 0–0 SPORTING', ['NESSUN GOL ALL\'OLIMPICO'], "Gol di Malen annullato per fuorigioco prima dell'intervallo. Svilar tiene in piedi la Roma.", 260)
save(im, 'cl-2.jpg')

# 3 punti e invito
im, d = base(3, 'PUNTI DOPO 6 GIORNATE SU 8')
y = title(d, 'LA CORSA AGLI SPAREGGI.', s=110 if not VERT else 100)
y += 50
for tm, pt, col in (('NAPOLI', '7 PUNTI', MINT), ('ROMA', '6 PUNTI', (236, 170, 160))):
    d.rounded_rectangle([L, y, RX, y + 104], radius=14, fill=NAVY)
    d.text((L + 30, y + 22), tm, font=T(54), fill=CREAM)
    d.text((RX - 30 - d.textlength(pt, font=T(54)), y + 22), pt, font=T(54), fill=col); y += 120
y = para(d, y + 10, 'Spareggi dal 9° al 24° posto. Classifica provvisoria: domani giocano Como e Inter.', 34)
y += 30
if VERT:
    d.text((L, y), 'TROVI TUTTO SUL SITO', font=T(64), fill=CREAM)
    d.text((L, y + 72), 'calcioallday.it', font=K(36), fill=NAVY)
    f = T(44); t = 'LINK IN BIO'; tw = d.textlength(t, font=f)
    d.rounded_rectangle([RX - tw - 72, y + 48, RX, y + 128], radius=40, fill=NAVY); d.text((RX - tw - 36, y + 62), t, font=f, fill=MINT)
else:
    d.text((L, y), 'CLASSIFICA COMPLETA SUL SITO', font=fit(d, 'CLASSIFICA COMPLETA SUL SITO', RX - L, 64), fill=NAVY)
save(im, 'cl-3.jpg')
print('ok', OUT)
