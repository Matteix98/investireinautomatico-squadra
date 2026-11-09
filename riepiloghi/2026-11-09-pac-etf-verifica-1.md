sha256 bozza (dichiarata dal comando): 729ffb40606adc28157c875b755aa798f567dcd6ca6184b6f06504fbf418fc5d
Nota: non ho una shell, quindi non ho ricalcolato l'impronta; il testo che ho letto è il file bozze/2026-11-09-pac-etf.md attuale.

# Verifica 1 (rifatta): 2026-11-09-pac-etf
Data consultazione: 2026-11-09. Fonte unica: Banca d'Italia, Economia per tutti, "PIC e PAC. Parliamo di investimenti", 12/09/2022 (tipo: primaria ufficiale).
Link: https://economiapertutti.bancaditalia.it/notizie/pic-e-pac-parliamo-di-investimenti/ (WebFetch ha restituito una sintesi e indicato come URL https://economiapertutti.bancaditalia.it/notizie-e-rubriche/notizie/pic-e-pac-parliamo-di-investimenti).
Limite: WebFetch dà una sintesi, non il testo integrale. Le frasi tra virgolette della scheda NON sono state confrontate parola per parola con l'originale: dove la sintesi conferma solo il senso, l'esito è "OK (senso)" con riserva; le frasi letterali restano da controllare a occhio da Matteo/secondo verificatore sulla pagina.

## Dati e calcoli
| affermazione | fonte | tipo fonte | data fonte | data consultazione | esito | valore trovato |
|---|---|---|---|---|---|---|
| 100 euro x 120 rate = 12000 euro versati | strumenti/calcoli.py (pac 100 10 0), dato dal comando | altro (calcolo) | n/a | 2026-11-09 | OK | 12000.0 (valore del comando; banale 100x120; non eseguito da me per assenza di shell) |
| Valore finale 5% annuo, rate a fine mese, 10 anni = 15436,32 | strumenti/calcoli.py (pac 100 10 0.05), dato dal comando | altro (calcolo) | n/a | 2026-11-09 | OK | 15436.32 (valore del comando; mio controllo a mano della formula in calcoli.py: circa 15436,2, coerente; il codice usa tasso mensile (1,05)^(1/12)-1 e rate a fine mese, come dichiarato in bozza) |
| 5% = ipotesi didattica, non fonte né previsione | scheda fonti | altro | n/a | 2026-11-09 | OK | Nessuna fonte per il 5%, ed è dichiarato come ipotesi in bozza |
| "120 rate" in 10 anni; con rendimento zero il valore = 12000 | calcoli.py | altro | n/a | 2026-11-09 | OK | ramo rendimento 0 restituisce rata x mesi |

