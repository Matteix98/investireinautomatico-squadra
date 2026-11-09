sha256 bozza verificata (indicato dal comando, NON ricalcolato da me: in questa sessione non ho una shell): 729ffb40606adc28157c875b755aa798f567dcd6ca6184b6f06504fbf418fc5d

# Verifica 2 - bozze/2026-11-09-pac-etf.md

Verificatore indipendente. Non ho letto verifica-1, altre verifiche, né la scheda-fonti (regola assoluta della mia definizione, che prevale sull'indicazione del comando). Righe immagine/credito ignorate.
Fonte BdI: https://economiapertutti.bancaditalia.it/notizie/pic-e-pac-parliamo-di-investimenti/ (pubblicata 12 settembre 2022). Consultata il 2026-11-09 tramite WebFetch, che restituisce una sintesi della pagina, non il testo grezzo: le virgolette sono quelle riportate dallo strumento.

| affermazione | fonte | tipo fonte | data fonte | data consultazione | esito | valore trovato |
|---|---|---|---|---|---|---|
| PAC = Piano di accumulo, investimento "a rate" invece che in un'unica soluzione | link BdI sopra | primaria ufficiale (bancaditalia.it) | 2022-09-12 | 2026-11-09 | OK | "investimenti fatti a rate anziché versando un capitale in un'unica soluzione" |
| Pagina BdI consultata "è del 2022" | link BdI sopra | primaria ufficiale | 2022-09-12 | 2026-11-09 | OK | pubblicata 12 settembre 2022 |
| Versamenti a scadenze prefissate | link BdI sopra | primaria ufficiale | 2022-09-12 | 2026-11-09 | non verificabile | la sintesi ottenuta non riporta la frase "scadenze prefissate" (la nozione di versamenti periodici c'è). Da riconfermare sul testo integrale |
| Vantaggio 1: ridurre il rischio di investire tutto nel momento sbagliato | link BdI sopra | primaria ufficiale | 2022-09-12 | 2026-11-09 | OK | "il primo è quello di ridurre il rischio di investire tutto il capitale nel momento sbagliato" |
| Vantaggio 2: piano prestabilito limita le reazioni emotive ai movimenti di breve termine | link BdI sopra | primaria ufficiale | 2022-09-12 | 2026-11-09 | OK | "le reazioni emotive ai movimenti di breve termine del mercato ti portino a decisioni sbagliate" |
| Vantaggio 3: il PAC "costringe" a risparmiare | link BdI sopra | primaria ufficiale | 2022-09-12 | 2026-11-09 | OK | "un PAC ti costringe a risparmiare" |
| Costi fissi anche a ogni rata, oltre a apertura e disinvestimento | link BdI sopra | primaria ufficiale | 2022-09-12 | 2026-11-09 | OK | "anche al versamento delle rate" |
| Esempio fonte: 1 euro per ogni versamento | link BdI sopra | primaria ufficiale | 2022-09-12 | 2026-11-09 | OK | "un euro per ogni versamento delle rate di un PAC" |
| Costi per rata "di solito relativamente trascurabili" | link BdI sopra | primaria ufficiale | 2022-09-12 | 2026-11-09 | non verificabile | la sintesi non conferma l'aggettivo "trascurabile"; conferma solo che per importi bassi pesano di più. Da riconfermare sul testo integrale |
| Esempio 50 euro al mese per un anno: l'euro a rata pesa di più | link BdI sopra | primaria ufficiale | 2022-09-12 | 2026-11-09 | OK | "un investimento di 50 euro al mese per un anno" |
| Commissioni di ingresso nel PAC potrebbero essere più alte a parità di fondo | link BdI sopra | primaria ufficiale | 2022-09-12 | 2026-11-09 | OK | "potrebbero essere più alte" (la fonte porta l'esempio 2% PAC vs 1,5% PIC, che la bozza non riporta) |
| Potrebbe essere chiesto di pagarne buona parte o tutte in anticipo | link BdI sopra | primaria ufficiale | 2022-09-12 | 2026-11-09 | OK | "ti potrebbe essere chiesto di pagarne una buona parte, o addirittura tutte, in anticipo" |
| Commissioni di gestione sempre presenti, in PIC e PAC | link BdI sopra | primaria ufficiale | 2022-09-12 | 2026-11-09 | OK | "i fondi le hanno sempre, sia nei PIC sia nei PAC" |
| Liquidità non ancora investita resta sul conto corrente, infruttifera o quasi | link BdI sopra | primaria ufficiale | 2022-09-12 | 2026-11-09 | OK | "lasciare sul conto corrente delle somme infruttifere" (la bozza dice "non rendono o rendono pochissimo": lieve ampliamento) |
| Chiusura anticipata: costi iniziali incidono molto sul capitale effettivamente investito | link BdI sopra | primaria ufficiale | 2022-09-12 | 2026-11-09 | OK | "prima della scadenza prevista... incidere molto" |
| Se non si è sicuri di reggere le rate, guardare PAC con commissioni di ingresso distribuite in modo lineare | link BdI sopra | primaria ufficiale | 2022-09-12 | 2026-11-09 | OK | "distribuzione lineare delle commissioni di ingresso, pagate a ogni versamento" |
| Rischio e rendimento dipendono in primo luogo dagli strumenti scelti | link BdI sopra | primaria ufficiale | 2022-09-12 | 2026-11-09 | OK | "dipendono in primo luogo dai rischi e rendimenti di tali strumenti" |
| Rata 100 euro x 10 anni = 120 rate = 12000 euro versati | calcolo da strumenti/calcoli.py (pac_valore_finale, zero rendimento = rata*mesi) | altro (calcolo interno, non fonte) | n/d | 2026-11-09 | OK | 100*120 = 12000 |
| Valore finale 5% annuo, tasso mensile equivalente (1.05^(1/12)-1), rate a fine mese: 15436,32 euro | strumenti/calcoli.py riga 26-36 | altro (calcolo interno) | n/d | 2026-11-09 | OK | ricalcolo a mano con la stessa formula (non ho potuto eseguire il codice): r=0,00407412; 1,05^10=1,628895; (0,628895/0,00407412)=154,3632; x100 = 15436,32. La formula nel codice corrisponde a quanto scritto nella bozza |
| Esempio dichiarato come ipotesi, non previsione; a rendimento zero il valore = 12000 | bozza + calcoli.py | altro | n/d | 2026-11-09 | OK | coerente con il ramo rendimento_annuo == 0 del codice |

## Segnalazioni (non modifico la bozza)
1. Due righe "non verificabili" (scadenze prefissate; costi per rata "relativamente trascurabili"): la sintesi dello strumento non le conferma. Servono sul testo integrale della pagina, oppure ammorbidire.
2. Manca la data di consultazione in bozza: fonti-ammesse.md la richiede. C'è solo "pagina del 2022".
3. Il passaggio sul prezzo medio di acquisto è dichiarato dalla bozza come "precisazione nostra, non della fonte": corretto, non attribuibile alla BdI.
4. Nel titolo del file compare "etf" ma la bozza non cita ETF né dati di prodotto: nessun KID/factsheet da verificare.
5. Non ho potuto calcolare lo sha256 (nessuna shell): l'impronta in testa è quella del comando.
6. errori-ricorrenti.md è vuoto: nessun errore noto da ricontrollare.
