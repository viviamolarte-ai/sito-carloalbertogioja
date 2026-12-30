"""Post «L'articolo» (rubrica articoli) dall'articolo del giorno del sito.
Uso: [ANTEPRIME=frasi.json] python3 articolo.py <repo_sito> <slug|latest> <cartella_uscita>
(frasi.json: lista JSON con una frase per capitolo, che spiega cosa si legge; senza, le frasi si prendono dal testo)
Produce articolo-1..3.jpg (1080x1350) e post.json con i testi per rete.
Grafica: fondo crema, titoli Source Serif, doppio filetto da testata, retino
terracotta in basso a destra. Testi presi solo dall'articolo pubblicato.
"""
import json, os, random, sys, datetime
from PIL import Image, ImageDraw, ImageFont
H0 = os.path.dirname(os.path.abspath(__file__))
F = lambda n, s: ImageFont.truetype(os.path.join(H0, n), s)
T = lambda s: F('barlow-condensed-800.ttf', s)
B = lambda s: F('inter-400.ttf', s)
K = lambda s: F('inter-600.ttf', s)
S = lambda s: F('serif-700.ttf', s)
NAVY = (20, 38, 56); CREAM = (247, 242, 232); TERRA = (174, 81, 69); INK = (23, 33, 43); GREY = (89, 103, 117)
VERT = os.environ.get('FORMATO') == '916'   # TikTok: 1080x1920 nativo
W, H, L = 1080, (1380 if VERT else 1350), 90
R = 150 if VERT else 90   # in verticale si lascia libera la colonna dei pulsanti di TikTok
TW = W - L - R           # larghezza utile del testo
MESI = 'gennaio febbraio marzo aprile maggio giugno luglio agosto settembre ottobre novembre dicembre'.split()
GIORNI = 'lunedì martedì mercoledì giovedì venerdì sabato domenica'.split()

repo, slug, out = sys.argv[1], sys.argv[2], sys.argv[3]
os.makedirs(out, exist_ok=True)
src = open(f'{repo}/src/data/editorial/launchArticles.ts').read()
arts = json.loads(src[src.index('= [') + 2: src.rindex(']') + 1])
art = max(arts, key=lambda a: a['publishedAt']) if slug == 'latest' else next(a for a in arts if a['slug'] == slug)
dt = datetime.datetime.fromisoformat(art['publishedAt'])
when = f"{GIORNI[dt.weekday()]} {dt.day} {MESI[dt.month - 1]}".upper()
heads = [b['text'] for b in art['body'] if b['type'] == 'h2'][:4]
# Sotto ogni capitolo una frase che dice cosa si legge (Carlo, 30/12: il solo elenco dei titoletti non serve).
# Si possono scrivere a mano in ANTEPRIME=<file.json> (lista di frasi, una per capitolo, max ~110 caratteri);
# altrimenti si prende la prima frase del capitolo, accorciata.
import re as _re0
def _anteprima_auto(h):
    """Ripiego: la frase più informativa del capitolo (con nomi o numeri, non un attacco a effetto)."""
    i = next(k for k, b in enumerate(art['body']) if b['type'] == 'h2' and b['text'] == h)
    frasi = []
    for b in art['body'][i + 1:]:
        if b['type'] == 'h2': break
        if b['type'] == 'p': frasi += _re0.split(r'(?<=[.!?])\s+', b['text'].strip())
    def punti(f):
        p = 0
        if 50 <= len(f) <= 130: p += 3
        elif len(f) < 35: p -= 3
        if _re0.match(r"(Per questo|Ma |E |Eppure|Così|Anche|Poi|Qui|Lì|Questo|Quello|Allora)", f): p -= 3
        p += min(3, len(_re0.findall(r"(?<!^)(?<![.!?] )\b[A-ZÀ-Ý][a-zà-ÿ]+", f)))
        p += min(2, len(_re0.findall(r"\d", f)))
        return p
    if not frasi: return ''
    f = max(frasi[:6], key=punti)
    if len(f) > 120: f = f[:117].rsplit(' ', 1)[0].rstrip(',;:') + '…'
    return f
_ant_file = os.environ.get('ANTEPRIME')
ANT = json.load(open(_ant_file)) if _ant_file and os.path.exists(_ant_file) else [_anteprima_auto(h) for h in heads]
if not (_ant_file and os.path.exists(_ant_file)):
    print('NOTA: slide 2 con frasi prese dal testo. Meglio scriverle a mano: ANTEPRIME=file.json con una frase per capitolo (cosa si legge, max ~110 caratteri).')
LOGO = Image.open(os.path.join(H0, 'logo-navy.png'))
# Foto in copertina (decisione di Carlo del 30/12/2026): archivio in social/foto del repo calcioallday
try:
    sys.path.insert(0, os.path.join(os.path.abspath(repo), '..', 'social', 'foto', 'tools')); import foto_post
