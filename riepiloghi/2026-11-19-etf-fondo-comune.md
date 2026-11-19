# Riepilogo: ETF o fondo comune: differenze di costo e di gestione

Slug: 2026-11-19-etf-fondo-comune
Bozza: bozze/2026-11-19-etf-fondo-comune.md
Impronta sha256 della bozza: af19eea25ef3f3c87ddced641c08f8466a1d89a7d236a9b76fda6f0c3353fbcc
ID WordPress: nessuno (bozza non ancora salvata su WordPress)
Data proposta (Europe/Rome): 2026-11-23 07:00 (lunedì; solo se il semaforo scende a Giallo dopo la correzione sotto)

## Titolo
- Titolo WordPress (H1): ETF o fondo comune: differenze di costo e di gestione
- Titolo SEO: ETF o fondo comune: differenze di costo e gestione
- Slug WordPress: etf-o-fondo-comune

## Semaforo
ROSSO (non pubblicabile per ora) - secondo `semaforo.md`, un valore presente come "non verificabile" nelle tabelle è Rosso. In `verifica-1` risultano "non verificabile" gli input dell'esempio: rendimento 5% annuo, capitale 10.000 euro, 20 anni (nessun versamento, nessuna tassa). `verifica-2` li marca invece "OK" (solo per il 5%): i due verificatori non concordano su come classificarli. Non è un errore di contenuto, ma la regola si applica alla lettera e nel dubbio vale il colore più prudente.

Tutto il resto regge: sha256 uguale in compito, ricalcolo e `legale.md`; legale OK; controlli senza problemi; calcoli tornano; nessun dato fiscale; avvisi presenti.

## Cosa correggere
1. Il verificatore-fonti deve rifare la riga degli input dell'esempio (5%, 10.000 euro, 20 anni, nessun versamento, nessuna tassa) in modo uniforme nelle due verifiche, ad esempio come "ipotesi di esempio dichiarata nella bozza, non è un dato di fatto" e non come "non verificabile". Senza modificare la bozza né le cifre. Con le tabelle allineate e nessun altro punto bloccante, il semaforo sarebbe Giallo (vedi sotto), e questo riepilogo andrebbe rigenerato.
2. In alternativa, Matteo può decidere di togliere l'esempio numerico: sarebbe una modifica alla bozza e richiederebbe nuovi controlli.
3. Allineare anche la parola "emblematico" (bozza) vs "caso tipico" (nota di verifica-1): verifica-2 trova "caso emblematico" nella fonte, quindi è solo una discrepanza tra le due verifiche, ma va chiusa nella tabella.

