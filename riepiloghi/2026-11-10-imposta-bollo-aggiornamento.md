# Riepilogo: Imposta di bollo sul conto titoli: quanto costa davvero (aggiornamento del post 1623)

Slug: 2026-11-10-imposta-bollo-aggiornamento
Bozza: bozze/2026-11-10-imposta-bollo-aggiornamento.md
Impronta sha256 della bozza: 17206ecef5dd99d092801e597045f2a8bf6b209d296bfebc33962d5bf04a83e3
ID WordPress: 1623 (post già pubblicato, da aggiornare solo dopo il sì di Matteo; ora non applicabile)
Data proposta (Europe/Rome): nessuna (semaforo Rosso)

## Titolo
- Titolo SEO: Imposta di bollo sul conto titoli: quanto costa davvero (da `2026-11-10-imposta-bollo-aggiornamento-seo.md`)
- Slug di WordPress: imposta-di-bollo-conto-titoli (invariato, post 1623)

## Semaforo
ROSSO (non pubblicabile) - la bozza è cambiata dopo gli esiti di legale e verifiche, e restano dati fiscali "non verificabili" nelle tabelle (semaforo.md, sezione Rosso).

## Motivi del Rosso (e cosa correggere)

1. **Impronta diversa dal legale.** `-legale.md` riporta l'impronta b60d084bb9202c4b2bcd87d4db4f4778762a7184034a0249b667fe0eb8e4bf82 e il revisore dichiara di non aver potuto calcolarla. L'impronta attuale è 17206ecef5dd...83e3. Le due non coincidono: la bozza è cambiata dopo la revisione legale. Inoltre `-legale.md` dice ancora "DA CORREGGERE" (avviso "Non è consulenza finanziaria"). La correzione è stata applicata, ma nessun esito OK la copre. Da fare: nuova revisione legale sulla bozza con impronta 17206ece....
2. **Esito di `controlli.py --link` senza impronta.** Mi è stato comunicato l'esito `[]` ma non l'impronta del file controllato. Non posso dimostrare che si riferisca alla bozza finale. Da fare: rieseguire i controlli sul file finale e riportarne l'impronta.
3. **Righe "non verificabili" nelle tabelle, riformulate ma mai riverificate.** V1 riga 17 (BTP/titoli di Stato nel bullet "Mettilo nei conti"), V1 righe 19 e 27 / V2 riga 14 (definizione di ente gestore, "fisso nel tempo"). La bozza ora le attenua, ma i giri massimi (2) sono finiti e nessun verificatore ha controllato il testo nuovo. Per semaforo.md un valore che nelle tabelle è "non verificabile" è Rosso, e le modifiche dopo le verifiche sono Rosso.
4. **Dato fiscale su fonte letta solo in parte.** La nota 3-ter è stata letta troncata dopo "buoni postali fruttiferi". La bozza afferma, in più punti (sezione Aliquota, bullet "Mettilo nei conti", FAQ BTP), che nel testo letto non risulta alcuna esenzione per i titoli di Stato. Non è dimostrabile senza la nota intera. Da fare: Matteo legge per intero la nota 3-ter su Normattiva e la trascrive nel file di lettura diretta, poi un giro di verifica.
5. **Verifiche non indipendenti dalle fonti.** I verificatori non hanno aperto Normattiva, la Circolare 48/E e la Risposta 496: hanno usato i brani letti da Matteo nel Chrome. Solo la lettera Buffett è stata aperta direttamente. I calcoli non sono stati rieseguiti da loro ma controllati a mano.

