# Esito controllo legale: 2026-11-09-pac-etf

- Bozza esaminata: bozze/2026-11-09-pac-etf.md
- sha256 ricevuto dal comando (riportato, non ricalcolato da me: non avevo strumenti per calcolarlo): 729ffb40606adc28157c875b755aa798f567dcd6ca6184b6f06504fbf418fc5d
- Tipo di controllo: ripetizione dopo l'aggiunta della sola copertina (testo dichiarato identico alla versione già verificata)

## Esito: OK

Nessun problema bloccante. Un solo punto da far confermare al comando (sha256, vedi sotto).

## Avvisi obbligatori (avvisi-standard.md)

| Avviso | Presente | Righe |
|---|---|---|
| Non è consulenza finanziaria / scopo informativo | Sì, testo identico allo standard | 134 |
| Rischio di perdita del capitale / rendimenti passati | Sì, testo identico allo standard | 135 |
| Disclosure di affiliazione (+ Amazon Associates) | Non richiesta: nessun link di affiliazione nella bozza (gli unici link sono Banca d'Italia e Pexels) | n/a |
| Uso dell'IA, controllato dall'autore | Sì, testo identico allo standard | 136 |

Rafforzano gli avvisi: riga 21 ("non è un consiglio"), righe 58, 74, 120 (il 5% è un'ipotesi, non una previsione), riga 45 (nessuna promessa di guadagno), riga 112 (rimando agli avvisi).

## Checklist

- Consulenza: nessun "compra/vendi" né raccomandazione personalizzata. Riga 96 riporta un'indicazione della Banca d'Italia ed è esplicitamente non un consiglio. OK.
- Promesse di rendimento: nessuna. L'esempio da 15436,32 euro è dichiarato ipotetico e si ricorda il caso a rendimento zero. OK.
- Dati personali: nessuno. OK.
- Citazioni: la fonte (Banca d'Italia, "Economia per tutti") è citata nel front matter e nel testo; il testo è parafrasato, nessuna frase copiata evidente. OK. Non ho rifatto il confronto parola per parola, che era già stato fatto sulla versione verificata (testo identico).
- Cifre del calcolo (12000 e 15436,32): fuori dal mio ambito (verificatore-fonti); non modificate.

## Immagine di copertina

- Foto reale Pexels, non risulta etichettata IA. Verificato con WebFetch: autore Towfiqu barbhuiya, "License: Free", metadati fotocamera Fujifilm X-T2, 2017. OK.
- Licenza: Pexels License (uso gratuito, anche commerciale), indicata nel front matter (riga 10). OK.
- Credito presente sotto il titolo con link alla pagina Pexels (riga 17). OK.
- Alt text in italiano, descrittivo e coerente con la foto "piantina che germoglia da monete" (righe 11 e 16). OK.
- Persone: nessuna nella foto (le miniature "More like this" con mani sono foto diverse). OK.
- Tema "pianta che cresce dalle monete": è una metafora generica di crescita del denaro e potrebbe suggerire un guadagno. È attenuata dal testo (righe 45, 58, 74, 120) e dagli avvisi in chiusura. Nessuna promessa esplicita, quindi non è un problema di conformità. Suggerimento facoltativo: non aggiungere didascalie o testo social che leghino la foto a "crescita" del capitale.
- LINK_ROTTO di controlli.py sui link pexels.com: falso positivo (Pexels risponde 403 agli script). Pagina esistente verificata a mano, sia dal comando sia da me.

## Problemi

1. Nota (non bloccante): l'unica nota è sull'sha256. Non potendolo ricalcolare, ho riportato quello ricevuto. Il comando deve confermare che corrisponda al file letto (`sha256sum`).
2. Nota (non bloccante): il front matter "fonti" elenca solo la pagina Banca d'Italia. Il credito Pexels è nel blocco "immagine". Nessuna correzione necessaria.

Nessuna correzione richiesta al testo. Nessuna modifica fatta alla bozza.
