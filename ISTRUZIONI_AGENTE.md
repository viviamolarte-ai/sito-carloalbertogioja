# Regole per l'aggiornamento automatico del sito

Sito: https://carloalbertogioja.com (GitHub Pages dal ramo `main`: ciò che è su main è pubblicato), HTML statico bilingue IT/EN.

## Cosa aggiornare
- **index.html**
  - Hero `.h-news`: TUTTI gli eventi futuri (un evento esce dall'hero solo quando la sua data è passata — richiesta di Carlo del 07/12/2026), poi i più recenti passati fino ad arrivare ad almeno 4 voci; ordine cronologico DECRESCENTE.
  - `#appuntamenti` ("In scena"): tutti gli eventi futuri + SEMPRE almeno gli 8 eventi passati più recenti, righe complete `.event-row` (testi IT + EN con classe `en-s` e `style="display:none"`), ordine cronologico DECRESCENTE.
  - Archivio eventi passati (a scomparsa): solo gli eventi più vecchi oltre quegli 8, righe compatte `opacity:.6`, ordine DECRESCENTE.
  - Bio, premi, teatri, media: solo con fatti verificati (email di Carlo, articoli, CV).
- **direttore.html** "Direzioni selezionate": aggiungere i concerti in cui Carlo dirige.
- **cantante.html** repertorio: aggiungere ruoli nuovi.

## Regole
- Voce: sempre **Basso** (non basso-baritono).
- NON inserire eventi in cui Carlo canta solo come artista del coro (es. Carmina Burana 2026).
- Mai compensi, IBAN, dati personali, indirizzi privati.
- Scarta omonimi e notizie non pertinenti.
- Lavorare su un branch `bozza-AAAA-MM-GG` e aprire una Pull Request. Anteprima per Carlo: https://raw.githack.com/viviamolarte-ai/sito-carloalbertogioja/<ramo>/index.html. Mai fare merge su `main` senza l'ok di Carlo.
- Ogni nuovo articolo su Carlo va come prima scheda in `<section id="press">` di index.html.
- Non togliere i file `CNAME` e `.nojekyll`.

## Pubblicazione (dal 30/11/2026)
- Hosting: GitHub Pages, ramo `main`, cartella `/ (root)`, dominio personalizzato `carloalbertogioja.com` con HTTPS obbligatorio. Netlify non pubblica più il sito.
- DNS su Porkbun: 4 record A verso GitHub (185.199.108.153, .109.153, .110.153, .111.153) e CNAME `www` → `viviamolarte-ai.github.io`. Non toccare i record MX e TXT (posta).
- Dopo il merge su `main` il sito si aggiorna in 1-2 minuti: verificare sempre https://carloalbertogioja.com.

## Avvisi a Carlo (richiesta del 30/11/2026)
- Ogni volta che trovi novità da inserire (nuovi eventi, articoli per la Rassegna stampa, ruoli, premi), avvisa subito Carlo con una notifica push: cosa hai trovato, cosa proponi di cambiare, link all'anteprima e alla Pull Request.
- Se non c'è nulla da inserire, non mandare notifiche.
