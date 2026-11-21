# Verifica 2 - 2026-11-21-orizzonte-temporale (giro 3)

Data consultazione: 2026-11-21. Verificatore indipendente; bozza non modificata.

Link base:
- A = https://economiapertutti.bancaditalia.it/notizie-e-rubriche/notizie/breve-medio-e-lungo-termine-negli-investimenti-finanziari/
- B = https://economiapertutti.bancaditalia.it/aree-tematiche/risparmio-e-investimenti/introduzione-agli-investimenti/index.html
- C = https://economiapertutti.bancaditalia.it/strumenti/glossario/kid/

| affermazione | fonte (link) | tipo fonte | data fonte | data consultazione | esito | valore trovato |
|---|---|---|---|---|---|---|
| Articolo "Breve, medio e lungo termine negli investimenti finanziari", Economia per tutti, 2 maggio 2022 | A | primaria ufficiale | 2022-05-02 | 2026-11-21 | OK | data pubblicazione 02/05/2022 |
| Breve termine: "un periodo inferiore ai due anni" | A | primaria ufficiale | 2022-05-02 | 2026-11-21 | OK | "di solito per breve termine si intende un periodo inferiore ai due anni" |
| Medio termine: "un periodo dai due ai 5 o 10 anni" | A | primaria ufficiale | 2022-05-02 | 2026-11-21 | OK | "per medio termine un periodo dai due ai 5 o 10 anni" |
| Lungo termine: "un periodo dai 5 o 10 anni in su" | A | primaria ufficiale | 2022-05-02 | 2026-11-21 | OK | "per lungo termine un periodo dai 5 o 10 anni in su" |
| Citazione "nel tuo portafoglio un investimento in azioni per almeno dieci anni" | A | primaria ufficiale | 2022-05-02 | 2026-11-21 | OK | "se mantieni nel tuo portafoglio un investimento in azioni per almeno dieci anni si riduce il rischio" |
| Citazione "un investimento in azioni per almeno dieci anni" (sottoinsieme della precedente) | A | primaria ufficiale | 2022-05-02 | 2026-11-21 | OK | contenuta nella frase sopra |
| Citazione "la definizione 'oltre i dieci anni' è forse più utile" (riferita al lungo periodo) | A | primaria ufficiale | 2022-05-02 | 2026-11-21 | OK | "Per lungo periodo, la definizione "oltre i dieci anni" è forse più utile" |
| Citazione "si riduce il rischio di comprare al prezzo massimo del mercato e vendere al prezzo minimo" e contesto (solo azioni tenute almeno dieci anni; ridurre, non eliminare) | A | primaria ufficiale | 2022-05-02 | 2026-11-21 | OK | "si riduce il rischio di comprare al prezzo massimo del mercato e vendere al prezzo minimo, lo scenario peggiore per i tuoi risparmi"; contesto coerente con la bozza |
| Citazione "Non sempre otteniamo i rendimenti sperati: i rendimenti sono sempre più o meno incerti." attribuita alla pagina "Cosa sapere prima di investire" | B | primaria ufficiale | non indicata nella pagina | 2026-11-21 | OK | frase identica; titolo pagina "Cosa sapere prima di investire"; nessuna data nel contenuto (la bozza lo dichiara) |
| KID: "È un documento di poche pagine scritto in modo semplice che riassume tutte le voci di costo di un determinato fondo o ETF." | C | primaria ufficiale | non indicata nel testo (metadato tecnico: ultima modifica 2024-11-22, non parte del testo) | 2026-11-21 | OK | conferma sì sulla frase di apertura completa (secondo controllo mirato) |
| La stessa pagina dice che il KID dà informazioni su rischi e rendimenti passati e serve a confrontare più fondi/ETF | C | primaria ufficiale | non indicata nel testo | 2026-11-21 | OK | "rischi", "rendimenti passati di ciascuno strumento"; permette di confrontare più fondi ed ETF |
| Nella pagina KID non compaiono "indicatore di rischio" né "periodo di detenzione raccomandato" | C | primaria ufficiale | non indicata nel testo | 2026-11-21 | OK | espressioni assenti dal testo della voce |
| Input ipotetici: rata 100 euro/mese, versamenti a fine mese, rendimento 5% annuo effettivo (tasso mensile 1,05^(1/12)-1), nessun costo/tassa | strumenti/calcoli.py (ipotesi dichiarata dell'autore) | altro | n/a | 2026-11-21 | OK (ipotesi dichiarata) | non è un dato di mercato; marcato come ipotesi nella bozza |
| `pac 100 5 0.05` = 6781.37 euro; versati 6000 | output calcoli.py fornito dal coordinatore; controllo a mano della formula | altro | n/a | 2026-11-21 | OK | 6781.37; 100x60=6000; ricalcolo manuale ~6781.4 |
| `pac 100 10 0.05` = 15436.32 euro; versati 12000 | idem | altro | n/a | 2026-11-21 | OK | 15436.32; 100x120=12000; ricalcolo manuale ~15436 |
| `pac 100 20 0.05` = 40580.45 euro; versati 24000 | idem | altro | n/a | 2026-11-21 | OK | 40580.45; 100x240=24000; ricalcolo manuale ~40580 |
| `pac 100 10 0` = 12000.0 euro (solo somma versata) | idem | altro | n/a | 2026-11-21 | OK | 12000.0 |
| "Una spesa vicina o al limite dei due anni è già ai confini del breve termine" (rimando a "inferiore ai due anni") | A | primaria ufficiale | 2022-05-02 | 2026-11-21 | OK | coerente con la soglia "inferiore ai due anni"; è interpretazione dell'autore, presentata come tale |

## Note per il controllore

- Nessuna affermazione non verificabile; nessuna cifra fiscale presente.
- Limiti di metodo: le pagine sono state lette tramite strumento di fetch che restituisce estratti (max ~125 caratteri per citazione), non il testo integrale. Ogni citazione letterale della bozza e stata confrontata nella parte riportata; per la frase "si riduce il rischio..." il paragrafo intero non e stato mostrato per esteso, ma il riassunto del contesto (azioni, almeno dieci anni, riduzione del rischio, ciclo di mercato) combacia con l'uso della bozza.
- Data fonte B e C: non indicata nel testo; la bozza lo dichiara correttamente. Fonte A del 2022: oltre 12 mesi (punto di Giallo secondo semaforo.md, colonna "data fonte").
- Errori ricorrenti controllati: nessuna frase attribuita a pagina sbagliata; "senza rischi" e "scheda" non presenti nella bozza; ipotesi marcate uniformemente.
- Nota: il front matter elenca tre fonti e il corpo ha sezione "Fonti" con i link: OK.
