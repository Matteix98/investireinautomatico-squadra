# Riepilogo: Cos'è l'inflazione e perché erode il potere d'acquisto dei risparmi

Slug: 2026-11-09-inflazione-risparmi
Bozza: bozze/2026-11-09-inflazione-risparmi.md
Impronta sha256 della bozza: 287e97f5de704f4747c71883e0465db6bca77bf34c3ae30c3bf1139cbac8950c (passata nel compito, verificata con sha256sum dal chiamante; io non ho potuto ricalcolarla)
ID WordPress: nessuno
Data proposta (Europe/Rome): 2026-11-16 07:00 (non confermata: il semaforo è Rosso)

## Titolo
- Titolo WordPress: Cos'è l'inflazione e perché erode il potere d'acquisto dei risparmi
- Titolo SEO: Inflazione: cos'è e come riduce il potere d'acquisto
- Slug WordPress: inflazione-risparmi
- Nota: `riepiloghi/2026-11-09-inflazione-risparmi-seo.md` descrive la versione vecchia. Il suo testo alternativo (carrello della spesa) non vale più: la copertina attuale è il banco di mercato, con l'alt scritto nella bozza.

## Semaforo
ROSSO (non pubblicabile, per ora). Motivo: `semaforo.md` dice Rosso se `strumenti/controlli.py` segnala problemi. Il controllo dei link segnala LINK_ROTTO su pexels.com. Il chiamante lo ritiene un falso positivo (Pexels risponde 403 ai bot) e ha controllato la pagina a mano. Io non posso riaprirla e la regola non prevede eccezioni, quindi applico il colore più prudente.

Un secondo punto, più piccolo: nel compito mi arriva solo il riassunto dell'esito di controlli.py. Non vedo l'impronta sha256 che il comando ha usato, quindi non posso confermare che si riferisca alla bozza finale.

## Cosa correggere per passare
1. Far trattare a `controlli.py --link` il 403 di pexels.com come "non controllabile" e non come link rotto. In alternativa, cambiare il link in modo che il controllo passi. Poi rilanciare il comando sulla bozza con sha 287e97f5... e riportare l'impronta stampata dal comando.
2. Rifare (o aggiornare) `riepiloghi/2026-11-09-inflazione-risparmi-foto.md`. Oggi descrive 3 foto di carrelli e non cita la copertina scelta (Pexels, banco di mercato, Zeynep M.).
3. Rilanciare le verifiche con l'impronta nuova, oppure far scrivere a Matteo che accetta la dichiarazione del chiamante. Le due verifiche portano ancora l'impronta vecchia a1b6ffa7... Il chiamante dice che il testo è identico, byte per byte, tolte le righe immagine. Io non posso confermarlo.

Con questi punti chiusi il semaforo diventerebbe Giallo, per i motivi qui sotto.

## Dati verificati
13 affermazioni con valori. Per 12 la fonte è primaria ufficiale (Banca d'Italia, BCE, ISTAT) e il valore coincide in entrambe le verifiche. L'ultima è il calcolo 1000 x 1,02^10 = 1218,99, controllato da entrambe come aritmetica. Tutte le cifre e le date della bozza compaiono nelle tabelle: 2%, 10 anni, 1000 e 1218,99 euro, +5% di reddito, 9% di inflazione, circa 4%, 30 giugno 2025, 30 ottobre 2026, NIC +0,9% / +5,4% / da +4,2%, IPCA +1,2% / +5,6% / da +4,2%.

Punti aperti, da guardare:
- Disaccordo iniziale su "beni e servizi". La verifica 1 l'aveva segnata non verificabile, perché la frase trovata dice "dei beni". La verifica 2 l'ha data OK. L'orchestratore ha poi riletto la pagina Banca d'Italia (via WebFetch, che restituisce una sintesi) e ha trovato "beni ... e dei servizi". Non c'è un terzo verificatore, quindi il disaccordo è segnalato e non risolto. Va riaperta la pagina a vista.
- Le due pagine Banca d'Italia non hanno data di pubblicazione, quindi non si può dire se hanno più di 12 mesi.
- La fonte BCE è del 30/06/2025, cioè oltre 12 mesi fa.
- Il dato ISTAT di ottobre 2026 è provvisorio (30/10/2026). Va riverificato col comunicato definitivo. La data del definitivo, 17/11, non è verificata. Entrambi i verificatori hanno letto PDF e pagina con un estrattore automatico: serve una rilettura umana dei numeri.
- La riga sul calo "circa 4%" (+5% di reddito, 9% di inflazione) segue la pagina Banca d'Italia. Il calcolo esatto dà circa 3,7%. La bozza dice "circa" e non usa virgolette.
- Nessun [DA VERIFICARE] residuo nella bozza. Nessun dato fiscale.

## Frasi da leggere
1. "Il 30 ottobre 2026 l'Istituto ha diffuso la stima preliminare..." con NIC +5,4% e IPCA +5,6% annui: dati provvisori, salto forte da +4,2%.
2. "L'inflazione è l'aumento generalizzato dei prezzi di beni e servizi": è il punto del disaccordo tra le verifiche.
3. "Se i guadagni aumentano del 5% ma l'inflazione è al 9%... circa il 4 per cento": approssimazione della fonte.

## Calcoli e controlli
- `strumenti/calcoli.py`: 1000 x 1,02^10 = 1218,99, torna (confermato da verifica 1 e verifica 2; il comando non l'ho rieseguito io).
- `strumenti/controlli.py --link`: solo LINK_ROTTO su pexels.com (403 ai bot). Conta come problema, vedi Semaforo.
- Revisore legale (`riepiloghi/2026-11-09-inflazione-risparmi-legale.md`): OK. La sua impronta è 287e97f5..., uguale a quella della bozza. Avvisi presenti: non è consulenza, rischio di perdita del capitale, uso dell'IA. Nessun link di affiliazione, quindi nessuna disclosure.

## Foto
La foto la inserisce Matteo in wp-admin.
- Copertina: banco di mercato con mele, patate, arance, fragole e funghi in cesti di legno - licenza: Pexels License (gratuita, anche commerciale) - autore: Zeynep M. - https://www.pexels.com/photo/vegetables-fruits-and-mushrooms-in-a-market-stall-19539529/
- Alt: "Banco di mercato all'aperto con mele, patate, arance, fragole e funghi esposti in cesti di legno"
- Credito sotto il titolo, presente. Pagina verificata a mano dal chiamante: Free, nessuna etichetta IA. Io non l'ho riaperta.
- Il file `-foto.md` non copre questa foto (vedi sopra).

## Richiesta
Nessuna richiesta di approvazione: il semaforo è Rosso. Quando i punti sopra sono chiusi, la richiesta sarà "sì pubblica lunedì 16/11 7:00 / no". Il silenzio vale no. Non è stato pubblicato nulla.
