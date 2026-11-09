# Verifica 2 (indipendente) - 2026-11-09-inflazione-risparmi

Nota di processo: il secondo verificatore non ha potuto scrivere questo file (strumenti di sola lettura/web). La tabella qui sotto è la sua, trascritta senza modifiche di merito dall'orchestratore. Il verificatore non ha letto verifica-1, né la scheda-fonti, né altro lavoro del redattore.

Bozza: bozze/2026-11-09-inflazione-risparmi.md
Impronta sha256 della bozza finale: a1b6ffa7f15daed83adf84863391f5117a4499530ffa25575e75ae9b90e16b11 (fornita dall'orchestratore con sha256sum; il verificatore non l'ha ricalcolata, non avendo strumenti per farlo)
Data consultazione: 2026-11-09

| Affermazione | Fonte | Tipo | Data fonte | Esito | Valore trovato |
|---|---|---|---|---|---|
| L'inflazione è l'aumento generalizzato dei prezzi di beni e servizi (riga 20, dichiarata parafrasi) | bancaditalia.it, "inflazione" (index) | primaria ufficiale | non riportata | OK | La pagina dice "aumento generalizzato dei prezzi dei beni" e prosegue con i servizi |
| Citazione "l'inflazione riduce il valore della moneta nel tempo" (riga 22) | stessa pagina | primaria ufficiale | non riportata | OK | "riduce il valore della moneta nel tempo" |
| Riga 26: "spiegazione da principiante, in parole mie, non una citazione" | stessa pagina | primaria ufficiale | non riportata | OK | La nuova riga è un'autodichiarazione e non attribuisce nulla alla Banca d'Italia. Le righe 28-30 non citano fonti |
| Citazione "L'inflazione colpisce i risparmi accumulati nel tempo, ne riduce il valore, il potere di acquisto" (riga 34) | bancaditalia.it, "gli effetti dell'inflazione" | primaria ufficiale | non riportata | OK | Testo identico |
| Citazione "Anche i nostri redditi, se non crescono come l'inflazione, avranno un valore reale minore." (riga 54) | stessa pagina | primaria ufficiale | non riportata | OK | Testo identico |
| Redditi +5%, inflazione 9%, potere d'acquisto sceso di circa il 4% (riga 56, parafrasi dichiarata) | stessa pagina | primaria ufficiale | non riportata | OK | La pagina conclude "diminuito del 4 per cento"; il calcolo preciso 1,05/1,09-1 dà circa -3,7%; la bozza scrive "circa" e non usa virgolette |
| La BCE indica "un'inflazione del due per cento a medio termine" (riga 62) | ecb.europa.eu, strategy statement | primaria ufficiale | 30/06/2025 | OK | Frammento al paragrafo 5; la data 30/06/2025 è nei metadati |
| ISTAT ha diffuso il 30 ottobre 2026 la stima preliminare dei prezzi al consumo di ottobre 2026, dati provvisori (riga 70) | istat.it, comunicato + PDF | primaria ufficiale | 30/10/2026 | OK | Entrambe le fonti riportano data di diffusione e dati provvisori |
| NIC ottobre 2026: +0,9% m/m, +5,4% a/a, da +4,2% del mese precedente (riga 74) | stesse fonti ISTAT | primaria ufficiale | 30/10/2026 | OK | Pagina e PDF concordano; settembre +4,2% a/a |
| IPCA ottobre 2026: +1,2% m/m, +5,6% a/a, da +4,2% (riga 78) | stesse fonti ISTAT | primaria ufficiale | 30/10/2026 | OK | Pagina e PDF concordano; settembre +4,2% a/a |
| NIC: indice per l'intera collettività, al lordo dei tabacchi (riga 74) | stessa pagina ISTAT | primaria ufficiale | 30/10/2026 | OK | La definizione coincide |
| Il valore annuo (+5,4% NIC, +5,6% IPCA) è superiore al 2% dell'obiettivo BCE (riga 82) | ISTAT e BCE | primaria ufficiale | 30/10/2026 e 30/06/2025 | OK | Confronto aritmeticamente corretto |
| Calcolo 1000 x 1,02^10 = 1218,99 (righe 46, 48, 93) | calcolo aritmetico | altro | n/d | OK | 1,02^10 = 1,218994..., quindi 1218,99; dichiarato ipotesi didattica |
| Il 2% dell'esempio coincide con il riferimento BCE ma è dichiarato valore didattico (righe 44 e 66) | BCE | primaria ufficiale | 30/06/2025 | OK | Non è una previsione e la bozza lo dice |

## Riepilogo
- Righe OK: 14 su 14. Corretto: 0. Non verificabile: 0.
- La nuova riga 26 è corretta.

## Osservazioni (non bloccanti)
1. Le due pagine Banca d'Italia non mostrano data di pubblicazione o aggiornamento; data di consultazione 2026-11-09.
2. Il dettaglio di settembre (+0,7% / +2,1% m/m) c'è solo nel PDF; la bozza non lo cita.
3. PDF e pagina web sono stati letti con un estrattore automatico: i numeri coincidono tra le due fonti, ma una rilettura umana dei valori ISTAT prima della pubblicazione è prudente.
