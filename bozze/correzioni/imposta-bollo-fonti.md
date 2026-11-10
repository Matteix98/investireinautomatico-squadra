# Verifica fonti: articolo "imposta di bollo conto titoli"

Articolo letto: https://investireinautomatico.it/imposta-di-bollo-conto-titoli/ (aperto il 2026-11-10)
Data di consultazione: 2026-11-10
Esito generale: NESSUN dato confermato. Tutte le pagine ufficiali tentate hanno restituito "client_error" e nulla è stato recuperato. Per le regole di `fonti-ammesse.md` una fonte non raggiungibile non conta: tutti i dati sono "non verificabile". Il blog stesso non è fonte ammessa.

## (1) Tabella

Colonna "URL aperto": "nessuno" = tentato ma non aperto.

| dato nell'articolo | fonte ufficiale cercata | frase esatta | URL aperto | esito |
|---|---|---|---|---|
| Aliquota 2 per mille annuo (0,2%) dal 2014 | DPR 642/1972, Tariffa art. 13 c. 2-ter (normattiva); Circolare 48/E 2012 | nessuna | nessuno (normattiva apre solo art. 1, vedi scheda del 2026-11-09) | non verificabile |
| Base di calcolo: valore di mercato | Circolare 48/E 2012; Tariffa art. 13 c. 2-ter | nessuna | nessuno | non verificabile |
| Art. 13 c. 2-ter Tariffa DPR 642/1972 riguarda prodotti finanziari | normattiva.it | nessuna | nessuno | non verificabile |
| Circolare 48/E del 2012 (21 dicembre 2012) | Agenzia delle Entrate | nessuna | nessuno (3 URL tentati, tutti client_error) | non verificabile |
| Proporzionalità ai giorni del periodo rendicontato | Circolare 48/E 2012 | nessuna | nessuno | non verificabile |
| 34,20 euro annui solo per conti correnti e libretti (c. 2-bis), non per il deposito titoli | Tariffa art. 13 c. 2-bis | nessuna | nessuno | non verificabile |
| Tetto 14.000 euro solo per clienti non persone fisiche (nota 3-ter) | Tariffa art. 13 c. 2-ter, nota 3-ter | nessuna | nessuno | non verificabile |
| Addebito al 31 dicembre o alla chiusura del rapporto (rif. "Risposta 496/2019") | Agenzia Entrate, risposta 496/2019 | nessuna | nessuno (non tentata, vedi nota) | non verificabile |
| Con rendiconto trimestrale, imposta divisa in quattro rate | Circolare 48/E 2012 / norma | nessuna | nessuno | non verificabile |
| Esenzioni: fondi pensione, fondi sanitari, previdenza obbligatoria, ONLUS; titoli di Stato non esentati | Tariffa, note; DM 24 maggio 2012 | nessuna | nessuno | non verificabile |
| DM 24 maggio 2012 | gazzettaufficiale.it / mef.gov.it | nessuna | nessuno | non verificabile |
| Esempi 5.000/20.000/50.000/100.000 euro -> 10/40/100/200 euro | calcolo, dipende dall'aliquota | n/a | n/a | non verificabile (aritmetica coerente con 0,2%, ma l'aliquota non è confermata) |
| Simulazione PAC 200 euro x 10 anni, 5%: 30.873 / 30.511 / 362 euro | `strumenti/calcoli.py` | n/a | n/a | non verificabile (dipende dall'aliquota; da rieseguire con `pac` e `bollo` dopo la verifica) |
| Incoerenza interna: intestazione "aggiornato il 21 ottobre 2026", testo "Ultimo aggiornamento: 6 ottobre 2026" | articolo | n/a | https://investireinautomatico.it/imposta-di-bollo-conto-titoli/ | confermato (difetto dell'articolo) |

URL ufficiali candidati per la Circolare 48/E (trovati dalla ricerca ma NON aperti: non citarli come fonte):
- https://www.agenziaentrate.gov.it/portale/documents/20143/299337/Circolare+48+imposta+bollo_cir48e+del+21+12+12.pdf/82024aae-3b12-b5e2-6800-9fc7a939dd8b
- https://www.agenziaentrate.gov.it/portale/documents/20143/299337/Circolare+48+imposta+bollo_cir48e+del+21+12+12.pdf

Tentativi del 2026-11-10 falliti con client_error: i due URL sopra, Risposta n. 75/2025, Risposta n. 20/2025. La risposta 496/2019 non è stata cercata né aperta.

## (2) Proposta di sezione "Fonti"

Da NON pubblicare finché i link non sono aperti e le frasi verificate. Nessun link ufficiale è stato aperto, quindi per ora la sezione non può essere scritta con link affidabili. Bozza da completare:

```
## Fonti
Consultate il 10 novembre 2026.
- Agenzia delle Entrate, Circolare n. 48/E del 21 dicembre 2012: [DA COMPLETARE dopo apertura del link ufficiale]
- DPR 642/1972, Allegato A, Tariffa, art. 13, commi 2-bis e 2-ter, testo vigente su Normattiva: [DA COMPLETARE]
```

## (3) Correzioni di testo proposte

Un dato non confermato non può restare come fatto. Finché non verificato:
1. Aliquota e base di calcolo: togliere il tono assertivo o sospendere la pagina; non scrivere "0,2% sul valore di mercato" senza fonte aperta.
2. Frasi sulla Circolare 48/E, nota 3-ter, Risposta 496/2019 e DM 24 maggio 2012: rimuovere i riferimenti finché non c'è la frase copiata dalla fonte.
3. Esenzioni (incluso "titoli di Stato non esentati"): rimuovere finché non verificate.
4. Esempi e simulazione PAC: etichettare come ipotetici; ricalcolare con `strumenti/calcoli.py` solo con aliquota verificata.
5. Uniformare la data di aggiornamento (21 ottobre vs 6 ottobre 2026) e aggiungere la data di consultazione.
6. "Normattiva, testo vigente consultato il 6 ottobre 2026": la scheda del 2026-11-09 mostra che Normattiva apre solo l'art. 1; non confermabile.

## Prossimo passo

Apertura manuale (browser) della Circolare 48/E e dell'Allegato A, art. 13 su normattiva.it; poi incollare qui le frasi.
