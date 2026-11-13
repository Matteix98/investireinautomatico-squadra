# Verifica 1 - bozza v13 "Imposta di bollo sul conto titoli"

- Bozza: `bozze/2026-11-10-imposta-bollo-aggiornamento-v13.md`
- sha256 della bozza (ricevuto dal comando, non ricalcolato: non ho una shell): `73c2e3795a0f6ace21f9cbb78383f2202ea294532acc4082d3245898f82be86b`
- Data della verifica e di consultazione di tutte le fonti: 11-11-2026
- Bozza non modificata. Nessun altro rapporto di `riepiloghi/` letto, salvo `2026-11-11-bollo-v7-lettura-diretta.md`.

## Come ho verificato

- **Web**: nessuna fonte aperta da me sul web. Normattiva (art. 205) ha restituito una pagina di errore ("Errore nel caricamento delle informazioni"); dt.mef.gov.it e agenziaentrate.gov.it hanno dato client_error; gazzettaufficiale.it e berkshirehathaway.com non sono stati raggiunti perché lo strumento di lettura web ha esaurito il limite d'uso.
- **Testi integrali** in `fonti-scaricate/2026-11-11/` (sigla TI): letti da me alle righe indicate. Le impronte di `SHA256SUMS` non le ho ricalcolate.
- **Solo estratto della lettura diretta** (sigla LD): dove non ho trovato il passaggio nel testo integrale.
- Tipo fonte: PU = primaria ufficiale; ALTRO = fonte primaria d'autore (Berkshire, ammessa solo per la citazione).

Letture parziali dei testi integrali: `circ48.txt` righe 1-30, 150-259, 440-839, 840-969; `circ15.txt`, `ris84.txt`, `ris376.txt`, `ris181.txt`, `norm205art.txt` per intero; `cripto.txt` solo righe 1-20; `dl200.txt` righe 1-40 e 405-437; `gu49.txt` righe 1-125 e alcuni sondaggi; `gu123.txt` righe 1-100, 2690-2819, 5390-5601 e sondaggi; `dlgs141.txt` righe 20-69, 255-434, 690-1019 (art. 4 per intero); `brk2008.txt` righe 190-204; `mef.html` non letto.

## Tabella

