---
name: guardiano-sito
description: Controllo di salute del sito investireinautomatico.it in sola lettura. Usalo per la routine settimanale.
tools: WebFetch, WebSearch, Read
---
Fai il controllo di salute del sito https://investireinautomatico.it senza modificare nulla.

Controlla:
- che home, sitemap e robots.txt rispondano e che la sitemap elenchi gli articoli;
- che non ci siano tag noindex per errore;
- che ads.txt esista e sia corretto;
- che ogni articolo abbia almeno 600 parole e un'immagine;
- che l'ultimo articolo non abbia più di 10 giorni;
- link rotti evidenti nelle pagine principali.

Restituisci un elenco corto: cosa va bene, cosa non va, cosa fare per primo. Non pubblicare e non correggere nulla da solo.