## Affermazioni attribuite alla Banca d'Italia
| affermazione | fonte | tipo fonte | data fonte | data consultazione | esito | valore trovato |
|---|---|---|---|---|---|---|
| Pagina del 2022 | pagina BdI | primaria ufficiale | 2022-09-12 | 2026-11-09 | OK | 12/09/2022 |
| PAC = investimento a rate invece di un capitale unico | pagina BdI | primaria ufficiale | 2022-09-12 | 2026-11-09 | OK (senso) | confermato dalla sintesi; frase letterale non riconfrontata |
| Versamenti a scadenze prefissate | pagina BdI | primaria ufficiale | 2022-09-12 | 2026-11-09 | OK (senso) | la sintesi parla di piano prefissato; la frase "scadenze prefissate" è nella scheda, non riconfermata dalla sintesi |
| Tre vantaggi; il primo: ridurre il rischio di investire tutto nel momento sbagliato | pagina BdI | primaria ufficiale | 2022-09-12 | 2026-11-09 | OK | confermato; la sintesi lo elenca per primo |
| Prezzo di acquisto come media (acquisti a prezzi alti e bassi) | pagina BdI | primaria ufficiale | 2022-09-12 | 2026-11-09 | OK | "si compra in più momenti, a prezzi alti e a prezzi bassi" |
| Secondo vantaggio psicologico: piano prefissato, niente reazioni d'impulso ai movimenti di breve periodo | pagina BdI | primaria ufficiale | 2022-09-12 | 2026-11-09 | OK (senso) | ora presente nella sintesi (la scheda lo dava mancante); letterale non riconfrontato |
| Terzo vantaggio: il PAC "costringe" a risparmiare | pagina BdI | primaria ufficiale | 2022-09-12 | 2026-11-09 | OK (senso) | sintesi: "obbliga a mettere da parte una somma"; la virgolettatura "costringe" viene dalla scheda, da controllare sull'originale |
| Costi fissi anche a ogni rata, non solo apertura/disinvestimento | pagina BdI | primaria ufficiale | 2022-09-12 | 2026-11-09 | OK | confermato |
| Costo per rata di solito trascurabile; esempio 1 euro a versamento | pagina BdI | primaria ufficiale | 2022-09-12 | 2026-11-09 | OK | 1 euro per rata confermato; "relativamente trascurabile" non nella sintesi, solo nella scheda |
| Costi per rata pesano di più su cifre basse; esempio 50 euro al mese per un anno | pagina BdI | primaria ufficiale | 2022-09-12 | 2026-11-09 | OK | confermato |
| Commissioni di ingresso possibili più alte nel PAC rispetto al versamento unico | pagina BdI | primaria ufficiale | 2022-09-12 | 2026-11-09 | OK | confermato (la pagina dà 2% contro 1,5% come esempio; la bozza non cita cifre, giusto) |
| "Una buona parte, o addirittura tutte" in anticipo | pagina BdI | primaria ufficiale | 2022-09-12 | 2026-11-09 | non verificabile | la sintesi dice solo "possono essere chieste in anticipo, già con la prima rata"; la formula "buona parte o tutte" resta da vedere sull'originale |
| Commissioni di gestione sempre presenti (versamento unico e rate) | pagina BdI | primaria ufficiale | 2022-09-12 | 2026-11-09 | OK (senso) | sintesi: presenti sia nei PIC sia nei PAC, in alcuni casi elevate; "sempre" e "i fondi" non letterali, da ammorbidire o controllare |
| Capitale fermo sul conto corrente senza rendimento o quasi | pagina BdI | primaria ufficiale | 2022-09-12 | 2026-11-09 | OK | confermato |
| Chiusura anticipata: costi iniziali pesano su somma investita minore; "anche molto elevato" | pagina BdI | primaria ufficiale | 2022-09-12 | 2026-11-09 | OK (senso) | senso confermato; l'espressione "in modo anche molto elevato" non è nella sintesi |
| Consiglio BdI: commissioni di ingresso distribuite linearmente se non si è sicuri di reggere le rate | pagina BdI | primaria ufficiale | 2022-09-12 | 2026-11-09 | OK | confermato |
| Rischio e rendimento dipendono prima di tutto dagli strumenti scelti | pagina BdI | primaria ufficiale | 2022-09-12 | 2026-11-09 | OK | confermato |

## Affermazioni proprie della bozza (non attribuite alla fonte)
- Frase sul rischio che "si riduce, non sparisce": dichiarata nostra, non della fonte. Non verificabile come dato, accettabile come precisazione.
- Il blocco finale (non è consulenza, rischio di perdita del capitale, rendimenti passati): avvisi, non dati; la scheda ricorda che la BdI non descrive la perdita del capitale e la bozza non la attribuisce alla fonte. OK.
- Nessuna aliquota, nome di prodotto o rendimento storico nella bozza (26%, bollo 0,2% esclusi, correttamente).

## Giudizio
Nessun valore da correggere. Calcoli coerenti con calcoli.py. Nessun esito "corretto" necessario.
Riserve aperte, per un controllo sul testo originale:
1. "una buona parte, o addirittura tutte, in anticipo": non confermata dalla sintesi (non verificabile).
2. "i fondi le hanno sempre" per le commissioni di gestione: la fonte, per sintesi, dice presenti in PIC e PAC e talvolta elevate; suggerisco "sono presenti anche nel PAC" o controllo letterale.
3. Le frasi virgolettate della scheda ("relativamente trascurabile", "costringe", "scadenze prefissate", "anche molto elevato") non sono state riconfrontate parola per parola, perché WebFetch riassume.
Il fatto che la bozza sia cambiata solo per la copertina non è stato verificato da me (non ho la versione 6fe862d1...). Righe immagine/credito ignorate come richiesto.
