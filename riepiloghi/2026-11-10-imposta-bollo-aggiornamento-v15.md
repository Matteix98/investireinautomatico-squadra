# Riepilogo: Imposta di bollo sul conto titoli: quanto costa davvero

Slug: 2026-11-10-imposta-bollo-aggiornamento-v15
Bozza: bozze/2026-11-10-imposta-bollo-aggiornamento-v15.md
Impronta sha256 della bozza: c2a187408fd4fe2339d2ef21591b546eb65d992b6df569a49bfb1e739d8af107 (calcolata dalla sessione principale con sha256sum; il controllore non ha una shell e non l'ha ricalcolata)
ID WordPress: 1623 (aggiornamento di un post già pubblicato)
Data proposta (Europe/Rome): 2026-11-13 07:00 (venerdì, primo giorno utile della cadenza lun/mer/ven; proposta del controllore, non indicata nel compito)

## Titolo
- Titolo WordPress: "Imposta di bollo sul conto titoli: quanto costa davvero" (invariato rispetto al post pubblicato).
- Titolo SEO: non disponibile, `riepiloghi/2026-11-10-imposta-bollo-aggiornamento-v15-seo.md` non esiste. Secondo il compito il titolo resta quello del post pubblicato.
- Slug di WordPress: imposta-di-bollo-conto-titoli (dal compito e dal front matter della bozza).

## Semaforo
Giallo - nessuna condizione di Rosso risulta dai file letti, ma si applicano tre punti di Giallo di `semaforo.md`: fonti più vecchie di 12 mesi, un dato con una sola fonte non primaria (citazione di Graham), manca il file -foto.md e autore e licenza dell'immagine non sono documentati.

### Condizioni di Rosso, una per una
- verifica-1 e verifica-2: presenti.
- legale: presente, "Esito: OK", nessuna correzione obbligatoria.
- Impronte sha256: la stessa (c2a18740...af107) nel compito, in legale, in verifica-1 e in verifica-2; `controlli.py` è stato eseguito dalla sessione principale sulla stessa bozza. Limite: legale e verificatori riportano l'impronta ricevuta, nessuno di loro l'ha ricalcolata.
- Cifre, norme e date della bozza: confrontate riga per riga con le due tabelle. Non ho trovato valori assenti da entrambe né righe "non verificabile" (verifica-1: 52 su 52 "verificata"; verifica-2: 49 su 49 "OK").
- Dato senza fonte: nessuno.
- Disaccordo tra verificatori su norma, aliquota, scadenza o cifra di calcolo: nessuno.
- Calcoli e controlli: tornano (sotto).
- Avvisi obbligatori: presenti alle righe 163-165, testo identico ad `avvisi-standard.md` secondo il revisore legale; nessun link di affiliazione.
- [DA VERIFICARE] residui nella bozza: nessuno.

### Punti di Giallo, uno per uno
1. Fonte vecchia di oltre 12 mesi (colonna "data fonte"). Quasi tutte: Circolare 48/E (21-12-2012), pagina MEF (2012), Circolare 15/E (10-5-2013), Risoluzione 84/E (16-9-2014), Risposta 376 (2019), Circolare 30/E (27-10-2023), Risposta 181 (2024), G.U. S.O. 29/L (12-8-2025), lettera Berkshire (27-2-2009). Entro 12 mesi solo G.U. n. 302, G.U. n. 49, D.Lgs. 141/2026 e Normattiva art. 205. Aliquota, base di calcolo, minimi e tetti del regime oggi in vigore poggiano su prassi 2012-2014; il testo vigente dell'art. 13 della Tariffa e dell'art. 3 del DPR 642/1972 su Normattiva non è stato letto.
2. Un dato con una sola fonte non primaria. La citazione di Graham (righe 75-77 e 159) ha come unica fonte la lettera Berkshire 2008, tipo fonte "ALTRO" (verifica-1) ed "emittente/autore" (verifica-2).
3. Manca `riepiloghi/<slug>-foto.md`. L'immagine resta quella del post (media 1768 nel testo, 1793 in evidenza); autore e licenza non sono documentati in questa cartella. Lo segnala anche il revisore legale (nota 2).

### Altri punti deboli (non cambiano il colore, ma impediscono comunque il Verde)
4. Le due verifiche non sono indipendenti sulle fonti. Entrambi i verificatori hanno letto gli stessi file scaricati dalla sessione principale in `fonti-scaricate/2026-11-11/`. Verifica-1 non ha aperto nessuna fonte dal web. Verifica-2 ha aperto dal web solo le quattro G.U. (primi 100.000 caratteri) e Berkshire; Agenzia delle Entrate, MEF e Normattiva non si sono aperti. Nessuno dei due ha ricalcolato gli sha256 dei file scaricati. Se un file scaricato fosse sbagliato o incompleto, sbaglierebbero entrambi allo stesso modo.
5. I rapporti v15 riprendono la verifica completa fatta sulla v14. I verificatori dichiarano di aver riletto la v15 e riverificato le righe 46 e 152; che le righe cambiate siano solo due lo dice la sessione principale, nessun verificatore ha eseguito un diff.
6. Riga 111, "nelle parti che abbiamo letto, gli importi e l'aliquota citati qui non cambiano": ha una riga propria solo in verifica-2 (n. 46). In verifica-1 il D.Lgs. 141/2026 è verificato per estremi e rinvio modificato (n. 49-50), non per questa affermazione. Le cifre e le norme della frase sono in entrambe le tabelle, quindi non l'ho contata come valore assente; la frase è però verificata da un solo verificatore e solo sull'art. 4 del decreto.
7. Riga 18 di verifica-2 cita ris376.txt r. 86-89 per il comma 2-bis; verifica-1 avverte che quelle righe stanno nel quesito della banca, non nel parere dell'Agenzia. Il dato ha altre fonti ufficiali (Risoluzione 84/E, Circolare 48/E, Circolare 15/E) e i due concordano sul valore.
8. Contenuto della pagina MEF (5.000 €, 34,20 €): verifica-1 lo ha letto sul file scaricato, verifica-2 solo sull'estratto della lettura diretta. Il dato è comunque verificato da entrambi sulla Circolare 48/E.
9. Anno 2019 della Risposta 376: non è nel testo; risulta dal nome del file ufficiale e dal titolo di un risultato di ricerca (pagina non aperta).
10. Manca `-seo.md`: titolo SEO non disponibile.

## Dati verificati
- Verifica-1: 52 dati, 52 "verificata", di cui 46 con fonte primaria ufficiale, 5 calcoli, 1 fonte non primaria (Graham).
- Verifica-2: 49 dati, 49 "OK", di cui 41 con fonte primaria ufficiale, 5 calcoli, 1 fonte non primaria (Graham), 2 righe su registro interno e struttura della bozza.
- Non verificabili: nessuno. [DA VERIFICARE] nella bozza: nessuno.
- Disaccordi tra i verificatori sui valori: nessuno (differenze di metodo ai punti 6-8).

## Frasi da leggere
1. Righe 48 e 121, minimo di 1 euro: "se l'imposta dovuta sulla singola rendicontazione è inferiore a 1 euro, si applica comunque 1 euro" e, nella FAQ, "con il solo limite di 1 euro per rendicontazione". È presentato come limite attuale ma la fonte è la Circolare 48/E del 2012; l'art. 3 del DPR 642/1972 vigente non è stato riletto.
2. Righe 48, 121 e 137: "Per i prodotti finanziari il minimo di 34,20 € non c'è più dal 2014" e riga 50 "per il risparmiatore privato non indica alcun massimo". Sono deduzioni per assenza (la Risoluzione 84/E e la nota del testo in G.U. non riportano un minimo dal 2014), non frasi letterali di una fonte. Chi apre il link della pagina MEF trova ancora il minimo di 34,20 € del 2012 per i prodotti finanziari.
3. Riga 111: "nelle parti che abbiamo letto, gli importi e l'aliquota citati qui non cambiano (nostra lettura). Le altre modifiche non le abbiamo verificate una per una". La bozza dichiara il limite; del D.Lgs. 141/2026 è stato letto solo l'art. 4 e la frase è coperta da un solo verificatore.
4. Riga 24: "sono stati scaricati dai siti ufficiali e riletti l'11 novembre 2026". Vero per lo scaricamento secondo INDICE.md; la rilettura dei verificatori è avvenuta per blocchi, non per intero, e sui file scaricati.

## Calcoli e controlli
- `strumenti/calcoli.py pacbollo 200 10 0.05 0.002`: 30510.56, coincide con la bozza (riga 88).
- `strumenti/calcoli.py pac 200 10 0.05`: 30872.63, coincide con la bozza (riga 87). Differenza 362,07, coerente con "circa 362 €".
- Esempi bollo 0,2% su 5.000 / 20.000 / 50.000 / 100.000: 10, 40, 100, 200, coincidono. Eseguiti con lo strumento sulla v12, non rieseguiti sulla v15; le cifre in bozza non sono cambiate e i due verificatori le hanno ricalcolate.
- `strumenti/controlli.py --link`: "[]", exit 0, nessun problema.
- Revisore legale (`riepiloghi/2026-11-10-imposta-bollo-aggiornamento-v15-legale.md`): OK, sulla stessa impronta. Quattro note non bloccanti (descrizione della Circolare 48/E a riga 149 incompleta; immagine senza licenza verificabile; frase "riletti l'11 novembre 2026"; sintesi senza il limite di 1 euro).
- Parole: 2677 (front matter compreso), sopra il minimo di 900.

## Foto
`riepiloghi/2026-11-10-imposta-bollo-aggiornamento-v15-foto.md` non esiste. Nessuna foto nuova: resta quella già nel post.
- Immagine nel testo (media 1768) - licenza: non documentata - autore: non documentato.
- Immagine in evidenza (media 1793) - licenza: non documentata - autore: non documentato.
Da controllare in wp-admin che siano foto reali con licenza gratuita e che il credito, se richiesto, sia nel post.

## Richiesta
sì pubblica venerdì 13 novembre 2026 7:00 / no

È l'aggiornamento del post 1623 già pubblicato. Il messaggio dell'11-11-2026 ("risolviamo tutti i problemi... e poi pubblichiamo") non vale come sì a questa versione: serve un sì esplicito su questo riepilogo, il silenzio vale no.
