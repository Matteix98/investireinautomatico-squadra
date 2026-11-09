---
description: Rilettura mensile degli articoli pubblicati: rifà la verifica dei dati più vecchi di 90 giorni e segnala cosa è superato, senza toccare il sito
---
Leggi `registro-articoli.md`. Per ogni articolo calcola da oggi i giorni trascorsi dall'ultimo controllo fonti. Rileggi solo quelli con ultimo controllo oltre 90 giorni.

Per ogni articolo da rileggere, in ordine:

1. Usa `guardiano-sito` per leggere il testo dell'articolo online (sola lettura) e ricavare i dati citati: cifre, aliquote, norme, scadenze, date.
2. Rifai la verifica di ogni dato usando solo le fonti di `fonti-ammesse.md`, con `verificatore-fonti`, a cui passi il testo dell'articolo online e il percorso ESATTO del suo file di uscita: `riepiloghi/rilettura-AAAA-MM-<slug>-verifica.md` (anno e mese di oggi, slug dell'articolo). Non modificare né il sito né i file degli articoli.
3. Confronta con quanto scritto nell'articolo. Un dato fiscale che non riesci a verificare sulle fonti ammesse è "non verificabile": mai dedurlo a memoria.

Scrivi l'elenco complessivo in `riepiloghi/rilettura-AAAA-MM.md` (anno e mese di oggi). Per ogni articolo indica:

- slug, titolo e data dell'ultimo controllo;
- per ogni cosa superata: il dato nell'articolo, la fonte consultata (con indirizzo) e la data della fonte;
- i dati "non verificabili", separati dai superati;
- la correzione proposta, scritta come testo da sostituire. È solo una proposta per Matteo.

Se nessun articolo supera i 90 giorni, scrivi nel file solo: nessun articolo da rileggere.

Alla fine mostrami in breve il contenuto del file. Non aggiornare `registro-articoli.md`: la data dell'ultimo controllo cambia solo dopo il mio sì.

NON modificare il sito: segnala soltanto a Matteo.
