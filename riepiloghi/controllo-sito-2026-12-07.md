# Controllo sito – 2026-12-07

**Esito: eseguito (rilancio manuale, sostituisce il "non eseguito" di stamattina). Sito raggiungibile; 3 articoli senza immagine e pubblicazioni ferme.**

## Da sistemare
1. Tre articoli del 27/11 senza immagine (né nel testo né in evidenza):
   - https://investireinautomatico.it/regime-amministrato-o-dichiarativo-differenze/
   - https://investireinautomatico.it/fondo-pensione-o-etf-tasse-tfr-confronto/
   - https://investireinautomatico.it/quadro-rw-ivafe-broker-estero/
2. Ultimo articolo del 27/11 (10 giorni fa, al limite). Non risultano uscite il 30/11, 2/12, 4/12 e 7/12.

## Va bene
- Home, robots.txt, sitemap e ads.txt rispondono; la sitemap elenca 33 articoli.
- Nessun noindex in home, pagine in sitemap, categorie e 3 articoli del 27/11.
- 33 articoli su 33 sopra le 900 parole (minimo 999, conteggio dall'API pubblica).
- 33 articoli e 34 link interni nei testi: tutti HTTP 200.

## Da guardare a mano (non confermati)
- La home mostra come "recenti" articoli fino al 27/10 (elenco fisso o cache?).
- Banner cookie: nel testo estratto compaiono `{vendor_count}` e `{title}`.
- "Cos'è un PAC" e inflazione: foto nel testo ma nessuna immagine in evidenza.

## Non verificato
- Link affiliati Amazon (il sito rifiuta i controlli automatici) e gli altri link esterni.
- Bozze o articoli programmati in WordPress; header X-Robots-Tag; meta robots degli altri articoli.
- Alcune pagine sono state lette da copie in cache (date tra 14/10 e 28/11).

Nessuna modifica fatta al sito.
