# Riepilogo: Cos'è l'inflazione e perché erode il potere d'acquisto dei risparmi

Slug: 2026-11-09-inflazione-risparmi
Bozza: bozze/2026-11-09-inflazione-risparmi.md
Impronta sha256 della bozza: a1b6ffa7f15daed83adf84863391f5117a4499530ffa25575e75ae9b90e16b11 (calcolata dall'orchestratore con sha256sum; la stessa impronta è scritta in verifica-1, verifica-2 e legale)
ID WordPress: nessuno (la bozza non è ancora salvata su WordPress)
Data proposta (Europe/Rome): 2026-11-16 07:00 (lunedì)

## Titolo
- Titolo per WordPress: Cos'è l'inflazione e perché erode il potere d'acquisto dei risparmi
- Titolo SEO: Inflazione: cos'è e come riduce il potere d'acquisto
- Slug di WordPress: inflazione-risparmi

## Semaforo
GIALLO. Tutti i dati hanno una fonte e nessuno è Rosso, ma ci sono punti deboli da conoscere prima del sì (sotto).

Perché non è Rosso: ci sono verifica-1, verifica-2 e il parere legale (OK, con tutti gli avvisi obbligatori). L'impronta della bozza è uguale in tutti i file. controlli.py dà [] e il calcolo torna. Nessun dato fiscale è "non verificabile".

Perché non è Verde, punti di Giallo:
1. Le due pagine della Banca d'Italia non hanno data di pubblicazione. Si sa solo che le ho consultate il 09/11/2026.
2. La fonte BCE è del 30/06/2025, quindi ha più di 12 mesi (circa 16).
3. I dati ISTAT del 30/10/2026 sono una stima preliminare. Vanno ricontrollati quando esce il dato definitivo. La data di uscita (si parla del 17/11) non è verificata e non è scritta nell'articolo.
4. Le due verifiche non concordano su un punto (non è una norma né una cifra di calcolo): la parola "e servizi" nella definizione di inflazione. La verifica 1 l'ha segnata "non verificabile". La verifica 2 l'ha trovata OK. L'orchestratore ha riletto la pagina e ha trovato "beni ... e dei servizi", ma l'ha fatto con uno strumento che riassume il testo. Non c'è un terzo verificatore, quindi il disaccordo non è risolto: lo segnalo. Matteo, riapri la pagina e guardala tu.
5. La foto non è ancora nella bozza. La sceglie e la inserisce Matteo, da guardare a vista prima di pubblicare. La bozza oggi non ha nessuna immagine, e il progetto ne richiede almeno una.

## Dati verificati
13 dati verificati, di cui 12 con fonte primaria ufficiale (Banca d'Italia, BCE, ISTAT) e 1 calcolo aritmetico (fonte "altro", ma il calcolo è controllato da calcoli.py). Elenco: definizione di inflazione, 3 citazioni della Banca d'Italia, esempio reddito +5% / inflazione 9% (circa -4%), obiettivo BCE del 2% a medio termine con data 30/06/2025, comunicato ISTAT del 30/10/2026 (stima preliminare), NIC +0,9% mensile e +5,4% annuo (da +4,2%), IPCA +1,2% mensile e +5,6% annuo (da +4,2%), confronto con il 2%, calcolo 1000 euro che diventano 1218,99 euro.

Non verificabili: nessuno rimasto. Unica eccezione da tenere presente: "e servizi" (punto 4 sopra), segnato non verificabile dalla verifica 1 e confermato solo dalla verifica 2 e da una rilettura riassunta. Dopo le verifiche non sono stati cambiati valori: il parere SEO ha toccato solo la forma. [DA VERIFICARE] rimasti nella bozza: nessuno.

## Frasi da leggere
1. Riga 14 e riga 20: "aumento generalizzato dei prezzi di beni e servizi". È il punto su cui le due verifiche non concordano. Controlla la pagina Banca d'Italia (link nel testo, dopo il titolo).
2. Righe 74 e 78: NIC +5,4% annuo e IPCA +5,6% annuo, da +4,2%. Sono numeri alti, e il salto dal mese prima è forte. Sono dati provvisori. Confrontali a occhio con il comunicato ISTAT del 30/10/2026 prima di pubblicare. Se esce il definitivo prima del 16/11 e i numeri cambiano, la bozza va corretta.
3. Riga 56: "potere d'acquisto diminuito di circa il 4 per cento" (redditi +5%, inflazione 9%). La Banca d'Italia scrive 4 per cento. Il calcolo preciso darebbe circa 3,7%. La bozza dice "circa" e non usa virgolette, quindi regge, ma ricontrolla la formulazione.

## Calcoli e controlli
- `strumenti/calcoli.py interesse 1000 10 0.02`: 1218,99. Torna con la bozza (righe 46, 48, 93). Il 2% è dichiarato ipotesi didattica, non previsione.
- `strumenti/controlli.py --link`: [] (nessun problema). Non mi è stata passata l'impronta stampata da controlli.py: ho usato quella dell'orchestratore.
- Revisore legale (`riepiloghi/2026-11-09-inflazione-risparmi-legale.md`): OK. Tre avvisi su quattro presenti (consulenza, rischio, IA). Quello di affiliazione non serve: non ci sono link affiliati. Nessuna promessa di rendimento, nessun dato privato. Il revisore non ha ricontrollato le cifre contro le fonti e non ha ricalcolato l'hash.

## Note sul processo (non bloccanti, da sapere)
- Verifica 2 è stata trascritta dall'orchestratore, perché il verificatore non poteva scrivere il file. Nessuno dei due verificatori ha ricalcolato l'hash.
- Il file SEO e il file foto parlano di un "paragone con il carrello della spesa" aggiunto al testo, ma nella bozza attuale non lo trovo. Probabilmente si riferiscono a una versione precedente. Per me vale la bozza con l'impronta indicata. L'alt text e la foto "carrelli" funzionano comunque come illustrazione generica. I link interni suggeriti dal SEO sono solo idee: vanno verificati contro gli articoli esistenti sul sito.

## Foto
Da `riepiloghi/2026-11-09-inflazione-risparmi-foto.md`. La foto NON è ancora inserita: la scegli e la inserisci tu in wp-admin. Controlla a vista che non ci siano persone riconoscibili (la loro assenza è dedotta dalla descrizione, non vista).
- Copertina consigliata: carrelli della spesa vuoti davanti a un supermercato - licenza: Pexels License (gratuita, uso commerciale ammesso, credito non obbligatorio ma consigliato) - autore: David Brown (@ninobur) - https://www.pexels.com/photo/shopping-trolleys-by-the-supermarket-16989513/ - alt: "Carrelli della spesa vuoti allineati accanto a un muro, davanti a un supermercato"
- Alternativa 1 (nel testo, sotto "Un esempio con i numeri"): carrello con confezioni in corsia vuota - licenza: Pexels License - autore: Wallace Chuck (@chuck) - https://www.pexels.com/photo/shopping-cart-filled-with-packages-in-empty-aisle-15491800/
- Alternativa 2: carrello in un negozio di Padova - licenza: Pexels License - autore: Christian Naccarato - https://www.pexels.com/photo/a-shopping-cart-in-a-grocery-store-4124939/ (scartala se vedi persone riconoscibili)

## Richiesta
sì pubblica lunedì 16/11 7:00 / no

Il silenzio vale no. Non è stato pubblicato nulla.
