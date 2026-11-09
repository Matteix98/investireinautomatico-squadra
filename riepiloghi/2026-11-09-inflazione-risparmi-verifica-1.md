sha256 bozza verificata (indicata dal comando): 287e97f5de704f4747c71883e0465db6bca77bf34c3ae30c3bf1139cbac8950c
(Nota: in questa sessione non avevo una shell, quindi non ho potuto ricalcolare l'impronta sul file; il valore è quello dichiarato dal comando. Il testo letto è quello di bozze/2026-11-09-inflazione-risparmi.md, righe immagine/credito ignorate.)

# Verifica 1: 2026-11-09-inflazione-risparmi

Data consultazione: 2026-11-09. Fonti lette direttamente (WebFetch) il 2026-11-09.

| affermazione | fonte (link) | tipo fonte | data fonte | data consultazione | esito | valore trovato |
|---|---|---|---|---|---|---|
| L'inflazione è l'aumento generalizzato dei prezzi di beni e servizi | https://economiapertutti.bancaditalia.it/notizie-e-rubriche/in-parole-semplici/inflazione/index.html | primaria ufficiale (bancaditalia.it) | non indicata nella pagina | 2026-11-09 | OK | "L'inflazione è l'aumento generalizzato dei prezzi dei beni (cibo, energia elettrica, carburanti, ecc.) e dei servizi" |
| "l'inflazione riduce il valore della moneta nel tempo" (citazione) | stessa pagina | primaria ufficiale | non indicata | 2026-11-09 | OK | "riduce il valore della moneta nel tempo" |
| "L'inflazione colpisce i risparmi accumulati nel tempo, ne riduce il valore, il potere di acquisto" (citazione) | https://economiapertutti.bancaditalia.it/notizie-e-rubriche/in-parole-semplici/inflazione/gli-effetti-dell-inflazione/index.html | primaria ufficiale | non indicata | 2026-11-09 | OK | frase identica |
| "Anche i nostri redditi, se non crescono come l'inflazione, avranno un valore reale minore." (citazione) | stessa pagina effetti | primaria ufficiale | non indicata | 2026-11-09 | OK | frase identica |
| Esempio: guadagni +5%, inflazione 9%, potere d'acquisto sceso di circa il 4 per cento | stessa pagina effetti (sezione "Scala mobile o sabbie mobili?") | primaria ufficiale | non indicata | 2026-11-09 | OK | "il mio potere di acquisto è diminuito del 4 per cento" |
| BCE: documento sulla revisione della strategia datato 30 giugno 2025 | https://www.ecb.europa.eu/mopo/strategy/strategy-review/ecb.strategyreview202506_strategy_statement.it.html | primaria ufficiale (ecb.europa.eu) | 2025-06-30 | 2026-11-09 | OK | Dichiarazione sulla strategia di politica monetaria 2025, data 30 giugno 2025 (da metadati pagina) |
| BCE: riferimento "un'inflazione del due per cento a medio termine" (frammento) | stessa pagina BCE | primaria ufficiale | 2025-06-30 | 2026-11-09 | OK | punto 5: «perseguire un'inflazione del due per cento a medio termine» |
| ISTAT: il 30 ottobre 2026 diffusa la stima preliminare dei prezzi al consumo di ottobre 2026 | https://www.istat.it/comunicato-stampa/prezzi-al-consumo-dati-provvisori-ottobre-2026/ | primaria ufficiale (istat.it) | 2026-10-30 | 2026-11-09 | OK | data diffusione 30 ottobre 2026, dati provvisori/stime preliminari |
| NIC (collettività, al lordo tabacchi) ottobre 2026: +0,9% mensile | stessa pagina ISTAT | primaria ufficiale | 2026-10-30 | 2026-11-09 | OK | +0,9% |
| NIC ottobre 2026: +5,4% annuo, da +4,2% del mese precedente | stessa pagina ISTAT | primaria ufficiale | 2026-10-30 | 2026-11-09 | OK | +5,4% annuo; settembre +4,2% |
| IPCA ottobre 2026: +1,2% mensile | stessa pagina ISTAT | primaria ufficiale | 2026-10-30 | 2026-11-09 | OK | +1,2% |
| IPCA ottobre 2026: +5,6% annuo, da +4,2% del mese precedente | stessa pagina ISTAT | primaria ufficiale | 2026-10-30 | 2026-11-09 | OK | +5,6% annuo; settembre +4,2% |
| Il dato di ottobre è provvisorio e potrebbe essere rivisto nel definitivo | stessa pagina ISTAT + ricerca su istat.it | primaria ufficiale | 2026-10-30 | 2026-11-09 | OK | Definitivo di ottobre NON ancora uscito: la pagina indica il comunicato successivo previsto il 17 novembre 2026; la ricerca su istat.it mostra solo il definitivo di settembre e il provvisorio di ottobre. Il testo dice correttamente "stima preliminare": va ricontrollato dopo il 17/11 |
| Il valore annuo (5,4% / 5,6%) è superiore al 2% dell'obiettivo BCE | confronto tra i valori sopra | primaria ufficiale | 2026-10-30 / 2025-06-30 | 2026-11-09 | OK | 5,4% e 5,6% > 2% |
| Esempio: 1000 euro oggi, con inflazione costante 2% per 10 anni, costerebbero 1218,99 euro | strumenti/calcoli.py (interesse 1000 10 0.02), formula round(capitale*(1+tasso)^anni, 2) | altro (calcolo interno) | n/a | 2026-11-09 | OK (con riserva) | 1000*1,02^10 = 1218,99. Il comando non è stato eseguito in questa sessione (nessuna shell): controllato a mano sulla formula del codice, risultato coincidente con il valore dichiarato 1218,99 |
| Ripetizione 1218,99 nei punti "Cosa portarsi a casa" e "Leggiamolo con calma" | come sopra | altro | n/a | 2026-11-09 | OK (con riserva) | stesso valore, 1218,99 |
| Nelle pagine Banca d'Italia non è attribuita una definizione formale di "potere d'acquisto" (il testo la presenta come spiegazione propria) | pagine Banca d'Italia | primaria ufficiale | non indicata | 2026-11-09 | OK | nessuna attribuzione errata nel testo |
| Data di pubblicazione delle pagine "Economia per tutti" | pagine Banca d'Italia | primaria ufficiale | non indicata | 2026-11-09 | non verificabile | Nessuna data presente; l'articolo non ne cita una |

## Esiti
- Nessuna affermazione "corretto" (da correggere): tutti i valori nel testo coincidono con le fonti.
- Non verificabile: solo la data di pubblicazione delle pagine Banca d'Italia (il testo non la usa).
- Da ripetere: dopo il 17 novembre 2026 controllare il definitivo ISTAT di ottobre; se i valori cambiano, aggiornare o togliere la sezione ISTAT.
- Limiti di questa verifica: impronta sha256 e esecuzione di calcoli.py non eseguibili qui (nessuna shell).