## Dati verificati
Confronto con V1 (30 righe) e V2 (27 righe). Cifre e norme della bozza che trovano riscontro OK in entrambe: art. 13 testo vigente 23-5/31-12-2026; aliquota 2 per mille dal 2014 (1 per mille nel 2012, 1,5 nel 2013); minimo 34,20 € solo 2012-2013; 34,20 € per conto corrente e libretti (comma 2-bis); soglia 5.000 € (nota 3-bis); tetto 14.000 € solo per non persone fisiche; proporzione ai giorni; 31 dicembre o chiusura; esenzioni del comma 2-ter (fondi pensione, PEPP, fondi sanitari); cripto-attività (art. 67 c.1 lett. c-sexies TUIR); Circolare 48/E del 21-12-2012; DM 24 maggio 2012; Risposta 496/2019; tabella 10/40/100/200 €; PAC 24.000 € versati, 30.872,63 €, 30.510,56 €, differenza circa 362 €; citazione Graham/Buffett 2008. Quasi tutte con fonte primaria ufficiale, ma le primarie sono state lette da Matteo e non dai verificatori. Eccezioni: calcoli (tipo "calcolo") e citazione Buffett (tipo "altro", ammessa solo per citazioni).
Non verificabili o non riverificati dopo la modifica: elenco ai punti 3 e 4. Non verificabili e fuori dalle fonti ammesse: link interni, post 1623, frase "letto e verificato da me" (solo Matteo può confermarla).
Fonti con più di 12 mesi: Circolare 48/E (2012) e Risposta 496 (2019), documenti normativi di riferimento. Date esatte della Risposta 496: nei brani c'è solo l'anno.
Disaccordi tra V1 e V2: nessuno sulle cifre. V1 ha trattato come "non verificabile" l'affermazione sui BTP nel bullet, V2 come "corretto (da precisare)": differenza di giudizio, da segnalare.

## Frasi da leggere
1. Sezione Aliquota e FAQ BTP: "Nel testo letto non risulta alcuna esenzione per i titoli di Stato..." perché la nota 3-ter è stata letta troncata.
2. Bullet "Mettilo nei conti": "per i titoli di Stato non risulta un'esenzione nell'art. 13": ripete la stessa affermazione, senza il "testo letto".
3. Sezione "Quando e come viene pagata" e FAQ "Chi applica il bollo?": ente gestore e DM 24 maggio 2012, attenuati dopo il giro 2 e non riveduti.
4. Frase "Il bollo... si ripete ogni anno" (dopo la tabella PAC) e la base di calcolo attribuita alla Risposta 496: modificate dopo il giro 2.
5. Per Matteo: il paragrafo personale è stato rimosso per tua decisione; il paragrafo sulle cripto-attività è presente su tua richiesta (lo conferma il testo vigente, V1 riga 3 e V2 riga 3, ma non è approfondito).

## Calcoli e controlli
- `strumenti/calcoli.py`: `pac 200 10 0.05` = 30.872,63 (torna con la bozza); `pacbollo 200 10 0.05 0.002` = 30.510,56 (torna); differenza 362,07, in bozza "circa 362 €" (torna).
- `strumenti/controlli.py --link`: esito `[]`, nessun problema segnalato, ma impronta del file controllato non comunicata (punto 2).
- Revisore legale (`-legale.md`): DA CORREGGERE, riferito all'impronta b60d084b... (diversa dall'attuale). Unico rilievo, l'avviso standard "Non è consulenza finanziaria:", ora corretto in bozza (riga 139 con la frase standard), ma senza nuovo esito.

## Foto
`riepiloghi/2026-11-10-imposta-bollo-aggiornamento-foto.md` non esiste. Immagine invariata (già nel post 1623), nessuna foto nuova. Licenza e autore non documentati qui. Il legale segnala di non poter controllare licenza e crediti dell'immagine esistente. Da solo sarebbe Giallo.

## Richiesta
Variante Rosso: nessuna richiesta di "sì pubblica". Nota breve per Matteo: i 2 giri di correzione sono finiti e le ultime modifiche non sono state riviste. Serve una tua lettura completa della nota 3-ter, poi nuova revisione legale e nuovi controlli sul file con impronta 17206ece.... L'aggiornamento del post 1623 resta in sospeso e non parte senza il tuo sì. Il silenzio vale no.
