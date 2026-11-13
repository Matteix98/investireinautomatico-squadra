# Riepilogo: Imposta di bollo sul conto titoli: quanto costa davvero (aggiornamento)

Slug: 2026-11-10-imposta-bollo-aggiornamento-v12
Bozza: bozze/2026-11-10-imposta-bollo-aggiornamento-v12.md
Impronta sha256 della bozza: 91ee6ee7759af5eda53f969c9f8385b9e4d524152ee3a8f56ec7e9a4287712f1
ID WordPress: 1623 (post già pubblicato, questo è un aggiornamento)
Data proposta (Europe/Rome): nessuna (semaforo Rosso)

## Titolo
- Titolo: "Imposta di bollo sul conto titoli: quanto costa davvero" (dal front matter della bozza).
- Titolo SEO: non disponibile. `riepiloghi/2026-11-10-imposta-bollo-aggiornamento-v12-seo.md` non esiste.
- Slug di WordPress: imposta-di-bollo-conto-titoli (indicato nel compito e nel front matter, non da un file SEO).

## Semaforo
Rosso - nella tabella di verifica-1 restano righe "non verificabile", una delle quali su un dato fiscale (la decorrenza 1° gennaio 2027 come data oggi in vigore).

Regole di `semaforo.md` che lo determinano:

1. "ogni cifra, norma e data della bozza finale va confrontata con le tabelle delle due verifiche: un valore non presente nelle tabelle, o presente come "non verificabile", è Rosso".
2. ""non verificabile" o [DA VERIFICARE] residuo su un dato fiscale".
3. "Un dato "non verificabile" non conta mai come verificato." e "Nel dubbio vince il colore più prudente."

Le tre righe "non verificabile" di verifica-1, valutate una per una:

- **Riga 31 (bozza riga 106): la data 1° gennaio 2027 è ancora quella in vigore? Rosso.**
  - È un dato fiscale: è la decorrenza di una norma tributaria. La bozza la afferma al presente ("si applica dal 1° gennaio 2027") e ci costruisce una sezione con la data nel titolo.
  - È verificato solo che il D.L. 200/2025 (dicembre 2025) e il testo coordinato (febbraio 2026) hanno fissato quella data.
  - Nessuno ha letto l'art. 205 vigente del D.Lgs. 123/2025 su Normattiva. Del D.Lgs. 141/2026 sono stati letti solo i primi 100.000 caratteri su circa 2,2 milioni.
  - Restano nove mesi di norme non controllate, in un anno in cui i testi unici sono stati modificati (D.Lgs. 141/2026, D.Lgs. 117/2026).
  - L'avvertenza in bozza ("Non abbiamo verificato se norme successive...") è onesta, ma dichiara il buco senza chiuderlo.
  - Verifica-2 segna la stessa riga "OK (dichiarazione di limite, corretta)": giudica la frase di avvertenza, non la data. Nella sostanza i due concordano che la vigenza non è verificata.
- **Riga 41 (bozza righe 23 e 146): "ricontrollate / consultate l'11 novembre 2026 sui documenti ufficiali". Rosso per la regola 1 letta alla lettera.**
  - È una data della bozza presente come "non verificabile".
  - Non è un dato fiscale: presa da sola, per la regola sui dati non fiscali, sarebbe Giallo. Tra le due letture vale la più prudente.
  - Nel merito: nessuno dei due verificatori ha aperto i documenti di Agenzia delle Entrate, MEF, G.U. n. 49 e Berkshire. Verifica-2 lo segnala al punto 9, il revisore legale alla nota 2.
- **Riga 36 (bozza riga 108): "non esiste, che noi sappiamo, una tabella ufficiale di corrispondenza". Giallo, non Rosso.**
  - Non è una cifra, una norma o una data. È un'affermazione negativa non dimostrabile, già attenuata in bozza. Rientra in ""non verificabile" residuo su un dato non fiscale".

Non sono motivo di Rosso:
- le impronte sha256 coincidono (compito, legale, verifica-1, verifica-2);
- il revisore legale dice OK;
- controlli e calcoli tornano;
- non ho trovato cifre, norme o date della bozza assenti da entrambe le tabelle;
- non ci sono disaccordi tra i verificatori su valori.

## Dati verificati
- Verifica-1: 42 righe. 39 "verificata", di cui 32 con fonte primaria ufficiale. 3 "non verificabile" (righe 31, 36, 41).
- Verifica-2: 49 righe, tutte "OK". 41 con fonte primaria ufficiale, 8 di tipo "altro" (calcoli, controlli sulla bozza, citazione Berkshire).
- Non verificabili: i tre elencati sopra.

Punti deboli che resterebbero anche dopo aver tolto il Rosso (porterebbero a Giallo):

