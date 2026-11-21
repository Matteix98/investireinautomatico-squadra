# Riepilogo: Orizzonte temporale: quanti anni servono per investire in azioni

Nota di lettura (sessione non presidiata): l'argomento "Orizzonte temporale" è stato preso come primo "libero". Angolo scelto: educativo, con gli intervalli di Banca d'Italia (breve/medio/lungo; "almeno dieci anni" per le azioni, come indicazione e non come garanzia) e un PAC ipotetico a 5, 10 e 20 anni. Se l'argomento o l'angolo non ti vanno, dì no e basta.

Slug: 2026-11-21-orizzonte-temporale
Bozza: bozze/2026-11-21-orizzonte-temporale.md
Impronta sha256 della bozza: ab9813ad1038aafbc399035f39e59bf14ead3d369842446230eeb70db636528c
ID WordPress: nessuno (la bozza non è ancora salvata su WordPress)
Data proposta (Europe/Rome): 2026-11-23 07:00 (lunedì; solo una proposta, decidi tu)

## Titolo
- Titolo WordPress (H1): Orizzonte temporale: quanti anni servono per investire in azioni
- Titolo SEO: Orizzonte temporale: quanti anni per investire in azioni
- Slug di WordPress: orizzonte-temporale

## Semaforo
GIALLO - tutto è verificato da entrambi i verificatori e nessuna condizione di Rosso si applica, ma la fonte principale (Banca d'Italia, 2 maggio 2022) ha più di 12 mesi (punto di Giallo di `semaforo.md`, colonna "data fonte").

Controllo delle condizioni di Rosso, tutte escluse:
- verifica-1, verifica-2 e legale esistono e il legale dice OK;
- impronta sha256 identica in tre punti (passo 6, ricalcolata ora, file legale): ab9813ad...36528c; le uniche versioni della bozza esaminate sono quella finale;
- ogni cifra, norma e data della bozza compare in entrambe le tabelle con il valore uguale a quello della fonte (vedi sotto); nessun "non verificabile", nessun [DA VERIFICARE];
- i due verificatori concordano su ogni riga, nessun disaccordo;
- i calcoli tornano, `controlli.py --link` senza problemi;
- avvisi obbligatori presenti (consulenza, rischio di perdita, IA); nessun link affiliato, quindi nessuna disclosure richiesta;
- nessun dato fiscale nella bozza.

Perché non Verde: la fonte A ha data 2022-05-02 (oltre 12 mesi). Nel dubbio, colore più prudente.

## Dati verificati
Verifica 1: 21 righe, tutte OK, di cui 15 con fonte primaria ufficiale. Verifica 2: 18 righe, tutte OK, di cui 13 con fonte primaria ufficiale. Le righe non primarie (6 + 5) sono solo gli input ipotetici dell'autore e gli output di `calcoli.py`: non sono dati di mercato e sono dichiarati come ipotesi nella bozza.
Tutti i dati testuali (definizioni di breve/medio/lungo termine, "almeno dieci anni", "oltre i dieci anni", frase sul rischio di comprare al massimo e vendere al minimo, frase sui rendimenti incerti, definizione di KID, data 2 maggio 2022) hanno fonte primaria ufficiale (bancaditalia.it, Economia per tutti) verificata da entrambi.
Non verificabili: nessuno.
Disaccordi tra le due verifiche: nessuno.

Confronto valori bozza / tabelle:
- 2 maggio 2022: V1 OK, V2 OK (data pagina 02/05/2022).
- "inferiore ai due anni", "dai due ai 5 o 10 anni", "dai 5 o 10 anni in su": V1 e V2 OK, citazioni letterali.
- "almeno dieci anni", "oltre i dieci anni", "si riduce il rischio di comprare al prezzo massimo del mercato e vendere al prezzo minimo": V1 e V2 OK, con contesto (solo azioni tenute a lungo) corretto.
- 6781.37 / 15436.32 / 40580.45 / 12000.0 euro e versati 6000 / 12000 / 24000: V1 e V2 OK, uguali all'output di `calcoli.py`.
- Date di consultazione 2026-11-21 e "data pagina non indicata" per le pagine B e C: V1 e V2 OK.

Limiti di metodo dichiarati dai verificatori (da sapere): hanno letto le pagine con uno strumento che limita le citazioni lunghe. La V1 ha confermato le stringhe lunghe a segmenti con prova di identità; la V2 non ha visto per esteso il paragrafo intero della frase "si riduce il rischio...", ma il contesto combacia. Nessuno dei due ha rieseguito `calcoli.py`: gli output sono quelli passati dal coordinatore; la V2 ha però ricalcolato a mano la formula (6781.4 / 15436 / 40580, coerenti).

## Frasi da leggere
1. Riga 28 e 38 (interpretazioni dell'autore: intervalli "non netti" e l'esempio delle due persone che comprano ai prezzi alti): non sono dati di fonte, sono ragionamenti. Controlla che il tono non ti sembri una promessa.
2. Riga 36, la frase di Banca d'Italia sul rischio di comprare al massimo e vendere al minimo: è una fonte del 2022 e vale solo per azioni tenute almeno dieci anni; la bozza lo precisa, ma conviene leggerla con attenzione.
3. Righe 59-63 e 89: nel testo compaiono i comandi interni (`pac 100 5 0.05`, ecc.), poco chiari per un lettore. L'editor SEO e il revisore legale lo segnalano come scelta di stile; toglierli o riscriverli richiederebbe una nuova verifica (se modifichi i numeri, torna Rosso).

## Calcoli e controlli
- `strumenti/calcoli.py`: `pac 100 5 0.05` = 6781.37 (torna); `pac 100 10 0.05` = 15436.32 (torna); `pac 100 20 0.05` = 40580.45 (torna); `pac 100 10 0` = 12000.0 (torna). Ipotesi dichiarate: 100 euro al mese, versamenti a fine mese, 5% annuo effettivo, nessun costo né tassa.
- `strumenti/controlli.py --link`: `[]`, nessun problema (rc=0), sulla bozza con impronta ab9813ad...36528c.
- Revisore legale (`riepiloghi/2026-11-21-orizzonte-temporale-legale.md`): OK, nessun problema bloccante, impronta uguale a quella della bozza. Nota: il revisore ha dichiarato di non aver ricalcolato l'hash, ma l'impronta ricalcolata ora coincide.

## Foto
Da `riepiloghi/2026-11-21-orizzonte-temporale-foto.md`. La foto la inserisce Matteo in wp-admin. Nella bozza c'è ancora solo il segnaposto alla riga 16: non va online così com'è. Le foto non sono state aperte né scaricate dal ricercatore: guarda a colpo d'occhio che non ci siano persone o loghi.
- Copertina consigliata: clessidra su tavolo di legno - licenza: Pexels (gratuita) - autore: Towfiqu barbhuiya - https://www.pexels.com/photo/clear-hour-glass-on-brown-wooden-table-9862247/
- Alternativa: sentiero nel bosco - licenza: Unsplash License - autore: Gavin Allanwood (@fp4) - https://unsplash.com/photos/a-winding-forest-path-leads-through-the-trees-qnZbLtKBc3Y
- Alternativa: calendario da scrivania - licenza: Pexels (gratuita) - autore: Jo Seph - https://www.pexels.com/photo/calendar-standing-on-desk-15556833/ (la pagina non dice se ci sono persone)
- Scartata: foto Annie Spratt (Unsplash+, licenza premium).
- Testo alternativo (alt) proposto dal SEO, da adattare alla foto scelta; per la clessidra vale l'alt del file foto: "Clessidra con la sabbia su un tavolo di legno rustico, sfondo grigio chiaro".

## Altre note
- Link interni suggeriti dal SEO (cos-e-un-pac, inflazione-risparmi, broker-etf) non sono nel corpo: se li vuoi, aggiungili al caricamento su testi già esistenti o come riga "Leggi anche", senza nuove affermazioni.
- Programmazione: la proposta è lunedì 2026-11-23 alle 07:00 Europe/Rome (06:00 UTC in inverno). Il file ha data del sabato 21; la cadenza prevede lunedì, mercoledì e venerdì.
- Non è stato pubblicato né salvato nulla su WordPress.

## Richiesta
sì pubblica lunedì 23 novembre 7:00 / no

Il silenzio vale no.
