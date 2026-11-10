# Bozza correzioni prudenti: articolo "imposta di bollo conto titoli" (WP id 1623)

Stato: BOZZA, nulla è stato modificato sul sito. Serve il sì di Matteo.
Motivo: l'articolo online afferma dati fiscali che non risultano confermati da fonti ufficiali aperte (vedi imposta-bollo-circolare-48E-esito.md). Si tolgono o si attenuano finché non c'è il testo vigente della Tariffa art. 13 commi 2-bis e 2-ter.
Fonte ufficiale aperta e letta il 10 novembre 2026: Circolare 48/E del 21 dicembre 2012 (Agenzia delle Entrate).

## Cosa resta (confermato dalla 48/E)
- Il bollo si calcola sul valore di mercato dei prodotti finanziari risultante dalla comunicazione (in mancanza: valore nominale o di rimborso).
- Periodi inferiori all'anno: imposta rapportata ai giorni rendicontati.
- Senza rendiconti: applicazione al 31 dicembre e all'estinzione del rapporto (principio confermato).
- 34,20 euro annui e soglia 5.000 euro valgono per conti correnti e libretti di persone fisiche.

## Modifiche proposte (testo attuale -> testo nuovo)

1. Riga iniziale
   - Ora: "Ultimo aggiornamento: 6 ottobre 2026. Norme controllate sul testo vigente del DPR 642/1972 e sui documenti dell'Agenzia delle Entrate elencati in fondo all'articolo."
   - Nuovo: "Ultimo aggiornamento: 10 novembre 2026. Base di calcolo e criterio dei giorni sono verificati sulla Circolare 48/E del 2012 dell'Agenzia delle Entrate; aliquota attuale e importi minimi o massimi sono in corso di ricontrollo sul testo vigente della norma."
   - Anche l'intestazione "aggiornato il 21 ottobre 2026" va allineata a questa data.

2. Paragrafo "Aliquota e base di calcolo"
   - Togliere: "(testo vigente dell'art. 13, comma 2-ter; ribadita dalla Risposta n. 496 del 2019)", "Nessun importo minimo per i prodotti finanziari. I 34,20 euro annui riguardano gli estratti di conto corrente e i libretti di risparmio (comma 2-bis), non il deposito titoli.", "Il tetto di 14.000 euro vale solo per i clienti che non sono persone fisiche (nota 3-ter)...".
   - Nuovo: "La base di calcolo è il valore di mercato dei prodotti finanziari risultante dalla comunicazione dell'intermediario. L'aliquota che usiamo negli esempi è del 2 per mille annuo (0,2%); è un dato che stiamo ricontrollando sul testo vigente della norma, perché la Circolare 48/E del 2012 riporta aliquote diverse (1 e 1,5 per mille) riferite a quegli anni. Per eventuali importi minimi o massimi guarda il rendiconto della tua banca o del tuo broker."

3. Frase "Senza rendiconto l'imposta si applica comunque una volta l'anno, al 31 dicembre o alla chiusura del rapporto (nota 3-ter, Risposta 496/2019)"
   - Nuovo: "... (Circolare 48/E del 2012)". Togliere i riferimenti a nota 3-ter e Risposta 496/2019.

4. Frase sui titoli di Stato ("Titoli di Stato: tra le esenzioni indicate...")
   - Eliminare. Sostituire con: "Per eventuali esenzioni, controlla le condizioni del tuo intermediario e i documenti ufficiali."

5. Frase "con rendiconto trimestrale l'imposta annuale viene divisa in quattro rate"
   - Nuovo: "l'addebito segue la frequenza dei rendiconti del tuo intermediario".

6. Esempio numerico e simulazione PAC
   - Tenere i numeri, ma scrivere sopra: "Esempi ipotetici con aliquota 0,2%: l'aliquota è in corso di ricontrollo". I conti (10/40/100/200 euro e 362 euro) sono coerenti con lo 0,2%; da rieseguire con strumenti/calcoli.py solo se l'aliquota cambia.

7. FAQ "C'è un importo minimo per chi ha pochi soldi investiti?"
   - Nuovo: "Per i conti correnti e i libretti di persone fisiche la Circolare 48/E indica 34,20 euro annui (esenti se la giacenza media non supera 5.000 euro). Per i prodotti finanziari importi minimi e massimi sono in corso di verifica sul testo vigente: guarda il rendiconto del tuo intermediario."

8. FAQ "Il bollo si paga anche sui BTP?"
   - Nuovo: "Le esenzioni vanno verificate sul rendiconto del tuo intermediario e sui documenti ufficiali; qui non le diamo per certe."

9. Riepilogo finale ("In sintesi")
   - Togliere "Per le persone fisiche non c'è un minimo sui prodotti finanziari; il tetto di 14.000 euro riguarda solo chi non è persona fisica."
   - Tenere: "si calcola sul valore, non sui guadagni" e l'esempio come ipotetico.

10. Sezione "Fonti ufficiali"
   - Tenere solo: Agenzia delle Entrate, Circolare n. 48/E del 21 dicembre 2012 (link al PDF ufficiale), consultata il 10 novembre 2026.
   - Togliere: Normattiva "testo vigente consultato il 6 ottobre 2026" e Risposta a interpello 496/2019 (non aperte né verificate) e DM 24 maggio 2012 come fonte autonoma.
   - Link: https://www.agenziaentrate.gov.it/portale/documents/20143/299337/Circolare+48+imposta+bollo_cir48e+del+21+12+12.pdf/82024aae-3b12-b5e2-6800-9fc7a939dd8b?t=1360061709145

## Dopo l'approvazione
Applicare le modifiche via wp-admin con il Chrome di Matteo (post 1623), come per gli altri articoli, e registrare l'esito. Quando arriverà il testo vigente della Tariffa, rimettere aliquota, minimo, tetto ed esenzioni con la frase della fonte.
