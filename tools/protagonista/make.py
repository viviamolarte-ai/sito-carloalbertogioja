"""Rubrica «Il Protagonista» (Carlo, 2/1/2027): un calciatore a settimana, giovedì 20:30.
Uso: python3 make.py scheda.json <cartella_uscita> [FORMATO=916]
La scheda JSON ha: nome, cognome, squadra (slug), colori [hex, hex], sottotitolo, identita [[etichetta, valore]],
viaggio [[anni, squadra, nota]], tappe [[titolo, testo]], numeri [[valore, etichetta]], momento (testo), domanda.
Foto: dall'archivio social/foto del repository calcioallday (solo licenze libere, credito sulla slide).
"""
import json, os, sys
from PIL import Image, ImageDraw, ImageFont
H0 = os.path.dirname(os.path.abspath(__file__)); P = os.path.join(H0, '..', 'promo')
F = lambda n, s: ImageFont.truetype(os.path.join(P, n), s)
T = lambda s: F('barlow-condensed-800.ttf', s); B = lambda s: F('inter-400.ttf', s); K = lambda s: F('inter-600.ttf', s); S = lambda s: F('serif-700.ttf', s)
NAVY = (20, 38, 56); MINT = (69, 213, 165); CREAM = (247, 242, 232); INK = (23, 33, 43); GREY = (89, 103, 117)
FOTO = os.environ.get('FOTO_REPO', '/home/claude/calcioallday/social/foto/tools'); sys.path.insert(0, FOTO)
import foto_post
VERT = os.environ.get('FORMATO') == '916'
W, H = (1080, 1920) if VERT else (1080, 1350)
L = 90; R = 930 if VERT else W - L          # su TikTok i testi restano a sinistra di x=930
TOP = 150 if VERT else 0; BOT = 1510 if VERT else H   # e tra y=130 e y=1510
hexrgb = lambda h: tuple(int(h.lstrip('#')[i:i + 2], 16) for i in (0, 2, 4))

def wrap(d, text, font, maxw):
    out, cur = [], ''
    for w in text.split():
        t = (cur + ' ' + w).strip()
        if d.textlength(t, font=font) <= maxw: cur = t
        else: out.append(cur); cur = w
    return out + [cur]

def para(d, x, y, text, font, fill, maxw, gap):
    for ln in wrap(d, text, font, maxw): d.text((x, y), ln, font=font, fill=fill); y += gap
    return y

def logo(im, x, y, w=230, which='navy'):
    lg = Image.open(os.path.join(P, f'logo-{which}.png')); lg = lg.resize((w, int(w * lg.height / lg.width)), Image.LANCZOS); im.paste(lg, (x, y), lg)

def fascia(im, foto, fh):
    """Foto in alto a tutta larghezza, alta fh, ritagliata sul fuoco (fx, fy in frazioni), sfumata nel crema."""
    src = Image.open(foto['file']).convert('RGB'); zw = foto.get('zoom', 1.0)
    sc = max(W / src.width, fh / src.height) * zw; r = src.resize((int(src.width * sc) + 1, int(src.height * sc) + 1), Image.LANCZOS)
    fx, fy = foto['fuoco']; x = min(max(int(fx * r.width - W / 2), 0), r.width - W); y = min(max(int(fy * r.height - fh / 2), 0), r.height - fh)
    r = r.crop((x, y, x + W, y + fh))
    sf = Image.new('L', (1, fh)); g = int(fh * 0.55)
    for yy in range(fh): sf.putpixel((0, yy), 255 if yy < fh - g else int(255 * (fh - yy) / g))
    im.paste(r, (0, 0), sf.resize((W, fh)))

