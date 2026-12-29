"""Fantacalcio, verso la 17ª: squalificati, rientri e chi arriva in forma (rubrica fantacalcio).
Squalifiche dopo la 16ª: Comunicato n. 85 del 22/12/2026 (Corriere dello Sport, Tuttosport, Calciomagazine, Tifojuventus, Fantamaster).
Squalificati della 16ª che rientrano: SOS Fanta (15/12) e Calciodangolo (16/12).
Gol e assist 14ª-16ª: sito/src/data/editorial/eventi/giornata-14..16.json (repo calcioallday).
Ruoli e calendario della 17ª: serie-a.json (fetchedAt 2026-12-29T01:41Z).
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


# 1 copertina: gli squalificati
save(slide(1, 'VERSO LA 17ª · GLI SQUALIFICATI', 'BERARDI, OULAI E JUAN JESUS SALTANO LA RIPRESA.', [
    ('DOMENICO BERARDI', 'Sassuolo · Inter-Sassuolo, dom 3 ore 12:30', 'FUORI', '1 GIORNATA'),
    ('CHRIST OULAI', 'Fiorentina · Fiorentina-Lazio, sab 2 ore 15', 'FUORI', '1 GIORNATA'),
    ('JUAN JESUS', 'Venezia · Torino-Venezia, sab 2 ore 15', 'FUORI', '1 GIORNATA')],
    'Oulai è stato espulso con il Bologna; Berardi e Juan Jesus erano diffidati.', s=(92 if VERT else 98)), 'verso-1.jpg')

# 2 rientri e diffidati
save(slide(2, 'CHI RIENTRA DALLA SQUALIFICA', 'COMUZZO, MONTERISI E POBEGA DI NUOVO DISPONIBILI.', [
    ('PIETRO COMUZZO', 'Difensore · Torino-Venezia', 'TORNA', 'SQUALIFICA SCONTATA'),
    ('ILARIO MONTERISI', 'Difensore · Roma-Frosinone', 'TORNA', 'SQUALIFICA SCONTATA'),
    ('TOMMASO POBEGA', 'Centrocampista · Bologna-Juventus', 'TORNA', 'SQUALIFICA SCONTATA')],
    'Zaccagni e Soulé sono diffidati: con un giallo saltano la 18ª.', s=(84 if VERT else 90)), 'verso-2.jpg')

# 3 in forma: bonus delle ultime tre giornate
save(slide(3, 'BONUS DALLA 14ª ALLA 16ª GIORNATA', 'TRE DELL’INTER TRA I PIÙ IN FORMA.', [
    ('NICK WOLTEMADE', 'Juventus · 3 gol e 1 assist', '+10', 'BONUS'),
    ('NICOLÒ BARELLA', 'Inter · 3 gol e 1 assist', '+10', 'BONUS'),
    ('PIO ESPOSITO', 'Inter · 3 gol e 1 assist', '+10', 'BONUS'),
    ('LAUTARO MARTÍNEZ', 'Inter · 2 gol e 3 assist', '+9', 'BONUS')],
    'Regolamento base: +3 a gol, +1 ad assist.', s=(96 if VERT else 104)), 'verso-3.jpg')

# 4 assist
save(slide(4, 'ASSIST DALLA 14ª ALLA 16ª GIORNATA', 'DIMARCO E ZERBIN, TRE ASSIST A TESTA.', [
    ('FEDERICO DIMARCO', 'Difensore · Inter', '3', 'ASSIST'),
    ('ALESSIO ZERBIN', 'Attaccante · Frosinone, anche 1 gol', '3', 'ASSIST'),
    ('ÁLEX JIMÉNEZ', 'Difensore · Fiorentina', '2', 'ASSIST'),
    ('GVIDAS GINEITIS', 'Centrocampista · Torino', '2', 'ASSIST')],
    'Anche Lautaro è a tre assist (slide 3).', s=(96 if VERT else 104)), 'verso-4.jpg')

# 5 calendario e invito al sito
im, d = base(5, 'IL CALENDARIO DELLA 17ª GIORNATA')
y = title(d, 'DIECI PARTITE IN DUE GIORNI.', s=(73 if VERT else 79))
y += 24
CAL = [('SAB 2', [('12:30', 'CAGLIARI', 'GENOA'), ('15:00', 'TORINO', 'VENEZIA'), ('15:00', 'FIORENTINA', 'LAZIO'), ('18:00', 'ROMA', 'FROSINONE'), ('20:45', 'MONZA', 'MILAN')]),
       ('DOM 3', [('12:30', 'INTER', 'SASSUOLO'), ('15:00', 'UDINESE', 'ATALANTA'), ('15:00', 'COMO', 'LECCE'), ('18:00', 'PARMA', 'NAPOLI'), ('20:45', 'BOLOGNA', 'JUVENTUS')])]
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
    para(d, y + 10, 'Gol e assist di tutti i giocatori sul sito.', 34)
save(im, 'verso-5.jpg')
print('ok', OUT)
