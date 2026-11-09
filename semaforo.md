# Semaforo di pubblicazione

Lo assegna `controllore-rischio` applicando queste regole alla lettera. Il giudizio parte dal Rosso e sale solo se ogni condizione è dimostrata dai file letti. Nel dubbio vince il colore più prudente.

## Rosso (non pubblicabile)

Basta una di queste cose:
- manca `riepiloghi/slug-verifica-1.md` o `riepiloghi/slug-verifica-2.md`;
- manca `riepiloghi/slug-legale.md`, oppure dice "avvisi mancanti" o "da correggere";
- ogni cifra, norma e data della bozza finale va confrontata con le tabelle delle due verifiche: un valore non presente nelle tabelle, o presente come "non verificabile", è Rosso;
- resta un dato senza fonte;
- i verificatori non concordano su una norma, un'aliquota, una scadenza o una cifra di calcolo;
- un calcolo di `strumenti/calcoli.py` non torna o `strumenti/controlli.py` segnala problemi;
- manca un avviso obbligatorio (elenco sotto);
- "non verificabile" o [DA VERIFICARE] residuo su un dato fiscale.

Gli agenti provano a correggere per due giri. Se non ci riescono, Matteo riceve una nota breve, non una bozza da approvare.

## Giallo

Tutto è verificato, ma con un punto debole:
- un dato con una sola fonte non primaria;
- fonte vecchia di oltre 12 mesi;
- disaccordo tra i verificatori su un dato che non è norma, aliquota, scadenza o cifra di calcolo (non c'è un terzo verificatore: il disaccordo non si "risolve", si segnala);
- "non verificabile" o [DA VERIFICARE] residuo su un dato non fiscale;
- articolo senza dati verificabili: Giallo con la nota "nessun dato verificato".

Il riepilogo indica le 2-3 frasi da leggere con attenzione.

## Verde

Solo se, insieme: ogni dato ha almeno una fonte primaria ufficiale verificata da ENTRAMBI i verificatori, ogni valore della bozza compare nelle tabelle, i calcoli tornano, i controlli passano, `riepiloghi/slug-legale.md` dice OK e nessun punto di Giallo si applica. Arriva il riepilogo e basta un sì.

## Avvisi obbligatori

- non è consulenza finanziaria (solo scopo informativo);
- rischio di perdita del capitale e rendimenti passati non garanti del futuro;
- disclosure di affiliazione vicino ai link, se ci sono link di affiliazione.

## Regole sui dati

- Un dato "non verificabile" non conta mai come verificato.
- Revisore legale ed editor SEO non cambiano cifre, aliquote, norme, date, nomi di prodotti o emittenti: se servono, lo segnalano. Ogni modifica a quei valori dopo le verifiche porta a Rosso.

Un Verde non vuol dire sicuro al 100%: resta la rilettura mensile.