- **Indipendenza delle verifiche.** I due verificatori hanno aperto da sé solo le tre Gazzette Ufficiali (n. 302/2025, S.O. 29/L del 12-8-2025, S.O. 28/L del 6-8-2026), e solo in parte. Tutti i dati di Agenzia delle Entrate e MEF, il testo coordinato G.U. n. 49 e la lettera Berkshire sono confrontati con lo stesso file, `riepiloghi/2026-11-11-bollo-v7-lettura-diretta.md`, preparato dalla sessione principale. Sono due confronti con un'unica lettura.
- **Fonti con più di 12 mesi.** Circolare 48/E (21-12-2012), pagina MEF (2012), Circolare 15/E (10-5-2013), Risoluzione 84/E (16-9-2014), Risposta 376 (2019), Circolare cripto (27-10-2023), Risposta 181 (2024), G.U. S.O. 29/L (12-8-2025).
- **Citazione di Graham.** Una sola fonte, non primaria ufficiale (lettera Berkshire, tipo "altro" in verifica-2). Nessuno dei due verificatori l'ha aperta e l'estratto non ha sha256.
- **"Oggi" e "non c'è un minimo dal 2014" (righe 47, 120, 136).** È una deduzione per assenza. Il testo vigente dell'art. 13 della Tariffa su Normattiva non è stato letto da nessuno.
- **Risposta n. 376 "del 2019".** L'anno risulta solo dal nome del file.
- **Legge n. 26/2026.** Estremi confermati solo dal titolo nei risultati di ricerca.
- **Formato di verifica-1.** La tabella non ha le colonne "fonte (link)", "data fonte" e "data consultazione" previste da `semaforo.md`. L'età delle fonti l'ho ricavata da verifica-2.
- **Foto.** `riepiloghi/2026-11-10-imposta-bollo-aggiornamento-v12-foto.md` manca. Autore e licenza delle immagini (media 1768 e 1793) non sono documentati.

## Cosa correggere
1. **Data 1° gennaio 2027 (riga 106 e sezione "Dal 1° gennaio 2027").** Due strade:
   - far leggere a entrambi i verificatori l'art. 205 vigente del D.Lgs. 123/2025 (Normattiva, o gli atti in Gazzetta Ufficiale successivi a febbraio 2026) e, se la data è confermata, togliere l'avvertenza;
   - oppure togliere la sezione sul 2027 da questo aggiornamento e pubblicarla quando sarà verificata.
2. **"Ricontrollate / consultate l'11 novembre 2026" (righe 23 e 146).** Due strade:
   - dare ai verificatori i file integrali scaricati (con sha256), non gli estratti, così che aprano loro i documenti di Agenzia delle Entrate e MEF;
   - oppure riscrivere la frase limitandola a ciò che è stato effettivamente riaperto, come propone il revisore legale alla nota 2.
3. **Riga 108.** Togliere l'inciso "non esiste, che noi sappiamo, una tabella ufficiale di corrispondenza". Se resta, vale Giallo.
4. **Tabella di verifica-1.** Rifarla con le colonne di `semaforo.md`.
5. **File mancanti.** Scrivere `-foto.md` (autore e licenza di media 1768 e 1793) e `-seo.md` (titolo SEO).
6. **Miglioramenti segnalati dai verificatori, facoltativi:**
   - riga 45: attribuire "1 per mille nel 2012 e 1,5 per mille nel 2013" alla Circolare 48/E;
   - riga 110: aggiungere "art. 4, comma 1, lettera eee)" del D.Lgs. 141/2026.

Ogni modifica alla bozza cambia l'impronta sha256: vanno rifatti verifiche, legale e controlli sulla nuova versione.

Anche dopo queste correzioni il colore atteso è Giallo, non Verde, per le fonti con più di 12 mesi e per la citazione con una sola fonte non primaria ufficiale.

## Calcoli e controlli
- `strumenti/calcoli.py` (esiti passati dalla sessione principale):
  - `pacbollo 200 10 0.05 0.002` = 30510.56;
  - `pac 200 10 0.05` = 30872.63;
  - `bollo` su 5000, 20000, 50000, 100000 con 0.002 = 10.0, 40.0, 100.0, 200.0.
  - Coincidono con la bozza. Differenza 362,07, in bozza "circa 362 €".
  - I ricalcoli a mano dei due verificatori sono coerenti.
- `strumenti/controlli.py --link`: output `[]`, exit 0, nessun problema. Eseguito sulla bozza con l'impronta indicata sopra.
- Revisore legale (`riepiloghi/2026-11-10-imposta-bollo-aggiornamento-v12-legale.md`): OK, stessa impronta sha256. Nessuno dei tre agenti l'ha ricalcolata: l'ha calcolata due volte la sessione principale. Avvisi obbligatori presenti alle righe 161-163. Nessun link di affiliazione.
- Parole: 2582, front matter compreso.

## Foto
`riepiloghi/2026-11-10-imposta-bollo-aggiornamento-v12-foto.md` non esiste.
- Immagine invariata del post 1623 (media 1768 nel testo, 1793 in evidenza) - licenza: non documentata - autore: non documentato.

## Nota breve per Matteo
La v12 non è pubblicabile così. I numeri del 2026 (0,2%, esempi, simulazione PAC) tornano e gli avvisi ci sono. Il blocco è la sezione sul 2027: nessuno ha controllato che la data del 1° gennaio 2027 sia ancora in vigore dopo febbraio 2026. C'è poi la frase "ricontrollate l'11 novembre 2026", che i verificatori non hanno potuto confermare aprendo i documenti. La strada più corta è togliere o far verificare la sezione sul 2027 e correggere quella frase, poi rifare il giro.

Il messaggio dell'11-11-2026 ("risolviamo tutti i problemi... e poi pubblichiamo") non è un sì a questa bozza: con semaforo Rosso non c'è richiesta di approvazione.