def base(s, n, tot, titolo=None, foto=None):
    im = Image.new('RGB', (W, H), CREAM)
    fh = 0
    if foto: fh = int(H * (0.19 if VERT else 0.31)) + (TOP if VERT else 0); fascia(im, foto, fh)
    d = ImageDraw.Draw(im, 'RGBA')
    c1, c2 = s['_c']
    d.rectangle([0, 0, 18, H], fill=c1); d.rectangle([18, 0, 26, H], fill=c2)      # fascia nei colori della squadra
    y0 = TOP + 80
    if foto:
        lab = 'IL PROTAGONISTA'; d.rounded_rectangle([L, y0 - 10, L + d.textlength(lab, font=K(26)) + 44, y0 + 42], radius=26, fill=CREAM)
        d.text((L + 22, y0), lab, font=K(26), fill=c1)
        if titolo: d.text((L, fh - 110), titolo, font=T(104), fill=NAVY)
        if foto.get('credito'): im = foto_post.credito_verticale(im, foto['credito'], x=(W - 44) if not VERT else 955, y=60, colore=(247, 242, 232, 200), size=18); d = ImageDraw.Draw(im, 'RGBA')
        s['_im'] = im
        y0 = fh - 160
    else:
        d.text((L, y0), 'IL PROTAGONISTA', font=K(26), fill=c1)
        d.text((L + d.textlength('IL PROTAGONISTA', font=K(26)) + 16, y0), '·  ' + f"{s['nome']} {s['cognome']}".upper(), font=K(26), fill=GREY)
    if titolo and not foto:
        d.text((L, y0 + 50), titolo, font=T(118), fill=NAVY)
    fy = BOT - 112
    d.line([(L, fy), (R, fy)], fill=NAVY + (60,), width=2); d.rectangle([L, fy - 1, L + 60, fy + 2], fill=c1)
    logo(im, L, fy + 22, 200)
    t = f'{n}/{tot}'; d.text((R - d.textlength(t, font=K(26)), fy + 24), t, font=K(26), fill=c1)
    return im, d, y0 + 200

def copertina(s, out):
    c1, c2 = s['_c']; fh = int(H * (0.70 if VERT else 0.80))
    img, cred, info = foto_post.foto_per_post([f"{s['nome']} {s['cognome']}"], [s['squadra']], W, fh, CREAM, 'auto', sfumatura=0.62, nota='protagonista')
    im = Image.new('RGB', (W, H), CREAM); im.paste(img, (0, 0)); d = ImageDraw.Draw(im, 'RGBA')
    d.rectangle([0, 0, 18, H], fill=c1); d.rectangle([18, 0, 26, H], fill=c2)
    d.rounded_rectangle([L, TOP + 70, L + 300, TOP + 122], radius=26, fill=CREAM); d.text((L + 22, TOP + 80), 'IL PROTAGONISTA', font=K(26), fill=c1)
    y = fh - (400 if VERT else 360)
    if s.get('gancio'):
        g = s['gancio'].upper(); fg = T(60); gl = wrap(d, g, fg, R - L - 40); gy = y - 30 - 62 * len(gl)
        d.rounded_rectangle([L - 4, gy - 14, L + max(d.textlength(t, font=fg) for t in gl) + 30, gy + 62 * len(gl) + 4], radius=10, fill=NAVY)
        for t in gl: d.text((L + 12, gy - 6), t, font=fg, fill=MINT); gy += 62
    wn = d.textlength(s['nome'].upper(), font=T(84))
    d.rectangle([L - 4, y + 6, L + wn + 24, y + 98], fill=c1)
    d.text((L + 10, y + 2), s['nome'].upper(), font=T(84), fill=CREAM)
    d.text((L - 6, y + 80), s['cognome'].upper(), font=T(210), fill=NAVY)
    y = para(d, L, y + 300, s['sottotitolo'], K(34), INK, R - L, 46)
    fy = BOT - 112; d.line([(L, fy), (R, fy)], fill=NAVY + (60,), width=2); d.rectangle([L, fy - 1, L + 60, fy + 2], fill=c1)
    logo(im, L, fy + 22, 200); t = f"1/{s['_tot']}"; d.text((R - d.textlength(t, font=K(26)), fy + 24), t, font=K(26), fill=c1)
    if cred: im = foto_post.credito_verticale(im, cred, x=(W - 44) if not VERT else 955, y=60, colore=(247, 242, 232, 200), size=18)
    im.save(out, quality=92); return info, cred

def identita(s, out, n):
    im, d, y = base(s, n, s['_tot'], "CARTA D'IDENTITÀ")
    passo = (BOT - 170 - y) // len(s['identita'])
    for i, (et, val) in enumerate(s['identita']):
        yy = y + i * passo
        d.text((L, yy), et.upper(), font=K(28), fill=s['_c'][0])
        para(d, L, yy + 42, val, T(74), NAVY, R - L, 74)
        d.line([(L, yy + passo - 24), (R, yy + passo - 24)], fill=NAVY + (35,), width=2)
    im.save(out, quality=92)

