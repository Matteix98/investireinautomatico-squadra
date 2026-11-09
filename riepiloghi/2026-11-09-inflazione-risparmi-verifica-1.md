# Verifica 1: 2026-11-09-inflazione-risparmi

Bozza: bozze/2026-11-09-inflazione-risparmi.md (riga 26 ora: "Quella che segue è una spiegazione da principiante, in parole mie, non una citazione.")
Data consultazione: 2026-11-09
Fonti ammesse lette: fonti-ammesse.md. errori-ricorrenti.md: vuoto.
Impronta sha256 della bozza finale, FORNITA DALL'UTENTE (non calcolata da me): a1b6ffa7f15daed83adf84863391f5117a4499530ffa25575e75ae9b90e16b11

| # | affermazione (riga) | fonte (link) | tipo fonte | data fonte | data consultazione | esito | valore trovato |
|---|---|---|---|---|---|---|---|
| 1 | Inflazione = "aumento generalizzato dei prezzi di beni e servizi" (r. 14, 20, 90; r. 20 la dichiara parafrasi) | https://economiapertutti.bancaditalia.it/notizie-e-rubriche/in-parole-semplici/inflazione/index.html | primaria ufficiale | non indicata nella pagina | 2026-11-09 | OK per "aumento generalizzato dei prezzi"; non verificabile per "e servizi" | La pagina dice: "L'inflazione è l'aumento generalizzato dei prezzi dei beni". "e servizi" non compare nella frase trovata. |
| 2 | "l'inflazione riduce il valore della moneta nel tempo" (r. 22) | stessa pagina | primaria ufficiale | non indicata | 2026-11-09 | OK | Frase identica. |
| 3 | "L'inflazione colpisce i risparmi accumulati nel tempo, ne riduce il valore, il potere di acquisto" (r. 34) | https://economiapertutti.bancaditalia.it/notizie-e-rubriche/in-parole-semplici/inflazione/gli-effetti-dell-inflazione/index.html | primaria ufficiale | non indicata | 2026-11-09 | OK | Frase identica. |
| 4 | "Anche i nostri redditi, se non crescono come l'inflazione, avranno un valore reale minore." (r. 54) | stessa pagina effetti | primaria ufficiale | non indicata | 2026-11-09 | OK | Frase identica. |
| 5 | Esempio: guadagni +5%, inflazione 9%, potere d'acquisto sceso di circa il 4% (r. 56, parafrasi dichiarata) | stessa pagina effetti | primaria ufficiale | non indicata | 2026-11-09 | OK | "crescono del 5 per cento"; "il mio potere di acquisto è diminuito del 4 per cento" (esempio 30.000 -> 31.500 euro, inflazione 9%). |
| 6 | Riga 26: spiegazione di "potere d'acquisto" dichiarata "in parole mie, non una citazione" (r. 26-30) | n/a | n/a | n/a | 2026-11-09 | OK (nessuna affermazione verificabile da controllare) | Il testo non attribuisce più alcuna definizione alla Banca d'Italia. Annotazione: la pagina BdI non definisce esplicitamente il termine, quindi non va mai attribuita una definizione formale. La riga precedentemente non verificabile è risolta. |
| 7 | BCE: riferimento "un'inflazione del due per cento a medio termine", documento datato 30 giugno 2025 (r. 62) | https://www.ecb.europa.eu/mopo/strategy/strategy-review/ecb.strategyreview202506_strategy_statement.it.html | primaria ufficiale | 2025-06-30 | 2026-11-09 | OK | Par. 5: "perseguire un'inflazione del due per cento a medio termine"; la bozza riporta solo il frammento e lo dichiara. |
| 8 | ISTAT 30 ottobre 2026, stima preliminare ottobre 2026 (r. 70) | https://www.istat.it/comunicato-stampa/prezzi-al-consumo-dati-provvisori-ottobre-2026/ | primaria ufficiale | 2026-10-30 | 2026-11-09 | OK | Pubblicato il 30/10/2026, "stime preliminari", "Dati provvisori". |
| 9 | NIC: +0,9% mensile, +5,4% annuo, da +4,2% del mese precedente (r. 74) | stessa pagina + PDF https://www.istat.it/wp-content/uploads/2026/10/CS_Prezzi-al-consumo_Prov_Ottobre2026.pdf | primaria ufficiale | 2026-10-30 | 2026-11-09 | OK | "+0,9% su base mensile e a +5,4% su base annua (da +4,2% del mese precedente)". Pagina e PDF coincidono. |
| 10 | IPCA: +1,2% mensile, +5,6% annuo, da +4,2% (r. 78) | stessa pagina + PDF | primaria ufficiale | 2026-10-30 | 2026-11-09 | OK | "+1,2% su base mensile e a +5,6% su base annua (da +4,2% del mese precedente)". |
| 11 | Il valore annuo (5,4% / 5,6%) è superiore al 2% (r. 82) | ISTAT + BCE (righe 7, 9, 10) | primaria ufficiale | vedi sopra | 2026-11-09 | OK | Confronto numerico corretto. |
| 12 | Il 2% è il riferimento ufficiale BCE (r. 66) | BCE (riga 7) | primaria ufficiale | 2025-06-30 | 2026-11-09 | OK | Coerente con il par. 5. |
| 13 | Calcolo: 1000 x 1,02^10 = 1218,99 (r. 46, 48, 93) | verifica aritmetica (non è un dato di fonte); scheda: schede-fonti/2026-11-09-inflazione-risparmi.md, comando "interesse 1000 10 0.02" | altro (calcolo) | n/a | 2026-11-09 | OK | 1,02^10 = 1,218994..., quindi 1218,99 arrotondato a 2 decimali. Il 2% è dichiarato ipotesi didattica (r. 44), non dato osservato. |

## Note
- Pagine Banca d'Italia: nessuna data di pubblicazione visibile, quindi la data di consultazione è l'unico riferimento temporale.
- Non è stato riletto nulla dalle altre verifiche, come richiesto.
- Righe senza dati verificabili (opinioni, riassunto, avvisi, r. 100-103): non controllate come dati.

## Cosa resta non verificabile
1. Solo la parte "e servizi" della definizione di inflazione (r. 14, 20, 90) non è confermata dalla frase della pagina Banca d'Italia ("dei beni"). Gli altri elementi sono OK. Al redattore: o si cita "prezzi dei beni", o si trova una fonte ammessa che dica "beni e servizi" (per esempio una pagina ISTAT o BCE sull'inflazione).
2. Data di pubblicazione delle pagine Banca d'Italia: non indicata (non incide sull'esito dei dati).

Nessun'altra affermazione risulta non verificabile. La riga 26 non è più un problema.

## Nota dell'orchestratore (dopo la verifica) - punto "e servizi"
La verifica 1 ha segnato non verificabile la parte "e servizi" della definizione di inflazione (righe 14, 20 e 90). La verifica 2, indipendente, l'ha trovata coerente con la fonte. Rilettura diretta della definizione sulla pagina Banca d'Italia (https://economiapertutti.bancaditalia.it/notizie-e-rubriche/in-parole-semplici/inflazione/index.html) il 2026-11-09: la definizione dice "l'aumento generalizzato dei prezzi dei beni (cibo, energia elettrica, carburanti, ecc.) e dei servizi", con esempi di servizi (taglio di capelli, biglietto del treno). Esito: "beni e servizi" è corretto, nessuna modifica al testo. Limite: la lettura è passata da WebFetch, che restituisce una sintesi, quindi vale la pena riaprire la pagina a vista.
