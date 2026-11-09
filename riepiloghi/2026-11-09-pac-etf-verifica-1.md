sha256 bozza (dichiarata dal comando): 729ffb40606adc28157c875b755aa798f567dcd6ca6184b6f06504fbf418fc5d
Nota: non ho una shell, quindi non ho ricalcolato l'impronta; il testo che ho letto è il file bozze/2026-11-09-pac-etf.md attuale.

# Verifica 1 (rifatta, aggiornata dopo i controlli mirati): 2026-11-09-pac-etf
Data consultazione: 2026-11-09. Fonte unica: Banca d'Italia, Economia per tutti, "PIC e PAC. Parliamo di investimenti", 12/09/2022 (tipo: primaria ufficiale).
Link: https://economiapertutti.bancaditalia.it/notizie/pic-e-pac-parliamo-di-investimenti/
Limite: WebFetch restituisce risposte di un modello, con citazioni limitate a circa 125 caratteri; non è il testo integrale. Le frasi dei 5 punti mirati sono riportate come WebFetch le ha date (una richiesta per punto). Dove sono troncate, lo segnalo. Un'ultima lettura a occhio sulla pagina resta consigliata.

## Dati e calcoli
| affermazione | fonte | tipo fonte | data fonte | data consultazione | esito | valore trovato |
|---|---|---|---|---|---|---|
| 100 euro x 120 rate = 12000 euro versati | strumenti/calcoli.py (pac 100 10 0), dato dal comando | altro (calcolo) | n/a | 2026-11-09 | OK | 12000.0 (valore del comando; banale 100x120; non eseguito da me per assenza di shell) |
| Valore finale 5% annuo, rate a fine mese, 10 anni = 15436,32 | strumenti/calcoli.py (pac 100 10 0.05), dato dal comando | altro (calcolo) | n/a | 2026-11-09 | OK | 15436.32 (valore del comando; mio controllo a mano della formula: circa 15436,2, coerente; tasso mensile (1,05)^(1/12)-1, rate a fine mese, come dichiarato in bozza) |
| 5% = ipotesi didattica, non fonte né previsione | scheda fonti | altro | n/a | 2026-11-09 | OK | Nessuna fonte per il 5%, dichiarato come ipotesi in bozza |
| "120 rate" in 10 anni; con rendimento zero il valore = 12000 | calcoli.py | altro | n/a | 2026-11-09 | OK | ramo rendimento 0 restituisce rata x mesi |

## Cinque punti ricontrollati con richiesta mirata (righe della bozza)
| # | affermazione (riga) | fonte | tipo fonte | data fonte | data consultazione | esito | frase trovata |
|---|---|---|---|---|---|---|---|
| 1 | "scadenze prefissate" (31, 33) | pagina BdI, sezione "Cosa sono i PIC e i PAC?" | primaria ufficiale | 2022-09-12 | 2026-11-09 | Confermato | "a fare un investimento diluito nel tempo a scadenze prefissate" (frase intera troncata dal limite di citazione; il resto spiega versamenti a intervalli stabiliti, es. ogni mese o tre mesi) |
| 2 | costi per rata "relativamente trascurabile" e un euro a versamento (84) | pagina BdI | primaria ufficiale | 2022-09-12 | 2026-11-09 | Confermato | "Questi costi sono di solito di importo relativamente trascurabile" (singolare, come nella bozza); "(es. 10 euro all'apertura e al disinvestimento del PAC/PIC e un euro per ogni versamento delle rate di un PAC)" |
| 3 | commissioni di ingresso "una buona parte, o addirittura tutte, in anticipo" (86) | pagina BdI | primaria ufficiale | 2022-09-12 | 2026-11-09 | Confermato | "ti potrebbe essere chiesto di pagarne una buona parte, o addirittura tutte, in anticipo" (frase intera troncata; il pagamento anticipato avviene con la prima rata). Sostituisce il precedente "non verificabile" |
| 4 | i fondi hanno "sempre" commissioni di gestione (88) | pagina BdI | primaria ufficiale | 2022-09-12 | 2026-11-09 | Confermato | "Infine ricordiamo che i fondi hanno sempre delle commissioni di gestione, PIC o PAC che siano, e a volte sono molto elevate." La bozza non dice che siano elevate: omissione, non errore |
| 5 | chiusura anticipata: costi iniziali incidono "in modo anche molto elevato" (92, parafrasi senza virgolette) | pagina BdI | primaria ufficiale | 2022-09-12 | 2026-11-09 | Coerente | "Se avrai bisogno di chiudere il PAC prima della scadenza prevista"; "i costi iniziali incideranno su un investimento più basso di quanto programmato"; "una percentuale molto elevata dell'investimento effettivamente realizzato". Il senso coincide; la fonte dice "possono"/"molto elevata" (percentuale), la bozza "anche molto elevato": parafrasi accettabile |

