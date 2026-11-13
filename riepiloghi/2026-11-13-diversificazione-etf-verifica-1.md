# Verifica 1 - 2026-11-13-diversificazione-etf

Bozza: bozze/2026-11-13-diversificazione-etf.md (non modificata). Data consultazione di tutte le fonti: 2026-11-13.
Lette prima di iniziare: fonti-ammesse.md, errori-ricorrenti.md.
Hash sha256 dichiarato dal coordinatore: 8e9f48c01a8658c11cb5c84a57aeeed91f6c0008478b41eeeb79a4fe8c72eff9. NON ricalcolato da me (nessuna shell): ho letto il file attuale per intero (104 righe, comprese introduzione, H3 e meta description) ma non posso confermare che l'hash coincida.

| Dato | Valore trovato | Fonte | Tipo fonte | Data fonte | Esito |
|---|---|---|---|---|---|
| Consob: "Diversificare significa distribuire i propri risparmi tra investimenti diversi" | frase presente, identica | https://www.consob.it/web/investor-education/la-diversificazione | primaria ufficiale | pagina senza data | OK |
| Consob: "l'andamento negativo di una parte del portafoglio possa essere compensato, almeno in parte" | presente | idem | primaria ufficiale | pagina senza data | OK |
| Consob: "La diversificazione non elimina il rischio, ma può aiutare a contenerlo." | presente | idem | primaria ufficiale | pagina senza data | OK |
| Consob: rischi da "dal settore di attività, dalla situazione economica generale" e "dalle caratteristiche della singola società o dell'emittente" | presenti | idem | primaria ufficiale | pagina senza data | OK |
| "rischio specifico" e "rischio sistematico" non compaiono nella pagina Consob (come dichiarato in bozza) | termini assenti | idem | primaria ufficiale | pagina senza data | OK |
| Consob: "Diversificare vuol dire evitare la concentrazione"; esempio "nello stesso titolo, nello stesso settore o nello stesso Paese" | presenti | idem | primaria ufficiale | pagina senza data | OK |
| Consob: "In altre parole, non conta solo quanti strumenti hai in portafoglio." | presente | idem | primaria ufficiale | pagina senza data | OK |
| Banca d'Italia: "È corretto investire due terzi dei tuoi risparmi nello stesso settore e su due sole società?" (bozza: riportata come domanda, senza risposta, opinione dichiarata come propria) | domanda presente; il testo non dà una risposta esplicita (la bozza è coerente) | https://economiapertutti.bancaditalia.it/aree-tematiche/trappole-comportamentali/diversificazione-ingenua/index.html | primaria ufficiale | pagina senza data | OK |
| Banca d'Italia: "Aumentare il numero dei titoli su cui investiamo non basta per fare una buona diversificazione" | presente | idem | primaria ufficiale | pagina senza data | OK |
| Banca d'Italia: "gli strumenti in portafoglio non devono essere correlati tra loro" | presente (nel testo: "Per una buona diversificazione gli strumenti in portafoglio non devono essere correlati tra loro") | idem | primaria ufficiale | pagina senza data | OK |
| Nome fondo "iShares Core MSCI World UCITS ETF USD Acc" | iShares Core MSCI World UCITS ETF, classe U.S. Dollar (Accumulating), ISIN IE00B4L5Y983 | https://www.ishares.com/gls-download/literature/fact-sheet/swda-ishares-core-msci-world-ucits-etf-fund-fact-sheet-en-gb.pdf | emittente | settembre 2026 | OK |
| Indice replicato "MSCI World Index (Net)" | MSCI World Index (Net) | idem | emittente | settembre 2026 | OK |
| Numero di titoli 1.250 | 1.250 | idem | emittente | settembre 2026 | OK |
| Primi 10 titoli 27,78% al 30-09-2026 | 27,78% (dati al 30-09-2026) | idem | emittente | 30-09-2026 | OK |
| TER 0,20% | 0,20% | idem | emittente | settembre 2026 | OK |
| SWDA = quotazione Londra in GBP; IWDA esiste in USD/EUR | SWDA Londra GBP; IWDA Londra USD e Amsterdam EUR | idem | emittente | settembre 2026 | OK |
| Sezione Fonti: "dati al 30-09-2026, altri dati al 05-10-2026" | factsheet: dati al 30-09-2026, altri dati al 05-10-2026 | idem | emittente | settembre 2026 | OK (la bozza attuale è già corretta) |
| "Più di mille titoli" (deduzione) | coerente con 1.250 | idem | emittente | settembre 2026 | OK |
| Calcolo 10.000 euro, 10 anni, 3% = 13.439,16 | 13439.16 (output reale di `python strumenti/calcoli.py interesse 10000 10 0.03`, eseguito dal coordinatore; non rieseguito da me) | output calcoli.py | altro (calcolo, non fonte ammessa) | 2026-11-13 | OK |
| Calcolo 5% = 16.288,95 | 16288.95 (output calcoli.py) | output calcoli.py | altro | 2026-11-13 | OK |
| Calcolo 7% = 19.671,51 | 19671.51 (output calcoli.py) | output calcoli.py | altro | 2026-11-13 | OK |
| Meta description: "esempio ipotetico su 10.000 euro" | coerente con il calcolo sopra | output calcoli.py | altro | 2026-11-13 | OK |
| Introduzione e H3 ("I tre numeri che ho guardato", "Cosa ci imparo", "Il rischio che resta") | nessuna cifra o citazione oltre a quelle già in tabella; ripartizione per Paese non riportata, come dichiarato | n/a | n/a | n/a | OK |
| Nessun dato fiscale nella bozza (rimando all'articolo sul bollo senza cifre) | nessuna cifra fiscale | n/a | n/a | n/a | OK |

## Note
- Le pagine Consob e Banca d'Italia non riportano data di pubblicazione o aggiornamento: la bozza lo dichiara già.
- Le citazioni sono state confrontate tramite lettura della pagina da parte dello strumento di fetch (citazioni letterali restituite); non ho potuto confrontare la punteggiatura (apostrofi tipografici) carattere per carattere.
- Il link interno `/imposta-di-bollo-conto-titoli/` non è verificabile su fonte ammessa e non l'ho controllato.
- La sezione "Fonti" è nel corpo, come richiesto da errori-ricorrenti.md.
- Il factsheet è di settembre 2026: ricontrollare prima della pubblicazione se ne esce uno nuovo.
- Il calcolo non è una fonte ammessa: l'esito OK vale solo come coincidenza con l'output dello script, per istruzione del coordinatore. Resta da confermare l'hash della bozza con una shell.
