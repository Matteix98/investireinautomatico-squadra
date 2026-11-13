# Riepilogo: imposta di bollo, aggiornamento v6

Slug: 2026-11-10-imposta-bollo-aggiornamento-v6
Bozza: bozze/2026-11-10-imposta-bollo-aggiornamento-v6.md
Impronta sha256 della bozza: 609a7f50afee866c5d5a7f932e6997247635c993ab493f37f0b8304530dc9da7 (passata nel compito; verifica 1, verifica 2 e legale riportano lo stesso valore; io non ho shell e non l'ho ricalcolata)
ID WordPress: nessuno (post 1623 esistente, aggiornamento; ID da confermare)
Data proposta (Europe/Rome): nessuna, semaforo Rosso

## Titolo
Titolo SEO e slug di WordPress: non disponibili, manca `riepiloghi/2026-11-10-imposta-bollo-aggiornamento-v6-seo.md`.

## Semaforo
ROSSO - non pubblicabile. Motivo: dati fiscali "non verificabili" (regola Rosso di `semaforo.md`).

Perche:
- La verifica 2 non ha potuto aprire Normattiva né i PDF dell'Agenzia delle Entrate: tutti i dati normativi sono "non verificabile" (2 per mille, 34,20 €, soglia 5.000 €, tetto 14.000 €, buoni postali, nessuna esenzione per i titoli di Stato, Circolare 48/E, Risposta 496/2019, D.Lgs. 123/2025, data 1° gennaio 2027, 118 €/100 €, "in vigore dal 23 maggio 2026").
- La verifica 1 dice "verificata", ma solo contro le trascrizioni del team, non contro le fonti ufficiali. Non conta come verifica indipendente.
- Il 2,00 € (nuovo testo) contro 1,81 € e la corrispondenza art. 13 / art. 9 poggiano su una trascrizione fatta a mano da un'immagine del PDF della Gazzetta Ufficiale. Nessuna verifica l'ha letta sulla fonte.
- Nessun disaccordo fra V1 e V2 sui valori. Nessun errore trovato.

## Dati verificati
Con lettura diretta della fonte: 2 punti. La citazione Graham/Buffett (lettera 2008, letta da entrambe le verifiche) e l'aritmetica (tabella 0,2% e simulazione PAC, circa 362 €; V2 non ha ricalcolato al centesimo il 30.510,56).
Con fonte primaria ufficiale verificata da ENTRAMBI sul testo ufficiale: 0.
Non verificabili: tutti i dati normativi sopra elencati; anche i link interni al sito (spetta al guardiano-sito). Un "non verificabile" non conta come verificato.

## Cosa NON è stato controllato
- Testo ufficiale su Normattiva e PDF delle Entrate (irraggiungibili per V2; V1 non li ha aperti).
- Allegato 3 della G.U.: solo immagine, trascritto a mano.
- L. 88/2026 e art. 12 del D.L. 38/2026: V2 conferma solo che il D.L. esiste.
- Comma 2-ter: trascrizione parziale (manca "ivi compresi i depositi bancari e postali").
- I link interni del sito.
- Hash: nessun agente aveva una shell.

## Frasi da leggere
1. "118 € invece di 100 €" (riga 105): non dice quale testo ha quale importo.
2. Il 2,00 € contro 1,81 € dei buoni postali: è il punto più fragile, da una trascrizione di un'immagine.
3. FAQ sui BTP: il titolo promette una risposta, il testo non dice né sì né no.

## Calcoli e controlli
- `strumenti/calcoli.py`: esito non trasmesso nel compito, non valutabile da me. V1 e V2 hanno rifatto a mano la simulazione PAC (30.872,63 / 30.510,56, differenza circa 362 €) con scarti di arrotondamento sotto 1 €.
- `strumenti/controlli.py --link`: nessun problema (`[]`), come riferito nel compito.
- Revisore legale: OK, 0 correzioni obbligatorie, 5 consigliate. Tre avvisi obbligatori presenti; affiliazione non richiesta.

## Foto
Manca `riepiloghi/2026-11-10-imposta-bollo-aggiornamento-v6-foto.md`. Immagine del post 1623 senza licenza né autore documentati. Questo, da solo, sarebbe Giallo.

## Cosa deve decidere Matteo (correzioni di forma consigliate)
1. Chiarire "118 € invece di 100 €", oppure toglierlo (non riguarda le persone fisiche).
2. Aggiungere "secondo la nostra lettura" al 2,00 €.
3. Scrivere una frase chiara sul BTP: "dalle fonti lette qui non possiamo dare un sì o un no".
4. Mettere vicino alla tabella PAC una frase sull'ipotesi del 5%.
5. Data "ultimo aggiornamento" 10 o 11 novembre (alcune conferme sono dell'11).
6. Documentare fonte e licenza della foto.
Attenzione: queste modifiche toccano il testo dopo le verifiche. Se cambiano cifre o frasi sui dati, serve una nuova verifica.

## Cosa correggere per passare a Giallo o Verde
- Fare aprire Normattiva (DPR 642/1972 art. 13, D.Lgs. 123/2025 Allegato 3) e i PDF delle Entrate (Circolare 48/E, Risposta 496/2019, D.L. 38/2026) da una persona o da un agente che ci riesca, e riempire la tabella con "verificata" per entrambe le verifiche.
- Rileggere il comma 2-ter per intero.
- Per il 2,00 €: controllare su un testo digitale o su un secondo documento ufficiale, oppure togliere la frase.
- Creare il file foto e il file SEO.
- Rifare controlli e legale sull'impronta della bozza finale, se la bozza cambia.

## Richiesta
Nessuna richiesta di approvazione: semaforo Rosso. Nota breve per Matteo: non pubblicare, la bozza non è ancora verificata sulle fonti ufficiali.
