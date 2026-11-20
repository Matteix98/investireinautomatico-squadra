# Riepilogo: Gli errori più comuni del primo anno di investimento

Lettura scelta dell'argomento (sessione non presidiata): errori comportamentali del primo anno, con taglio educativo e senza dati fiscali.

Nota per Matteo: il segnaposto immagine nella bozza (riga 21, corsivo dopo l'introduzione) va sostituito da te con la foto scelta tra quelle di `riepiloghi/2026-11-20-errori-primo-anno-foto.md`. Il testo del segnaposto non deve finire online.

Slug: 2026-11-20-errori-primo-anno
Bozza: bozze/2026-11-20-errori-primo-anno.md
Impronta sha256 della bozza: 6ee04ab9b8dcbcf2eb11db3491484ba6f0e3e65dc1750b3697867727c10a72ee
ID WordPress: nessuno finché la bozza non è salvata su WordPress
Data proposta (Europe/Rome): 2026-11-23 07:00

## Titolo
- Titolo WordPress (H1): Gli errori più comuni del primo anno di investimento
- Titolo SEO: Errori del primo anno di investimento: gli 8 più comuni
- Slug di WordPress: errori-primo-anno-investimento
- Meta description: nel front matter c'è una versione; `-seo.md` ne propone un'altra con il numero 8. Scegli tu quale usare.

## Semaforo
Giallo - tutti i valori compaiono nelle tabelle e i controlli passano, ma restano punti deboli di tipo non fiscale e non numerico: un "non verificabile" (assenza del termine "market timing") con disaccordo tra i due verificatori, e fonti BdI con più di 12 mesi (`semaforo.md`, sezione Giallo).

Perché non Rosso: tutte le cifre, le date e le citazioni della bozza sono presenti nelle due tabelle con valore coincidente. L'unica riga "non verificabile" è un'affermazione negativa sul testo di una pagina (non è una cifra, una norma, una data o un dato fiscale). Non ci sono [DA VERIFICARE] residui, non ci sono dati fiscali, legale OK, avvisi presenti, calcolo coerente.

## Dati verificati
Circa 25 dati con fonte primaria ufficiale (consob.it e bancaditalia.it: citazioni e date delle pagine) verificati da entrambi i verificatori, più 3 voci di calcolo e conteggio interno (15436.32 euro, 12.000 euro versati, "otto" errori), che non sono fonti esterne e non contano come fonte primaria. Calcolo e versamenti controllati anche a mano da entrambi.

Non verificabili:
- "La pagina Consob non usa il termine market timing": Verificatore 1 OK, Verificatore 2 "non verificabile" (non ha potuto leggere la pagina intera). Disaccordo: non conta come verificato da entrambi.
- Rinvio interno all'articolo sulla diversificazione degli ETF: non è un dato, ma l'articolo deve esistere e essere pubblicato prima del caricamento (lo slug non è confermato in `-seo.md`).

Altri disaccordi o precisazioni tra i verificatori:
- Frammento "comprare al prezzo massimo del mercato e vendere al prezzo minimo": V1 OK, V2 "corretto (precisazione di contesto)": nella fonte le due espressioni non sono una sola citazione continua e il contesto è un rischio che si riduce tenendo i titoli a lungo. Nella bozza è dichiarato frammento.
- Frammento "ridurre, anche notevolmente, i rendimenti dei tuoi investimenti": V1 OK, V2 conferma "ridurre, anche notevolmente, i rendimenti" ma non la coda "dei tuoi investimenti" (non ritornata nell'estrazione, non contraddetta).
- "più adatta al breve termine" nell'ultimo punto elenco: parafrasi senza virgolette, la fonte ha "più adatto". Citazione dell'Errore 7 letterale. Nessuna correzione.

Fonti vecchie (oltre 12 mesi, rispetto al 2026-11-20): BdI "Breve, medio e lungo termine" (2022-05-02) e BdI "PIC e PAC" (2022-09-12). Le altre: BdI "indice della paura" 2024-04-19 (circa 19 mesi), Consob (2 pagine) e BdI "Introduzione agli investimenti" senza data in pagina. Anche 2024-04-19 supera i 12 mesi.

## Frasi da leggere
1. Errore 3 (righe 39-41): la citazione BdI "comprare al prezzo massimo del mercato e vendere al prezzo minimo" è un frammento di una frase in cui il rischio viene ridotto; la bozza lo usa come scenario da evitare. L'articolo dichiara che è un'opinione sua, ma conviene leggere che il collegamento regga (ripetuto anche in Errore 7, riga 65).
2. Errore 2 (riga 33): "La pagina Consob non usa il termine market timing". Affermazione negativa non confermata da V2. Se hai dubbi, togli la frase: il paragrafo regge senza.
3. Errore 4 (righe 49-51): opinione dichiarata su fermare il PAC, con "questo non è un consiglio". Per il legale è accettabile; controlla il tono.

Stile (non bloccante): restano frasi in prima persona e riferimenti al processo di lavoro ("le fonti che ho a disposizione", righe 19, 37, 49); decidi se tenerle.

## Calcoli e controlli
- `strumenti/calcoli.py`: `pac 100 10 0.05` = 15436.32 euro (ipotesi dichiarata; versamenti 120 x 100 = 12.000). Coerente con il controllo a mano di entrambi i verificatori (circa 15.436).
- `strumenti/controlli.py --link`: `[]`, nessun problema. Nota: l'output passato a me non riporta un'impronta sha256 propria; mi è stato detto che è stato lanciato sulla bozza finale.
- Impronta sha256: passata nel compito, ricalcolata con sha256sum dal chiamante (uguale) e uguale a quella scritta in `-legale.md`. Io non ho potuto ricalcolarla (nessuna shell); i due verificatori non l'hanno ricalcolata.
- Revisore legale (`riepiloghi/2026-11-20-errori-primo-anno-legale.md`): OK. I tre avvisi obbligatori sono presenti; disclosure di affiliazione non applicabile (nessun link di affiliazione).

## Foto
Da `riepiloghi/2026-11-20-errori-primo-anno-foto.md`. La foto la inserisce Matteo in wp-admin. Solo proposte, non viste dall'agente: guardale prima di usarle. La pagina non dichiara se sono generate con IA.
- Copertina consigliata: piantina verde che cresce da un barattolo di vetro con monete - licenza: Pexels License - autore: Kindel Media - https://www.pexels.com/photo/plant-on-a-glass-bottle-with-coins-6774947/
- Alternativa: piccola pianta tra monete d'argento - licenza: Pexels License - autore: Towfiqu barbhuiya - https://www.pexels.com/photo/green-plant-between-a-pile-of-silver-coins-11391951/
- Immagine nel testo (Errore 6 / esempio con i numeri): scrivania con calcolatrice, quaderno e occhiali - licenza: Unsplash License - autore: Cht Gsml (@karepesinde) - https://unsplash.com/photos/desk-with-calculator-binders-notebook-and-glasses--6LEDthF1AI

Nota: il testo alternativo in `-seo.md` descrive un sentiero in salita, non la foto proposta. Va adattato alla foto scelta.

## Richiesta
La decisione è tua. Nulla viene pubblicato senza il tuo sì; il silenzio vale no.
sì pubblica lunedì 2026-11-23 7:00 / no
