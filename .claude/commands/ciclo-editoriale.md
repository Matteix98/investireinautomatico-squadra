---
description: Fa lavorare tutta la squadra su un nuovo articolo, fino al riepilogo con semaforo da approvare
argument-hint: argomento dell'articolo
---
Argomento: $ARGUMENTS

Scegli uno slug (minuscolo, trattini) e usalo per tutti i file. Prima usa sequential-thinking per decidere angolo e struttura. Poi esegui in questo ordine, un passo alla volta:

1. `ricercatore-fonti`: prepara la scheda in `schede-fonti/slug.md` usando solo le fonti di `fonti-ammesse.md`.
2. `redattore`: scrive la bozza in `bozze/slug.md` partendo solo dalla scheda.
3. `verificatore-fonti` e `secondo-verificatore`: due verifiche indipendenti della stessa bozza, lanciate separate. Scrivono `riepiloghi/slug-verifica-1.md` e `riepiloghi/slug-verifica-2.md`; il secondo non deve leggere il lavoro del primo, e tu non passi all'uno il giudizio dell'altro.
4. Script senza IA: `python strumenti/controlli.py bozze/slug.md` e, per ogni calcolo citato nella bozza, `python strumenti/calcoli.py` (interesse, pac, bollo) con i numeri dell'articolo. Un controllo che fallisce o un calcolo che non torna è un errore da correggere.
5. `revisore-legale`: controlla avvisi, affiliazione, privacy, IA.
6. `editor-seo`: rende il testo umano e ottimizzato.
7. `ricercatore-immagini`: propone le foto con licenza e autore.
8. `controllore-rischio`: legge bozza, le due verifiche e gli esiti degli script, applica `semaforo.md` e scrive `riepiloghi/slug.md` nel formato di `riepiloghi/TEMPLATE.md`.
9. Riepilogo: mostrami il contenuto di `riepiloghi/slug.md` in breve (titolo, semaforo, frasi da leggere, foto) e chiedimi "sì pubblica [giorno] 7:00 / no".

Correzioni: se i passi 3, 4 o 8 trovano errori, rimanda la bozza al `redattore` e ripeti dal passo 3. Al massimo due giri di correzione. Se dopo due giri restano problemi, il semaforo è rosso: non presentarmi una bozza da approvare, mandami una nota breve con il motivo.

Silenzio: se non rispondo, è come un no. Silenzio = nessuna pubblicazione.
Aggiorna `registro-articoli.md` e `errori-ricorrenti.md` solo dopo il mio sì, o per annotare un errore corretto.

NON pubblicare su WordPress senza il sì esplicito: nessuna pubblicazione automatica.
