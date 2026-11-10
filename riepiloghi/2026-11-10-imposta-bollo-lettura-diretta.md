# Lettura diretta delle fonti ufficiali (imposta di bollo, conto titoli)

Letta il 2026-11-10 dal Chrome di Matteo, perché le pagine ufficiali non si aprono con gli strumenti automatici. Per i verificatori: questi sono i brani delle fonti ufficiali, con l'indicazione di dove stanno.

## A. Normattiva, DPR 642/1972, Allegato A, Tariffa parte I, art. 13 (testo vigente dal 23-5-2026 al 31-12-2026)
URL: https://www.normattiva.it/uri-res/N2Ls?urn:nir:presidente.repubblica:decreto:1972-10-26;642~allA!vig= (si apre l'atto; poi indice a sinistra: Allegato A > TARIFFA > art. 13)

- Comma 2-ter, oggetto: "Comunicazioni periodiche alla clientela relative a prodotti finanziari, anche non soggetti ad obbligo di deposito". Nel testo vigente compare anche "relative a cripto-attività di cui all'articolo 67, comma 1, lettera c-sexies)" del TUIR.
- Comma 2-ter, esenzione: "L'imposta non è dovuta per le comunicazioni ricevute ed emesse dai fondi pensione, dei prodotti pensionistici individuali paneuropei... e dai fondi sanitari."
- Comma 2-ter, base: "sul complessivo valore di mercato o, in mancanza, sul valore nominale o di rimborso."
- Comma 2-ter, aliquota: "1 per mille annuo per il 2012 1,5 per mille per l'anno 2013 e 2 per mille a decorrere dall'anno 2014."
- Comma 2-bis: estratti conto e rendiconti dei libretti, "per ogni esemplare con periodicità annuale": persona fisica euro 34,20; soggetto diverso da persona fisica euro 118,00.
- Nota 3-bis: "l'imposta non è dovuta quando il valore medio di giacenza risultante dagli estratti e dai libretti è complessivamente non superiore a euro 5.000" (se il cliente è persona fisica). Vale per i conti e i libretti. Dice anche che, se gli estratti sono inviati periodicamente, l'imposta è "rapportata al periodo rendicontato".
- Nota 3-ter: comunicazione sui prodotti finanziari "inviata almeno una volta nel corso dell'anno anche quando non sussiste un obbligo di invio"; "L'imposta è comunque dovuta una l'anno o alla chiusura del rapporto"; se periodiche, "rapportata al periodo rendicontato". Minimo/massimo: "Limitatamente all'anno 2012... minima di euro 34,20 e nella massima di euro 1.200"; "Per l'anno 2013... minima di euro 34,20 e... massima di euro 4.500" (non persone fisiche); "A decorrere dall'anno 2014, se il cliente è soggetto diverso da persona fisica... massima di euro 14.000".
- Nel testo dell'art. 13 non compare alcuna esenzione per i titoli di Stato, né per "previdenza obbligatoria" o "ONLUS" (ricerca della parola fatta sul testo letto).

## B. Circolare 48/E del 21 dicembre 2012 (Agenzia delle Entrate)
URL: https://www.agenziaentrate.gov.it/portale/documents/20143/299337/Circolare+48+imposta+bollo_cir48e+del+21+12+12.pdf/82024aae-3b12-b5e2-6800-9fc7a939dd8b?t=1360061709145

- Pag. 27: l'imposta si applica "sul valore di mercato dei prodotti finanziari o, in mancanza, sul valore nominale o di rimborso"; "In assenza di rendicontazioni, l'imposta deve essere applicata al 31 dicembre di ciascun anno e, comunque, al momento dell'estinzione del rapporto". Aliquote della circolare: 1 per mille (2012) e 1,5 per mille (dal 2013).
- Pag. 22-23: "sono, pertanto, assoggettate all'imposta di bollo in commento le comunicazioni relative a valori mobiliari, a quote di organismi di investimento collettivo del risparmio, a strumenti finanziari derivati".
- Pag. 12 e seguenti: "in caso di apertura o cessazione del rapporto in corso d'anno, l'imposta deve essere determinata in considerazione degli effettivi giorni rendicontati"; anno di riferimento: l'anno civile.
- Pag. 5: conti correnti e libretti di persone fisiche 34,20 euro annui; esenzione se giacenza media non superiore a 5.000 euro.

## C. Risposta a interpello n. 496 del 2019 (Agenzia delle Entrate)
URL: https://www.agenziaentrate.gov.it/portale/documents/20143/2138217/Risposta+n.+496+del+2019.pdf/223e2545-9a05-a609-d111-d375ee121a7e
Oggetto: applicazione dell'imposta di bollo alle comunicazioni per conti deposito di non residenti in Italia.