def viaggio(s, out, n):
    im, d, y = base(s, n, s['_tot'], 'IL VIAGGIO', s.get('foto_viaggio')); c1 = s['_c'][0]
    if s.get('foto_viaggio'): y += 10
    x = L + 14; passo = (BOT - 190 - y) // max(1, len(s['viaggio']))
    passo = min(passo, 190); corto = passo < 160
    d.line([(x, y + 20), (x, y + 20 + passo * (len(s['viaggio']) - 1))], fill=NAVY + (90,), width=4)
    for i, (anni, sq, nota) in enumerate(s['viaggio']):
        yy = y + i * passo; ultimo = i == len(s['viaggio']) - 1
        r = 16 if ultimo else 11
        d.ellipse([x - r, yy + 20 - r, x + r, yy + 20 + r], fill=c1 if ultimo else NAVY)
        if corto:
            d.text((x + 44, yy - 2), anni, font=K(24), fill=c1 if ultimo else GREY)
            d.text((x + 44, yy + 24), sq.upper(), font=T(56), fill=NAVY)
            if nota: para(d, x + 44, yy + 84, nota, B(25), INK, R - x - 44, 32)
        else:
            d.text((x + 44, yy - 4), anni, font=K(26), fill=c1 if ultimo else GREY)
            d.text((x + 44, yy + 26), sq.upper(), font=T(64), fill=NAVY)
            if nota: para(d, x + 44, yy + 96, nota, B(28), INK, R - x - 44, 36)
    im.save(out, quality=92)

def tappe(s, out, n):
    im, d, y = base(s, n, s['_tot'], 'LE TAPPE'); c1 = s['_c'][0]
    passo = (BOT - 170 - y) // len(s['tappe'])
    for i, (tit, txt) in enumerate(s['tappe']):
        yy = y + i * passo
        d.rectangle([L, yy + 8, L + 10, yy + 62], fill=c1)
        y2 = para(d, L + 34, yy, tit.upper(), T(66), NAVY, R - L - 34, 66)
        para(d, L + 34, y2 + 8, txt, B(34), INK, R - L - 34, 46)
    im.save(out, quality=92)

def momento(s, out, n):
    f = s.get('foto_momento'); im, d, y = base(s, n, s['_tot'], 'IL MOMENTO', f); c1 = s['_c'][0]
    if f: y -= 10
    colw = (R - L) // len(s['numeri'])
    for i, (val, et) in enumerate(s['numeri']):
        x = L + i * colw
        d.text((x, y + 20), str(val), font=T(230), fill=c1 if i == 0 else NAVY)
        para(d, x, y + 255, et, K(30), GREY, colw - 20, 36)
    d.line([(L, y + 370), (R, y + 370)], fill=NAVY + (35,), width=2)
    y = para(d, L, y + 420, s['momento'], S(52), NAVY, R - L, 68)
    im.save(out, quality=92)

def chiusura(s, out, n):
    im, d, y = base(s, n, s['_tot']); c1 = s['_c'][0]
    y = TOP + (300 if not VERT else 420)
    for ln in wrap(d, s['domanda'], T(104), R - L): d.text((L, y), ln, font=T(104), fill=NAVY); y += 100
    y = para(d, L, y + 30, s.get('invito', 'Rispondi nei commenti. Ogni giovedì un nuovo protagonista.'), B(34), INK, R - L, 46)
    d.text((L, y + 60), 'TROVI TUTTO SUL SITO', font=K(28), fill=GREY)
    d.text((L, y + 100), 'calcioallday.it', font=T(96), fill=c1)
    if VERT: d.text((L, y + 210), 'Link in bio', font=K(32), fill=NAVY)
    im.save(out, quality=92)

if __name__ == '__main__':
    s = json.load(open(sys.argv[1])); outd = sys.argv[2]; os.makedirs(outd, exist_ok=True)
    s['_c'] = [hexrgb(c) for c in s['colori']]; s['_tot'] = 6
    suf = '-916' if VERT else ''
    info, cred = copertina(s, f'{outd}/prot-1{suf}.jpg')
    identita(s, f'{outd}/prot-2{suf}.jpg', 2); viaggio(s, f'{outd}/prot-3{suf}.jpg', 3)
    tappe(s, f'{outd}/prot-4{suf}.jpg', 4); momento(s, f'{outd}/prot-5{suf}.jpg', 5); chiusura(s, f'{outd}/prot-6{suf}.jpg', 6)
    print(json.dumps({'foto': info, 'credito': cred}, ensure_ascii=False))
