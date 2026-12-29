"""Reel «a sfoglio» per Instagram (decisione di Carlo del 16/12/2026).

Trasforma le slide 9:16 (1080x1920) di un carosello in un video da pubblicare
come Reel su Instagram: le slide scorrono una dopo l'altra con un leggero zoom
(movimento dal primo fotogramma) e una dissolvenza breve, con una base musicale.
Solo Instagram: TikTok e Facebook restano come sono.

Uso:
  python3 tools/promo/sfoglio.py <uscita.mp4> <slide1.jpg> <slide2.jpg> ... \
      [--musica base.mp3] [--secondi auto, 1,1-1,4] [--prima 1.5]
  (Carlo, 29/12/2026: su Instagram reel di 7-8 secondi al massimo)

- Le slide devono essere le versioni 9:16 (cartelle tiktok/ dell'archivio,
  oppure FORMATO=916 degli script). Se una slide è 4:5 viene centrata su fondo
  navy, ma è meglio usare il 9:16.
- --prima: durata della prima slide (il gancio deve arrivare subito, quindi è
  più corta delle altre).
- --musica: una base di social/reel/musica/ del repository calcioallday
  (licenza Pixabay: vedi LICENZE.md). Senza musica il video esce muto.
- Produce anche <uscita>-copertina.jpg (prima slide) per la copertina del Reel.
"""
import argparse, os, subprocess, sys, tempfile, shutil
from PIL import Image

NAVY = (20, 38, 56)
W, H, FPS = 1080, 1920, 30
XF = 0.35  # durata della dissolvenza tra slide, secondi


def prepara(src, dst):
    im = Image.open(src).convert('RGB')
    if im.size != (W, H):
        bg = Image.new('RGB', (W, H), NAVY)
        im.thumbnail((W, H))
        bg.paste(im, ((W - im.width) // 2, (H - im.height) // 2))
        im = bg
    im.save(dst, quality=95)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('uscita')
    ap.add_argument('slide', nargs='+')
    ap.add_argument('--musica')
    ap.add_argument('--secondi', type=float, default=None)  # se manca: calcolata per restare sui 7-8 secondi (Carlo, 29/12)
    ap.add_argument('--prima', type=float, default=1.5)
    a = ap.parse_args()
    if len(a.slide) < 2:
        sys.exit('servono almeno 2 slide')
    tmp = tempfile.mkdtemp()
    try:
        if a.secondi is None:
            n = max(len(a.slide) - 1, 1)
            a.secondi = max(1.1, min(1.4, (7.8 - a.prima - 1.1) / n))
        durate = [a.prima] + [a.secondi] * (len(a.slide) - 1)
        durate[-1] += 0.8  # l'ultima slide («Trovi tutto sul sito») resta un po' di più
        inputs, filtri = [], []
        for i, (s, d) in enumerate(zip(a.slide, durate)):
            p = os.path.join(tmp, f's{i}.jpg'); prepara(s, p)
            frames = int(round((d + XF) * FPS))
            inputs += ['-loop', '1', '-t', f'{d + XF:.2f}', '-i', p]
            # zoom lento dall'1.00 all'1.04: c'è movimento già al fotogramma 0
            filtri.append(
                f"[{i}:v]scale={W*2}:{H*2},zoompan=z='1+0.04*on/{frames}':"
                f"x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={frames}:s={W}x{H}:fps={FPS},"
                f"setsar=1,format=yuv420p[v{i}]")
        cur, t = 'v0', durate[0]
        for i in range(1, len(a.slide)):
            filtri.append(f"[{cur}][v{i}]xfade=transition=fade:duration={XF}:offset={t:.2f}[x{i}]")
            cur, t = f'x{i}', t + durate[i]
        totale = t + XF
        cmd = ['ffmpeg', '-y', '-loglevel', 'error'] + inputs
        if a.musica:
            cmd += ['-i', a.musica]
            ia = len(a.slide)
            filtri.append(f"[{ia}:a]atrim=0:{totale:.2f},afade=t=in:d=0.3,"
                          f"afade=t=out:st={max(totale - 1.2, 0):.2f}:d=1.2,volume=0.8[a]")
        cmd += ['-filter_complex', ';'.join(filtri), '-map', f'[{cur}]']
        if a.musica:
            cmd += ['-map', '[a]', '-c:a', 'aac', '-b:a', '160k']
        cmd += ['-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-pix_fmt', 'yuv420p',
                '-r', str(FPS), '-t', f'{totale:.2f}', '-movflags', '+faststart', a.uscita]
        subprocess.run(cmd, check=True)
        cop = os.path.splitext(a.uscita)[0] + '-copertina.jpg'
        shutil.copy(os.path.join(tmp, 's0.jpg'), cop)
        print(f'ok {a.uscita} ({totale:.1f} s, {len(a.slide)} slide) · copertina {cop}')
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


if __name__ == '__main__':
    main()
