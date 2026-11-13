# Riepilogo: Come scegliere un broker per investire in ETF: cosa guardare oltre alle commissioni

Slug: 2026-11-13-broker-etf
Bozza: bozze/2026-11-13-broker-etf.md
Impronta sha256 della bozza: c704dbe4fb1de0f57859740502a7caea0bbca5daeaa29caa8c1eaa8ec519aaa6 (ricalcolata con sha256sum dal comando; uguale in verifica-1, verifica-2 e legale; io non ho una shell e non l'ho ricalcolata)
ID WordPress: 1915 (salvato e programmato dal browser di Matteo: stato "future", 2026-11-20 06:00 UTC = 07:00 Europe/Rome, categoria Strumenti e broker; contenuto rilevato identico alla bozza approvata; foto ancora da inserire da Matteo)
Data proposta (Europe/Rome): 2026-11-16 07:00 (lunedì, cadenza del progetto; da confermare)

## Titolo
- Titolo WordPress (H1): Come scegliere un broker per investire in ETF: cosa guardare oltre alle commissioni
- Titolo SEO (da -seo.md, 51 caratteri): Come scegliere un broker per ETF: 5 controlli prima
- Slug WordPress: broker-etf
- Meta description (già nella bozza): Prima delle commissioni, controlla che il broker sia autorizzato e come sono separati i tuoi strumenti dai suoi. Guida per chi inizia con gli ETF.

## Semaforo
GIALLO - tutto è verificato e concordante, ma ci sono punti deboli previsti dal Giallo di `semaforo.md`: fonti con più di 12 mesi (Regolamento Fondo di garanzia 2007, Risoluzione 71/E 2016, Relazione Consob 2022), pagine Consob senza data (non si può dimostrare che siano entro 12 mesi) e "non verificabile" residuo su dati non fiscali (vigenza del Regolamento 2007, processo del redattore, link interni). Il Verde è escluso da questi punti.

Perché non Rosso (controllato regola per regola):
- verifica-1, verifica-2 e legale esistono; legale dice OK, nessuna correzione obbligatoria, tre avvisi presenti (righe 118-120), nessun link di affiliazione;
- impronta sha256 identica in compito, verifica-1, verifica-2, legale;
- `controlli.py --link`: [] (secondo e terzo tentativo; il primo è andato in timeout sui link Consob);
- nessuna cifra di calcolo: `calcoli.py` non richiesto, la bozza non contiene cifre, aliquote o percentuali;
- ogni norma e data della bozza compare in entrambe le tabelle con valore coincidente: D.Lgs. 58/1998 art. 22, D.Lgs. 28/2026 (9-2-2026) e 39/2026 (13-3-2026), decreto 19-6-2007 con decreti 1998 e 2001, Risoluzione 71/E del 1-9-2016, Relazione Consob del 22-12-2022, "dieci anni", data 13-11-2026;
- nessun disaccordo sui valori tra i due verificatori.

Punto di attenzione sul Rosso: la vigenza oggi del Regolamento del Fondo di garanzia (2007) è "non verificabile" in verifica-1 (riga 15). Ho letto la regola "non verificabile su un dato fiscale = Rosso" come non applicabile perché il Fondo non è un dato fiscale e la bozza non afferma la vigenza (la dichiara non verificata e non scrive importi). Se chi decide la considera una norma "da verificare", va letta come Rosso. Il dato fiscale (Risoluzione 71/E) è verificato nel contenuto, attribuito e attenuato in bozza ("ha dieci anni: controlla la norma vigente"), ma la sua vigenza oggi non è verificata.

## Dati verificati
Verifica-1: 27 dati verificati su 30 righe, tutti con fonte primaria ufficiale (consob.it, agenziaentrate.gov.it). Verifica-2: 27 dati verificati su 29 righe, tutti con fonte primaria ufficiale. Entrambi hanno aperto tutte e sei le fonti (con WebFetch: sintesi/estratti, non testo integrale; TUF letto per blocchi).
Non verificabili:
- vigenza attuale del Regolamento del Fondo nazionale di garanzia 2007 (v1 riga 15; dichiarata in bozza, nessun importo scritto);
- "non ho aperto le pagine di ricerca per nome dei registri" (v1 riga 8; dichiarazione di processo);
- link interni (v1 riga 30, v2 riga 28);
- raccomandazione "verifica che il KID sia disponibile sul sito dell'emittente" (v2 riga 27; non è un dato).

Differenze minori tra le due verifiche (nessun disaccordo sui valori): sul verbo "versa" (riga 58) v1 lo legge alla lettera, v2 no ("contenuto coerente"). Sull'elenco intermediari (riga 60) entrambi lo giudicano semplificato, non errato. Nessun [DA VERIFICARE] rimasto nella bozza.

## Frasi da leggere
1. Riga 60: "secondo la Risoluzione del 2016 (ha dieci anni: controlla la norma vigente), gli intermediari del regime amministrato sono soggetti residenti in Italia, oppure stabili organizzazioni in Italia di soggetti non residenti, e i broker esteri non sono tra i soggetti previsti dalla norma". È l'unico dato fiscale; viene da una Risoluzione su Forex/trading online, non su ETF. Elenco semplificato (mancano Poste e agenti di cambio, e l'elenco completo è banche, SIM, fiduciarie, SGR).
2. Riga 96 (sintesi): la stessa affermazione senza ripetere "controlla la norma vigente". Ritocco facoltativo proposto da verifica-1: aggiungerlo.
3. Righe 46 e 50: Fondo nazionale di garanzia, regolamento del 2007 di cui non è verificata la vigenza; la bozza non scrive importi (il testo riporta un limite per investitore che è giusto non citare).