except Exception as e:
    foto_post = None; print('ATTENZIONE: archivio foto non trovato, copertina senza foto:', e)
PH = 470   # altezza della fascia con la foto

def wrap(d, text, font, maxw):
    res, cur = [], ''
    for w in text.split():
        t = (cur + ' ' + w).strip()
        if d.textlength(t, font=font) <= maxw: cur = t
        else: res.append(cur); cur = w
    return res + [cur]

def base(n, tot=3):
    im = Image.new('RGB', (W, H), CREAM); d = ImageDraw.Draw(im, 'RGBA')
    for gy in range(22):
        for gx in range(22):
            x, y = W - 30 - gx * 24, H - 140 - gy * 24
            r = max(0, 9 - (gx + gy) * 0.32)
            if r > .6: d.ellipse([x - r, y - r, x + r, y + r], fill=(174, 81, 69, 40))
    tw = None
    lg = LOGO.resize((280, int(280 * LOGO.height / LOGO.width)), Image.LANCZOS); im.paste(lg, (L, 92), lg)
    f = K(26); t = "L'ARTICOLO"; tw = d.textlength(t, font=f)
    tw = d.textlength(t, font=f); d.rounded_rectangle([W - R - tw - 36, 96, W - R, 146], radius=25, fill=NAVY); d.text((W - R - tw - 18, 105), t, font=f, fill=CREAM)
    d.line([(L, 196), (W - R, 196)], fill=INK, width=4); d.line([(L, 206), (W - R, 206)], fill=INK, width=1)
    d.line([(L, H - 112), (W - R, H - 112)], fill=INK + (70,), width=2); d.rectangle([L, H - 113, L + 60, H - 110], fill=TERRA)
    d.text((L, H - 90), 'calcioallday.it/news', font=K(28), fill=INK)
    s = f'{n}/{tot}'; d.text((W - R - d.textlength(s, font=K(26)), H - 88), s, font=K(26), fill=TERRA)
    return im, d

def texture(d, y0, y1):
    rnd = random.Random(7)
    if y1 - y0 < 80: return
    for x0, x1 in ([(L, 330), (380, 640), (670, 990)] if not VERT else [(L, 300), (350, 590), (640, W - R)]):
        y = y0
        while y < y1:
            ln = x1 - x0 if rnd.random() > .15 else int((x1 - x0) * rnd.uniform(.4, .8))
            d.rectangle([x0, y, x0 + ln, y + 7], fill=(23, 33, 43, 14)); y += 22
            if rnd.random() < .07: y += 26
    for x in ((355, 655) if not VERT else (325, 615)): d.line([(x, y0), (x, y1)], fill=(23, 33, 43, 18), width=2)

def save(im, path):
    if VERT:
        full = Image.new('RGB', (W, 1920), CREAM); full.paste(im, (0, 130)); im = full
    im.save(path, quality=92)

def button(d, text):
    f = T(50); w = d.textlength(text, font=f)
    d.rounded_rectangle([L, H - 260, L + w + 68, H - 170], radius=12, fill=NAVY); d.text((L + 34, H - 244), text, font=f, fill=CREAM)

# 1 copertina
im, d = base(1)
Y0 = 236; FOTO = None
if foto_post:
    try:
        gioc, sq = foto_post.soggetti_da_testo(art['title'] + ' ' + art['summary'])
        FOTO = foto_post.foto_per_post(gioc, sq, W, PH, CREAM, sfumatura=0.6, nota=f"articolo {art['slug']}")
    except Exception as e:
        print('ATTENZIONE: foto non generata:', e)
if FOTO:
    fimg, cred, finfo = FOTO
    # il credito deve stare intero nella fascia (niente lettere tagliate) e, nel 9:16, a sinistra di x=930
    from PIL import ImageFont as _IF
    csz = 18
    while csz > 12 and _IF.load_default(size=csz).getlength(cred) + 10 > PH - 20: csz -= 1
    fimg = foto_post.credito_verticale(fimg, cred, x=(925 - (csz + 10)) if VERT else None, colore=(247, 242, 232, 210), size=csz)
    im.paste(fimg, (0, 214)); d = ImageDraw.Draw(im, 'RGBA'); Y0 = 214 + PH - 40
    json.dump(dict(finfo, credito=cred), open(f'{out}/foto.json', 'w'), ensure_ascii=False, indent=1)
d.text((L, Y0), f"{art['category'].upper()} · {when}", font=K(28), fill=TERRA)
size = 92
while True:
    lines = wrap(d, art['title'], S(size), TW)
    # il sommario deve finire sopra il bottone (H - 260): altrimenti si riduce ancora il titolo
    fondo = Y0 + 64 + len(lines) * int(size * 1.13) + 70 + len(wrap(d, art['summary'], B(40), TW)) * 58
    if (len(lines) <= 5 and fondo <= H - 290) or size <= 56: break
    size -= 4
