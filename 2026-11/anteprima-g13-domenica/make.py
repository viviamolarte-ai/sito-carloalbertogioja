import sys, os, contextlib, io
sys.path.insert(0, '/home/claude/sito-carloalbertogioja/tools/promo')
_cwd = os.getcwd(); os.chdir('/tmp')
with contextlib.redirect_stdout(io.StringIO()):
    import rubriche as R
os.chdir(_cwd)
from rubriche import *
N = 5
def base(i, kicker):
    im, d = R.campionato_base()
    d.text((L, 240), kicker, font=K(30), fill=MINT)
    footer(d, CREAM, MINT, 'calcioallday.it/risultati')
    n = f'{i}/{N}'; d.text((880 - d.textlength(n, font=K(26)), H - 88), n, font=K(26), fill=MINT)
    return im, d
def fit(d, t, maxw, s=60):
    while d.textlength(t, font=T(s)) > maxw: s -= 2
    return T(s)
def row(d, y, h, t, a, hgt=120, s0=60):
    d.rounded_rectangle([L, y, W - L, y + hgt], radius=16, fill=GREEN)
    mw = (W - 2 * L - 60 - 170) / 2
    s = min(fit(d, h, mw, s0).size, fit(d, a, mw, s0).size); f = T(s)
    d.text((L + 30, y + (hgt - s) / 2 - 4), h, font=f, fill=CREAM)
    d.text((W - L - 30 - d.textlength(a, font=f), y + (hgt - s) / 2 - 4), a, font=f, fill=CREAM)
    d.text((540 - d.textlength(t, font=T(52)) / 2, y + (hgt - 52) / 2 - 4), t, font=T(52), fill=MINT)
def para(d, y, txt, size=40, col=CREAM):
    for ln in wrap(d, txt, B(size), W - 2 * L):
        d.text((L, y), ln, font=B(size), fill=col); y += int(size * 1.45)
    return y
def title(d, txt, y=300, s=120):
    for ln in wrap(d, txt, T(s), W - 2 * L): d.text((L, y), ln, font=T(s), fill=CREAM); y += int(s * .97)
    return y
def stat(d, y, big, small):
    d.rounded_rectangle([L, y, W - L, y + 132], radius=16, fill=CREAM)
    d.text((L + 30, y + 24), big, font=fit(d, big, 250, 80), fill=NAVY)
    x = L + 300
    ls = wrap(d, small, K(28), W - L - 30 - x)
    yy = y + 66 - len(ls) * 19
    for ln in ls: d.text((x, yy), ln, font=K(28), fill=GREEN); yy += 38
    return y + 154

# 1 apertura
im, d = base(1, 'SERIE A · SABATO 28 NOVEMBRE')
y = title(d, 'LAZIO E INTER IN CAMPO NELLO STESSO GIORNO.', s=100)
y = para(d, y + 40, 'Tre partite della 13ª giornata, dal primo pomeriggio alla sera.')
y += 55
def row2(d, y, h, t, a, hgt):
    row(d, y, h, t, a, hgt)

# 1 apertura
im, d = base(1, 'SERIE A · DOMENICA 29 NOVEMBRE')
y = title(d, 'QUATTRO PARTITE, DA UDINE A COMO.', s=100)
y = para(d, y + 30, 'La domenica della 13ª giornata, dall’ora di pranzo alla sera.')
y += 40
for h, t, a in (('UDINESE', '12:30', 'FIORENTINA'), ('SASSUOLO', '15:00', 'NAPOLI'), ('ROMA', '18:00', 'MONZA'), ('COMO', '20:45', 'JUVENTUS')):
    row(d, y, h, t, a, 116); y += 134
im.save('anteprima-1.jpg', quality=92)

def match(i, ora, citta, h, a, tit, stats, chiusa=None):
    im, d = base(i, f'ORE {ora} · {citta}')
    row(d, 300, h, 'OGGI', a, 128)
    y = title(d, tit, 490, 88)
    y += 45
    for b, s in stats: y = stat(d, y, b, s)
    if chiusa: para(d, y + 6, chiusa, 34)
    return im
match(2, '12:30', 'UDINE', 'UDINESE', 'FIORENTINA',
      'L’UDINESE IN CASA NON HA ANCORA VINTO.',
      [('1 N · 5 P', 'Le sei partite dell’Udinese in casa in questo campionato'),
       ('6 E 9', 'I punti di Udinese e Fiorentina dopo dodici giornate'),
       ('2 SU 6', 'Le vittorie della Fiorentina di Grosso in trasferta')]).save('anteprima-2.jpg', quality=92)
match(3, '15:00', 'REGGIO EMILIA', 'SASSUOLO', 'NAPOLI',
      'IL SASSUOLO HA PERSO LE ULTIME CINQUE.',
      [('5 KO', 'Di fila per il Sassuolo di Aquilani, dalla 8ª alla 12ª giornata'),
       ('4', 'Le partite del Napoli di Allegri senza gol subiti'),
       ('4 + 1', 'Gol e assist di Kevin De Bruyne, il miglior marcatore del Napoli')]).save('anteprima-3.jpg', quality=92)
match(4, '18:00', 'ROMA', 'ROMA', 'MONZA',
      'MALEN E VARELA, I DUE BOMBER DEL CAMPIONATO.',
      [('12 GOL', 'Donyell Malen, il capocannoniere della Serie A'),
       ('11 SU 20', 'Gustavo Varela, i suoi gol sui 20 segnati dal Monza'),
       ('0 KO', 'La Roma di Gasperini: nove vittorie e tre pareggi')]).save('anteprima-4.jpg', quality=92)
match(5, '20:45', 'COMO', 'COMO', 'JUVENTUS',
      'IL COMO IN CASA NON HA ANCORA PERSO.',
      [('4 V · 1 N', 'Le cinque partite del Como in casa in questo campionato'),
       ('6', 'Le partite della Juventus di Spalletti senza gol subiti'),
       ('3 + 3', 'Gol e assist di Nico Paz in campionato')],
      'Risultati e classifica aggiornati sul sito.').save('anteprima-5.jpg', quality=92)
print('ok')
