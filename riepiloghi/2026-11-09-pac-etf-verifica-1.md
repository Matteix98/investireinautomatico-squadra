# Verifica 1 - 2026-11-09-pac-etf (rifatta dopo modifica righe 22, 69, 73)

Bozza: /home/claude/investireinautomatico-squadra/bozze/2026-11-09-pac-etf.md (non modificata)
Data consultazione: 2026-11-09
Impronta sha256 della bozza: 01ff87a6ea4eac84de97d7e08cfc95369b58b56c1f8b7d97688d00dd78a1a566 (fornita dall'orchestratore, NON calcolata dal verificatore).
controlli.py: [] (fornito dall'orchestratore). calcoli.py: pac 100 10 0.05 = 15436.32; pac 100 10 0 = 12000.0 (output forniti, non rieseguiti da me).

Fonte: https://economiapertutti.bancaditalia.it/notizie/pic-e-pac-parliamo-di-investimenti/ (bancaditalia.it, dominio ammesso; pubblicata il 12/09/2022). Scheda: schede-fonti/2026-11-09-pac-etf.md.
Limite: la pagina e' stata letta due volte tramite lo strumento di estrazione (riassunto automatico, non testo integrale); le frasi sotto sono quelle restituite e coincidono con la scheda. Prima della pubblicazione resta utile un controllo a occhio sulla pagina.

| Riga | Affermazione | Fonte | Tipo fonte | Data fonte | Consultazione | Esito | Valore trovato (frase della fonte) |
|---|---|---|---|---|---|---|---|
| 18 | Banca d'Italia descrive i piani di accumulo come investire un po' alla volta, con versamenti ripetuti, invece del capitale in un colpo solo; pagina "del 2022" | link sopra | primaria ufficiale | 12/09/2022 | 2026-11-09 | OK | "sono investimenti fatti 'a rate' anziche' versando un capitale in un'unica soluzione". "Versamenti ripetuti" e' implicito in "a rate". Data 12/09/2022 confermata. |
| 22 | Con il PAC ci si impegna a investire un po' alla volta, con versamenti a scadenze prefissate | link sopra | primaria ufficiale | 12/09/2022 | 2026-11-09 | OK | "Con il PAC ci si impegna, in altre parole, a fare un investimento diluito nel tempo a scadenze prefissate". "fin dall'inizio" e' stato tolto: rilievo precedente risolto. |
| 65 | Un PAC porta vantaggi ma ha anche costi, da valutare con attenzione | link sopra | primaria ufficiale | 12/09/2022 | 2026-11-09 | OK | "dove ci sono dei vantaggi ci sono pure dei costi, a cui bisogna sempre stare molto attenti". |
| 69 | Costi fissi non solo all'apertura e al disinvestimento: ce ne sono anche a ogni rata versata | link sopra | primaria ufficiale | 12/09/2022 | 2026-11-09 | OK | "comporta dei costi fissi non solo all'apertura e al momento del disinvestimento"; la pagina aggiunge i costi anche "al versamento delle rate" (esempio: 1 euro per ogni versamento). La parte sui costi a ogni rata ora e' coperta. "Non basta guardare un solo numero" e' commento del redattore, non della fonte. |
| 71 | A parita' di fondo, nel PAC le commissioni di ingresso potrebbero essere piu' alte che in un versamento unico | link sopra | primaria ufficiale | 12/09/2022 | 2026-11-09 | OK | Fonte: commissioni di ingresso del PAC "potrebbero essere piu' alte", a parita' di fondo, confronto PAC vs PIC (esempio 2% vs 1,5%, non riportato in bozza). Il condizionale della bozza e' coerente. |
| 73 | Se il PAC si chiude prima della scadenza, la somma investita e' inferiore a quella programmata e i costi iniziali pesano su quella cifra ridotta | link sopra | primaria ufficiale | 12/09/2022 | 2026-11-09 | OK | "i costi iniziali incideranno su un investimento piu' basso di quanto programmato" (caso di chiusura anticipata). La riformulazione ("si distribuiscono su quella cifra ridotta") e' una parafrasi fedele nel significato; la riga 75 e' coerente. |
| 85 | Rischio e rendimento attesi dipendono prima di tutto dagli strumenti scelti | link sopra | primaria ufficiale | 12/09/2022 | 2026-11-09 | OK | "i rischi e i rendimenti attesi dipendono in primo luogo dai rischi e rendimenti di tali strumenti". |
| 100 | Riepilogo punto 4 (costi fissi, commissioni di ingresso a parita' di fondo) | link sopra | primaria ufficiale | 12/09/2022 | 2026-11-09 | OK | Coerente con righe 69 e 71. |
| 49, 98 | 100 euro x 120 rate = 12000 euro | calcoli.py (output fornito) + aritmetica | altro (calcolo) | n/a | 2026-11-09 | OK | pac 100 10 0 = 12000.0 |
| 53, 99 | Valore finale con 5% annuo, tasso mensile composto equivalente, versamenti a fine mese = circa 15436,32 euro | calcoli.py (output fornito) | altro (calcolo) | n/a | 2026-11-09 | OK | pac 100 10 0.05 = 15436.32. Ricontrollo a mano: i = 1,05^(1/12)-1 = 0,0040741; 1,05^10 = 1,628895; FV = 100 x 0,628895 / i = circa 15436,3, coerente. |
| 36, 43, 45 | Il 5% e' un'ipotesi di calcolo dichiarata, non una previsione | n/a | n/a | n/a | 2026-11-09 | OK | Dichiarato come ipotesi nel testo; nessun dato da fonte attribuito. |
| 61 | Con rendimento zero il valore finale coincide con 12000 | calcoli.py (output fornito) | altro (calcolo) | n/a | 2026-11-09 | OK | 12000.0 |

## Rilievi
1. Nessuna riga da correggere: tutte le righe richieste (18, 22, 65, 69, 71, 73, 85) e i numeri risultano OK.
2. Il rilievo del giro precedente su riga 22 ("fin dall'inizio") e' risolto. Le righe 65 e 73, prima "non verificabili" perche' non riesaminate, ora sono verificate.
3. Nota minore (riga 69): l'ultima frase ("Per questo non basta guardare un solo numero") e' commento del redattore, non attribuibile a Banca d'Italia. Accettabile.
4. Righe 113-115 (avvisi): la scheda segnala che la pagina non descrive la perdita del capitale; l'avviso e' un'avvertenza del blog, non attribuita alla fonte.
5. La fonte e' del 2022: la bozza lo dichiara a riga 18.
6. Impronta sha256 non verificata da me.
