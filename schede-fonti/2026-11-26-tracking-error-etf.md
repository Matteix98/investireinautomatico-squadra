# Scheda fonti: 2026-11-26-tracking-error-etf

Argomento: Cos'è il tracking error di un ETF, in parole semplici
Data odierna (consultazione): 2026-11-26

## Tabella dati

| affermazione | link | frase esatta | data fonte | consultata il |
|---|---|---|---|---|
| Gli ETF sono fondi/società di investimento negoziati in borsa | https://economiapertutti.bancaditalia.it/strumenti/glossario/etf-exchange-traded-funds/ | "Fondi e società di investimento negoziati in borsa" | pagina senza data visibile; ultima modifica nei metadati 2024-11-22 | 2026-11-26 |
| Gli ETF hanno bassi costi di gestione | https://economiapertutti.bancaditalia.it/strumenti/glossario/etf-exchange-traded-funds/ | "Sono caratterizzati da bassi costi di gestione." | idem (metadati 2024-11-22) | 2026-11-26 |
| Di solito gli ETF seguono l'andamento di un indice (glossario Banca d'Italia) | https://economiapertutti.bancaditalia.it/strumenti/glossario/index.html?letter=E | "replicano l'andamento di un indice di mercato" (frase intera: "Di solito, gli ETF replicano l'andamento di un indice di mercato", letta nella voce ETF del glossario, lettera E; la citazione intera è confermata dal PDF del glossario Le donne contano) | pagina senza data | 2026-11-26 |
| Benchmark = indice o parametro di riferimento | https://economiapertutti.bancaditalia.it/documenti/percorsi-formativi/Le%20donne%20contano_Glossario.pdf | "Indice o parametro di riferimento." (voce BENCHMARK) | documento senza data | 2026-11-26 |
| Gestione passiva: il portafoglio rispecchia l'indice | https://economiapertutti.bancaditalia.it/aree-tematiche/risparmio-e-investimenti/i-fondi-comuni-di-investimento/index.html | "investe in modo che il portafoglio del fondo rispecchi la composizione dell'indice." | pagina senza data | 2026-11-26 |
| I costi riducono il rendimento netto | https://economiapertutti.bancaditalia.it/notizie-e-rubriche/notizie/i-costi-degli-investimenti-un-freno-ai-rendimenti/ | "Le spese riducono infatti il rendimento netto anno dopo anno" | 2026-01-27 | 2026-11-26 |
| Esempio di prodotto: iShares Core MSCI World UCITS ETF, TER 0,20% | https://www.ishares.com/gls-download/literature/fact-sheet/swda-ishares-core-msci-world-ucits-etf-fund-fact-sheet-en-gb.pdf | "Total Expense Ratio : 0.20%" | factsheet: performance al 30-Sep-2026, altri dati al 05-Oct-2026 | 2026-11-26 |
| Stesso ETF: struttura fisica, metodologia "Optimised" (replica fisica non completa) | stesso factsheet iShares (link sopra) | "Product Structure : Physical" ; "Methodology : Optimised" | 05-Oct-2026 | 2026-11-26 |
| Stesso ETF: obiettivo e indice | stesso factsheet iShares (link sopra) | "The Fund seeks to track the performance of an index composed of companies from developed countries." ; "Benchmark : MSCI World Index (Net)" | 05-Oct-2026 | 2026-11-26 |
| Il factsheet riporta rendimento della classe e del benchmark anno per anno (la differenza è un calcolo, non un dato pubblicato; nel 2025 il factsheet mostra classe 21,16% e benchmark 21,09%) | stesso factsheet iShares (link sopra) | non è una frase: valori di tabella "Performance" 2025 (21,16% classe; 21,09% benchmark), letti tramite estrazione automatica | 30-Sep-2026 | 2026-11-26 |

Note per il redattore:
- Il factsheet iShares NON contiene le parole "tracking error" né "tracking difference" (verificato anche sulla pagina prodotto iShares UK). Non scrivere che il factsheet "indica" il tracking error di quell'ETF.
- Le frasi dei glossari Banca d'Italia sono da attribuire al titolo mostrato in pagina ("ETF (Exchange Traded Funds)", "I costi degli investimenti: un freno ai rendimenti", "I fondi comuni di investimento"). Da errori-ricorrenti: i "costi" della pagina sui fondi sono costi del fondo, non quelli di acquisto/vendita dell'ETF.
- La prima citazione della terza riga: la verifica di apertura ha riportato la frase tra virgolette con "replicano l'andamento di un indice di mercato" (la forma "Di solito, gli ETF replicano..." è nel PDF del glossario). Per l'articolo usare la forma breve confermata.

## Calcoli richiesti

Input ipotetici (ipotesi dichiarata): capitale 10000 euro, 10 anni, indice 7% annuo; ETF che rende 0,2 punti percentuali in meno (6,8%), ipotesi che richiama il TER 0,20% della riga factsheet iShares, ma i due tassi sono inventati per l'esempio e non sono il rendimento reale di nessun prodotto.

```
interesse 10000 10 0.07
interesse 10000 10 0.068
```

(Il redattore deve eseguire `python strumenti/calcoli.py` e usare l'output; la differenza tra i due montanti è la "tracking difference" cumulata dell'esempio.)

## Non trovato

- Definizione di "tracking error" (scostamento della volatilità/deviazione standard delle differenze di rendimento tra ETF e indice) da fonte ammessa: Banca d'Italia (glossario ETF, glossario "Le donne contano", pagina fondi comuni) non usa il termine; il factsheet e la pagina prodotto iShares non lo riportano. Non verificabile con le fonti ammesse.
- Definizione di "tracking difference" e distinzione tracking error / tracking difference da fonte ammessa: non trovata.
- Spiegazione di replica sintetica (swap) e di campionamento da fonte ammessa generale: non trovata. Dal solo factsheet iShares si ricava "Product Structure : Physical" e "Methodology : Optimised", non una definizione.
- Effetto dei dividendi (reinvestiti/distribuiti, imposte sui dividendi esteri) sul tracking: nessuna fonte ammessa trovata.
- Consob: la pagina https://www.consob.it/web/area-operativa-interattiva/faq_d17297 ha reindirizzato a una pagina di verifica anti-bot (non seguita): non verificabile.
- Indicazione nel KID di dove trovare il tracking error: non verificato (nessun KID aperto in questa ricerca). Non verificabile.
- Voci "tracking error" nel glossario Banca d'Italia lettere R/T: i tentativi sulla pagina del glossario non hanno mostrato la lettera richiesta (ha restituito la lettera P), quindi l'assenza della voce è non verificata.
