"""Rubrica AMARCORD (pellicola) - decisione di Carlo del 02/12/2026.
Uso: python3 tools/amarcord/make.py spec.json <cartella-uscita>   (FORMATO=916 per TikTok 9:16)
spec.json:
{"anno":"2020","data":"13 dicembre · Dall'Ara · Serie A",
 "casa":"BOLOGNA","gol_casa":"1","ospite":"ROMA","gol_ospite":"5",
 "gancio":["Sei gol, tutti nel primo tempo.","Venerdì al Dall'Ara si rigioca."],
 "storia":{"titolo":"COM'ANDÒ","righe":[["5'","Autogol di Poli"],["10'","Dzeko"],...]},   (max 6 righe)
 "oggi":{"titolo":"E OGGI","anno":"2026","testo":["Venerdì 4 dicembre, 20:45.","Bologna–Roma, 14ª giornata."]},
 "chiusura":["Le storie del calcio","di ieri e di oggi"],
 "foto":{"file":"percorso/immagine.jpg","credito":"Foto: Nome Autore, CC BY-SA 4.0, via Wikimedia Commons"}}   (facoltativa)
FOTO: solo immagini con licenza libera verificata (pubblico dominio, CC0, CC BY, CC BY-SA), con autore e licenza nel credito.
Mai foto di agenzie (Getty, LaPresse, ANSA...), mai foto generate con l'AI su persone o partite reali.
Ogni fatto confermato da due fonti; niente stemmi, foto o loghi dei club."""
import os, sys, json
from PIL import Image, ImageDraw, ImageFont, ImageOps
HERE = os.path.dirname(os.path.abspath(__file__)); PROMO = os.path.join(HERE, '..', 'promo')
F = lambda n, s: ImageFont.truetype(os.path.join(PROMO, n), s)
T = lambda s: F('barlow-condensed-800.ttf', s); I = lambda s: F('inter-400.ttf', s); IB = lambda s: F('inter-600.ttf', s)
VERT = os.environ.get('FORMATO') == '916'
W, H = 1080, (1380 if VERT else 1350)
L = 120; R = 160 if VERT else 120
BG = (18, 20, 24); STRIP = (10, 10, 12); HOLE = (60, 58, 54); SEP = (226, 206, 170); CREAM = (247, 242, 232); MINT = (69, 213, 165); GHOST = (40, 40, 44)

def film(h):
    im = Image.new('RGB', (W, h), BG); d = ImageDraw.Draw(im)
    for x0 in (0, W - 70):
        d.rectangle([x0, 0, x0 + 70, h], fill=STRIP)
        for y in range(20, h, 64): d.rounded_rectangle([x0 + 18, y, x0 + 52, y + 36], radius=6, fill=HOLE)
    return im, d

def base():
    im, d = film(H)
    d.text((L, 96), 'AMARCORD', font=T(58), fill=MINT)
    return im, d

def foot(d, n, tot):
    d.text((L, H - 90), 'Link in bio · calcioallday.it' if VERT else 'calcioallday.it', font=IB(28), fill=MINT)
    s = f'{n}/{tot}'; d.text((W - R - d.textlength(s, font=IB(26)), H - 88), s, font=IB(26), fill=(120, 120, 120))

def fit(d, t, f, maxw):
    s = f.size
    while d.textlength(t, font=f) > maxw and s > 30: s -= 4; f = T(s)
    return f

def save(im, path):
    if VERT:
        full, _ = film(1920); full.paste(im, (0, 130)); im = full
    im.save(path, quality=92)

def ctext(d, y, t, f, fill, x0, x1):
    d.text((x0 + (x1 - x0 - d.textlength(t, font=f)) / 2, y), t, font=f, fill=fill)

def main(spec, out):
    s = json.load(open(spec)); os.makedirs(out, exist_ok=True); tot = 4
    # 1 copertina
    im, d = base()
    foto = s.get('foto')
    if foto and os.path.exists(foto.get('file', '')):
        fw, fh = W - L - R, 400
        ph = ImageOps.fit(Image.open(foto['file']).convert('L'), (fw, fh), method=Image.LANCZOS)
        ph = ImageOps.colorize(ph, black=(30, 24, 18), white=SEP)
        im.paste(ph, (L, 170)); d.rectangle([L, 170, L + fw, 170 + fh], outline=SEP, width=3)
        cr = foto.get('credito', ''); cf = I(20)
        while d.textlength(cr, font=cf) > fw and cf.size > 14: cf = I(cf.size - 1)
        d.text((L, 580), cr, font=cf, fill=(150, 140, 120))
        d.text((L, 620), s['anno'] + ' · ' + s['data'], font=I(34), fill=SEP)
        bx0, bx1, by = L, W - R, 680
    else:
        d.text((L - 4, 150), s['anno'], font=T(380), fill=GHOST)
        d.text((L, 540), s['data'], font=I(34), fill=SEP)
        bx0, bx1, by = L, W - R, 620
    bh = 330 if foto else 380; fs = 96 if foto else 110
    d.rectangle([bx0, by, bx1, by + bh], outline=SEP, width=3)
    for k, (sq, g) in enumerate(((s['casa'], s['gol_casa']), (s['ospite'], s['gol_ospite']))):
        t = f'{sq}  {g}'; f = fit(d, t, T(fs), bx1 - bx0 - 60); ctext(d, by + 35 + k * (bh // 2 - 20), t, f, SEP, bx0, bx1)
    y = by + bh + 50
    for r in s['gancio'][:2]: d.text((L, y), r, font=I(38), fill=CREAM); y += 55
    foot(d, 1, tot); save(im, f'{out}/amarcord-1.jpg')
    # 2 storia
    im, d = base(); st = s['storia']
    d.text((L, 190), st['titolo'], font=fit(d, st['titolo'], T(110), W - L - R), fill=SEP)
    y = 360
    for m, t in st['righe'][:6]:
        d.text((L, y), m, font=T(64), fill=MINT); d.text((L + 150, y + 12), t, font=I(40), fill=CREAM); y += 120
    foot(d, 2, tot); save(im, f'{out}/amarcord-2.jpg')
    # 3 oggi
    im, d = base(); og = s['oggi']
    d.text((L - 4, H - 520), og.get('anno', '2026'), font=T(380), fill=GHOST)
    d.text((L, 190), og['titolo'], font=fit(d, og['titolo'], T(160), W - L - R), fill=SEP)
    y = 420
    for r in og['testo'][:4]: d.text((L, y), r, font=I(46), fill=CREAM); y += 70
    foot(d, 3, tot); save(im, f'{out}/amarcord-3.jpg')
    # 4 chiusura
    im, d = base()
    d.text((L - 4, 220), s['anno'], font=T(380), fill=GHOST)
    y = 640
    for r in s['chiusura'][:2]: d.text((L, y), r, font=T(84), fill=SEP); y += 100
    if VERT:
        d.text((L, 900), 'Trovi tutto sul sito', font=I(44), fill=CREAM)
        d.text((L, 960), 'calcioallday.it', font=T(72), fill=MINT)
        d.rounded_rectangle([L, 1070, L + 300, 1140], radius=35, fill=MINT); ctext(d, 1084, 'LINK IN BIO', IB(32), BG, L, L + 300)
    else:
        d.text((L, 900), 'Ogni martedì su', font=I(44), fill=CREAM)
        d.text((L, 960), 'calcioallday.it', font=T(72), fill=MINT)
    foot(d, 4, tot); save(im, f'{out}/amarcord-4.jpg')

if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