Nota per Matteo: nessuna bozza da approvare adesso. Il problema è formale (classificazione degli input dell'esempio), la bozza è altrimenti in ordine.

## Dati verificati
Circa 36 affermazioni controllate, tutte con fonte primaria ufficiale (Banca d'Italia, Consob) tranne i calcoli dell'esempio (script del progetto e aritmetica) e la data interna. Valori controllati e trovati in entrambe le tabelle: 1,5% (ESMA via Banca d'Italia), 0,3%, 4 gennaio 2023, 22 novembre 2024, 25 ottobre 2024, 22 dicembre 2022, 19 novembre 2026, 26532,98, 25057,26, 19897,89, 5159,37, tassi netti 4,7% e 3,5%.
Non verificabili / in disaccordo: 5% annuo, 10.000 euro, 20 anni, nessun versamento, nessuna tassa (ipotesi di esempio; verifica-1 "non verificabile", verifica-2 "OK" solo per il 5%). Nessun [DA VERIFICARE] residuo nella bozza.
Fonti oltre 12 mesi (punto Giallo): pagina Banca d'Italia "c'è fondo e fondo" (2023-01-04, da cui 1,5% e 0,3%), PDF Consob (2022-12-22), "Quanto costa la gestione" (2024-10-25), glossario ETF (ultima modifica 2024-11-22). La pagina "I fondi comuni di investimento" non ha data. Anno dei dati ESMA non indicato.

## Frasi da leggere
1. Riga 21, "Quando ho iniziato a leggere di ETF mi sembrava di entrare in un mondo a parte...": frase in prima persona aggiunta dall'editor SEO dopo le verifiche, solo di forma. Il revisore legale la ritiene compatibile con "esposizione personale minima" (nessun dettaglio su portafoglio o prodotti). Decidi tu; alternativa più neutra proposta dal legale: "Quando si comincia a leggere di ETF sembra di entrare in un mondo a parte...".
2. Riga 64 e 99: i costi medi 1,5% (fondi azionari UE, ESMA riportato dalla Banca d'Italia) e 0,3% (ETF azionari UE): medie di seconda mano, pagina del 2023, anno dei dati non indicato, usate come costi nell'esempio. La bozza lo dichiara.
3. Riga 41, "ETF caso emblematico di gestione passiva", e riga 17 "spese correnti ... ogni anno": parafrasi vicine alla fonte ("ogni anno" non compare letteralmente; la fonte dice "periodiche"). Nella fonte il rendimento passivo è "lordo", la bozza non lo dice. Righe 82 e 41-56: alcune frasi seguono da vicino il testo della Banca d'Italia (nota del legale, non bloccante).

Altre cose da sapere:
- I link interni /cos-e-un-pac/ (in corso nel piano) e /broker-etf/ (programmato per il 2026-11-20) puntano ad articoli non ancora online: verificare che siano pubblicati prima di questo, altrimenti i link portano a una pagina inesistente.
- Gli importi dell'esempio sono scritti senza separatore delle migliaia (26532,98): scelta di formato, non modificata.
- Resta il segnaposto [FOTO] nel testo e nel front matter: va sostituito prima della pubblicazione.

## Calcoli e controlli
- `strumenti/calcoli.py`: interesse 10000 20 0.05 = 26532,98; 0.047 = 25057,26; 0.035 = 19897,89; differenza 25057,26 - 19897,89 = 5159,37 (python 5159,3745). Tutti tornano con la bozza. I valori 0.048 e 0.032 non sono usati.
- `strumenti/controlli.py --link`: [] nessun problema (1915 parole, soglia 900 rispettata).
- Revisore legale: OK, con 2 note non bloccanti (segnaposto immagine; frasi vicine alla fonte) e promemoria sulla frase in prima persona. Impronta sha256 identica a quella passata e ricalcolata.

## Foto
Da `riepiloghi/2026-11-19-etf-fondo-comune-foto.md`. La foto la inserisce Matteo in wp-admin. Controllare a vista che non ci siano persone o marchi riconoscibili.
- Copertina: calcolatrice, penna e rapporto finanziario su scrivania - licenza: Pexels License - autore: Bia Limova - https://www.pexels.com/photo/office-desk-with-calculator-and-financial-report-33175669/
- Nel testo dopo il primo paragrafo: calcolatrice e taccuino su scrivania - licenza: Unsplash License (verificare che non sia Unsplash+) - autore: Cht Gsml (@karepesinde) - https://unsplash.com/photos/desk-with-calculator-notebook-pencil-and-plant-QfQW294I8sQ
- Alternativa: calcolatrice, monete e appunti - licenza: Pexels License - autore: olia danilevich - https://www.pexels.com/photo/black-calculator-beside-coins-and-notebook-5466785/

## Prospettiva dopo la correzione
Se le due tabelle vengono allineate sugli input dell'esempio, il semaforo sarebbe GIALLO (non Verde): fonti primarie ma oltre i 12 mesi (2023, 2022, 2024), una pagina senza data, medie di seconda mano. Frasi da leggere: quelle sopra. In quel caso la richiesta sarebbe: "sì pubblica lunedì 23 novembre 7:00 / no" (lunedì e non venerdì 20, perché le bozze si leggono la domenica e il 20 esce l'articolo sui broker, a cui questo rimanda).

## Richiesta
Nessuna richiesta di approvazione (semaforo Rosso). Il silenzio vale no.
