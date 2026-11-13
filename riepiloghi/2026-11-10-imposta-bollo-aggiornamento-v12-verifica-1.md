# Verifica 1 - bozza imposta di bollo v12

**Ricontrollo dell'11-11-2026 dopo integrazione della lettura diretta.** Riletta solo la parte finale di `riepiloghi/2026-11-11-bollo-v7-lettura-diretta.md` (sezioni "Berkshire Hathaway, lettera agli azionisti 2008" e "Date e titoli dei documenti"). Cambiata la riga 27 (citazione di Graham): da "non verificabile" a "verificata", solo lettura diretta. Aggiornate le note delle righe 8 e 22 (date dei documenti ora presenti come righe di intestazione). Le altre tre righe "non verificabile" (31, 36, 41) restano invariate: la lettura diretta non le chiude. Bozza invariata (stesso sha256 comunicato dal comando).

- Bozza: `bozze/2026-11-10-imposta-bollo-aggiornamento-v12.md`
- sha256 ricevuto dal comando: `91ee6ee7759af5eda53f969c9f8385b9e4d524152ee3a8f56ec7e9a4287712f1` (non ricalcolato: in questa sessione non ho una shell)
- Data di consultazione: 11 novembre 2026
- Letti: bozza, `fonti-ammesse.md`, `errori-ricorrenti.md`, `riepiloghi/2026-11-11-bollo-v7-lettura-diretta.md`. Nessun altro rapporto. Bozza non modificata.

## Cosa ho aperto io e cosa no

Aperte da me (WebFetch, lettura parziale: lo strumento restituisce un riassunto con citazioni brevi, non il PDF intero):

- G.U. n. 302 del 31-12-2025 (D.L. 200/2025): art. 4, comma 5, titolo e data del decreto. Letti i primi 100.000 caratteri su 657.445.
- G.U. n. 186 del 12-8-2025, S.O. n. 29/L (D.Lgs. 123/2025): intestazione e preambolo (caratteri 0-100.000); art. 205 testo originario e art. 168 (200.000-300.000); Allegato 3, tariffa parte I, art. 9, commi 3 e 4 (300.000-400.000). Non letti i caratteri 100.000-200.000 e 400.000-406.294.
- G.U. n. 181 del 6-8-2026, S.O. n. 28/L (D.Lgs. 141/2026): intestazione e lettera eee). Letti solo i primi 100.000 caratteri su 2.219.977.

Non aperte da me:

- agenziaentrate.gov.it: Circolare 48/E, Risoluzione 84/E, Circolare 15/E, Risposta 376/2019, Risposta 181/2024, Circolare cripto-attività 27-10-2023 (client_error).
- dt.mef.gov.it (client_error).
- G.U. n. 49 del 28-2-2026, testo coordinato (la richiesta di accesso richiedeva un'approvazione che non è stata mostrata).
- berkshirehathaway.com, lettera 2008 (stesso motivo). Dopo l'integrazione, la lettura diretta riporta la frase e la data della lettera; lì è indicato che la pagina è stata aperta con lo strumento di lettura web della sessione principale, senza file scaricato e quindi senza sha256.
- Normattiva: testo vigente dell'art. 13 della Tariffa (DPR 642/1972) e consolidato del D.Lgs. 123/2025 non letti.

Legenda colonna "come": **A** = aperta da me; **LD** = solo confronto con la lettura diretta; **T** = solo titolo/URL da ricerca su dominio ammesso; **calc** = ricalcolo a mano.

## Tabella

| # | Riga bozza | Dato | Fonte | Tipo fonte | Esito | Come | Valore trovato / nota |
|---|---|---|---|---|---|---|---|
| 1 | 25, 45, 132 | Aliquota 2 per mille (0,2%) annuo dal 2014 | Risposta 376/2019; Risoluzione 84/E; G.U. S.O. 29/L All. 3 art. 9 c. 4 | primaria ufficiale | verificata | LD (AdE) + A (G.U.) | "2 per mille a decorrere dal 2014" |
| 2 | 45 | 1 per mille nel 2012, 1,5 per mille nel 2013 | Circolare 48/E; G.U. S.O. 29/L All. 3 art. 9 c. 4 | primaria ufficiale | verificata | LD + A | La frase "Lo indica la Risposta n. 376" segue anche questi due valori, che negli estratti della Risposta 376 non compaiono: vengono da Circ. 48/E e G.U. Attribuzione imprecisa, dato giusto |
| 3 | 45, 65 | Base: valore di mercato o, in mancanza, valore nominale o di rimborso | Risposta 376/2019; G.U. S.O. 29/L All. 3 art. 9 c. 4 | primaria ufficiale | verificata | LD + A | "complessivo valore di mercato ... in mancanza ... valore nominale o di rimborso" |
| 4 | 35 | Art. 13, comma 2-ter, Tariffa parte I allegata al DPR 26-10-1972 n. 642; comunicazioni periodiche alla clientela relative a prodotti finanziari | Risposta 376/2019 | primaria ufficiale | verificata | LD | Testo vigente su Normattiva non letto |
| 5 | 37, 124 | Circ. 48/E: esempi valori mobiliari, quote di OICR, derivati; rinvio all'art. 1 del TUF | Circolare 48/E | primaria ufficiale | verificata | LD | "A titolo esemplificativo ... valori mobiliari, quote di organismi di investimento collettivo del risparmio, strumenti finanziari derivati" |
| 6 | 39 | Cripto-attività: bollo 2 per mille annuo sulle comunicazioni periodiche | Risposta 181/2024; Circolare 27-10-2023; G.U. S.O. 29/L All. 3 art. 9 c. 4 | primaria ufficiale | verificata | LD + A | Confermato anche nel comma 4 del testo G.U. |
| 7 | 39 | Dal 1-1-2023, senza intermediario che applichi il bollo: imposta sul valore delle cripto-attività; esempi chiavi USB, PC, smartphone, intermediari non residenti; modalità e termini delle imposte sui redditi | Risposta 181/2024; G.U. S.O. 29/L art. 168 | primaria ufficiale | verificata | LD + A (art. 168: "a decorrere dal 2023, in luogo dell'imposta di bollo") | "a decorrere dal 1° gennaio 2023, in assenza di un intermediario che applichi l'imposta di bollo" |
| 8 | 39, 153 | Circolare AdE cripto-attività "del 27 ottobre 2023" | Circolare 27-10-2023 | primaria ufficiale | verificata | LD | Dopo l'integrazione: riga di intestazione del PDF "Roma, 27 ottobre 2023" |
| 9 | 47, 120 (modifica 1) | Circ. 48/E indicava misura minima annua di 34,20 € | Circolare 48/E | primaria ufficiale | verificata | LD | "L'imposta è dovuta nella misura minima annua di euro 34,20 e, limitatamente al 2012, nella misura massima annua di euro 1.200": il "limitatamente al 2012" riguarda il massimo, quindi la nuova formulazione senza "solo per il 2012" è corretta |
| 10 | 47, 120 (modifica 1) | Ris. 84/E riporta il minimo di 34,20 € per l'anno 2013 | Risoluzione 84/E | primaria ufficiale | verificata | LD | "Per l'anno 2013 ... nella misura minima di euro 34,20" |
| 11 | 47, 120 (modifica 1) | Ris. 84/E: dal 2014 aliquota 2 per mille e misura massima per i non persone fisiche, nessuna misura minima riportata | Risoluzione 84/E | primaria ufficiale | verificata | LD | "A decorrere dall'anno 2014, se il cliente è soggetto diverso da persona fisica ... misura massima di euro 14.000". La formulazione descrive fedelmente il passaggio |
| 12 | 47, 120, 136 | "Non c'è un importo minimo dal 2014" (titolo del punto, FAQ, sintesi) | Risoluzione 84/E; G.U. S.O. 29/L All. 3 art. 9 nota | primaria ufficiale | verificata | LD + A | È una deduzione (minimo previsto solo per 2012 e 2013), non una frase letterale. Coerente con la nota del testo G.U. letta da me. Testo vigente Normattiva non letto |
| 13 | 47, 120 | 34,20 € per estratti c/c e libretti delle persone fisiche (comma 2-bis) | Risoluzione 84/E; MEF Dip. Tesoro; G.U. S.O. 29/L All. 3 art. 9 c. 3 | primaria ufficiale | verificata | LD + A (importo presente nel c. 3; l'abbinamento lettera a/importo non era leggibile nella mia apertura, lo è nella LD) | "pari ad euro 34,20, se l'intestatario del rapporto è persona fisica" |
| 14 | 47, 148, 152 | Nessuna imposta se giacenza media complessiva non supera 5.000 € (persone fisiche) | Circolare 48/E par. 1.3; MEF Dip. Tesoro; G.U. S.O. 29/L All. 3 art. 9 c. 3 | primaria ufficiale | verificata | LD + A | "complessivamente non superiore a euro 5.000" |
| 15 | 49, 136, 149 | Tetto 14.000 € dal 2014 per soggetti diversi dalle persone fisiche | Risoluzione 84/E; G.U. S.O. 29/L | primaria ufficiale | verificata | LD + A | "misura massima di euro 14.000". "Per il risparmiatore privato non indica alcun massimo" è deduzione coerente |
| 16 | 51, 78 | Imposta rapportata al periodo rendicontato / ai giorni; anno civile; DM 24-5-2012 | Circolare 48/E (art. 3 DM 24-5-2012) | primaria ufficiale | verificata | LD | "Il periodo di riferimento ... è l'anno civile"; "rapportata ai giorni del periodo rendicontato" |
| 17 | 53, 61 | Senza rendiconto: 31 dicembre o chiusura del rapporto | Circolare 48/E | primaria ufficiale | verificata | LD | "al 31 dicembre di ciascun anno e, comunque, al termine del rapporto" |
| 18 | 57 | Esenzioni: fondi pensione, fondi sanitari; comunicazioni a soggetti diversi dai propri clienti | Circolare 48/E | primaria ufficiale | verificata | LD | Entrambi i passaggi presenti con contesto |
| 19 | 61, 128 (modifica 2) | L'imposta si applica ai rapporti tra ente gestore e propria clientela | Risoluzione 84/E | primaria ufficiale | verificata | LD | "si applica nel caso di rapporti intrattenuti tra un ente gestore e la propria clientela" |
| 20 | 61, 128, 150 (modifica 2) | Definizione di ente gestore (DM 24-5-2012, art. 1) riportata dalla Circ. 15/E | Circolare 15/E | primaria ufficiale | verificata | LD | "il soggetto che a qualsiasi titolo esercita sul territorio della Repubblica l'attività bancaria, finanziaria o assicurativa rispettivamente secondo le disposizioni del ..." La bozza taglia la definizione prima di "rispettivamente secondo le disposizioni" (TUB ecc.): non è errata, è abbreviata. "Per ente gestore si intende" è aderente |
| 21 | 150 | Circolare 15/E del 10 maggio 2013 | Circolare 15/E | primaria ufficiale | verificata | LD | "Roma, 10 maggio 2013" |
| 22 | 148, 149, 151 | Estremi: Circ. 48/E 21-12-2012; Ris. 84/E 16-9-2014; Risposta 376/2019 | AdE | primaria ufficiale | verificata | LD | Dopo l'integrazione: righe di intestazione "Roma, 21 dicembre 2012" (48/E) e "Roma, 16 settembre 2014" (84/E). Per la Risposta 376 l'anno resta solo da intestazione LD e nome del file |
| 23 | 67-72 | Tabella: 10, 40, 100, 200 € | calcolo | - | verificata | calc | 0,2% di 5.000, 20.000, 50.000, 100.000 |
| 24 | 82 | 24.000 € versati | calcolo | - | verificata | calc | 200 x 120 |
| 25 | 86 | Senza bollo 30.872,63 € | calcolo | - | verificata | calc | tasso mensile 0,0040741; fattore 154,3632; 30.872,6 |
| 26 | 87, 88, 138 | Con bollo 30.510,56 €; differenza circa 362 € | calcolo | - | verificata | calc | A mano ottengo circa 30.510,6 (precisione ±0,1 €): "circa 362" regge, i centesimi non li ho potuti riprodurre senza strumento di calcolo |
| 27 | 74-76, 157 | Citazione "Il prezzo è ciò che paghi; il valore è ciò che ricevi", Buffett dice di averla imparata da Graham, lettera sull'esercizio 2008 | berkshirehathaway.com | fonte primaria autore | verificata | LD (solo lettura diretta; fonte non aperta da me; estratto senza sha256) | "Long ago, Ben Graham taught me that "Price is what you pay; value is what you get."" e "February 27, 2009". Traduzione fedele; attribuzione ("Buffett dice di aver imparato da Graham") aderente; lettera sull'esercizio 2008, datata 27-2-2009. Ricontrollo dell'11-11-2026: esito precedente "non verificabile" |
| 28 | 106, 154 (modifica 3) | Testo unico applicabile dal 1-1-2027; data iniziale 1-1-2026 spostata dall'art. 4 c. 5 D.L. 200/2025, G.U. n. 302 del 31-12-2025 | G.U. n. 302; G.U. S.O. 29/L art. 205 | primaria ufficiale | verificata | A | "le parole: «1° gennaio 2026» sono sostituite dalle seguenti: «1° gennaio 2027»"; art. 205 originario: "dal 1° gennaio 2026". D.L. 31-12-2025 n. 200, "Disposizioni urgenti in materia di termini normativi" |
| 29 | 106, 154 | Testo coordinato G.U. n. 49 del 28-2-2026 riporta la stessa modifica | G.U. n. 49 | primaria ufficiale | verificata | LD | Comma identico nell'estratto LD; PDF non aperto da me |
| 30 | 106, 154 | Legge di conversione n. 26/2026 | Normattiva (titolo) | primaria ufficiale | verificata | T + intestazione LD | Titolo del risultato Normattiva: "LEGGE 27 febbraio 2026, n. 26", pubblicazione 28-2-2026. Solo titolo, testo non aperto |
| 31 | 106 (modifica 3) | Avvertenza: norme successive a febbraio 2026 sulla data non verificate | - | - | non verificabile | ricerca su domini ammessi senza esito utile | L'avvertenza è corretta e va mantenuta: non ho trovato né escluso ulteriori rinvii. Normattiva (art. 205 vigente) non letto. Nel D.Lgs. 141/2026 ho letto solo i primi 100.000 caratteri: lì l'art. 205 non è toccato |
| 32 | 106, 156 | D.Lgs. 123/2025 = testo unico imposta di registro e altri tributi indiretti | G.U. S.O. 29/L | primaria ufficiale | verificata | A | D.Lgs. 1° agosto 2025, n. 123 |
| 33 | 108 | Preambolo: «riordinare in un unico corpus normativo le disposizioni legislative vigenti» | G.U. S.O. 29/L | primaria ufficiale | verificata | A + LD | Citazione esatta nella LD; inizio confermato nella mia apertura |
| 34 | 108, 156 | Bollo = Allegato 3; S.O. n. 29/L del 12-8-2025; comunicazioni prodotti finanziari = art. 9 c. 4 parte I; estratti conto = art. 9 c. 3 | G.U. S.O. 29/L | primaria ufficiale | verificata | A | Commi 3 e 4 letti |
| 35 | 108 | Corrispondenza art. 13 c. 2-ter/2-bis -> art. 9 All. 3 | lettura propria della bozza | - | verificata (come lettura dichiarata) | A | I contenuti coincidono; la bozza la presenta come lettura propria |
| 36 | 108 | "Non esiste, che noi sappiamo, una tabella ufficiale di corrispondenza" | - | - | non verificabile | - | Affermazione negativa, non dimostrabile; in bozza è già attenuata con "che noi sappiamo" |
| 37 | 110 | Testo G.U. agosto 2025: 2 per mille (cripto comprese), 34,20 € estratti conto, nessuna imposta fino a 5.000 € di giacenza media | G.U. S.O. 29/L All. 3 art. 9 c. 3-4 | primaria ufficiale | verificata | A | Tutti e quattro i valori presenti |
| 38 | 110, 155 (modifiche 3 e 4) | D.Lgs. 5 agosto 2026, n. 141, G.U. n. 181 del 6-8-2026, S.O. n. 28/L | G.U. n. 181 S.O. 28/L | primaria ufficiale | verificata | A | Intestazione confermata |
| 39 | 110, 155 (modifica 3) | Modifica riferita ad "art. 9, comma 3 (nota 2) e comma 4" dell'Allegato 3: rinvio al vecchio TUIR sostituito con rinvio al D.Lgs. 117/2026 | G.U. n. 181 S.O. 28/L, lettera eee) | primaria ufficiale | verificata | A + LD | "all'articolo 9, comma 3, nota 2, e comma 4 della tariffa, parte I, allegato 3"; nuovo rinvio: art. 76 c. 1 lett. i), D.Lgs. 19-6-2026 n. 117 |
| 40 | 110 | Importi e aliquota non cambiati dal D.Lgs. 141/2026 "nelle parti che abbiamo letto" | G.U. n. 181 S.O. 28/L | primaria ufficiale | verificata (nei limiti dichiarati) | A parziale + LD | Nei primi 100.000 caratteri nessun'altra modifica all'art. 9 dell'All. 3. Il resto del decreto (oltre 2 milioni di caratteri) non l'ho letto |
| 41 | 23, 146 | "Norme e prassi ricontrollate l'11 novembre 2026 sui documenti ufficiali elencati" | - | - | non verificabile da me per AdE, MEF, G.U. n. 49, Berkshire | - | In questa verifica quei documenti non si sono aperti: l'affermazione poggia sulla lettura diretta (file scaricati con sha256; per Berkshire pagina aperta dalla sessione principale, senza sha256). L'integrazione non cambia l'esito: non posso confermare io il ricontrollo |
| 42 | 144-157 | Sezione "Fonti" nel corpo, con tutti i 12 link del front matter (errori-ricorrenti.md) | bozza | - | verificata | lettura bozza | 12 su 12; tutti i domini sono in fonti-ammesse.md (dt.mef.gov.it è sottodominio di mef.gov.it) |

## Osservazioni (non bloccanti)

- Riga 45: "Lo indica la Risposta n. 376" segue una frase che contiene anche 1 per mille (2012) e 1,5 per mille (2013), valori che vengono da Circolare 48/E e dal testo in G.U. Sarebbe più preciso riferire alla Risposta 376 solo la base di calcolo e il 2 per mille.
- Righe 47 e 120, "oggi": le fonti di prassi sono del 2012-2019 (cripto: 2023-2024). L'attualità al 2026 poggia sul testo unico pubblicato ad agosto 2025, che riporta gli stessi valori; il testo vigente dell'art. 13 su Normattiva non è stato letto.
- Aggiornamento delle fonti: nessuna fonte ammessa aperta contraddice i valori della bozza.

## Fonti consultate l'11-11-2026

- https://www.gazzettaufficiale.it/eli/gu/2025/12/31/302/sg/pdf (aperta, parziale)
- https://www.gazzettaufficiale.it/eli/gu/2025/08/12/186/so/29/sg/pdf (aperta, parziale)
- https://www.gazzettaufficiale.it/eli/gu/2026/08/06/181/so/28/sg/pdf (aperta, parziale)
- Normattiva, scheda "LEGGE 27 febbraio 2026, n. 26" (solo titolo da ricerca)
- `riepiloghi/2026-11-11-bollo-v7-lettura-diretta.md` per tutto il resto (compresa, dopo l'integrazione, la frase della lettera Berkshire 2008)
