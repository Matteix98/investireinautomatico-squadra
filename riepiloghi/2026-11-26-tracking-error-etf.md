# Riepilogo: Cos'è il tracking error di un ETF, in parole semplici

Nota di lettura (sessione non presidiata): preso come primo argomento "libero". Angolo scelto: spiegare il tracking error come scostamento del rendimento dell'ETF dal benchmark, con un esempio ipotetico (10000 euro, 10 anni, indice 7% contro ETF 6,8%).

Slug: 2026-11-26-tracking-error-etf
Bozza: bozze/2026-11-26-tracking-error-etf.md
Impronta sha256 della bozza: 0386c4eca5246ca5b94970dacb292f2dadac2a2343844ef5dae8193f048ff577
ID WordPress: nessuno

## Semaforo
ROSSO - manca `riepiloghi/2026-11-26-tracking-error-etf-verifica-2.md` (il secondo verificatore non ha potuto scrivere il file: Write non consentito nella sua sessione). Per il passo 4 del ciclo: stop. I passi 5-9 (SEO, controlli.py, legale, foto, controllore-rischio) NON sono stati eseguiti. Nessuna richiesta di approvazione.

## Cosa è emerso (utile per rifare il ciclo)
- Le fonti ammesse non contengono una definizione di "tracking error" né di "tracking difference", né spiegazioni di replica sintetica, campionamento, dividendi o KID. La bozza dichiara onestamente che la definizione è dell'autore; resta un limite di fondo dell'argomento. Opzioni: ampliare `fonti-ammesse.md` (es. ESMA, KID/factsheet con la voce tracking error di un emittente) oppure cambiare argomento.
- Dalla verifica 1 (file presente): citazioni Banca d'Italia e dati factsheet iShares (TER 0,20%, benchmark MSCI World Index (Net)) OK; calcoli a mano 19671.51 / 19306.9 / differenza 364,61 coerenti (calcoli.py eseguito solo nella sessione principale: 19671.51 e 19306.9).
- Da correggere in bozza (verifica 1 e tabella del secondo verificatore, letta nel messaggio ma non salvata su file): la citazione "replicano l'andamento di un indice di mercato" omette "Di solito"; "benchmark e indice di riferimento sono la stessa cosa" è troppo forte (la fonte dice "spesso indici di mercato"); "l'ETF non cerca di battere il mercato" e "l'indice non ha attriti" sono inferenze non coperte da fonte; due fonti nel front matter sono la stessa voce di glossario.
- Giallo-motivi per un eventuale rifacimento: voce ETF Banca d'Italia modificata 2024-11-22 (oltre 12 mesi), pagine senza data, factsheet solo emittente.

## Richiesta
Nessuna: variante Rosso. Argomento messo "bloccato" in `piano-editoriale.md`. Per rifare il ciclo dimmelo (anche con fonti ammesse ampliate).
