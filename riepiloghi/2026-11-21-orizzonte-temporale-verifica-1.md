# Verifica 1 - 2026-11-21-orizzonte-temporale (giro 3, riverifica da zero)

Bozza: /home/claude/investireinautomatico-squadra/bozze/2026-11-21-orizzonte-temporale.md (non modificata). Data consultazione: 2026-11-21.

Metodo: pagine aperte una per una; le citazioni sono state confrontate parola per parola con il testo della pagina (lo strumento di lettura limita le citazioni lunghe, quindi le stringhe lunghe sono state confermate per segmenti consecutivi e con prova identico si/no). Le virgolette della bozza sono state ignorate nel confronto; parole e ordine coincidono.

URL A = https://economiapertutti.bancaditalia.it/notizie-e-rubriche/notizie/breve-medio-e-lungo-termine-negli-investimenti-finanziari/
URL B = https://economiapertutti.bancaditalia.it/aree-tematiche/risparmio-e-investimenti/introduzione-agli-investimenti/index.html
URL C = https://economiapertutti.bancaditalia.it/strumenti/glossario/kid/

| affermazione | fonte (link) | tipo fonte | data fonte | data consultazione | esito | valore trovato |
|---|---|---|---|---|---|---|
| Titolo articolo "Breve, medio e lungo termine negli investimenti finanziari", Economia per tutti, 2 maggio 2022 | URL A | primaria ufficiale | 2022-05-02 | 2026-11-21 | OK | Pagina con data 02/05/2022 (fonte vecchia di oltre 12 mesi: giallo da semaforo) |
| Breve termine: "un periodo inferiore ai due anni" | URL A | primaria ufficiale | 2022-05-02 | 2026-11-21 | OK | Testo: "di solito per breve termine si intende un periodo inferiore ai due anni"; la citazione e una porzione letterale |
| Medio termine: "un periodo dai due ai 5 o 10 anni" | URL A | primaria ufficiale | 2022-05-02 | 2026-11-21 | OK | Testo: "per medio termine un periodo dai due ai 5 o 10 anni" |
| Lungo termine: "un periodo dai 5 o 10 anni in su" | URL A | primaria ufficiale | 2022-05-02 | 2026-11-21 | OK | Testo: "per lungo termine un periodo dai 5 o 10 anni in su" |
| Confine medio/lungo "5 o 10 anni" in entrambe le definizioni (commento: intervalli non netti) | URL A | primaria ufficiale | 2022-05-02 | 2026-11-21 | OK | Entrambe le definizioni contengono "5 o 10 anni"; il commento e interpretazione dell'autore, dichiarata come tale |
| "nel tuo portafoglio un investimento in azioni per almeno dieci anni" | URL A | primaria ufficiale | 2022-05-02 | 2026-11-21 | OK | Stringa identica; frase originale: "Questo e importante perche se mantieni nel tuo portafoglio un investimento in azioni per almeno dieci anni si riduce il rischio di comprare al prezzo massimo del mercato e vendere al prezzo minimo" |
| "un investimento in azioni per almeno dieci anni" / "per almeno dieci anni" (righe 12, 36, 87) | URL A | primaria ufficiale | 2022-05-02 | 2026-11-21 | OK | Porzioni letterali della stessa frase |
| "si riduce il rischio di comprare al prezzo massimo del mercato e vendere al prezzo minimo" (righe 36, 88) | URL A | primaria ufficiale | 2022-05-02 | 2026-11-21 | OK | Stringa identica; contesto corretto: condizionata alle azioni mantenute almeno dieci anni, come la bozza precisa |
| "la definizione 'oltre i dieci anni' è forse più utile" (per il lungo periodo) | URL A | primaria ufficiale | 2022-05-02 | 2026-11-21 | OK | Parole identiche; nella pagina segue una virgola ("..., perche solo in periodi cosi lunghi...") e l'apertura del paragrafo e "Per lungo periodo, la definizione..." |
| "Non sempre otteniamo i rendimenti sperati: i rendimenti sono sempre più o meno incerti." attribuita alla pagina "Cosa sapere prima di investire" | URL B | primaria ufficiale | non indicata nella pagina | 2026-11-21 | OK | Frase identica, nella sezione "Rischio: quali pericoli corri investendo nei mercati finanziari"; titolo pagina "Cosa sapere prima di investire" confermato |
| Dichiarazione "data della pagina non indicata" (sezione Fonti) | URL B, URL C | primaria ufficiale | non indicata | 2026-11-21 | OK | Nessuna data presente nel testo delle due pagine |
| Glossario KID: "È un documento di poche pagine scritto in modo semplice che riassume tutte le voci di costo di un determinato fondo o ETF." | URL C | primaria ufficiale | non indicata nella pagina | 2026-11-21 | OK | Stringa identica |
| Nella stessa pagina: il KID dà informazioni su rischi e rendimenti passati e serve a confrontare più fondi e ETF | URL C | primaria ufficiale | non indicata nella pagina | 2026-11-21 | OK | La pagina dice che fornisce informazioni sui rischi e sui rendimenti passati di ogni strumento e che permette di confrontare più fondi ed ETF |
| Nella pagina KID non compaiono "indicatore di rischio" né "periodo di detenzione raccomandato" | URL C | primaria ufficiale | non indicata nella pagina | 2026-11-21 | OK | Nessuna delle due espressioni presente nella voce |
| Input: rata 100 euro/mese, versamenti a fine mese, rendimento 5% annuo effettivo (tasso mensile 1,05^(1/12)-1), durate 5/10/20 anni, caso 0% a 10 anni | nessuna (input ipotetici dell'autore) | altro | n/a | 2026-11-21 | OK (ipotesi dichiarata) | Dichiarati come ipotesi nel testo e nella sezione Fonti; non sono dati di mercato |
| `pac 100 5 0.05` = 6781.37 euro | output di calcoli.py (eseguito dal coordinatore, non da me) | altro | 2026-11-21 | 2026-11-21 | OK | 6781.37 (uguale alla bozza) |
| `pac 100 10 0.05` = 15436.32 euro | output di calcoli.py (coordinatore) | altro | 2026-11-21 | 2026-11-21 | OK | 15436.32 (uguale alla bozza) |
| `pac 100 20 0.05` = 40580.45 euro | output di calcoli.py (coordinatore) | altro | 2026-11-21 | 2026-11-21 | OK | 40580.45 (uguale alla bozza) |
| `pac 100 10 0` = 12000.0 euro | output di calcoli.py (coordinatore) | altro | 2026-11-21 | 2026-11-21 | OK | 12000.0 (uguale alla bozza) |
| Versato 6000 / 12000 / 24000 euro (5 / 10 / 20 anni) | aritmetica 100 x 12 x anni | altro | n/a | 2026-11-21 | OK | 6000, 12000, 24000 |
| "Una spesa vicina o al limite dei due anni è già ai confini del breve termine" (rimando a "inferiore ai due anni") | URL A | primaria ufficiale | 2022-05-02 | 2026-11-21 | OK | Coerente con la soglia di due anni; la valutazione è dell'autore, non della fonte |

## Note per il semaforo

- Nessun valore "non verificabile" e nessuna cifra "corretto" da sistemare: tutte le citazioni letterali, date e cifre coincidono con le fonti.
- Tutte le fonti testuali sono primarie ufficiali (bancaditalia.it, sottodominio economiapertutti). Punto debole da giallo: la fonte principale (URL A) ha data 2022-05-02, quindi oltre 12 mesi.
- Le tre pagine sono lette in sola lettura tramite uno strumento che limita le citazioni lunghe; la corrispondenza parola per parola è stata confermata a segmenti e con prova di identità, non con copia integrale del testo.
- I quattro output di calcoli.py sono riportati dal coordinatore; io non ho shell e non li ho rieseguiti. Il tasso mensile 1,05^(1/12)-1 e il fine mese sono dichiarati nella bozza (nota: i 5% non sono divisi per 12).
- Controllo "errori ricorrenti": sezione Fonti nel corpo presente; nessuna formula "senza rischi"; nessun termine "scheda"; citazioni attribuite alla pagina giusta e letterali; "Altre si fidano" non è presente.
- Frasi da rileggere con attenzione (interpretazioni, non dati): riga 28 (confini sfumati), riga 38 (esempio delle due persone), riga 48 (spesa vicina ai due anni).
