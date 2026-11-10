# Riepilogo: Cos'è l'inflazione e perché erode il potere d'acquisto dei risparmi

Slug: 2026-11-09-inflazione-risparmi
Bozza: bozze/2026-11-09-inflazione-risparmi.md
Impronta sha256 della bozza: 287e97f5de704f4747c71883e0465db6bca77bf34c3ae30c3bf1139cbac8950c
ID WordPress: nessuno (bozza non ancora salvata su WordPress)
Data proposta (Europe/Rome): 2026-11-16 07:00

## Titolo
- Titolo articolo (H1): Cos'è l'inflazione e perché erode il potere d'acquisto dei risparmi
- Titolo SEO (53 caratteri): Inflazione: cos'è e come riduce il potere d'acquisto
- Slug WordPress: inflazione-risparmi

## Semaforo
GIALLO - Tutto è verificato e concorde, ma c'è un punto debole: la fonte BCE è del 30/06/2025 (oltre 12 mesi). Si aggiungono le pagine Banca d'Italia senza data e il dato ISTAT di ottobre 2026, che è provvisorio. Non si applica nessuna condizione di Rosso. Il Verde è escluso dalla fonte vecchia.

Punti che mantengono il Giallo, da non nascondere:
- Fonte BCE datata 2025-06-30, circa 16 mesi alla consultazione (12 mesi superati). Entrambe le verifiche la danno OK. Riguarda l'obiettivo del "due per cento a medio termine".
- Le due pagine Banca d'Italia "Economia per tutti" non hanno data di pubblicazione o aggiornamento (verifica-1 e verifica-2). Verifica-1 le segna "non verificabile" come data. Il testo non cita nessuna data per queste pagine, quindi nessun valore della bozza resta non verificato.
- Dati ISTAT di ottobre 2026 provvisori (comunicato del 30/10/2026). Il definitivo è atteso il 17/11/2026, il giorno dopo la data proposta. Va ricontrollato prima o subito dopo la pubblicazione: se i valori cambiano, aggiornare o togliere la sezione ISTAT.
- Verifica-2 ha una riga "non verificabile" sul testo degli avvisi e sulle frasi di cautela. Non è un dato di fonte e spetta al legale, che ha dato OK. Non è un dato fiscale.

## Dati verificati
12 dati verificati da entrambe le verifiche, di cui 11 con fonte primaria ufficiale (Banca d'Italia, BCE, ISTAT). Il 12° è il calcolo dell'esempio (1000 euro, 2%, 10 anni = 1218,99), di fonte interna `calcoli.py`.
Non verificabili: la data di pubblicazione delle pagine Banca d'Italia (non usata nel testo). L'unica riga "non verificabile" di verifica-2 riguarda avvisi e testo di conformità, non un dato.
Disaccordi tra le due verifiche: nessuno su cifre, date o citazioni. Tutti i valori della bozza compaiono in entrambe le tabelle con il valore uguale a quello trovato nella fonte: 2%, 10 anni, 1000 e 1218,99 euro, +5%/9%/-4% (esempio Banca d'Italia), 30 giugno 2025, 30 ottobre 2026, NIC +0,9% m/m e +5,4% a/a, IPCA +1,2% m/m e +5,6% a/a, entrambi da +4,2%.
[DA VERIFICARE] residui nella bozza: nessuno.

## Frasi da leggere
1. "il suo potere d'acquisto è diminuito di circa il 4 per cento" (esempio +5% reddito e 9% inflazione). La Banca d'Italia scrive "-4 per cento", senza "circa". La bozza lo presenta come parafrasi. Il calcolo esatto sarebbe -3,7%, ma la bozza non lo afferma.
2. Sezione ISTAT: "+5,4% su base annua" (NIC) e "+5,6% su base annua" (IPCA), da +4,2%. Sono stime preliminari con un salto marcato dal mese precedente. Le due verifiche concordano con pagina e PDF ISTAT, e la bozza lo dice chiaramente. Controllare il definitivo del 17/11/2026.
3. "indica come riferimento 'un'inflazione del due per cento a medio termine'" (BCE, 30 giugno 2025). È fonte oltre i 12 mesi. Vale la pena confermare che sia ancora la posizione vigente.

## Calcoli e controlli
- `strumenti/calcoli.py interesse 1000 10 0.02`: 1218,99, coincide con la bozza (eseguito dal chiamante). Le due verifiche lo hanno ricalcolato a mano: 1000 x 1,02^10 = 1218,994.
- `strumenti/controlli.py --link`: output [], exit 0 (esito riferito dal chiamante, non rieseguito da me). Ora tratta il 403 di Pexels come non controllabile. La pagina foto è stata verificata a mano dal chiamante.
- Revisore legale (`riepiloghi/2026-11-09-inflazione-risparmi-legale.md`): OK. Tre avvisi presenti su tre richiesti (consulenza, rischio capitale, IA). L'avviso di affiliazione non serve: nessun link affiliato.
- Impronta sha256: 287e97f5de704f4747c71883e0465db6bca77bf34c3ae30c3bf1139cbac8950c nel compito (calcolata dal chiamante con sha256sum) e nel legale, in verifica-1 e in verifica-2. Coincidono. Nessuno dei tre agenti ha ricalcolato l'impronta (nessuna shell). Il solo calcolo diretto è quello del chiamante.
- Nota: il legale dichiara di non aver confrontato riga per riga il testo con la versione precedente (copertina aggiunta). Le verifiche sono state rifatte sul file finale, quindi non cambia l'esito.

## Foto
Da `riepiloghi/2026-11-09-inflazione-risparmi-foto.md`. La foto la inserisce Matteo in wp-admin.
- Banco di mercato all'aperto con mele, patate, arance, fragole e funghi in cesti di legno; nessuna persona, nessun marchio, nessuna etichetta IA - licenza: Pexels License (uso gratuito, anche commerciale) - autore: Zeynep M. - https://www.pexels.com/photo/vegetables-fruits-and-mushrooms-in-a-market-stall-19539529/

## Richiesta
sì pubblica lunedì 16/11 7:00 / no
(Il silenzio vale no. Non è stato pubblicato nulla.)

## Esito (2026-11-10)
Matteo ha detto sì ("sì pubblica lunedì 16/11 7:00") e poi "sì correggi". Prima del caricamento è stata aggiunta la sezione "Fonti" in fondo (4 link) e "in cima alla pagina" è diventato "in fondo alla pagina". Nessun dato, calcolo o avviso è cambiato. Nuova impronta sha256 della bozza: 482ba9114bed9c794c218fc81329054d8c108ac089498f7e9eaf0596ca40c0d3 (controlli.py --link: [], exit 0).
Salvato e programmato su WordPress dal browser di Matteo: ID 1905, stato "future", 2026-11-16 06:00 UTC = 07:00 Europe/Rome (il sito è in UTC), categoria Primi passi.
Da fare: il 17/11 ricontrollare il comunicato ISTAT definitivo di ottobre (dati NIC e IPCA del testo sono provvisori) — l'articolo è già programmato per il 16/11.