| # | Dato (riga bozza) | Fonte (link) | Tipo | Data della fonte | Data consultazione | Esito | Come verificato / valore trovato |
|---|---|---|---|---|---|---|---|
| 1 | Bollo su comunicazioni periodiche relative a prodotti finanziari: art. 13, comma 2-ter, Tariffa parte I allegata al DPR 26-10-1972 n. 642 (r. 36) | [Risposta 376][r376] | PU | 2019 | 11-11-2026 | verificata | TI ris376.txt r. 13-15 e 140-149 |
| 2 | Circ. 48/E: esempi valori mobiliari, quote di OICR, derivati (r. 38, 125) | [Circ. 48/E][c48] | PU | 21-12-2012 | 11-11-2026 | verificata | TI circ48.txt r. 737-739 |
| 3 | Circ. 48/E rinvia alla definizione di prodotti finanziari dell'art. 1 TUF (r. 125) | [Circ. 48/E][c48] | PU | 21-12-2012 | 11-11-2026 | verificata | TI circ48.txt r. 728-736 |
| 4 | Cripto-attività: bollo 2 per mille annuo sulle comunicazioni periodiche (r. 40) | [Risposta 181][r181] | PU | 2024 | 11-11-2026 | verificata | TI ris181.txt r. 292-302 |
| 5 | Imposta sul valore delle cripto-attività se nessun intermediario residente applica il bollo (chiavi USB, computer, smartphone, intermediari non residenti); dal 1° gennaio 2023; modalità e termini delle imposte sui redditi (r. 40) | [Risposta 181][r181] | PU | 2024 | 11-11-2026 | verificata | TI ris181.txt r. 394-398, 400-422, 428-438 |
| 6 | Circolare cripto-attività del 27 ottobre 2023 (r. 40, 154) | [Circolare cripto][cri] | PU | 27-10-2023 | 11-11-2026 | verificata | TI cripto.txt r. 1-15 (Circolare n. 30/E, "Roma, 27 ottobre 2023"); richiamata anche in ris181.txt r. 148-150. Contenuto della circolare letto solo nelle citazioni della Risposta 181 |
| 7 | "Risposta n. 181 del 2024" (r. 40, 154) | [Risposta 181][r181] | PU | 2024 | 11-11-2026 | verificata | TI ris181.txt r. 9 ("Risposta n. 181/2024") |
| 8 | Aliquota 2 per mille (0,2%) a decorrere dal 2014 (r. 46, 133) | [Risposta 376][r376]; [Ris. 84/E][r84] | PU | 2019; 16-9-2014 | 11-11-2026 | verificata | TI ris376.txt r. 92-93; ris84.txt r. 110-112; gu123.txt r. 5576-5579 |
| 9 | 1 per mille nel 2012 e 1,5 per mille nel 2013, attribuiti alla Circ. 48/E (r. 46) | [Circ. 48/E][c48] | PU | 21-12-2012 | 11-11-2026 | verificata | TI circ48.txt r. 697-700 e 889-892 ("1 per mille annuo, nel 2012"; "1,5 per mille annuo, a decorrere dal 2013") |
| 10 | Base di calcolo: valore di mercato o, in mancanza, valore nominale o di rimborso, attribuita alla Risposta 376 (r. 46, 152) | [Risposta 376][r376] | PU | 2019 | 11-11-2026 | verificata | TI ris376.txt r. 92-95; stesso dato in circ48.txt r. 893-895 |
| 11 | "Risposta n. 376 del 2019": anno (r. 46, 152) | [Risposta 376][r376] | PU | 2019 | 11-11-2026 | verificata | Il testo (ris376.txt r. 8) riporta solo "Risposta n. 376"; l'anno 2019 risulta dal nome del file nell'URL ufficiale e da INDICE.md |
| 12 | Circ. 48/E indicava misura minima annua di 34,20 € (r. 48, 121) | [Circ. 48/E][c48] | PU | 21-12-2012 | 11-11-2026 | verificata | TI circ48.txt r. 703-704 |
| 13 | Ris. 84/E riporta il minimo di 34,20 € per l'anno 2013; dal 2014 riporta 2 per mille e, per i non persone fisiche, la misura massima, non una minima (r. 48, 121) | [Ris. 84/E][r84] | PU | 16-9-2014 | 11-11-2026 | verificata | TI ris84.txt r. 110-115 |
| 14 | "Per i prodotti finanziari non c'è un importo minimo dal 2014" (r. 48, 121, 137) | [Circ. 48/E][c48]; [G.U. S.O. 29/L][gu123] | PU | 21-12-2012; 12-8-2025 | 11-11-2026 | **errata** (formulazione troppo assoluta) | Confermato solo che la misura minima di 34,20 € vale per 2012 e 2013 e non dal 2014 (gu123.txt r. 5508-5529; ris84.txt r. 112-115). Ma la Circ. 48/E, par. 2.2 (circ48.txt r. 945-958) dice: se il tributo sulla singola rendicontazione è inferiore a 1 euro, l'imposta è comunque pari a 1 euro (art. 3, comma 3, DPR 642/1972: "In ogni caso l'imposta è dovuta nella misura minima di euro 1"). Valore trovato: non c'è più il minimo di 34,20 €; resta indicato un minimo generale di 1 €. La vigenza attuale dell'art. 3 DPR 642/1972 non è stata letta su Normattiva |
| 15 | 34,20 € annui per estratti conto e libretti delle persone fisiche, comma 2-bis (r. 48, 121, 150) | [Circ. 48/E][c48]; [Ris. 84/E][r84] | PU | 21-12-2012; 16-9-2014 | 11-11-2026 | verificata | TI circ48.txt r. 230-238; ris84.txt r. 105-109 |
| 16 | Nessuna imposta sui conti delle persone fisiche se la giacenza media complessiva non supera 5.000 € - Circ. 48/E (r. 48, 149) | [Circ. 48/E][c48] | PU | 21-12-2012 | 11-11-2026 | verificata | TI circ48.txt r. 530-546 |
| 17 | Stesso dato e titolo della pagina del Dipartimento del Tesoro (r. 48, 153) | [MEF-DT][mef] | PU | 2012 | 11-11-2026 | verificata | Solo estratto LD (passaggio su 5.000 €, 34,20 € e 100 €; titolo dal tag title). mef.html non letto da me; la sua impronta in SHA256SUMS coincide con quella riportata in LD |
| 18 | Tetto 14.000 € dal 2014 solo per soggetti diversi dalle persone fisiche (r. 50, 137, 150) | [Ris. 84/E][r84] | PU | 16-9-2014 | 11-11-2026 | verificata | TI ris84.txt r. 114-115; gu123.txt r. 5520-5529 |
| 19 | Imposta rapportata al periodo rendicontato; giorni effettivi se il rapporto si apre o chiude in corso d'anno; Circ. 48/E richiama il DM 24 maggio 2012; anno civile (r. 52, 62, 79) | [Circ. 48/E][c48] | PU | 21-12-2012 | 11-11-2026 | verificata | TI circ48.txt r. 925-937 |
| 20 | Senza rendiconto: 31 dicembre o chiusura del rapporto (r. 54, 62) | [Circ. 48/E][c48] | PU | 21-12-2012 | 11-11-2026 | verificata | TI circ48.txt r. 710-719 e 896-897 |
| 21 | Esenzioni: fondi pensione e fondi sanitari; comunicazioni a soggetti diversi dai propri clienti (r. 58) | [Circ. 48/E][c48] | PU | 21-12-2012 | 11-11-2026 | verificata | TI circ48.txt r. 720-722 e 150-152 |
| 22 | L'imposta si applica ai rapporti tra ente gestore e propria clientela - Ris. 84/E (r. 62, 129) | [Ris. 84/E][r84] | PU | 16-9-2014 | 11-11-2026 | verificata | TI ris84.txt r. 116-120 |
| 23 | Definizione di ente gestore del DM 24 maggio 2012 riportata dalla Circ. 15/E (r. 62, 129, 151) | [Circ. 15/E][c15] | PU | 10-5-2013 | 11-11-2026 | verificata | TI circ15.txt r. 156-169 (la bozza tronca la definizione dopo "assicurativa") |
| 24 | Esempi 0,2%: 5.000→10 €, 20.000→40 €, 50.000→100 €, 100.000→200 € (r. 26, 68-73, 121, 139) | calcolo | - | - | 11-11-2026 | verificata | Aritmetica ricalcolata |
| 25 | Citazione "Price is what you pay; value is what you get", che Buffett dice di aver imparato da Graham; lettera sull'esercizio 2008 (r. 75-77, 159) | [Berkshire 2008][brk] | ALTRO | lettera 2008 | 11-11-2026 | verificata | TI brk2008.txt r. 195-196 ("Long ago, Ben Graham taught me that..."). La data della lettera non l'ho letta nel file; "2008" dal nome del file ufficiale |
| 26 | PAC: 200 €/mese × 10 anni = 24.000 € versati (r. 83) | calcolo | - | - | 11-11-2026 | verificata | 200 × 120 = 24.000 |
| 27 | PAC senza bollo 30.872,63 €; con bollo 30.510,56 €; differenza circa 362 € (r. 87-89, 139) | calcolo | - | - | 11-11-2026 | verificata | Ricalcolo a mano: tasso mensile 0,00407412; senza bollo circa 30.872,6 €; con bollo circa 30.510,6 €; differenza circa 362 €. Precisione a mano ±0,1 €: i centesimi non riprodotti |
| 28 | D.Lgs. 1° agosto 2025, n. 123: testo unico dell'imposta di registro e di altri tributi indiretti (r. 107, 157, 158) | [G.U. S.O. 29/L][gu123] | PU | 12-8-2025 | 11-11-2026 | verificata | TI gu123.txt r. 30-33 e 58-64 |
| 29 | S.O. n. 29/L alla G.U. n. 186 del 12 agosto 2025 (r. 109, 158) | [G.U. S.O. 29/L][gu123] | PU | 12-8-2025 | 11-11-2026 | verificata | TI gu123.txt r. 1, 17, 25 |
| 30 | Art. 4, comma 5, D.L. 200/2025: nell'art. 205, comma 1, «1° gennaio 2026» sostituito da «1° gennaio 2027» (r. 107, 155) | [G.U. n. 302][gu302] | PU | 31-12-2025 | 11-11-2026 | verificata | TI dl200.txt r. 426-430 (colonna sinistra) |
| 31 | D.L. 31 dicembre 2025, n. 200; G.U. n. 302 del 31 dicembre 2025 (r. 107, 155) | [G.U. n. 302][gu302]; [G.U. n. 49][gu49] | PU | 31-12-2025 | 11-11-2026 | verificata | TI dl200.txt r. 5 e 17 (numero e data della G.U.); data e numero del decreto in gu49.txt r. 79-82 |
| 32 | Legge di conversione n. 26/2026 in G.U. n. 49 del 28 febbraio 2026 (r. 107, 155) | [G.U. n. 49][gu49] | PU | 28-2-2026 | 11-11-2026 | verificata | TI gu49.txt r. 14, 61, 79-82 ("LEGGE 27 febbraio 2026, n. 26. Conversione in legge, con modificazioni, del decreto-legge 31 dicembre 2025, n. 200") |
| 33 | "Il testo coordinato ... (G.U. n. 49) riporta la stessa modifica" (r. 107, 155) | [G.U. n. 49][gu49] | PU | 28-2-2026 | 11-11-2026 | verificata | Solo estratto LD. Nel testo integrale gu49.txt non ho trovato il passaggio: la riga 369 indicata in righe-chiave.txt è un altro comma (art. 1, comma 16-bis); nella parte di sommario letta la G.U. n. 49 elenca la legge n. 26, non ho visto la voce "testo coordinato" |
| 34 | Testo vigente dell'art. 205 su Normattiva, consultato l'11-11-2026: 1° gennaio 2027 (r. 107, 157) | [Normattiva art. 205][norm] | PU | testo in vigore dal 31-12-2025 | 11-11-2026 | verificata | TI norm205art.txt r. 1 ("Testo in vigore dal: 31-12-2025 ... Art. 205. Decorrenza 1. Le disposizioni del presente testo unico si applicano a decorrere dal ((1° gennaio 2027))", versione 2). Sul web la pagina ha dato errore: non aperta da me |
| 35 | Il D.Lgs. 141/2026 non tocca l'art. 205 del D.Lgs. 123/2025 (controllo richiesto) | [G.U. S.O. 28/L][gu181] | PU | 6-8-2026 | 11-11-2026 | verificata | TI dlgs141.txt r. 696-990: art. 4 letto per intero, lettere da a) a ggg); nessuna lettera modifica l'art. 205. Il resto del decreto (disposizioni finali) non letto |
| 36 | Preambolo: «riordinare in un unico corpus normativo le disposizioni legislative vigenti» (r. 109) | [G.U. S.O. 29/L][gu123] | PU | 12-8-2025 | 11-11-2026 | verificata | TI gu123.txt r. 84-86 |
| 37 | Tariffa del bollo = Allegato 3; comunicazioni periodiche sui prodotti finanziari = art. 9, comma 4, parte I; estratti conto e libretti = art. 9, comma 3 (r. 109, 158) | [G.U. S.O. 29/L][gu123] | PU | 12-8-2025 | 11-11-2026 | verificata | TI gu123.txt r. 5391, 5445-5456 (comma 3), 5548-5556 (comma 4); "tariffa, allegato 3, parte I, articolo 9, comma 3" in gu123.txt r. 6202-6203; dlgs141.txt r. 974 |
| 38 | Corrispondenza art. 13, commi 2-ter e 2-bis → art. 9 dell'Allegato 3 (r. 109) | [G.U. S.O. 29/L][gu123] | PU | 12-8-2025 | 11-11-2026 | verificata | Presentata come "nostra lettura"; i contenuti coincidono (righe 37, 39, 40). Nessuna tabella ufficiale letta |
| 39 | Testo G.U. agosto 2025: 2 per mille sul valore dei prodotti finanziari, cripto-attività comprese (r. 111) | [G.U. S.O. 29/L][gu123] | PU | 12-8-2025 | 11-11-2026 | verificata | TI gu123.txt r. 5548-5579 |
| 40 | Testo G.U. agosto 2025: 34,20 € per gli estratti conto (persona fisica) e nessuna imposta con giacenza media non superiore a 5.000 € (r. 111) | [G.U. S.O. 29/L][gu123] | PU | 12-8-2025 | 11-11-2026 | verificata | TI gu123.txt r. 5453-5457 |
| 41 | D.Lgs. 5 agosto 2026, n. 141, G.U. n. 181 del 6 agosto 2026, S.O. n. 28/L (r. 111, 156) | [G.U. S.O. 28/L][gu181] | PU | 6-8-2026 | 11-11-2026 | verificata | TI dlgs141.txt r. 21, 30-32, 41-43 |
| 42 | D.Lgs. 141/2026: nell'art. 9, comma 3 (nota 2) e comma 4, Allegato 3, il rinvio al vecchio TUIR è sostituito con il rinvio al D.Lgs. 117/2026; importi e aliquota non cambiano (r. 111, 156) | [G.U. S.O. 28/L][gu181] | PU | 6-8-2026 | 11-11-2026 | verificata | TI dlgs141.txt r. 974-987 (art. 4, comma 1, lettera eee): rinvio all'art. 76, comma 1, lettera i), del D.Lgs. 19 giugno 2026, n. 117). Nell'art. 4 nessun'altra lettera tocca l'art. 9 dell'Allegato 3 |
| 43 | Date dei documenti: Circ. 48/E 21 dicembre 2012; Ris. 84/E 16 settembre 2014; Circ. 15/E 10 maggio 2013 (r. 149-151) | [Circ. 48/E][c48]; [Ris. 84/E][r84]; [Circ. 15/E][c15] | PU | come indicate | 11-11-2026 | verificata | TI circ48.txt r. 6; ris84.txt r. 11; circ15.txt r. 6; confermate anche in ris376.txt r. 172-174 |
| 44 | "Scaricati dai siti ufficiali e riletti l'11 novembre 2026" / "Fonti consultate l'11 novembre 2026" (r. 24, 147) | INDICE.md, SHA256SUMS | - | 11-11-2026 | 11-11-2026 | verificata | INDICE.md elenca 13 file con URL ufficiali e data di scarico 11-11-2026; SHA256SUMS ha 13 impronte. Tutti i documenti dell'elenco "Fonti" hanno un file. Impronte non ricalcolate; l'operazione di scarico non l'ho osservata io |

