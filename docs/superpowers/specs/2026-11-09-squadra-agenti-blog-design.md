# Squadra di agenti IA per investireinautomatico.it: progetto

Data: 2026-11-09
Stato: bozza da approvare

## 1. Obiettivo

Ottenere l'**approvazione di AdSense e i primi guadagni** dal blog investireinautomatico.it, facendo lavorare una squadra di agenti IA che prepara, controlla e programma gli articoli con il minimo lavoro per Matteo e con la minima probabilità di errori.

Criterio di successo a 2-3 mesi: il sito pubblica con regolarità, nessun dato fiscale o numerico sbagliato è andato online, AdSense è stato richiesto dopo 4-6 settimane di pubblicazione regolare e la risposta è positiva.

Limite onesto: l'approvazione la decide Google. La squadra può migliorare qualità e regolarità (le cause del rifiuto precedente, "contenuti di scarso valore"), non garantire l'esito.

## 2. Contesto

- Blog WordPress su Hostinger, categoria investimenti per principianti (ETF, PAC).
- Gestione via API REST con password applicazione.
- Il sito ha già: calcolatori, pagine legali (Privacy, Cookie, Disclaimer), dichiarazione sull'uso dell'IA e metodo editoriale, avviso sui link affiliati Amazon, sezioni Libreria, Come investo, Chi Sono.
- Calendario già concordato: 3 articoli a settimana (lunedì, mercoledì e venerdì, ore 7:00; decisione di Matteo del 2026-11-09), almeno 900 parole e 1 immagine, foto reali gratuite, nessuna immagine generata con IA.
- Esiste già una prima versione di sei agenti e due comandi nella cartella `geo-investireinautomatico` (`.claude/agents`, `.claude/commands`).

## 3. Decisioni prese

| Tema | Decisione |
|---|---|
| Risultato principale | AdSense approvato e primi guadagni |
| Tempo di Matteo | Pochissimo: solo riepilogo e sì o no |
| Modello di lavoro | Catena con semaforo di rischio (verde, giallo, rosso) |
| Priorità | Ridurre al minimo la probabilità di errori degli agenti |
| Dove gira | Archivio GitHub privato, con attività programmate nel cloud, anche a Mac spento |
| Pubblicazione | Mai senza il sì esplicito di Matteo; il silenzio vale come no |

## 4. Come si riducono gli errori

1. **Prima le fonti, poi il testo.** Un ricercatore raccoglie una scheda di fonti ufficiali (Agenzia delle Entrate, Normattiva, CONSOB, documenti degli ETF). Il redattore usa solo ciò che è nella scheda.
2. **Chi scrive non si controlla da solo.** Verificatori e controllore del rischio ricevono solo testo e fonti, non il ragionamento del redattore.
3. **Ogni dato ha una prova.** Per ogni numero, data, aliquota o norma: affermazione, link alla fonte, frase esatta. Senza fonte l'affermazione viene tolta.
4. **Doppia verifica indipendente** su tasse, norme e numeri. Se i due verificatori non concordano, l'articolo è almeno giallo.
5. **I calcoli li fa uno script**, mai l'IA a mente; il risultato viene inserito nel testo.
6. **Controlli automatici fissi** (script senza IA): almeno 900 parole, link funzionanti, disclaimer e dichiarazione affiliati presenti, nessun dato personale, nessuna frase che prometta rendimenti.
7. **Registro degli errori** (`errori-ricorrenti.md`): ogni correzione di Matteo viene letta da tutti gli agenti prima del pezzo successivo.
8. **Rilettura mensile** degli articoli già pubblicati, perché le norme cambiano.

## 5. Il semaforo

- **Verde**: tutti i dati con fonte primaria ufficiale, i due verificatori concordano, i calcoli tornano, i controlli automatici passano. Arriva il riepilogo e basta un sì.
- **Giallo**: tutto verificato ma con un punto debole (una sola fonte, fonte vecchia di oltre 12 mesi, disaccordo risolto al terzo controllo). Il riepilogo indica le 2-3 frasi da leggere.
- **Rosso**: resta un dato senza fonte, i verificatori non concordano su una norma o aliquota, un calcolo non torna o manca un avviso obbligatorio. Gli agenti provano a correggere per due giri; se non ci riescono Matteo riceve una nota breve, non una bozza da approvare.

Un verde non vuol dire sicuro al 100%: resta la rilettura mensile.

## 6. Agenti e flusso

Agenti: `ricercatore-fonti` (nuovo), `redattore`, `verificatore-fonti`, `secondo-verificatore` (nuovo), `revisore-legale`, `editor-seo`, `ricercatore-immagini`, `controllore-rischio` (nuovo), `guardiano-sito`. Strumenti senza IA: script di calcolo, script di controlli fissi.

Flusso di un articolo:

```
argomento -> ricercatore-fonti -> scheda-fonti
          -> redattore -> bozza
          -> verificatore + secondo-verificatore (separati)
          -> script calcoli + script controlli
          -> revisore-legale -> editor-seo -> immagini
          -> controllore-rischio -> verde / giallo / rosso
          -> riepilogo -> notifica a Matteo -> sì -> programmato su WordPress
```

File: `schede-fonti/`, `bozze/`, `riepiloghi/`, `errori-ricorrenti.md`, `registro-articoli.md` (articoli pubblicati con data dell'ultimo controllo delle fonti).

Formato del riepilogo: titolo, semaforo, dati verificati e quanti con fonte primaria, frasi da leggere, esito dei calcoli e dei controlli, foto con licenza e autore, richiesta "sì pubblica [giorno] 7:00 / no".

## 7. Esecuzione e sicurezza

- Archivio GitHub **privato** con agenti, comandi, schede, bozze, registri e script.
- Tre attività programmate nel cloud: preparazione della bozza (due volte a settimana), controllo settimanale del sito in sola lettura, rilettura mensile.
- La password applicazione di WordPress non va in archivio né in chat: la inserisce Matteo in un campo protetto, guidato passo passo.
- Gli agenti salvano su WordPress solo come **bozza**; la pubblicazione richiede il sì di Matteo.
- Gli agenti non modificano impostazioni del sito, plugin, né le pagine legali.
- Un passaggio che fallisce ferma l'articolo in rosso con una nota; non si pubblica mai a metà.
- Se Matteo non risponde entro la scadenza, non viene pubblicato nulla.

## 8. Prova prima di fidarsi

1. **Prova a vuoto**: due articoli completi senza salvarli su WordPress né programmarli; Matteo li legge con calma per valutare l'affidabilità del semaforo.
2. **Due settimane in prova**: gli articoli arrivano in bozza e Matteo controlla tutto, anche i verdi.
3. Poi ritmo normale: riepilogo e sì o no.

## 9. Punti aperti da verificare nel piano

- Come far arrivare il sì di Matteo all'agente dal telefono. Ipotesi: Matteo scrive "approvo" nella chat di Claude e l'articolo viene programmato. Alternativa semplice da definire se non funziona con le attività programmate.
- Dove conservare la password applicazione in modo protetto per le attività nel cloud.
- Quanto uso di Claude richiedono i passaggi aggiuntivi, per decidere se mantenere due articoli a settimana.

## 10. Fuori ambito (per ora)

Newsletter, pubblicazione automatica senza approvazione, altri siti (come AffFlowers), nuovi design del sito.
