# Riepilogo: Cos'è l'inflazione e perché erode il potere d'acquisto dei risparmi

Slug: 2026-11-09-inflazione-risparmi
Bozza: bozze/2026-11-09-inflazione-risparmi.md
Impronta sha256 della bozza: 9385acca08a6a56ef7eec9b5a8cd3f76305f98ba0bcc25e16e2da961f1ac72d1 (calcolata da Matteo con sha256sum; identica a quella scritta in verifica-1, verifica-2 e legale. Io non l'ho ricalcolata)
ID WordPress: nessuno (la bozza non è ancora salvata su WordPress)
Data proposta (Europe/Rome): 2026-11-20 07:00

## Titolo
- Titolo WordPress: Cos'è l'inflazione e perché erode il potere d'acquisto dei risparmi
- Titolo SEO (da `riepiloghi/2026-11-09-inflazione-risparmi-seo.md`): Inflazione: cos'è e come riduce il potere d'acquisto
- Slug WordPress: inflazione-risparmi

## Semaforo
GIALLO. Nessuna condizione di Rosso dimostrata; restano punti deboli di Giallo di `semaforo.md`: un "non verificabile" su un dato non fiscale (riga 26) con disaccordo tra le due verifiche, una fonte con più di 12 mesi (BCE), fonti Banca d'Italia senza data, foto da controllare a vista.

Perché la riga 26 non è Rosso: il Rosso scatta per cifre, norme o date "non verificabile", o per un "non verificabile" su dato fiscale. La riga 26 è un'affermazione negativa del redattore ("le pagine consultate non danno una definizione formale"), non una cifra, norma o data, e non è fiscale. Rientra nel Giallo ("non verificabile" su dato non fiscale; disaccordo non su cifra/norma/scadenza). Non conta però come verificata.

## Dati verificati
- 15 dati verificati da Verifica 1 (16 righe, 1 non verificabile); 14 con fonte primaria ufficiale. Il 15° è il calcolo 1000 x 1,02^10 = 1218,99 (tipo fonte "altro"), confermato da `calcoli.py`.
- Verifica 2: 15 righe, tutte OK (la riga 26 con riserva "limitato alle due pagine"); 14 con fonte primaria ufficiale più il calcolo.
- Valori della bozza presenti in entrambe le tabelle e coincidenti con la fonte: 1000 euro, 2%, 10 anni, 1218,99; 5%, 9%, "circa il 4 per cento"; 30 giugno 2025; 30 ottobre 2026; NIC +0,9% / +5,4% / da +4,2%; IPCA +1,2% / +5,6% / da +4,2%; le quattro citazioni (righe 22, 34, 54, 62).
- Riga 56 (unica modifica): entrambe le verifiche OK. "Circa il 4 per cento" è coerente con la fonte ("diminuito del 4 per cento") e con il calcolo esatto (1,05/1,09-1 = -3,7%).
- Non verificabile: riga 26 (Verifica 1, riga 7 della tabella). Nessun [DA VERIFICARE] residuo. Nessun dato fiscale o norma nella bozza.
- Disaccordi tra le due verifiche: solo la riga 26 (V1 "non verificabile", V2 "OK limitato alle due pagine"). Nessun disaccordo su cifre.

## Frasi da leggere
1. Riga 26: "Le pagine della Banca d'Italia che ho consultato non danno una definizione formale di 'potere d'acquisto'. Lo usano, ma non lo definiscono con una frase tutta sua." È l'affermazione non verificabile: una lettura a estratti non può escludere una definizione altrove.
2. Righe 74-78 e 84: dati ISTAT provvisori di ottobre 2026 (NIC +5,4%, IPCA +5,6%, da +4,2%), con salto netto. Le verifiche concordano con il comunicato. La riga 84 dice già che sono provvisori; la V1 segnala che i definitivi escono il 17 novembre 2026, prima della data proposta del 20 novembre: conviene un ultimo controllo.
3. Riga 62: la BCE è del 30 giugno 2025, circa 16 mesi prima della consultazione, quindi oltre i 12 mesi di `semaforo.md`. Il testo la data correttamente; è un punto debole formale, non un errore.

## Correzione consigliata alla riga 26 (facoltativa, non eseguita)
Ammorbidire così (suggerimento della V1: "non ne ho trovata una"), lasciando il resto del paragrafo:

"Nelle due pagine della Banca d'Italia che ho letto non ho trovato una definizione formale di "potere d'acquisto". Lo usano, ma non lo definiscono con una frase tutta sua."

Se si corregge, la riga diventa una dichiarazione su ciò che ha trovato l'autore e non sul contenuto delle pagine. Attenzione: ogni modifica cambia l'impronta, quindi vanno rifatti controlli, verifiche e legale. Se preferisci non toccare nulla, la bozza resta Giallo con questa frase da leggere.

## Calcoli e controlli
- `strumenti/calcoli.py interesse 1000 10 0.02`: 1218.99, coincide con la bozza (1218,99, righe 46, 93) e con il ricalcolo di entrambi i verificatori.
- `strumenti/controlli.py --link`: [] (nessun problema). Nota: mi è stato passato solo l'esito di `--link`, non il JSON completo di `controlli.py FILE` (parole, immagine, frasi vietate). Il conteggio parole del SEO (oltre 1.000) è una stima a mano. Eseguire `controlli.py FILE` completo prima del sì.
- Impronta sha256: 9385acca...ac72d1, riportata uguale in verifica-1, verifica-2 e legale. Nessuno dei tre ha potuto ricalcolarla: l'uguaglianza con il file è garantita dal tuo `sha256sum`.
- Revisore legale (`riepiloghi/2026-11-09-inflazione-risparmi-legale.md`): OK sulla bozza finale. Avvisi presenti (non è consulenza, rischio di perdita, uso dell'IA); affiliazione non necessaria, nessun link affiliato. Nessuna correzione obbligatoria.

## Altri punti deboli (Giallo)
- Pagine Banca d'Italia (4 citazioni e l'esempio 5%/9%): "data fonte non riportata". Non si può escludere che siano vecchie di oltre 12 mesi.
- Le due verifiche descrivono in modo diverso i dettagli dell'esempio sulla pagina Banca d'Italia (V1: 31.500 euro che diventano 28.800; V2: 30.000 che diventano 31.500, esempio del pane). Non sono nella bozza e non toccano alcun esito, ma indicano che la pagina va riletta a vista da Matteo prima del sì, soprattutto per la riga 56.
- Verifica 2 non ha riaperto il PDF ISTAT (solo la pagina del comunicato); lo ha fatto la Verifica 1, con valori coerenti.
- La bozza non riporta la data di consultazione delle fonti (nota di forma della V2).
- Definizione di inflazione quasi ripetuta alle righe 14 e 20 (nota del legale, facoltativa).
- Link interni proposti dal SEO: da verificare, non si sa quali articoli esistano.

## Foto
Da `riepiloghi/2026-11-09-inflazione-risparmi-foto.md`. La foto la inserisce Matteo in wp-admin. La bozza non contiene immagini; `CLAUDE.md` ne chiede almeno una. Tutte e tre hanno autore e licenza. L'assenza di persone riconoscibili è dedotta dalle descrizioni e non vista: da guardare a occhio prima di caricare.
- Copertina: carrelli della spesa vuoti davanti a un supermercato - licenza: Pexels License (gratuita, uso commerciale ammesso, attribuzione non obbligatoria) - autore: David Brown (@ninobur) - https://www.pexels.com/photo/shopping-trolleys-by-the-supermarket-16989513/
- Nel testo, sotto "Un esempio con i numeri": carrello con confezioni in corsia vuota - licenza: Pexels License - autore: Wallace Chuck (@chuck) - https://www.pexels.com/photo/shopping-cart-filled-with-packages-in-empty-aisle-15491800/
- Alternativa: carrello in una corsia a Padova - licenza: Pexels License - autore: Christian Naccarato - https://www.pexels.com/photo/a-shopping-cart-in-a-grocery-store-4124939/
- Testo alternativo suggerito: "Carrello della spesa con alcuni prodotti, per rappresentare l'aumento dei prezzi e il minor potere d'acquisto"

## Richiesta
sì pubblica venerdì 2026-11-20 7:00 / no

Nulla è stato pubblicato né salvato su WordPress. Il silenzio vale no.
