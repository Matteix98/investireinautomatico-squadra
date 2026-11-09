# Esito revisione legale: 2026-11-09-pac-etf

Bozza esaminata: bozze/2026-11-09-pac-etf.md
Impronta sha256 (fornita dall'orchestratore, non calcolata né verificata da me): 01ff87a6ea4eac84de97d7e08cfc95369b58b56c1f8b7d97688d00dd78a1a566
Nota: non ho strumenti per calcolare l'hash. Prima della pubblicazione conviene confrontarla con `sha256sum` sul file.
controlli.py: [] (dato dal comando). Riletta l'intera bozza. Questa revisione sostituisce la precedente.

## Esito: OK (con due note non bloccanti)

La riga 73, unico punto rimasto, ora è riformulata e non coincide più con la fonte. Nessun problema bloccante.

## Avvisi obbligatori (da avvisi-standard.md)

| Avviso | Richiesto | Presente |
|---|---|---|
| Non è consulenza finanziaria (scopo informativo, nessuna raccomandazione personalizzata) | sì | sì, riga 113, identico allo standard |
| Rischio di perdita del capitale e rendimenti passati non garantiti | sì | sì, riga 114, identico allo standard |
| Disclosure di affiliazione (e dicitura Amazon sugli acquisti idonei) | no, nessun link affiliato (unico URL: fonte Banca d'Italia nel front matter) | non applicabile, correttamente assente |
| Uso dell'IA, testi controllati dall'autore | sì | sì, riga 115, identico allo standard |

## Confronto con la pagina Banca d'Italia (riletta in questo giro, pubblicata il 12/09/2022)

Limite: lo strumento web restituisce estratti testuali, non la pagina integrale. Per un controllo completo serve una lettura a occhio o un antiplagio.

- Riga 18: riformulata ("un po' alla volta, con versamenti ripetuti"), nessuna sequenza identica. Data "2022" coerente con la pagina. OK.
- Riga 22: tolto "fin dall'inizio". Restano "ci si impegna" e "scadenze prefissate" (locuzioni brevi e comuni; la seconda è anche citata tra virgolette alla riga 24 con attribuzione). OK.
- Riga 69: la struttura (costi fissi non solo all'apertura e alla chiusura, ma anche a ogni rata) segue il contenuto della fonte, ma con parole diverse ("a ogni rata versata", "quando si disinveste"). Coincide solo "costi fissi". OK.
- Riga 71: "a parità di fondo sottostante" e "potrebbero essere più alte" sono formule della fonte riunite in una frase con struttura propria; senso fedele, condizionale mantenuto. Rischio basso, accettabile. Se si vuole azzerare il rischio, basta cambiare "a parità di fondo sottostante" in "a parità di strumento", ma solo se il verificatore-fonti conferma che il senso resta lo stesso.
- Riga 73: nuova versione ("Se ci si ferma prima della data prevista, la somma davvero investita risulta inferiore a quella programmata, e i costi pagati all'inizio si distribuiscono su quella cifra ridotta") diversa dalla fonte ("i costi iniziali incideranno su un investimento più basso di quanto programmato"). Resta solo l'idea. OK. Nota sul senso: "si distribuiscono" è una formula un po' diversa da "incidono su"; il significato è compatibile, ma la conferma finale spetta al verificatore-fonti.
- Riga 85: riformulata ("prima di tutto", "strumenti" sono termini comuni). OK.

## Altri controlli

- Consulenza o "compra/vendi": nessuna raccomandazione personalizzata. Le righe 12, 77 e 105 sono inviti generici alla prudenza o a un esercizio di calcolo.
- Promesse di rendimento: nessuna. Il 5% (righe 43-45, 53, 99) è dichiarato ipotesi di calcolo, non previsione; righe 45, 61 e 99 lo ribadiscono e la riga 61 mostra il caso a rendimento zero.
- Affiliazione: nessun link affiliato, nessun marchio o prodotto citato.
- Privacy: nessun dato personale dell'autore o di terzi, nessun dettaglio sul portafoglio.
- Cifre: non di mia competenza. Controllo di coerenza: 100 euro al mese, 120 rate, 5% annuo con tasso mensile composto equivalente, versamenti a fine mese danno circa 15436, coerente con la riga 53. Non è una verifica ufficiale.

## Problemi e correzioni proposte

Nessun problema bloccante.

## Note non bloccanti (per verificatore-fonti e altri agenti)

1. Fedeltà alla fonte, righe 65 e 69-79: la fonte dice anche che i costi per rata sono "di solito di importo relativamente trascurabile" (esempio: un euro a rata) e che le commissioni di ingresso sono quelle più elevate. La bozza non lo riporta; non è un problema legale, ma il verificatore-fonti può valutare se la riga 69 ("Per questo non basta guardare un solo numero") dia un peso eccessivo ai costi per rata. Anche l'affermazione alla riga 65 ("un PAC porta dei vantaggi") non è comparsa negli estratti che ho letto: da far controllare al verificatore-fonti.
2. Immagini: la bozza non contiene alcuna immagine né crediti. Il CLAUDE.md richiede almeno 1 immagine reale e gratuita (es. Pexels). Quando il ricercatore-immagini ne aggiunge una, vanno indicati fonte e licenza vicino all'immagine e la bozza va ricontrollata (l'impronta cambierà).
3. Hash: ricalcolare l'impronta del file prima della pubblicazione e confrontarla con quella riportata sopra.
