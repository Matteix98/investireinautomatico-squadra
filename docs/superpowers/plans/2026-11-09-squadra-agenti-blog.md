# Squadra di agenti per investireinautomatico.it: piano di realizzazione

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Costruire, a fasi, la squadra di agenti che prepara, controlla e programma gli articoli del blog con semaforo di rischio e approvazione finale di Matteo.

**Architecture:** Un archivio GitHub privato contiene agenti e comandi di Claude Code (file markdown) e tre piccoli strumenti Python senza IA (calcoli, controlli fissi, bozze WordPress). Attività programmate nel cloud avviano il comando `/ciclo-editoriale`. Il semaforo è deciso da un agente indipendente che legge solo bozza, prove e risultati degli script.

**Tech Stack:** Claude Code (subagenti e comandi), Python 3 con `pytest` e `requests`, WordPress REST API, GitHub.

**Spec:** `docs/superpowers/specs/2026-11-09-squadra-agenti-blog-design.md`

## Global Constraints

- Tre articoli a settimana, lunedì, mercoledì e venerdì alle 7:00 (decisione di Matteo del 2026-11-09); almeno 900 parole e 1 immagine per articolo.
- Foto reali gratuite (Pexels, Unsplash, Pixabay) o screenshot veri; nessuna immagine generata con IA.
- Nessuna pubblicazione senza il sì esplicito di Matteo; il silenzio vale come no.
- Gli agenti salvano su WordPress solo come bozza.
- La password applicazione di WordPress non va nell'archivio né in chat.
- Gli agenti non modificano impostazioni del sito, plugin, né le pagine legali.
- Archivio GitHub privato; testi e commenti in italiano.
- Rilettura mensile degli articoli già pubblicati.

## Review Focus

1. Bozza vuota o sotto le 900 parole: il controllo restituisce `PAROLE_POCHE`, non va in errore.
2. Credenziali WordPress sbagliate (risposta 401) o mancanti: stop con errore chiaro, mai una pubblicazione a metà.
3. Articolo senza alcun dato verificabile (solo opinioni): non può essere verde, è giallo con la nota "nessun dato verificato".
4. Fonte ufficiale irraggiungibile durante la verifica: il dato è "non verificabile", mai "OK".
5. Disclaimer scritto con apostrofo tipografico o maiuscole diverse ("Non è consulenza finanziaria"): il controllo lo riconosce.

---

### Task 1: Archivio GitHub privato e struttura

**Files:**
- Create: `.gitignore`, `README.md`, `schede-fonti/.gitkeep`, `bozze/.gitkeep`, `riepiloghi/.gitkeep`, `strumenti/__init__.py`, `tests/__init__.py`
- Move in: il contenuto attuale di `~/geo-investireinautomatico` (CLAUDE.md, `.claude/`, llms.txt, robots.txt, schema, docs/)

**Interfaces:**
- Produces: repository privato `investireinautomatico-squadra`; tutti i task successivi lavorano al suo interno.

- [ ] **Step 1: Test di sicurezza (da eseguire dopo la creazione)** `git ls-files | grep -iE "password|\.env|secret"` non deve stampare nulla.
- [ ] **Step 2: Creare il repository privato** con `gh repo create investireinautomatico-squadra --private`. Se `gh` non è autorizzato, Matteo crea un repository vuoto e privato con lo stesso nome (3 clic, guidati) e io lo collego.
- [ ] **Step 3: Scrivere `.gitignore`** con `.env`, `*.password`, `__pycache__/`, `.pytest_cache/`.
- [ ] **Step 4: Eseguire il test di sicurezza dello Step 1.** Atteso: nessun output.
- [ ] **Step 5: Commit** `git commit -m "chore: struttura iniziale dell'archivio"` e `git push`.

### Task 2: Strumento di calcolo

**Files:**
- Create: `strumenti/calcoli.py`
- Test: `tests/test_calcoli.py`

**Interfaces:**
- Produces: `interesse_composto(capitale: float, anni: int, tasso_annuo: float) -> float`, `pac_valore_finale(rata_mensile: float, anni: int, rendimento_annuo: float) -> float`, `bollo_conto_titoli(valore: float, aliquota: float) -> float`. Tutti arrotondano a 2 decimali. Da riga di comando: `python strumenti/calcoli.py pac 100 10 0.05` stampa il risultato.