y = Y0 + 64
for ln in lines: d.text((L, y), ln, font=S(size), fill=INK); y += int(size * 1.13)
y += 30; d.line([(L, y), (L + 120, y)], fill=TERRA, width=6); y += 40
# il sommario non deve mai toccare il bottone: se non entra, si tiene fino all'ultima frase intera che ci sta
import re as _re
somm = art['summary']; maxr = max(1, (H - 290 - y) // 58)
while len(wrap(d, somm, B(40), TW)) > maxr:
    frasi = _re.split(r'(?<=[.!?])\s+', somm)
    if len(frasi) > 1: somm = ' '.join(frasi[:-1])
    else: somm = ' '.join(somm.split()[:-1]) + '…'
for ln in wrap(d, somm, B(40), TW): d.text((L, y), ln, font=B(40), fill=GREY); y += 58
texture(d, y + 40, H - 300); button(d, 'LEGGI TUTTO SUL SITO')
save(im, f'{out}/articolo-1.jpg')

# 2 i capitoli dell'articolo
im, d = base(2)
d.text((L, 236), "NELL'ARTICOLO", font=K(28), fill=TERRA)
y = 300
HS, BS = (56, 34) if len(heads) <= 3 else (50, 31)
for i, h in enumerate(heads):
    d.text((L, y - 6), str(i + 1), font=S(110 if len(heads) <= 3 else 96), fill=TERRA)
    yy = y
    for ln in wrap(d, h, S(HS), TW - 110): d.text((L + 110, yy), ln, font=S(HS), fill=INK); yy += int(HS * 1.18)
    frase = ANT[i] if i < len(ANT) else ''
    if frase:
        yy += 6
        for ln in wrap(d, frase, B(BS), TW - 110)[:3]: d.text((L + 110, yy), ln, font=B(BS), fill=GREY); yy += int(BS * 1.42)
    y = max(y + 150, yy + 40)   # 150: la cifra non tocca il filetto con i titoletti di una riga
    if i < len(heads) - 1: d.line([(L, y - 24), (W - L, y - 24)], fill=(23, 33, 43, 40), width=2)
texture(d, y + 20, H - 300); button(d, 'CONTINUA SUL SITO')
save(im, f'{out}/articolo-2.jpg')

# 3 invito
im, d = base(3)
d.text((L, 236), 'OGNI MATTINA ALLE 7', font=K(28), fill=TERRA)
y = 300
INV = ['Trovi tutto', 'sul sito:', 'calcioallday.it'] if VERT else ['Un articolo', 'nuovo ogni giorno', 'su calcioallday.it']   # TikTok: link non cliccabili, si rimanda al sito e al link in bio
sz = 96   # riduce il corpo se una riga supera la larghezza utile (in 9:16 sforava x=930)
while sz > 60 and max(d.textlength(ln, font=S(sz)) for ln in INV) > TW: sz -= 2
for ln in INV:
    d.text((L, y), ln, font=S(sz), fill=INK); y += round(sz * 112 / 96)
y += 30; d.line([(L, y), (L + 120, y)], fill=TERRA, width=6); y += 40
for ln in wrap(d, "Risultati, pagelle, classifiche e l'articolo di oggi, tutto sul sito. Iscriviti alla newsletter del venerdì per non perderne uno.", B(40), TW):
    d.text((L, y), ln, font=B(40), fill=GREY); y += 58
texture(d, y + 40, H - 300); button(d, 'LINK IN BIO' if VERT else 'CALCIOALLDAY.IT')
save(im, f'{out}/articolo-3.jpg')

import re
first = next(b['text'] for b in art['body'] if b['type'] == 'p')
sents = re.split(r'(?<=[.!?])\s+', first); lead = ''
for x in sents:
    if len(lead) + len(x) > 230 and lead: break
    lead = (lead + ' ' + x).strip()
utm = lambda src, med: f"https://www.calcioallday.it/news/{art['slug']}?utm_source={src}&utm_medium={med}&utm_campaign=articolo-{dt:%Y%m%d}"
tags = '#SerieA #CalcioAllDay'
json.dump(dict(
    slug=art['slug'], title=art['title'],
    tiktok=dict(title=art['title'][:90], text=f"{lead} Trovi l'articolo completo sul sito: link in bio. {tags}"),
    instagram=f"{art['title']}\n\n{lead}\n\nL'articolo completo su calcioallday.it (link in bio).\n\n{tags}",
    facebook=f"{art['title']}\n\n{lead}\n\nLeggi l'articolo: {utm('facebook', 'post')}\n\n{tags}",
    links=dict(facebook=utm('facebook', 'post'))), open(f'{out}/post.json', 'w'), ensure_ascii=False, indent=1)
print('ok', art['slug'])
