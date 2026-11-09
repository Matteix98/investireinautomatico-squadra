# Verifica 2 (indipendente) - bozze/2026-11-09-pac-etf.md

Data consultazione: 2026-11-09. Fonte unica citata dalla bozza: https://economiapertutti.bancaditalia.it/notizie/pic-e-pac-parliamo-di-investimenti/ (dominio bancaditalia.it, ammesso). Pagina riaperta da me; data di pubblicazione trovata: 12 settembre 2022.

| # | Affermazione | Fonte (link) | Tipo fonte | Data fonte | Data consultazione | Esito | Valore trovato |
|---|---|---|---|---|---|---|---|
| 1 | PAC = Piano di accumulo | https://economiapertutti.bancaditalia.it/notizie/pic-e-pac-parliamo-di-investimenti/ | primaria ufficiale | 2022-09-12 | 2026-11-09 | OK | "PAC (Piano di Accumulo)" |
| 2 | Banca d'Italia: i piani di accumulo sono investimenti a rate anziché capitale in un'unica soluzione | stessa | primaria ufficiale | 2022-09-12 | 2026-11-09 | OK | PIC = investimento in un'unica soluzione; PAC = a rate |
| 3 | La pagina consultata è del 2022 | stessa | primaria ufficiale | 2022-09-12 | 2026-11-09 | OK | 12/09/2022 |
| 4 | Con il PAC ci si impegna a un investimento diluito nel tempo, a scadenze prefissate | stessa | primaria ufficiale | 2022-09-12 | 2026-11-09 | OK | "diluito nel tempo, versato a rate a scadenze prefissate" (es. mensili o trimestrali). Nota: la ricostruzione del testo è tramite sintesi dello strumento di fetch, non copia letterale; il senso coincide |
| 5 | Il PAC comporta costi fissi, non solo all'apertura e al disinvestimento (anche al versamento delle rate) | stessa | primaria ufficiale | 2022-09-12 | 2026-11-09 | OK | Costi anche "al versamento delle rate" (nella fonte esempio ~10 euro apertura/chiusura, 1 euro a rata: la bozza NON riporta queste cifre, corretto) |
| 6 | A parità di fondo, nel PAC le commissioni di ingresso potrebbero essere più alte | stessa | primaria ufficiale | 2022-09-12 | 2026-11-09 | OK | "possono essere più alte a parità di fondo" (esempio fonte 2% vs 1,5%, non riportato in bozza) |
| 7 | Se il piano è chiuso prima della scadenza, i costi iniziali incidono su un investimento più basso di quanto programmato | stessa | primaria ufficiale | 2022-09-12 | 2026-11-09 | OK | Le commissioni iniziali gravano su un investimento più piccolo |
| 8 | Un PAC porta dei vantaggi ma ha anche costi da valutare con attenzione | stessa | primaria ufficiale | 2022-09-12 | 2026-11-09 | OK | Fonte cita vantaggi (diversificazione temporale, risparmio costante) e costi da considerare |
| 9 | Rischi e rendimenti attesi dipendono in primo luogo dagli strumenti scelti | stessa | primaria ufficiale | 2022-09-12 | 2026-11-09 | OK | "dipendono in primo luogo dagli strumenti sottostanti, non dalla modalità di versamento" |
| 10 | Totale versato: 100 euro x 120 rate = 12000 euro | calcolo | n/a (aritmetica) | n/a | 2026-11-09 | OK | 12000 |
| 11 | 10 anni = 120 rate | calcolo | n/a | n/a | 2026-11-09 | OK | 120 |
| 12 | Valore finale ipotetico circa 15436,32 euro (5% annuo, tasso mensile equivalente, rate a fine mese) | calcolo con formula FV = R x ((1+i)^120 - 1)/i, i = 1,05^(1/12) - 1 | n/a (calcolo) | n/a | 2026-11-09 | OK (con riserva sulla precisione al centesimo) | i = 0,004074124; 1,05^10 = 1,628894627; FV = 100 x 0,628894627/0,004074124 = 15436,32 circa (154,3632 x 100). Calcolo fatto a mano: in questa sessione non ho potuto eseguire codice; il valore torna al centesimo con la precisione usata, ma consiglio una riprova con foglio di calcolo (=FV(1,05^(1/12)-1;120;-100) deve dare 15436,32) |
| 13 | Con rendimento zero il valore finale = 12000 | calcolo | n/a | n/a | 2026-11-09 | OK | 12000 |
| 14 | La differenza (circa 3436,32) nasce dal rendimento applicato anche a quanto già accumulato | calcolo | n/a | n/a | 2026-11-09 | OK | 15436,32 - 12000 = 3436,32 (la bozza non scrive questa cifra) |
| 15 | I numeri dell'esempio "non vengono da una fonte" | n/a | n/a | n/a | 2026-11-09 | OK | Coerente: sono ipotesi di calcolo dichiarate come tali |

## Note

- Nessuna norma fiscale, aliquota, nome di ETF o performance storica nella bozza: nulla da verificare su Agenzia Entrate/Normattiva.
- Il frontmatter cita solo la pagina Banca d'Italia: coerente con le affermazioni citate.
- Punto di attenzione sul calcolo: "5% annuo come tasso mensile equivalente" è dichiarato (i = 1,05^(1/12) - 1). Se un lettore usasse invece 5%/12 (tasso nominale, ~0,4167% mensile) otterrebbe un valore finale più alto (circa 15528, stima non verificata da me). La bozza è chiara sulla convenzione, ma potrebbe valere una frase di precisazione.
- Limite del metodo: il contenuto della pagina Banca d'Italia è stato letto tramite lo strumento di fetch (riassunto), non scaricato in forma letterale; punti 4-9 confermati nel senso, non nel testo parola per parola.
- Nessun errore da aggiungere a errori-ricorrenti.md.
- Bozza non modificata. Non ho letto altri file di verifica né la scheda-fonti.