- [ ] **Step 1: Scrivere i test falliti**

```python
def test_interesse_composto():
    assert interesse_composto(1000, 10, 0.05) == 1628.89

def test_pac_con_rendimento():
    assert pac_valore_finale(100, 10, 0.05) == 15436.32

def test_pac_rendimento_zero():
    assert pac_valore_finale(100, 10, 0.0) == 12000.0

def test_bollo_usa_aliquota_passata():
    assert bollo_conto_titoli(10000, 0.002) == 20.0
```

- [ ] **Step 2: Eseguire** `pytest tests/test_calcoli.py -v`. Atteso: FAIL (funzioni non definite).
- [ ] **Step 3: Implementare le tre funzioni.** Il PAC usa il tasso mensile equivalente `(1+r)^(1/12)-1` e la somma delle rate; rendimento zero è un caso a parte. L'aliquota del bollo non è scritta nel codice: arriva sempre dal chiamante, che la prende da una fonte ufficiale.
- [ ] **Step 4: Eseguire** `pytest tests/test_calcoli.py -v`. Atteso: PASS.
- [ ] **Step 5: Commit** `git commit -m "feat: strumento di calcolo per gli esempi"`.

### Task 3: Controlli fissi sugli articoli

**Files:**
- Create: `strumenti/controlli.py`
- Test: `tests/test_controlli.py`

**Interfaces:**
- Produces: `@dataclass Problema(codice: str, messaggio: str)`; `controlla_articolo(testo: str) -> list[Problema]` con i codici `PAROLE_POCHE`, `DISCLAIMER_MANCANTE`, `AFFILIATO_NON_DICHIARATO`, `PROMESSA_RENDIMENTO`, `DATO_PERSONALE`; `link_rotti(testo: str) -> list[str]`. Da riga di comando: `python strumenti/controlli.py bozze/x.md` stampa JSON e termina con codice 1 se ci sono problemi.

- [ ] **Step 1: Scrivere i test falliti**

```python
BASE = "parola " * 950 + " Non è consulenza finanziaria."

def test_articolo_valido_nessun_problema():
    assert controlla_articolo(BASE) == []

def test_testo_vuoto_non_va_in_errore():
    assert "PAROLE_POCHE" in [p.codice for p in controlla_articolo("")]

def test_disclaimer_con_apostrofo_tipografico():
    t = "parola " * 950 + " NON È CONSULENZA FINANZIARIA."
    assert "DISCLAIMER_MANCANTE" not in [p.codice for p in controlla_articolo(t)]

def test_link_amazon_senza_dichiarazione():
    t = BASE + " https://amzn.to/abc"
    assert "AFFILIATO_NON_DICHIARATO" in [p.codice for p in controlla_articolo(t)]

def test_promessa_di_rendimento():
    t = BASE + " Un rendimento garantito del 7%."
    assert "PROMESSA_RENDIMENTO" in [p.codice for p in controlla_articolo(t)]

def test_dato_personale_email():
    t = BASE + " scrivimi a mario@example.com"
    assert "DATO_PERSONALE" in [p.codice for p in controlla_articolo(t)]

def test_link_rotti_con_requests_simulato(monkeypatch):
    monkeypatch.setattr("requests.head", lambda url, **k: type("R", (), {"status_code": 404})())
    assert link_rotti("vedi https://esempio.it/x") == ["https://esempio.it/x"]
```

- [ ] **Step 2: Eseguire** `pytest tests/test_controlli.py -v`. Atteso: FAIL.
- [ ] **Step 3: Implementare** `controlla_articolo` normalizzando il testo (minuscolo, apostrofi tipografici resi uguali a quello semplice) prima dei confronti. Frasi vietate: "rendimento garantito", "guadagno garantito", "guadagno sicuro", "senza rischi", "non puoi perdere". Affiliazione richiesta se compaiono `amazon.`, `amzn.to` o `refnocode` e manca la parola "affiliat". Dati personali: indirizzi email e numeri di telefono italiani. `link_rotti` usa `requests.head` con timeout 10 secondi e segnala gli stati 400 o superiori.
- [ ] **Step 4: Eseguire** `pytest tests/test_controlli.py -v`. Atteso: PASS.
- [ ] **Step 5: Commit** `git commit -m "feat: controlli fissi sugli articoli"`.

### Task 4: Agenti della squadra

