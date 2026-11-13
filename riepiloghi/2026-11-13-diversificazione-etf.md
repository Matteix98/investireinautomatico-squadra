Lettura scelta: argomento "Diversificazione", primo libero del piano, angolo da principiante, esempio con 3 tassi ipotetici. Sessione non presidiata: la richiesta "sì pubblica" compare solo perché il semaforo non è Rosso.

# Riepilogo: Diversificazione spiegata semplice: perché non basta un solo ETF

Slug: 2026-11-13-diversificazione-etf
Bozza: bozze/2026-11-13-diversificazione-etf.md
Impronta sha256 della bozza: 8e9f48c01a8658c11cb5c84a57aeeed91f6c0008478b41eeeb79a4fe8c72eff9
ID WordPress: nessuno (la bozza non è ancora salvata su WordPress)
Data proposta (Europe/Rome): 2026-11-16 07:00 (lunedì, prossimo slot della cadenza; la posizione nel piano non è stata verificata da me)

## Titolo
- Titolo WordPress (H1): Diversificazione spiegata semplice: perché non basta un solo ETF
- Titolo SEO: Diversificazione: perché un solo ETF non sempre basta
- Slug di WordPress: diversificazione-etf

## Semaforo
Giallo. Nessuna condizione di Rosso dimostrata. Restano punti deboli da Giallo (vedi sotto): dati ETF con sola fonte dell'emittente, un'affermazione "non verificabile" non fiscale, una nota sulla data della top 10, foto ancora da inserire.

Motivi del Giallo:
1. I dati sull'ETF (1.250 titoli, top 10 al 27,78%, TER 0,20%, indice, ticker) hanno come unica fonte il factsheet iShares, tipo "emittente", non primaria ufficiale.
2. Verifica-2 segna "non verificabile" l'affermazione che il factsheet contenga una tabella per Paese (e per settori). Non è un dato fiscale e la bozza non riporta percentuali, quindi non è Rosso. Per regola non conta come verificata.
3. Le due verifiche non coincidono del tutto sulla data della top 10: verifica-1 dice "OK", verifica-2 dice "OK con nota", perché 30-09-2026 è la data generale dei dati di portafoglio e non è attribuita in modo esplicito alla sola top 10. Non è una norma, un'aliquota, una scadenza o una cifra di calcolo, quindi Giallo.
4. Foto presenti con autore e licenza, ma l'immagine nel testo è ancora un segnaposto.

Nessun dato fiscale nella bozza. Nessuna fonte con più di 12 mesi: il factsheet è di settembre 2026, mentre le pagine Consob e Banca d'Italia non hanno data.

## Dati verificati
22 dati verificati, di cui 11 con fonte primaria ufficiale (le citazioni di Consob e Banca d'Italia). Gli altri 11 sono 8 dati ETF da fonte emittente e 3 calcoli. Il conteggio è sulle righe della tabella di verifica-2; verifica-1 ha lo stesso contenuto. Altre 3 righe sono controlli senza fonte (nessuna cifra fiscale, date di consultazione, sezione Fonti).

Non verificabile: la presenza della tabella per Paese e per settori nel factsheet (verifica-2). Verifica-1 non l'ha controllata.

Confronto cifra per cifra con le tabelle di verifica-1 e verifica-2, che coincidono: 1.250; 27,78%; 0,20%; 30-09-2026; 05-10-2026; settembre 2026; 10.000 euro; 10 anni; 3%, 5%, 7%; 13.439,16; 16.288,95; 19.671,51; "più di mille titoli"; indice MSCI World Index (Net); nome del fondo; SWDA su Londra in GBP; IWDA in USD/EUR. Tutte le citazioni Consob e Banca d'Italia compaiono in entrambe le tabelle.

Nessun [DA VERIFICARE] residuo nella bozza.

Note minori:
- Verifica-2 ha controllato solo un frammento di due citazioni Consob (l'attacco "In altre parole" e il resto di "compensato, almeno in parte"). Verifica-1 le dà invece come presenti.
- Il link interno /imposta-di-bollo-conto-titoli/ non è verificabile da nessuna delle due verifiche. Non è un dato.
- Il calcolo non è una fonte ammessa: l'esito OK vale solo come coincidenza con calcoli.py.

## Frasi da leggere
1. "i primi 10 titoli pesano il 27,78% del portafoglio, al 30-09-2026": la data è quella dei dati di portafoglio, non solo della top 10. Verifica-2 suggerisce una formula tipo "dati di portafoglio al 30-09-2026".
2. "Il factsheet contiene anche una tabella con la ripartizione per Paese, ma i valori non li ho a disposizione": la presenza della tabella è "non verificabile" in verifica-2. Controllare sul factsheet o togliere la frase.
3. "Il consiglio pratico per chi impara è guardare sempre quella tabella...": il legale suggerisce, in modo facoltativo, "abitudine utile" al posto di "consiglio pratico". Il testo nomina un prodotto reale: l'avviso di non raccomandazione è vicino e accettabile.

## Calcoli e controlli
- `strumenti/calcoli.py interesse 10000 10 0.03/0.05/0.07`: 13439.16 / 16288.95 / 19671.51. Tornano con la bozza (13.439,16 / 16.288,95 / 19.671,51) e con entrambe le verifiche.
- `strumenti/controlli.py --link`: [] (nessun problema).
- Revisore legale (`riepiloghi/2026-11-13-diversificazione-etf-legale.md`): OK con note non bloccanti. I tre avvisi obbligatori sono presenti (nessun link affiliato, quindi nessuna disclosure di affiliazione). L'impronta sha256 scritta nel legale coincide con quella del compito.
- Impronta sha256: coincide tra il compito, il legale e il coordinatore, che l'ha ricalcolata. Verifica-1, verifica-2 e legale non l'hanno ricalcolata (nessuna shell): hanno riportato l'hash ricevuto. Io non ho una shell e mi baso sul ricalcolo del coordinatore. Hanno però letto il file per intero (verifica-1 cita 104 righe, come la bozza).

## Foto
Da `riepiloghi/2026-11-13-diversificazione-etf-foto.md`. La foto la inserisce Matteo in wp-admin. Il segnaposto alla riga 16 con la nota tra parentesi quadre va sostituito e tolto prima della pubblicazione. Le pagine sono state lette come testo, quindi controllare a colpo d'occhio che non ci siano persone riconoscibili.
- Copertina consigliata: cestino di vimini con uova marroni - licenza: Pexels License (gratuita, uso commerciale consentito) - autore: Rodolfo Clix - https://www.pexels.com/photo/basket-filled-with-poultry-eggs-1625385/
- Immagine nel testo: uova marroni in cestino al mercato - licenza: Pexels License - autore: Julian Schwarzenbach - https://www.pexels.com/photo/brown-eggs-in-brown-wicker-basket-2764163/
- Alternativa: uova bianche in cestino (tag Pasqua) - licenza: Unsplash License - autore: Eugenia Pan'kiv - https://unsplash.com/photos/white-eggs-in-brown-woven-basket-09I7_qrBqA8

## Richiesta
sì pubblica lunedì 2026-11-16 7:00 / no

Prima del sì Matteo deve fare tre cose:
- inserire la foto al posto del segnaposto;
- controllare che esista la pagina /imposta-di-bollo-conto-titoli/;
- decidere le due frasi segnalate sopra.

Il silenzio vale no.
