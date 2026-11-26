# Errori ricorrenti

Elenco degli errori già corretti in passato. Redattore e verificatori lo leggono prima di lavorare.
Aggiungi una riga per errore: cosa è stato sbagliato, cosa è corretto, fonte.


- Le fonti elencate solo nel front matter non arrivano su WordPress: ogni articolo deve avere una sezione "Fonti" nel corpo con i link (trovato il 2026-11-10 prima del caricamento).
- Il sito WordPress è in fuso UTC: per le 7:00 italiane (inverno) programmare alle 06:00 UTC, in estate alle 05:00 UTC.
- Gli input ipotetici di un esempio di calcolo (rendimento, capitale, anni) vanno marcati "ipotesi dichiarata" in modo uniforme nelle due verifiche: se uno dei due li segna "non verificabile" il semaforo è Rosso (ciclo 2026-11-19-etf-fondo-comune).
- Nella pagina Banca d'Italia "I fondi comuni di investimento" i "costi per le operazioni" sono costi sostenuti dal fondo, non quelli che l'investitore paga per comprare/vendere un ETF; lo 0,3% degli ETF è attribuito alla Banca d'Italia, solo l'1,5% all'ESMA.
- L'editor SEO non deve aggiungere frasi in prima persona dopo le verifiche.
- Le citazioni vanno attribuite alla pagina in cui stanno davvero e riportate letterali (es. "Altre si fidano", plurale); non attribuire alla fonte frasi che non ci sono (ciclo 2026-11-20-errori-primo-anno).
- Evitare nel testo la formula "senza rischi" (controlli.py la blocca come promessa di rendimento) e il termine interno "scheda" (ciclo 2026-11-20-errori-primo-anno).
- Attribuire alle pagine Banca d'Italia il titolo mostrato in pagina, non lo slug dell'URL (es. "Cosa sapere prima di investire", non "Introduzione agli investimenti"); non mettere tra virgolette parafrasi di una citazione (ciclo 2026-11-21-orizzonte-temporale).
- Una frase di fonte va riportata nel suo contesto (es. "si riduce il rischio di comprare al prezzo massimo..." vale per azioni tenute almeno dieci anni) e non si scrive che una fonte "non indica un numero" senza averla letta per intero (ciclo 2026-11-21-orizzonte-temporale).
- Il secondo verificatore ha solo Read/Write/Web: se il suo Write viene negato il file verifica-2 manca e il ciclo si ferma Rosso; controllare prima che possa scrivere in riepiloghi/. Per termini tecnici (tracking error) servono fonti ammesse con la definizione prima di scrivere (ciclo 2026-11-26-tracking-error-etf).