**Files:**
- Create: `.claude/agents/ricercatore-fonti.md`, `.claude/agents/secondo-verificatore.md`, `.claude/agents/controllore-rischio.md`, `fonti-ammesse.md`
- Modify: `.claude/agents/redattore.md`, `.claude/agents/verificatore-fonti.md`
- Test: `tests/test_agenti.py`

**Interfaces:**
- Produces: nove agenti con i nomi `ricercatore-fonti`, `redattore`, `verificatore-fonti`, `secondo-verificatore`, `revisore-legale`, `editor-seo`, `ricercatore-immagini`, `controllore-rischio`, `guardiano-sito`. File prodotti: `schede-fonti/AAAA-MM-GG-slug.md`, `riepiloghi/slug-verifica-1.md`, `riepiloghi/slug-verifica-2.md`, `riepiloghi/slug.md`.

- [ ] **Step 1: Scrivere il test fallito**

```python
NOMI = {"ricercatore-fonti","redattore","verificatore-fonti","secondo-verificatore",
        "revisore-legale","editor-seo","ricercatore-immagini","controllore-rischio","guardiano-sito"}

def test_nove_agenti_con_frontmatter_valido():
    trovati = set()
    for f in Path(".claude/agents").glob("*.md"):
        meta = leggi_frontmatter(f)
        assert meta["name"] == f.stem
        assert meta["description"] and meta["tools"]
        trovati.add(f.stem)
    assert trovati == NOMI

def test_redattore_usa_solo_la_scheda_fonti():
    assert "schede-fonti" in Path(".claude/agents/redattore.md").read_text()
    assert "errori-ricorrenti.md" in Path(".claude/agents/redattore.md").read_text()
```

- [ ] **Step 2: Eseguire** `pytest tests/test_agenti.py -v`. Atteso: FAIL.
- [ ] **Step 3: Scrivere `fonti-ammesse.md`** con i domini ufficiali: agenziaentrate.gov.it, normattiva.it, gazzettaufficiale.it, consob.it, bancaditalia.it, istat.it, mef.gov.it, ecb.europa.eu, più i documenti dell'emittente (KID e factsheet degli ETF). Ogni agente di ricerca e verifica la legge prima di lavorare.
- [ ] **Step 4: Scrivere i tre agenti nuovi e stringere i due esistenti.**
  - `ricercatore-fonti` (tools: WebSearch, WebFetch, Read, Write): per l'argomento crea la scheda con una riga per dato (affermazione, link, frase esatta della fonte) solo da fonti ammesse.
  - `redattore`: può usare solo le righe della scheda; legge `errori-ricorrenti.md`; ogni punto fuori scheda va marcato `[DA VERIFICARE]`.
  - `verificatore-fonti`: scrive `riepiloghi/slug-verifica-1.md` con tabella affermazione, fonte, esito (OK, corretto, non verificabile). Una fonte irraggiungibile è "non verificabile", mai "OK".
  - `secondo-verificatore`: non legge la verifica 1; rifà la ricerca partendo dall'elenco delle affermazioni; scrive `slug-verifica-2.md`.
  - `controllore-rischio` (tools: Read, Write): legge bozza, le due verifiche, l'esito di `controlli.py` e dei calcoli, applica `semaforo.md` e scrive `riepiloghi/slug.md`.
- [ ] **Step 5: Eseguire** `pytest tests/test_agenti.py -v`. Atteso: PASS.
- [ ] **Step 6: Commit** `git commit -m "feat: agenti della squadra"`.

### Task 5: Semaforo, riepilogo, comando e registri

**Files:**
- Create: `semaforo.md`, `riepiloghi/TEMPLATE.md`, `errori-ricorrenti.md`, `registro-articoli.md`
- Modify: `.claude/commands/ciclo-editoriale.md`
- Test: `tests/test_comandi.py`

**Interfaces:**
- Consumes: i nomi dei nove agenti (Task 4).
- Produces: comando `/ciclo-editoriale <argomento>` che esegue la catena e termina con il riepilogo; `registro-articoli.md` con colonne `slug | titolo | data pubblicazione | ultimo controllo fonti`.

- [ ] **Step 1: Scrivere i test falliti**