- Riporta che il comma 2-ter prevede il "2 per mille, a decorrere dall'anno 2014" (1,5 per mille per il 2013).
- Senza comunicazioni: "l'imposta deve essere applicata al 31 dicembre di ciascun anno e, comunque, al termine del rapporto".
- Cita il DM 24 maggio 2012 per chiarire chi è l'"ente gestore" che applica l'imposta.

## D. Calcoli (strumenti/calcoli.py, 2026-11-10)
bollo 0,2%: 5.000 -> 10; 20.000 -> 40; 50.000 -> 100; 100.000 -> 200.
PAC 200 euro x 10 anni, 5% annuo, versamenti a fine mese: 30.872,63 senza bollo; con bollo 0,2% sottratto a fine di ogni anno: 30.510,56; differenza 362,07 (script di simulazione eseguito in locale con la stessa convenzione).

## Cosa NON è stato verificato
- "Con rendiconto trimestrale l'imposta si divide in quattro rate": non trovato, tolto dalla bozza.
- Citazione di Buffett del 2008: da verificare sulla lettera agli azionisti (berkshirehathaway.com).

## Brano A2 - Normattiva, note 3-bis e 3-ter, testo COMPLETO e contiguo (incollato da Matteo, 10-11-2026, 12:43)
3-bis. L'estratto conto o il rendiconto si considerano in ogni caso inviati almeno una volta nel corso dell'anno anche quando non sussiste un obbligo di invio o di redazione. Se gli estratti conto sono inviati periodicamente nel corso dell'anno, l'imposta di bollo dovuta è rapportata al periodo rendicontato. Se il cliente è persona fisica, l'imposta non è dovuta quando il valore medio di giacenza risultante dagli estratti e dai libretti è complessivamente non superiore a euro 5.000.
3-ter. L'imposta è sostitutiva di quella dovuta per tutti gli atti e documenti formati o emessi ovvero ricevuti dalle banche nonché dagli uffici dell'Ente poste italiane, relativi a operazioni e rapporti regolati mediante conto corrente, ovvero relativi al deposito di titoli, indicati nell'articolo 2, nota 2-bis, e negli articoli 9, comma 1, lettera a), 13, commi 1 e 2, e 14. La comunicazione relativa ai prodotti finanziari, ivi compresi i buoni postali fruttiferi, anche non soggetti all'obbligo di deposito, nonché quella relativa alle cripto-attività di cui all'articolo 67, comma 1, lettera c-sexies), del testo unico delle imposte sui redditi, di cui al DPR 22 dicembre 1986, n. 917, si considera in ogni caso inviata almeno una volta nel corso dell'anno anche quando non sussiste un obbligo di invio o di redazione. L'imposta è comunque dovuta una l'anno o alla chiusura del rapporto. Se le comunicazioni sono inviate periodicamente nel corso dell'anno, l'imposta di bollo dovuta è rapportata al periodo rendicontato. Non sono soggetti all'imposta gli estratti dei conti correnti postali che presentino un saldo negativo per tre mesi consecutivi a seguito dell'applicazione della predetta imposta e che siano chiusi d'ufficio. Limitatamente all'anno 2012, l'imposta è dovuta nella misura minima di euro 34,20 e nella massima si euro 1.200. Per l'anno 2013, l'imposta è dovuta nella misura minima di euro 34,20 e, se il cliente è soggetto diverso da persona fisica, nella misura massima di di euro 4.500. A decorrere dall'anno 2014, se il cliente è soggetto diverso da persona fisica, l'imposta è dovuta nella misura massima di euro 14.000. Sono comunque esenti i buoni postali fruttiferi di valore di rimborso complessivamente non superiore a euro 5.000. Per i buoni postali fruttiferi emessi in forma cartacea prima del 1 gennaio 2009, l'imposta è calcolata sul valore nominale del singolo titolo ed è dovuta nella misura minima di euro 1,81, con esclusione della previsione di esenzione di cui al precedente periodo. L'imposta gravante sui buoni postali fruttiferi si rende comunque dovuta al momento del rimborso.
(Fine della nota 3-ter: non ci sono altre esenzioni oltre ai buoni postali fruttiferi fino a 5.000 € e ai conti correnti postali negativi chiusi d'ufficio.)

## Brano E - Consob sugli ETF
Non usato: il testo non è nei file e l'URL completo non è disponibile. La bozza non afferma che gli ETF siano OICR: riporta solo il contenuto della Circolare 48/E (valori mobiliari, quote di OICR, derivati).

## Ipotesi della simulazione PAC (brano D, precisazione)
Rata 200 EUR/mese, 10 anni, rendimento annuo effettivo 5% convertito in tasso mensile (1+r)^(1/12)-1, versamenti a fine mese, bollo 0,2% sottratto a fine di ogni anno compreso il decimo.
Comandi: `python strumenti/calcoli.py pac 200 10 0.05` -> 30872.63; `python strumenti/calcoli.py pacbollo 200 10 0.05 0.002` -> 30510.56.