## Calcoli e controlli
- `strumenti/calcoli.py`: nessun calcolo richiesto (nessuna cifra, aliquota o percentuale nella bozza).
- `strumenti/controlli.py --link`: [] (secondo e terzo tentativo; il primo con timeout sui link Consob).
- Revisore legale (`riepiloghi/2026-11-13-broker-etf-legale.md`): OK, tre note non bloccanti (foto da inserire; attribuzione Banca d'Italia tramite pagine Consob, già confermata da entrambi i verificatori; dato fiscale 2016 attenuato).
- Impronta sha256: coincide ovunque (vedi sopra).

## Note aperte
1. Ritocchi minori facoltativi (verifica-1): ripetere "controlla la norma vigente" nella sintesi (riga 96); semplificare o completare l'elenco intermediari (riga 60). Ogni modifica alla bozza cambia l'impronta e fa rifare verifiche, legale e controlli: se non servono, lasciare così.
2. Il segnaposto [FOTO] (riga 20) va sostituito con la foto scelta. Matteo deve guardare le foto per marchi e testi leggibili e le inserisce in wp-admin.
3. Link interni da controllare con guardiano-sito: /tasse-sugli-investimenti-guida/, /imposta-di-bollo-conto-titoli/, /come-aprire-un-conto-per-investire-guida-2026/, /metodo-editoriale/, /contatti/ (nessuno dei verificatori li ha aperti).
4. WebFetch dà sintesi, non testo integrale; nessun file scaricato con sha256 per le fonti. L'affermazione "riaperte il 13 novembre 2026" (righe 16 e 105) poggia su aperture di estratti; il TUF è stato letto per blocchi, non per intero.
5. Fonti oltre 12 mesi: 2007, 2016, 2022. Le pagine Consob "Occhio alle truffe" e "Intermediari" non hanno data (la bozza lo dichiara a riga 114).
6. Il file -seo.md è rimasto indietro rispetto alla bozza: segnala come aperti "due modi di gestire questi redditi" e "è un lavoro che si fa una volta sola", ma nella bozza finale le due frasi risultano già riscritte (riga 56 e riga 101); riporta inoltre un testo alternativo con "una persona" diverso da quello in bozza (scrivania, nessuna persona) e quello nel -foto.md. Usare il testo alternativo del -foto.md. L'H1 (87 caratteri) resta com'è; il titolo SEO va nel solo tag title.

## Foto
Da `riepiloghi/2026-11-13-broker-etf-foto.md` (il ricercatore non ha potuto vedere le immagini: Matteo guarda prima di inserirle; la foto la inserisce Matteo in wp-admin).
- Candidata 1 (copertina consigliata): scrivania di legno vista dall'alto con laptop, taccuino e penna - licenza: Pexels License (uso commerciale consentito, credito non obbligatorio) - autore: Breakingpic - https://www.pexels.com/photo/desk-laptop-notebook-pen-3059/ - da controllare a vista: marchio sul laptop.
- Candidata 2 (nel testo, vicino all'elenco di controllo): lista di cose da fare con penna - licenza: Pexels License - autore: Breakingpic - https://www.pexels.com/photo/pen-calendar-to-do-checklist-3243/ - da controllare a vista: testo sul foglio.
- Riserva: https://www.pexels.com/photo/notebook-and-pen-on-the-work-desk-8586182/ - Max Bonda, Pexels License.

## Richiesta
sì pubblica lunedì 16 novembre 7:00 / no

(Il silenzio vale no. Nulla è stato pubblicato né salvato su WordPress.)