```python
def test_comando_cita_tutti_gli_agenti_e_il_divieto():
    t = Path(".claude/commands/ciclo-editoriale.md").read_text()
    for nome in ["ricercatore-fonti","redattore","verificatore-fonti","secondo-verificatore",
                 "revisore-legale","editor-seo","ricercatore-immagini","controllore-rischio"]:
        assert nome in t
    assert "NON pubblicare" in t

def test_semaforo_contiene_le_regole_chiave():
    s = Path("semaforo.md").read_text()
    for frase in ["Verde","Giallo","Rosso","nessun dato verificato","non verificabile"]:
        assert frase in s
```

- [ ] **Step 2: Eseguire** `pytest tests/test_comandi.py -v`. Atteso: FAIL.
- [ ] **Step 3: Scrivere `semaforo.md`** con le regole della sezione 5 della spec e due righe in più: un articolo senza dati verificabili è giallo con la nota "nessun dato verificato"; un dato "non verificabile" non conta mai come verificato.
- [ ] **Step 4: Scrivere `riepiloghi/TEMPLATE.md`** nel formato della spec (titolo, semaforo, dati verificati, frasi da leggere, calcoli e controlli, foto con licenza, richiesta "sì pubblica [giorno] 7:00 / no") e i due registri con la sola intestazione.
- [ ] **Step 5: Aggiornare `/ciclo-editoriale`** con l'ordine: ricercatore-fonti, redattore, i due verificatori in modo indipendente, `strumenti/calcoli.py` e `strumenti/controlli.py`, revisore-legale, editor-seo, ricercatore-immagini, controllore-rischio. Due giri di correzione al massimo prima del rosso. Il comando termina con "NON pubblicare su WordPress senza il sì esplicito".
- [ ] **Step 6: Eseguire** `pytest tests/test_comandi.py -v`. Atteso: PASS.
- [ ] **Step 7: Commit** `git commit -m "feat: semaforo, riepilogo e comando ciclo-editoriale"`.

### Task 6: Prova a vuoto (nessuna scrittura su WordPress)

**Files:** nessun file nuovo; produce `bozze/` e `riepiloghi/` di due articoli.

**Interfaces:**
- Consumes: `/ciclo-editoriale` (Task 5).

- [ ] **Step 1: Eseguire** `/ciclo-editoriale` su due argomenti scelti con Matteo (uno con dati fiscali, uno senza).
- [ ] **Step 2: Verificare** che per ogni articolo esistano scheda, bozza, due verifiche e riepilogo con semaforo, e che non sia stata fatta nessuna chiamata a WordPress.
- [ ] **Step 3: Matteo legge entrambi gli articoli per intero** e dice se il semaforo era giusto. Ogni errore trovato viene scritto in `errori-ricorrenti.md` e, se serve, corretto nell'agente responsabile.
- [ ] **Step 4: Commit** `git commit -m "test: prova a vuoto con due articoli"`.

### Task 7: Bozze su WordPress (solo bozza)

**Files:**
- Create: `strumenti/wp_bozza.py`
- Test: `tests/test_wp_bozza.py`

**Interfaces:**
- Produces: `salva_bozza(titolo: str, html: str, categoria_id: int) -> int` e `programma(post_id: int, data_iso: str, approvato: bool) -> None`. Le credenziali vengono dalle variabili `WP_SITE`, `WP_USER`, `WP_APP_PASSWORD`. Con `DRY_RUN=1` `salva_bozza` non fa richieste e restituisce `-1`.

- [ ] **Step 1: Scrivere i test falliti**

```python
def test_salva_bozza_invia_sempre_draft(mock_post, env_wp):
    assert salva_bozza("T", "<p>x</p>", 3) == 42
    assert mock_post.last_json["status"] == "draft"

def test_credenziali_mancanti(monkeypatch):
    monkeypatch.delenv("WP_APP_PASSWORD", raising=False)
    with pytest.raises(RuntimeError):
        salva_bozza("T", "<p>x</p>", 3)

def test_risposta_401_ferma_tutto(mock_post_401, env_wp):
    with pytest.raises(RuntimeError):
        salva_bozza("T", "<p>x</p>", 3)

def test_programma_senza_approvazione_non_fa_richieste(mock_post, env_wp):
    with pytest.raises(PermissionError):
        programma(42, "2026-11-17T07:00:00", approvato=False)
    assert mock_post.calls == 0

def test_dry_run_non_fa_richieste(mock_post, env_wp, monkeypatch):
    monkeypatch.setenv("DRY_RUN", "1")
    assert salva_bozza("T", "<p>x</p>", 3) == -1
    assert mock_post.calls == 0
```