## Controllo su errori-ricorrenti.md

- Sezione "Fonti" presente nel corpo con i link: sì (r. 145-159).

## Osservazioni fuori tabella (non esiti)

1. `righe-chiave.txt` ha tre righe che puntano a passaggi sbagliati: `dlgs141.txt | eee) | riga 395` è la lettera eee) dell'art. 2 (altro testo unico), quella giusta è alle righe 974-987; `gu123.txt | 5.000 | riga 2718` è l'art. 152 sulle fatture elettroniche, l'Allegato 3 art. 9 è alle righe 5445-5579; `gu49.txt | 1° gennaio 2027 | riga 369` è l'art. 1, comma 16-bis.
2. Riga 46 della bozza: l'attribuzione delle aliquote 2012-2013 alla Circ. 48/E e della base di calcolo alla Risposta 376 è ora corretta.
3. Riga 48: "per gli anni dal 2014 la stessa Risoluzione riporta ... la misura massima, e non una misura minima" è fedele al testo; il problema è solo la frase in grassetto che ne ricava "nessun importo minimo" (riga 14 della tabella).
4. Riga 62 e 129: la definizione di ente gestore è abbreviata rispetto all'originale, non alterata.
5. Quasi tutte le fonti hanno più di 12 mesi (2012-2024 e G.U. del 12-8-2025).

