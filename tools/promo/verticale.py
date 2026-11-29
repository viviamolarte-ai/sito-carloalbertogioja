"""Versione 9:16 (1080x1920) per TikTok di una slide 1080x1350 delle rubriche.
Uso: python3 verticale.py <rubrica> <slide.jpg>... <cartella_uscita>
rubrica: campionato | fantacalcio | articolo | coppe

La slide resta intera e leggibile; sopra e sotto si allunga lo sfondo della
rubrica. La slide sta nella fascia centrale: in basso TikTok copre circa 400 px
con didascalia e pulsanti, in alto circa 150 px con le schede.
"""
import math, os, sys
from PIL import Image, ImageDraw

NAVY = (20, 38, 56); MINT = (69, 213, 165); CREAM = (247, 242, 232); GREEN = (36, 75, 61); TERRA = (174, 81, 69)
W, H = 1080, 1920
SCALE = 0.82          # la slide rimpicciolita: 886x1107
X0, TOP = 40, 200     # resta lontana dalla colonna dei pulsanti a destra (x > 940) e dalla didascalia in basso (y > 1500)

def fondo(rubrica):
    bg = {'campionato': NAVY, 'fantacalcio': GREEN, 'articolo': CREAM, 'coppe': TERRA}[rubrica]
    im = Image.new('RGB', (W, H), bg); d = ImageDraw.Draw(im, 'RGBA')
    if rubrica == 'campionato':
        for gy in range(0, H, 28):
            for gx in range(0, W, 28):
                a = int(55 * max(0, 1 - math.hypot(gx - W, gy) / 1500)) + 8
                d.ellipse([gx + 11, gy + 11, gx + 17, gy + 17], fill=(69, 213, 165, a))
    elif rubrica == 'fantacalcio':
        for x in range(0, W, 54): d.line([(x, 0), (x, H)], fill=(247, 242, 232, 14), width=1)
        for y in range(0, H, 54): d.line([(0, y), (W, y)], fill=(247, 242, 232, 14), width=1)
        d.rectangle([0, 0, 22, H], fill=MINT)
    elif rubrica == 'coppe':
        lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); ld = ImageDraw.Draw(lay)
        for ox, oy, base in ((W + 60, -60, 200), (-60, -60, 340)):
            for i in range(7):
                a = math.radians(base + i * 6); b = math.radians(base + i * 6 + 2.2)
                ld.polygon([(ox, oy), (ox + 3200 * math.cos(a), oy - 3200 * math.sin(a)), (ox + 3200 * math.cos(b), oy - 3200 * math.sin(b))], fill=(247, 242, 232, 22))
        im.paste(lay, (0, 0), lay)
    return im

def converti(rubrica, src, dst):
    sl = Image.open(src).convert('RGB')
    assert sl.size == (1080, 1350), f'{src}: attesa 1080x1350'
    sl = sl.resize((int(1080 * SCALE), int(1350 * SCALE)), Image.LANCZOS)
    im = fondo(rubrica)
    sh = Image.new('RGBA', (sl.width + 40, sl.height + 40), (0, 0, 0, 0)); ImageDraw.Draw(sh).rounded_rectangle([20, 26, sl.width + 20, sl.height + 26], radius=28, fill=(0, 0, 0, 70))
    im.paste(sh, (X0 - 20, TOP - 20), sh)
    # la slide diventa una scheda con angoli arrotondati e ombra leggera
    mask = Image.new('L', sl.size, 0); ImageDraw.Draw(mask).rounded_rectangle([0, 0, sl.width - 1, sl.height - 1], radius=28, fill=255)
    im.paste(sl, (X0, TOP), mask)
    im.save(dst, quality=92)

if __name__ == '__main__':
    rub, *files, out = sys.argv[1:]
    os.makedirs(out, exist_ok=True)
    for f in files:
        converti(rub, f, os.path.join(out, os.path.basename(f).replace('.jpg', '-916.jpg')))
    print('ok', len(files))
