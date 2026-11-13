# Pubblicazione: imposta di bollo, aggiornamento v15

- Post WordPress: 1623, slug `imposta-di-bollo-conto-titoli` (invariato), stato `publish`.
- Approvazione: "si pubblica" di Matteo, 11 novembre 2026, ore 22:53, sul riepilogo v15 (semaforo Giallo).
- Bozza pubblicata: `bozze/2026-11-10-imposta-bollo-aggiornamento-v15.md`, sha256 `c2a187408fd4fe2339d2ef21591b546eb65d992b6df569a49bfb1e739d8af107`.
- Aggiornato l'11 novembre 2026 (campo `modified` del sito: 2026-11-11T22:01:25), dal wp-admin di Matteo in Chrome, via REST.
- Copia prima: `backup/post-1623-prima-2026-11-11.json` (versione del 21 ottobre 2026). Copia dopo: `backup/post-1623-dopo-2026-11-11.json`.

## Cosa è cambiato sul sito
- Solo il contenuto del post. Titolo, slug, immagine in evidenza (media 1793) e foto nel testo (media 1768) invariati.
- Il front matter della bozza non è stato incollato.
- Link interni resi assoluti; citazione, separatore e nota di metodo con lo stesso markup di prima.

## Controlli dopo la pubblicazione
- HTML inviato: sha256 `fd90daa3a4735a70dd5f72f39bab61758bbab1a530d3772c492209d7edd1643f`, uguale nel browser e in locale prima dell'invio.
- Il contenuto restituito da WordPress è identico a quello inviato.
- Testo pubblico (REST) confrontato con la bozza convertita: uguale, 15.907 caratteri; 23 link, stessi indirizzi.
- Pagina pubblica: stato 200, mostra "Ultimo aggiornamento: 11 novembre 2026", non mostra più "6 ottobre 2026", la foto è presente.

## Rimasto da fare
- Meta description non aggiornata: sul sito dice "valore degli investimenti", la bozza dice "valore dei prodotti finanziari".
- Manca `-foto.md` con autore e licenza delle immagini 1768 e 1793 (punto di Giallo).

## Aggiornamento del 12 novembre 2026
- Riassunto (excerpt) del post allineato alla bozza l'11-11 alle 22:07: "valore dei prodotti finanziari".
- La meta description pubblica NON è cambiata: la scrive il plugin SureRank da un suo campo. Da correggere nel wp-admin (Chrome non raggiungibile il 12-11 alle 4:30).
- Pagina con indirizzo normale verificata il 12-11: mostra "11 novembre 2026". La sitemap elenca 27 articoli.
- File foto creato: autore e licenza non trovati.