## Altre affermazioni attribuite alla Banca d'Italia
| affermazione | fonte | tipo fonte | data fonte | data consultazione | esito | valore trovato |
|---|---|---|---|---|---|---|
| Pagina del 2022 | pagina BdI | primaria ufficiale | 2022-09-12 | 2026-11-09 | OK | 12/09/2022 |
| PAC = investimento a rate invece di un capitale unico | pagina BdI | primaria ufficiale | 2022-09-12 | 2026-11-09 | OK (senso) | confermato dalla sintesi (prima verifica); letterale non riconfrontato |
| Tre vantaggi; il primo: ridurre il rischio di investire tutto nel momento sbagliato | pagina BdI | primaria ufficiale | 2022-09-12 | 2026-11-09 | OK | confermato; elencato per primo |
| Prezzo di acquisto come media | pagina BdI | primaria ufficiale | 2022-09-12 | 2026-11-09 | OK | "si compra in più momenti, a prezzi alti e a prezzi bassi" |
| Secondo vantaggio psicologico: piano prefissato, niente reazioni d'impulso ai movimenti di breve periodo | pagina BdI | primaria ufficiale | 2022-09-12 | 2026-11-09 | OK (senso) | presente nella sintesi; letterale non riconfrontato |
| Terzo vantaggio: il PAC "costringe" a risparmiare | pagina BdI | primaria ufficiale | 2022-09-12 | 2026-11-09 | OK (senso) | sintesi: "obbliga a mettere da parte una somma"; virgolettatura "costringe" non riconfermata (solo scheda) |
| Costi fissi anche a ogni rata | pagina BdI | primaria ufficiale | 2022-09-12 | 2026-11-09 | OK | confermato (costo per ogni versamento) |
| Costi per rata pesano di più su cifre basse; 50 euro al mese per un anno | pagina BdI | primaria ufficiale | 2022-09-12 | 2026-11-09 | OK | confermato |
| Commissioni di ingresso possibili più alte nel PAC | pagina BdI | primaria ufficiale | 2022-09-12 | 2026-11-09 | OK | confermato (esempio della pagina 2% contro 1,5%, non riportato in bozza, giusto) |
| Capitale fermo sul conto corrente senza rendimento o quasi | pagina BdI | primaria ufficiale | 2022-09-12 | 2026-11-09 | OK | confermato |
| Consiglio BdI: commissioni di ingresso distribuite linearmente | pagina BdI | primaria ufficiale | 2022-09-12 | 2026-11-09 | OK | confermato |
| Rischio e rendimento dipendono prima di tutto dagli strumenti scelti | pagina BdI | primaria ufficiale | 2022-09-12 | 2026-11-09 | OK | confermato |

## Affermazioni proprie della bozza (non attribuite alla fonte)
- "Il rischio si riduce, non sparisce": dichiarata nostra, accettabile come precisazione.
- Blocco finale (avvisi, perdita del capitale, rendimenti passati): non attribuito alla fonte. OK.
- Nessuna aliquota, nome di prodotto o rendimento storico in bozza.

## Giudizio
Nessun valore da correggere. Calcoli coerenti con calcoli.py. I cinque punti mirati: 4 Confermato, 1 Coerente; nessuna riserva aperta su di essi.
Residuo: "costringe" (terzo vantaggio) e il secondo vantaggio sono confermati nel senso ma non riconfrontati in modo letterale; il confronto con la versione 6fe862d1... non è stato fatto da me. Righe immagine/credito ignorate.
