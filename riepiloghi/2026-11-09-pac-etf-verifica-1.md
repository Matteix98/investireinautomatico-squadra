# Verifica 1 - bozze/2026-11-09-pac-etf.md

Data consultazione: 2026-11-09. Fonti riaperte ex novo (pagina Banca d'Italia riletta due volte; dati di scheda e verifiche precedenti non usati). `errori-ricorrenti.md` esiste ma e vuoto. Bozza non modificata.

Fonte principale: https://economiapertutti.bancaditalia.it/notizie/pic-e-pac-parliamo-di-investimenti/ (dominio bancaditalia.it, ammesso). Titolo: "PIC e PAC. Parliamo di investimenti", L'economia per tutti. Pubblicata il 12/09/2022 (metadati di modifica: 12/09/2022).

| affermazione | fonte (link) | tipo fonte | data fonte | data consultazione | esito | valore trovato |
|---|---|---|---|---|---|---|
| PAC = Piano di accumulo; investimento a rate invece che in un'unica soluzione | https://economiapertutti.bancaditalia.it/notizie/pic-e-pac-parliamo-di-investimenti/ | primaria ufficiale | 12/09/2022 | 2026-11-09 | OK | PAC (Piano di accumulo) descritto come investimenti "a rate" anziche in unica soluzione (il PIC e l'investimento unico) |
| La pagina Banca d'Italia consultata e del 2022 | stessa pagina | primaria ufficiale | 12/09/2022 | 2026-11-09 | OK | Pubblicata 12/09/2022 |
| Con il PAC ci si impegna a un investimento diluito nel tempo, a scadenze prefissate | stessa pagina | primaria ufficiale | 12/09/2022 | 2026-11-09 | OK | "ci si impegna, in altre parole, a fare un investimento diluito nel tempo a scadenze prefissate" |
| Il PAC e un modo di investire, non un prodotto; rischio/rendimento dipendono dagli strumenti scelti | stessa pagina | primaria ufficiale | 12/09/2022 | 2026-11-09 | OK | "i rischi e i rendimenti attesi dipendono in primo luogo dai rischi e rendimenti di tali strumenti" (la bozza parafrasa: "degli strumenti scelti"; nessuna virgolettatura, quindi accettabile) |
| "Dove ci sono vantaggi ci sono costi" da valutare con attenzione | stessa pagina | primaria ufficiale | 12/09/2022 | 2026-11-09 | OK | "dove ci sono dei vantaggi ci sono pure dei costi, a cui bisogna sempre stare molto attenti" |
| Il PAC comporta costi fissi, non solo all'apertura e al disinvestimento | stessa pagina | primaria ufficiale | 12/09/2022 | 2026-11-09 | OK | "costi fissi non solo all'apertura e al momento del disinvestimento"; la fonte aggiunge un costo per ogni versamento (non citato in bozza, omissione non erronea) |
| A parita di fondo sottostante le commissioni di ingresso potrebbero essere piu alte nel PAC | stessa pagina | primaria ufficiale | 12/09/2022 | 2026-11-09 | OK | "a parita di fondo sottostante, potrebbero essere piu alte" (condizionale mantenuto in bozza) |
| Chiusura anticipata: i costi iniziali incidono su un investimento piu basso del programmato | stessa pagina | primaria ufficiale | 12/09/2022 | 2026-11-09 | OK | Se il PAC e interrotto presto, le commissioni iniziali incidono su una somma investita minore e possono ridurre molto il rendimento effettivo |
| Esempio: rata 100 euro, 10 anni = 120 rate | calcolo aritmetico (non serve fonte) | altro (calcolo) | n/d | 2026-11-09 | OK | 100 x 120 = 12000 |
| Totale versato 12000 euro | strumenti/calcoli.py `pac 100 10 0` (eseguito dall'orchestratore); ricontrollato a mano | altro (calcolo) | n/d | 2026-11-09 | OK | 12000,00 |
| Valore finale con 5% annuo, tasso mensile equivalente, rate a fine mese: circa 15436,32 euro | strumenti/calcoli.py `pac 100 10 0.05`; ricontrollato a mano: r=(1,05)^(1/12)-1=0,00407412; 100*((1,05)^10-1)/r | altro (calcolo) | n/d | 2026-11-09 | OK | 15436,32 (mio controllo manuale approssimato: circa 15436,3) |
| Con rendimento zero il valore finale coincide con 12000 euro | calcolo (`pac 100 10 0`) | altro (calcolo) | n/d | 2026-11-09 | OK | 12000,0 |
| Il 5% e un'ipotesi di calcolo, non una previsione | n/a (dichiarazione dell'autore, dato non fattuale) | altro | n/d | 2026-11-09 | OK | Non e una affermazione fattuale esterna; correttamente dichiarata ipotetica |
| "In questo articolo non ci sono cifre sui costi" | verifica sulla bozza | altro | n/d | 2026-11-09 | OK | Nessuna cifra sui costi presente nel testo |

## Esito complessivo

- Affermazioni verificate: 13. OK: 13. Corretto: 0. Non verificabile: 0.
- Nessuna norma fiscale, aliquota, nome di prodotto o performance storica nella bozza.
- Note (non errori): la data della fonte (2022) e dichiarata nel testo. Il file `errori-ricorrenti.md` e vuoto, quindi nessun errore ricorrente da controllare.
- Limite: la lettura della pagina e avvenuta tramite WebFetch con sintesi/estratti, non testo integrale; le frasi riportate sono quelle restituite dallo strumento.
