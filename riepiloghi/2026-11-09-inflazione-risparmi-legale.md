# Esito controllo legale: 2026-11-09-inflazione-risparmi

- Bozza esaminata: bozze/2026-11-09-inflazione-risparmi.md
- sha256 ricevuto nel compito (non ricalcolato da me, vedi nota): 287e97f5de704f4747c71883e0465db6bca77bf34c3ae30c3bf1139cbac8950c
- Nota: in questa sessione non avevo strumenti per eseguire sha256sum. Il comando che mi ha passato la bozza deve confermare che l'impronta coincide con il file letto.
- Tipo di controllo: ripetizione dopo l'aggiunta della copertina. Il testo è dichiarato identico alla versione già verificata e non l'ho confrontato riga per riga con quella.

## Esito: OK

Nessuna correzione obbligatoria. Il file non contiene altre modifiche oltre alla copertina.

## Avvisi obbligatori (da avvisi-standard.md)

| Avviso | Richiesto | Presente |
|---|---|---|
| Non è consulenza finanziaria, solo scopo informativo | sì | SÌ (riga 110, identico) |
| Rischio di perdita del capitale e rendimenti passati | sì | SÌ (riga 111, identico) |
| Disclosure di affiliazione e dicitura Amazon Associates | solo se ci sono link affiliati | NON RICHIESTA: nessun link affiliato nella bozza |
| Testi scritti con l'aiuto dell'IA e controllati dall'autore | sì | SÌ (riga 112, identico) |

Il link a pexels.com (riga 21 e front matter) è un credito fotografico, non un link di affiliazione.

## Controllo immagine

- Fonte e licenza: foto Pexels, autore Zeynep M., Pexels License (uso gratuito, anche commerciale). Verificato a mano dal chiamante: pagina esistente, Free, autore confermato, nessuna etichetta IA. Io non ho riaperto la pagina.
- Credito: presente sotto il titolo (riga 21), con link alla pagina Pexels. Pexels non lo impone, ma resta una buona pratica.
- Alt text (riga 20 e front matter): in italiano e descrittivo. Descrive solo il banco di mercato con mele, patate, arance, fragole e funghi nei cesti di legno. Non cita persone né marchi.
- Persone e marchi: la descrizione non indica persone né marchi. Non ho visionato io il file immagine, quindi questo punto si basa sul controllo del chiamante e sull'alt text.
- Coerenza: un banco di frutta e verdura è un soggetto ragionevole per rincari e spesa.
- Foto reale e non generata con IA: confermato dal chiamante (nessuna etichetta IA su Pexels), in linea con CLAUDE.md.

## Altri punti della checklist

- Raccomandazioni: nessun "compra/vendi" né consiglio personalizzato. Le righe 49, 97 e 104 dichiarano anzi di non dare consigli.
- Promesse di rendimento: nessuna. Il 2% e il 1218,99 euro sono presentati come ipotesi didattica, non previsione (righe 53-59).
- Dati personali: nessuno. Il "io" è solo narrativo (riga 25).
- Citazioni: brevi, virgolettate e attribuite (Banca d'Italia, BCE). Le parafrasi sono dichiarate come tali (righe 29, 35, 65, 71). Non ho cercato frasi copiate da altri siti.
- Cifre e norme (ISTAT ottobre 2026, BCE 30 giugno 2025): non modificate e non riverificate qui. Spettano al verificatore-fonti.

## Problemi

Nessuno. Il file di controlli.py segnala LINK_ROTTO sui link pexels.com solo perché Pexels risponde 403 agli script. Il chiamante ha verificato a mano e la segnalazione è un falso positivo.

Suggerimenti facoltativi, non bloccanti:
- Riga 111: l'avviso sul rischio d'investimento è fisso e un po' fuori tema in un articolo che non tratta strumenti d'investimento. Va tenuto così, perché è la frase standard.
- Prima della pubblicazione serve comunque l'approvazione di Matteo.
