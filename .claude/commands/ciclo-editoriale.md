---
description: Prende il prossimo argomento dal piano editoriale e fa lavorare tutta la squadra fino al riepilogo con semaforo da approvare
---
Prima usa sequential-thinking per decidere angolo e struttura.

Argomento: apri `piano-editoriale.md`, prendi il primo "libero" (il primo argomento con quello stato) e segnalo "in-corso". Se non c'è nessun "libero", fermati e dimmelo.

Slug: AAAA-MM-GG-argomento, con la data di oggi e l'argomento in minuscolo con trattini (es. 2026-11-17-pac-etf). È l'unica regola: tutti i file la seguono e a ogni agente passi il percorso ESATTO, mai un nome da inventare:
- `schede-fonti/<slug>.md` (scheda del ricercatore);
- `bozze/<slug>.md` (bozza);
- `riepiloghi/<slug>-verifica-1.md` e `riepiloghi/<slug>-verifica-2.md` (verifiche);
- `riepiloghi/<slug>-legale.md` (esito legale);
- `riepiloghi/<slug>-seo.md` (proposte SEO);
- `riepiloghi/<slug>-foto.md` (foto con link, licenza, autore);
- `riepiloghi/<slug>.md` (riepilogo finale, formato di `riepiloghi/TEMPLATE.md`).

Esegui in questo ordine, un passo alla volta:

1. `ricercatore-fonti`: prepara `schede-fonti/<slug>.md` usando solo le fonti di `fonti-ammesse.md`, con la sezione "Calcoli richiesti".
2. Script calcoli: esegui `python strumenti/calcoli.py` (interesse, pac, bollo) per ogni riga di "Calcoli richiesti" della scheda e tieni l'output come testo da passare al redattore.
3. `redattore`: scrive `bozze/<slug>.md` partendo solo dalla scheda e dai risultati dei calcoli, che incolli come testo nel suo compito, con `avvisi-standard.md` in chiusura. Il redattore non esegue script.
4. `verificatore-fonti` e `secondo-verificatore`: lanciali in parallelo, indipendenti, sulla stessa bozza invariata, senza passare al secondo alcun percorso di verifica. Scrivono `riepiloghi/<slug>-verifica-1.md` e `riepiloghi/<slug>-verifica-2.md`. Se manca uno dei due file: stop, semaforo rosso, nota breve.
5. `editor-seo`: rende il testo umano e ottimizzato e scrive `riepiloghi/<slug>-seo.md`. Non cambia cifre, aliquote, norme, date: se servono, le segnala.
6. Script controlli sulla bozza FINALE: `python strumenti/controlli.py --link bozze/<slug>.md` e `sha256sum bozze/<slug>.md`. Tieni output e impronta sha256 come testo. Un controllo che fallisce è un errore da correggere.
7. `revisore-legale`: controlla la bozza finale (avvisi, affiliazione, privacy, IA); nel compito gli passi l'impronta sha256 della bozza finale. Scrive `riepiloghi/<slug>-legale.md` (OK / avvisi mancanti / da correggere). Non cambia cifre, aliquote, norme, date.
8. `ricercatore-immagini`: propone le foto e scrive `riepiloghi/<slug>-foto.md` con link, licenza e autore. Per ora la foto la inserisce Matteo in wp-admin: nessuno strumento carica immagini.
9. `controllore-rischio`: legge bozza finale, le due verifiche, `riepiloghi/<slug>-legale.md`, `riepiloghi/<slug>-foto.md`, `riepiloghi/<slug>-seo.md` e applica `semaforo.md`; scrive `riepiloghi/<slug>.md`. Nel compito incolla come testo l'output di controlli.py e di calcoli.py riferiti alla bozza finale e passa sia l'impronta del passo 6 sia quella ricalcolata ora con `sha256sum bozze/<slug>.md` (se sono diverse, o diverse da quella del passo 7, rosso). Deve confrontare ogni cifra, norma e data della bozza finale con le tabelle di verifica-1 e verifica-2: un valore non presente nelle tabelle (o non verificabile) è rosso.
10. Riepilogo: mostrami il contenuto di `riepiloghi/<slug>.md` in breve (titolo, semaforo, frasi da leggere, foto) e chiedimi "sì pubblica [giorno] 7:00 / no". Se il semaforo è Rosso, usa la variante Rosso del template: solo nota breve, senza "sì pubblica".
11. Commit e `git push` su main di `schede-fonti/`, `bozze/`, `riepiloghi/`, `registro-articoli.md`, `piano-editoriale.md` ed `errori-ricorrenti.md`, anche per il Rosso, con messaggio "ciclo editoriale <slug>". Aggiungi al commit anche `piano-editoriale.md` ed `errori-ricorrenti.md`. Mai committare credenziali o password.

Correzioni: se i passi 4, 6, 7 (esito legale negativo in `<slug>-legale.md`) o 9 trovano errori, rimanda la bozza al `redattore` e ripeti dal passo 4 (verifiche, SEO, controlli e legale vanno rifatti sulla bozza corretta). Al massimo due giri di correzione. Se dopo due giri restano problemi, il semaforo è rosso: non presentarmi una bozza da approvare, mandami una nota breve con il motivo.

Silenzio: se non rispondo, è come un no. Silenzio = nessuna pubblicazione. Con un no o il silenzio, rimetti l'argomento a "libero" in `piano-editoriale.md`. Con un Rosso l'argomento va in stato "bloccato", con il motivo breve nella riga del piano.

Dopo il sì di Matteo (mai automatico, mai prima del mio sì esplicito):
- con semaforo Rosso non esegui mai `salva` né `programma`, anche se rispondo sì: si rifà il ciclo;
- prima di `salva` ricalcola `sha256sum bozze/<slug>.md` e confrontalo con l'impronta approvata (quella del riepilogo); se è diversa, fermati e rifai il ciclo;
- se la bozza non è già su WordPress: `python strumenti/wp_bozza.py salva --titolo "<titolo>" --file bozze/<slug>.md --categoria N` e annota l'ID in `riepiloghi/<slug>.md` (riga "ID WordPress:");
- poi `python strumenti/wp_bozza.py programma --id N --data <data ISO Europe/Rome> --approvo`;
- poi aggiorna `registro-articoli.md` con la riga `slug | titolo | data pubblicazione | ultimo controllo fonti` (date in formato AAAA-MM-GG), segna l'argomento "usato" in `piano-editoriale.md`, e fai commit e push come al passo 11 (compresi `piano-editoriale.md` ed `errori-ricorrenti.md`).
Aggiorna `errori-ricorrenti.md` quando un errore corretto merita di essere ricordato.

NON pubblicare su WordPress senza il sì esplicito: nessuna pubblicazione automatica.