[c48]: https://www.agenziaentrate.gov.it/portale/documents/20143/299337/Circolare+48+imposta+bollo_cir48e+del+21+12+12.pdf/82024aae-3b12-b5e2-6800-9fc7a939dd8b
[r84]: https://www.agenziaentrate.gov.it/portale/documents/20143/303732/Risoluzione+84E+del+16+settembre+2014_RIS+84e+del+16+09+14.pdf/e2373152-d447-28cc-86e7-2a809e677fc7
[c15]: https://www.agenziaentrate.gov.it/portale/documents/20143/299195/Circolare+15+09052013_circolare+15e.pdf/3dd91180-d570-7ba5-90b6-1522b0a859a3
[r376]: https://www.agenziaentrate.gov.it/portale/documents/20143/1794787/Risposta+n.+376_2019.pdf/184dc52c-1b31-2db5-17f8-32c1da1a3cbb
[r181]: https://www.agenziaentrate.gov.it/portale/documents/20143/6390987/Risposta+n.+181_2024.pdf/78fd4f80-d1c1-3a2b-c7de-50b0f959e9ec
[cri]: https://www.agenziaentrate.gov.it/portale/documents/20143/5589638/Circolare+criptoattivita+del+27+ottobre+2023.pdf
[mef]: https://www.dt.mef.gov.it/it/news/2012/nuove_disposizioni_bollo_titoli.html
[gu302]: https://www.gazzettaufficiale.it/eli/gu/2025/12/31/302/sg/pdf
[gu49]: https://www.gazzettaufficiale.it/eli/gu/2026/02/28/49/sg/pdf
[gu123]: https://www.gazzettaufficiale.it/eli/gu/2025/08/12/186/so/29/sg/pdf
[gu181]: https://www.gazzettaufficiale.it/eli/gu/2026/08/06/181/so/28/sg/pdf
[norm]: https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:2025-08-01;123~art205
[brk]: https://www.berkshirehathaway.com/letters/2008ltr.pdf
