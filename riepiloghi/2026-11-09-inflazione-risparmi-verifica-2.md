sha256 bozza verificata (indicata dal comando, non ricalcolata da me: nessuno strumento di hash disponibile): 287e97f5de704f4747c71883e0465db6bca77bf34c3ae30c3bf1139cbac8950c

# Verifica 2 - bozze/2026-11-09-inflazione-risparmi.md

Data consultazione: 2026-11-09. Verifica indipendente: non letti verifica-1, altre verifiche né scheda-fonti (regola del ruolo). Righe immagine/credito ignorate.

| affermazione | fonte (link) | tipo fonte | data fonte | data consultazione | esito | valore trovato |
|---|---|---|---|---|---|---|
| Inflazione = aumento generalizzato dei prezzi di beni e servizi (parafrasi) | https://economiapertutti.bancaditalia.it/notizie-e-rubriche/in-parole-semplici/inflazione/index.html | primaria ufficiale (bancaditalia.it) | pagina senza data | 2026-11-09 | OK | "L'inflazione è l'aumento generalizzato dei prezzi dei beni (...) e dei servizi" |
| Citazione "l'inflazione riduce il valore della moneta nel tempo" | stessa pagina | primaria ufficiale | senza data | 2026-11-09 | OK | frase identica |
| Citazione "L'inflazione colpisce i risparmi accumulati nel tempo, ne riduce il valore, il potere di acquisto" | https://economiapertutti.bancaditalia.it/notizie-e-rubriche/in-parole-semplici/inflazione/gli-effetti-dell-inflazione/index.html | primaria ufficiale | senza data | 2026-11-09 | OK | frase identica |
| Citazione "Anche i nostri redditi, se non crescono come l'inflazione, avranno un valore reale minore." (nella pagina effetti) | stessa pagina effetti | primaria ufficiale | senza data | 2026-11-09 | OK | frase identica |
| Esempio redditi +5%, inflazione 9%, potere d'acquisto circa -4% | stessa pagina effetti | primaria ufficiale | senza data | 2026-11-09 | OK | "+5 per cento - 9 per cento = -4 per cento" (BdI non scrive "circa"; la bozza lo dichiara parafrasi, accettabile) |
| Esempio: 1000 euro a inflazione 2% costante per 10 anni = 1218,99 euro | strumenti/calcoli.py (interesse_composto: round(capitale*(1+tasso)^anni, 2)) | altro (calcolo del progetto) | n/d | 2026-11-09 | OK | 1000*1,02^10 = 1218,994 -> 1218,99 (ricalcolato a mano; non eseguito il codice, nessuna shell disponibile). Formula del codice corretta. |
| BCE: documento sulla revisione della strategia datato 30 giugno 2025 | https://www.ecb.europa.eu/mopo/strategy/strategy-review/ecb.strategyreview202506_strategy_statement.it.html | primaria ufficiale (ecb.europa.eu) | 2025-06-30 | 2026-11-09 | OK | data del documento 30 giugno 2025 |
| BCE: frammento "un'inflazione del due per cento a medio termine" | stessa pagina | primaria ufficiale | 2025-06-30 | 2026-11-09 | OK | punto 5: mirare a "un'inflazione del due per cento a medio termine" |
| ISTAT ha diffuso il 30 ottobre 2026 la stima preliminare dei prezzi al consumo di ottobre 2026 | https://www.istat.it/comunicato-stampa/prezzi-al-consumo-dati-provvisori-ottobre-2026/ ; PDF https://www.istat.it/wp-content/uploads/2026/10/CS_Prezzi-al-consumo_Prov_Ottobre2026.pdf | primaria ufficiale (istat.it) | 2026-10-30 | 2026-11-09 | OK | 30 ottobre 2026, dati provvisori |
| NIC (intera collettività, al lordo tabacchi): +0,9% mensile, +5,4% annuo, da +4,2% di settembre | stessi link ISTAT (pagina e PDF concordano) | primaria ufficiale | 2026-10-30 | 2026-11-09 | OK | +0,9% m/m; +5,4% a/a; sett. +4,2% (indice 105,5 vs 104,6, base 2025=100) |
| IPCA: +1,2% mensile, +5,6% annuo, da +4,2% di settembre | stessi link ISTAT | primaria ufficiale | 2026-10-30 | 2026-11-09 | OK | +1,2% m/m; +5,6% a/a; sett. +4,2% (indice 106,2 vs 104,9) |
| 5,4% e 5,6% superiori al 2% dell'obiettivo BCE | confronto dei due valori sopra | primaria ufficiale | n/d | 2026-11-09 | OK | 5,4 e 5,6 > 2 |
| "Non esiste una serie storica verificata" / nessun altro dato numerico (avvisi, rischio capitale, IA) | n/d (testo di conformità, non dato) | altro | n/d | 2026-11-09 | non verificabile | non è un dato fattuale da fonte; spetta al revisore-legale |

## Note
- Nessuna affermazione corretta: tutte le cifre, date e citazioni coincidono con le fonti ammesse.
- Le due pagine Economia per tutti della Banca d'Italia non riportano data di pubblicazione/aggiornamento: data fonte "senza data"; vale la data di consultazione.
- Nota stilistica non fattuale: l'espressione "circa il 4 per cento" è più prudente dell'originale BdI (che scrive -4 per cento); il calcolo esatto sarebbe -3,7%, ma la bozza non lo afferma.
- Non verificata da me l'impronta sha256 (nessuno strumento per calcolarla).
