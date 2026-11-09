# Verifica 2 - pac-etf (bozza 2026-11-09-pac-etf.md)

Impronta sha256 bozza (fornita dall'orchestratore, non calcolata da me): 01ff87a6ea4eac84de97d7e08cfc95369b58b56c1f8b7d97688d00dd78a1a566
Data consultazione: 2026-11-09
Fonte: https://economiapertutti.bancaditalia.it/notizie/pic-e-pac-parliamo-di-investimenti/ (primaria ufficiale, bancaditalia.it, pubblicata 12/09/2022). Lettura tramite strumento di fetch che restituisce sintesi e citazioni brevi, non il testo integrale: le frasi tra virgolette sono quelle riportate dallo strumento.

| Riga | Affermazione | Fonte | Tipo | Data fonte | Consultazione | Esito | Valore trovato / frase della fonte |
|---|---|---|---|---|---|---|---|
| 18 | Banca d'Italia (Economia per tutti, pagina del 2022) descrive il PAC come investire un po' alla volta, con versamenti ripetuti, invece che tutto in una volta | link sopra | primaria ufficiale | 12/09/2022 | 2026-11-09 | corretto | "sono investimenti fatti "a rate" anziché versando un capitale in un'unica soluzione". Data 2022 confermata. |
| 22 | Con il PAC ci si impegna a investire con versamenti a "scadenze prefissate" | link sopra | primaria ufficiale | 12/09/2022 | 2026-11-09 | non verificabile (nel testo letterale) | Il concetto di versamenti periodici e a rate è confermato, ma l'espressione "scadenze prefissate" e la formula "ci si impegna" non compaiono nelle citazioni ottenute. La bozza le attribuisce alla fonte ("Sempre la stessa fonte aggiunge"). Da ricontrollare sul testo integrale o da riformulare senza attribuzione letterale. |
| 65 | La pagina dice che il PAC porta vantaggi ma ha anche costi da valutare con attenzione | link sopra | primaria ufficiale | 12/09/2022 | 2026-11-09 | corretto | La pagina elenca vantaggi (media dei prezzi, regolarità) e costi, e invita a "valutare con attenzione costi e strumenti". |
| 69 | Il PAC comporta costi fissi non solo all'apertura e al disinvestimento, ma anche a ogni rata | link sopra | primaria ufficiale | 12/09/2022 | 2026-11-09 | corretto | "comporta dei costi fissi non solo all'apertura e al momento del disinvestimento" (più ad ogni versamento). |
| 71 | A parità di fondo, nel PAC le commissioni di ingresso potrebbero essere più alte che nel versamento unico | link sopra | primaria ufficiale | 12/09/2022 | 2026-11-09 | corretto | Commissioni di ingresso "possono essere più alte nel PAC che nel PIC, a parità di fondo". Il condizionale della bozza è coerente. |
| 73 | Se il piano si chiude prima, la somma investita è inferiore a quella programmata e i costi iniziali pesano su quella cifra ridotta | link sopra | primaria ufficiale | 12/09/2022 | 2026-11-09 | corretto | "se avrai bisogno di chiudere il PAC prima della scadenza prevista, i costi iniziali incideranno" su un capitale investito più basso. |
| 85 | Per la Banca d'Italia rischio e rendimento attesi dipendono prima di tutto dagli strumenti scelti | link sopra | primaria ufficiale | 12/09/2022 | 2026-11-09 | impreciso (lieve) | La fonte dice che il profilo di rischio dipende dagli strumenti sottostanti, non dalla modalità di versamento ("Un PAC che prevede investimenti solo in azioni sarà più rischioso e avrà un rendimento atteso maggiore"). "Prima di tutto" e "lo dice chiaramente" sono enfasi del redattore, non della fonte. Il senso è corretto. |
| 49, 98 | Totale versato 100 x 120 = 12000 euro | calcoli.py (pac 100 10 0 = 12000.0); controllo aritmetico | altro (calcolo, non fonte) | n/a | 2026-11-09 | OK | 12000.0 |
| 53, 99 | Valore finale circa 15436,32 euro con 5% annuo, tasso mensile composto equivalente, versamenti a fine mese, 120 rate | calcoli.py (pac 100 10 0.05 = 15436.32); verifica mia a mano: i = 1,05^(1/12)-1 = 0,0040741; 100 x (1,05^10 - 1)/i = 100 x 0,62889/0,0040741 circa 15436 | altro (calcolo, non fonte) | n/a | 2026-11-09 | OK | 15436,32. Ipotesi dichiarate nella bozza e coerenti con il calcolo. Nessuna fonte esterna richiesta, la bozza lo dichiara. |
| 61 | Con rendimento zero il valore finale coincide con i 12000 versati | calcoli.py | altro | n/a | 2026-11-09 | OK | 12000.0 |

## Omissioni che possono cambiare il senso

1. Vantaggi del PAC omessi. La fonte dice che il PAC riduce il rischio di investire tutto nel momento sbagliato (media dei prezzi di acquisto), aiuta a non reagire d'impulso e a risparmiare con regolarità. La bozza (riga 28) dice "meglio non promettere vantaggi che non si possono dimostrare", ma questi vantaggi sono nella fonte ufficiale. La riga 65 li accenna in modo generico. Non è un errore, ma il quadro è sbilanciato sui costi.
2. Distribuzione lineare delle commissioni di ingresso. La fonte consiglia, per chi non è sicuro di versare fino alla fine, i PAC con commissioni distribuite proporzionalmente a ogni rata. Collegata alla riga 73, è l'indicazione pratica che la bozza non riporta. Inoltre la fonte dice che la commissione può essere chiesta quasi tutta in anticipo, con la prima rata: la bozza dice solo "costi pagati all'inizio".
3. Costi fissi "in genere contenuti ma pesano su versamenti piccoli". Con una rata da 100 euro (esempio della bozza) il dato è rilevante, e la bozza non lo menziona.
4. Commissioni di gestione presenti sia in PIC sia in PAC (a volte molto elevate) e commissioni di uscita meno diffuse, da verificare nel prospetto: non menzionate. La bozza dice "mantenerlo e chiuderlo" (riga 77), ma non cita la gestione in modo esplicito.
5. Titolo e meta description parlano di PAC con ETF (slug pac-etf), ma la fonte non parla di ETF e la bozza non ne tratta. Nessuna affermazione errata, solo disallineamento tra slug e contenuto.

## Altre note

- Il frontmatter cita solo la pagina Banca d'Italia: coerente con fonti-ammesse.md (bancaditalia.it ammesso).
- Il testo letterale integrale della pagina non è stato ottenuto: gli esiti "corretto" poggiano sulle citazioni brevi e sulla sintesi restituite dallo strumento. Per la riga 22 questo limite impedisce la conferma.
- errori-ricorrenti.md è vuoto: nessun errore ricorrente da controllare.