- [ ] **Step 2: Eseguire** `pytest tests/test_wp_bozza.py -v`. Atteso: FAIL.
- [ ] **Step 3: Implementare** le due funzioni con `requests.post` verso `/wp-json/wp/v2/posts` e autenticazione base con la password applicazione. `programma` imposta lo stato `future` e la data. Ogni risposta non riuscita solleva `RuntimeError` con il codice di stato.
- [ ] **Step 4: Eseguire** `pytest tests/test_wp_bozza.py -v`. Atteso: PASS.
- [ ] **Step 5: Commit** `git commit -m "feat: salvataggio bozze su WordPress, solo bozza"`.

### Task 8: Attività programmate e password

**Files:** nessun file nuovo; crea due attività programmate nel cloud.

**Interfaces:**
- Consumes: `/ciclo-editoriale`, `/controllo-sito`, le variabili del Task 7.

- [ ] **Step 1: Matteo inserisce `WP_SITE`, `WP_USER`, `WP_APP_PASSWORD`** nel campo protetto delle impostazioni dell'ambiente (in chat non passano mai). Io lo guido passo passo e verifico solo che le variabili esistano, senza leggerne i valori.
- [ ] **Step 2: Creare le due attività** con orario di Roma: preparazione bozza giovedì, venerdì e sabato alle 18:07 (`CRON_TZ=Europe/Rome 7 18 * * 4,5,6`, aggiornato il 2026-11-09), controllo del sito il lunedì alle 8:07 (`CRON_TZ=Europe/Rome 7 8 * * 1`). Gli orari vanno confermati con Matteo prima di crearli.
- [ ] **Step 3: Provare con `DRY_RUN=1`**: far partire la preparazione una volta e verificare che il riepilogo compaia e che WordPress non sia stato toccato.
- [ ] **Step 4: Commit** `git commit -m "chore: attività programmate in modalità di prova"`.

### Task 9: Canale del sì e periodo di prova

**Files:** nessun file nuovo.

**Interfaces:**
- Consumes: `salva_bozza`, `programma` (Task 7), attività del Task 8.

- [ ] **Step 1: Provare il canale del sì.** Dopo una preparazione reale (senza `DRY_RUN`), Matteo riceve la notifica e scrive "approvo" nella chat di Claude; l'agente esegue `programma(post_id, data_iso, approvato=True)`.
- [ ] **Step 2: Verificare in wp-admin** che l'articolo risulti "Programmato" alla data giusta. Se il canale non funziona dalle attività programmate, usare l'alternativa: la bozza resta in WordPress e il sì viene dato aprendo la chat.
- [ ] **Step 3: Periodo di prova di due settimane**: le bozze arrivano su WordPress solo come bozza e Matteo controlla tutto, anche i verdi. Alla fine si decide se passare a riepilogo e sì o no.
- [ ] **Step 4: Commit** `git commit -m "docs: esito della prova del canale del sì"`.

### Task 10 (fase 2): Rilettura mensile

**Files:**
- Create: `.claude/commands/rileggi-articoli.md`
- Test: aggiungere a `tests/test_comandi.py`

**Interfaces:**
- Consumes: `registro-articoli.md` (Task 5), agente `guardiano-sito`.
- Produces: comando `/rileggi-articoli` e una terza attività programmata il primo del mese (`CRON_TZ=Europe/Rome 17 8 1 * *`).

- [ ] **Step 1: Scrivere il test fallito**

```python
def test_rileggi_articoli_usa_il_registro():
    t = Path(".claude/commands/rileggi-articoli.md").read_text()
    assert "registro-articoli.md" in t and "guardiano-sito" in t
```

- [ ] **Step 2: Eseguire** `pytest tests/test_comandi.py -v`. Atteso: FAIL.
- [ ] **Step 3: Scrivere il comando**: per ogni articolo con ultimo controllo oltre 90 giorni, rifare la verifica dei dati sulle fonti ammesse e segnalare a Matteo cosa è superato, senza modificare il sito.
- [ ] **Step 4: Eseguire** `pytest tests/test_comandi.py -v`. Atteso: PASS.
- [ ] **Step 5: Creare la terza attività programmata e commit** `git commit -m "feat: rilettura mensile degli articoli"`.
