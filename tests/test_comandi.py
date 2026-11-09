import re
from pathlib import Path

from strumenti.controlli import controlla_articolo
from tests.helpers import leggi_frontmatter

RADICE = Path(__file__).resolve().parent.parent
COMANDO = RADICE / ".claude" / "commands" / "ciclo-editoriale.md"
AGENTI_DIR = RADICE / ".claude" / "agents"

AGENTI_CATENA = ["ricercatore-fonti", "redattore", "verificatore-fonti", "secondo-verificatore",
                 "revisore-legale", "editor-seo", "ricercatore-immagini", "controllore-rischio"]
AGENTI_TUTTI = [f.stem for f in AGENTI_DIR.glob("*.md")]

# Ordine reale dei passi: i calcoli stanno PRIMA del redattore, controlli e legale sulla bozza finale.
CATENA = ["ricercatore-fonti", "strumenti/calcoli.py", "redattore", "verificatore-fonti",
          "editor-seo", "strumenti/controlli.py", "revisore-legale", "ricercatore-immagini",
          "controllore-rischio"]

TABELLA_VERIFICA = ("affermazione | fonte (link) | tipo fonte (primaria ufficiale/emittente/altro) "
                    "| data fonte | data consultazione | esito | valore trovato")


def agente(nome):
    return (AGENTI_DIR / f"{nome}.md").read_text(encoding="utf-8")


def leggi_file(nome):
    return (RADICE / nome).read_text(encoding="utf-8")


def comando():
    return COMANDO.read_text(encoding="utf-8")


def passi():
    """Restituisce i passi numerati del comando come lista di testi."""
    return re.findall(r"^\d+\.\s+(.*(?:\n(?!\d+\.\s|\n).*)*)", comando(), flags=re.M)


INIZIO_PASSO = {"strumenti/calcoli.py": "Script calcoli", "strumenti/controlli.py": "Script controlli",
                "Riepilogo": "Riepilogo", "Commit": "Commit"}


def indice_passo(nome):
    """Indice del passo che INIZIA con l'agente o lo script indicato."""
    inizio = INIZIO_PASSO.get(nome, f"`{nome}`")
    for i, p in enumerate(passi()):
        if p.startswith(inizio):
            return i
    raise AssertionError(f"nessun passo inizia con {inizio}")


def test_comando_cita_tutti_gli_agenti_e_il_divieto():
    t = comando()
    for nome in ["ricercatore-fonti", "redattore", "verificatore-fonti", "secondo-verificatore",
                 "revisore-legale", "editor-seo", "ricercatore-immagini", "controllore-rischio"]:
        assert nome in t
    assert "NON pubblicare" in t


def test_riferimenti_a_file_esistenti():
    t = comando()
    citati = [n for n in AGENTI_TUTTI if f"`{n}`" in t]
    assert set(citati) == set(AGENTI_CATENA)
    for nome in citati:
        assert (RADICE / ".claude" / "agents" / f"{nome}.md").is_file(), nome
    # ogni nome in backtick che sembra un agente deve esistere
    for nome in re.findall(r"`([a-z]+-[a-z-]+)`", t):
        if nome not in ("sequential-thinking",) and "/" not in nome:
            assert nome in AGENTI_TUTTI, nome
    for f in ["strumenti/calcoli.py", "strumenti/controlli.py", "semaforo.md",
              "riepiloghi/TEMPLATE.md", "fonti-ammesse.md"]:
        assert f in t, f
        assert (RADICE / f).is_file(), f


def test_due_giri_di_correzione_poi_rosso():
    t = comando()
    assert "due giri" in t
    assert "rosso" in t.lower()
    assert "nota breve" in t


def test_silenzio_non_pubblica_e_niente_wordpress_automatico():
    t = comando()
    assert "silenzio" in t.lower() and "nessuna pubblicazione" in t.lower()
    ultima = [r for r in t.strip().splitlines() if r.strip()][-1]
    assert ultima.startswith("NON pubblicare su WordPress senza il sì esplicito")


def test_semaforo_contiene_le_regole_chiave():
    s = (RADICE / "semaforo.md").read_text(encoding="utf-8")
    for frase in ["Verde", "Giallo", "Rosso", "nessun dato verificato", "non verificabile"]:
        assert frase in s
    assert "12 mesi" in s
    assert "due giri" in s
    # il giallo per mancanza di dati non deve essere dichiarato verde
    riga = next(r for r in s.splitlines() if "nessun dato verificato" in r)
    assert "Giallo" in riga or "giallo" in riga


def test_template_riepilogo_ha_tutte_le_sezioni():
    t = (RADICE / "riepiloghi" / "TEMPLATE.md").read_text(encoding="utf-8")
    for sezione in ["Titolo", "Semaforo", "Dati verificati", "Frasi da leggere",
                    "Calcoli e controlli", "Foto", "licenza", "sì pubblica", "no"]:
        assert sezione in t
    assert re.search(r"sì pubblica \[giorno\] 7:00 / no", t)


def test_registri_hanno_intestazione_e_separatore():
    r = (RADICE / "registro-articoli.md").read_text(encoding="utf-8").splitlines()
    tab = [x for x in r if x.startswith("|")]
    assert tab[0] == "| slug | titolo | data pubblicazione | ultimo controllo fonti |"
    assert set(tab[1]) <= set("|- ")
    e = (RADICE / "errori-ricorrenti.md").read_text(encoding="utf-8")
    assert e.startswith("#")


def sem():
    return (RADICE / "semaforo.md").read_text(encoding="utf-8")


def ctrl():
    return (RADICE / ".claude" / "agents" / "controllore-rischio.md").read_text(encoding="utf-8")


def leg():
    return (RADICE / ".claude" / "agents" / "revisore-legale.md").read_text(encoding="utf-8")


def test_semaforo_parte_dal_rosso_e_regole_di_prudenza():
    s = sem()
    assert "parte dal Rosso" in s and "più prudente" in s
    assert "terzo controllo" not in s
    assert "ENTRAMBI i verificatori" in s


def test_semaforo_verifica_mancante_e_legale_mancante_sono_rossi():
    s = sem()
    for f in ["-verifica-1.md", "-verifica-2.md", "-legale.md"]:
        riga = next(r for r in s.splitlines() if f in r)
        assert "Rosso" in s and f in riga


def test_semaforo_rosso_collegato_ai_due_giri():
    s = sem()
    riga = next(r for r in s.splitlines() if "due giri" in r)
    assert "Rosso" in s and "nota breve" in s and riga


def test_semaforo_distingue_dati_fiscali_e_non():
    s = sem()
    assert "[DA VERIFICARE]" in s and "dato fiscale" in s and "non fiscale" in s
    assert "norma, aliquota, scadenza o cifra di calcolo" in s


def test_semaforo_elenca_avvisi_obbligatori():
    s = sem()
    for a in ["non è consulenza finanziaria", "perdita del capitale", "affiliazione"]:
        assert a in s


def test_coerenza_semaforo_controllore():
    c = ctrl()
    for f in ["<slug>-verifica-1.md", "<slug>-verifica-2.md", "<slug>-legale.md", "<slug>-foto.md"]:
        assert f in c and f in sem(), f
    assert "rosso" in c.lower()
    assert "non presente nelle tabelle" in c and "non presente nelle tabelle" in sem()
    assert "ogni cifra, norma e data" in c and "ogni cifra, norma e data" in sem()


def test_revisore_legale_scrive_esito_e_non_modifica_i_fatti():
    meta = leggi_frontmatter(RADICE / ".claude" / "agents" / "revisore-legale.md")
    tools = {x.strip() for x in meta["tools"].split(",")}
    assert "Write" in tools and "Edit" not in tools
    t = leg()
    assert "riepiloghi/<slug>-legale.md" in t
    for e in ["OK", "avvisi mancanti", "da correggere"]:
        assert e in t
    assert "non modifichi cifre, aliquote, norme, date" in t


def test_editor_seo_non_cambia_i_fatti():
    t = (RADICE / ".claude" / "agents" / "editor-seo.md").read_text(encoding="utf-8")
    assert "non modifichi cifre, aliquote, norme, date" in t




def test_frontmatter_del_comando_senza_argomenti():
    meta = leggi_frontmatter(COMANDO)
    assert meta["description"]
    assert "argument-hint" not in meta
    assert "$ARGUMENTS" not in comando()


def test_ordine_dei_passi_della_catena():
    posizioni = [indice_passo(n) for n in CATENA]
    assert posizioni == sorted(set(posizioni)), posizioni  # tutti in passi distinti e crescenti
    assert "`secondo-verificatore`" in passi()[indice_passo("verificatore-fonti")]


def test_calcoli_prima_del_redattore_e_risultati_passati():
    p = passi()[indice_passo("strumenti/calcoli.py")]
    assert indice_passo("strumenti/calcoli.py") < indice_passo("redattore")
    assert "scheda" in p and "testo" in p and "redattore" in p


def test_controlli_con_link_sulla_bozza_finale_dopo_editor_seo():
    assert indice_passo("editor-seo") < indice_passo("strumenti/controlli.py")
    p = passi()[indice_passo("strumenti/controlli.py")]
    assert "--link" in p and "bozze/<slug>.md" in p and "sha256" in p
    assert indice_passo("strumenti/controlli.py") < indice_passo("revisore-legale")


def test_legale_sulla_bozza_finale_e_scrive_il_suo_file():
    p = passi()[indice_passo("revisore-legale")]
    assert "riepiloghi/<slug>-legale.md" in p and "finale" in p


def test_verificatori_in_parallelo_stessa_bozza_e_stop_se_manca_un_file():
    p = passi()[indice_passo("verificatore-fonti")]
    assert "in parallelo" in p and "invariata" in p and "indipendent" in p
    assert "riepiloghi/<slug>-verifica-1.md" in p and "riepiloghi/<slug>-verifica-2.md" in p
    assert "stop" in p and "rosso" in p.lower()


def test_controllore_riceve_testo_degli_esiti_e_confronto_valori():
    p = passi()[indice_passo("controllore-rischio")]
    assert "testo" in p and "output" in p and "bozza finale" in p
    assert "ogni cifra, norma e data" in p
    assert "riepiloghi/<slug>-foto.md" in p and "riepiloghi/<slug>-seo.md" in p


def test_slug_regola_unica_e_percorsi_esatti_nel_comando():
    t = comando()
    assert "AAAA-MM-GG-argomento" in t and "2026-11-17-pac-etf" in t
    for percorso in ["schede-fonti/<slug>.md", "bozze/<slug>.md", "riepiloghi/<slug>-verifica-1.md",
                     "riepiloghi/<slug>-verifica-2.md", "riepiloghi/<slug>-legale.md",
                     "riepiloghi/<slug>-seo.md", "riepiloghi/<slug>-foto.md", "riepiloghi/<slug>.md"]:
        assert percorso in t, percorso
    assert "percorso ESATTO" in t


def test_ogni_agente_della_catena_conosce_slug_e_percorso_esatto():
    for nome in AGENTI_CATENA:
        a = agente(nome)
        assert "AAAA-MM-GG-argomento" in a, nome
        assert "percorso ESATTO" in a, nome


def test_file_di_output_degli_agenti():
    atteso = {"ricercatore-fonti": "schede-fonti/<slug>.md", "redattore": "bozze/<slug>.md",
              "verificatore-fonti": "riepiloghi/<slug>-verifica-1.md",
              "secondo-verificatore": "riepiloghi/<slug>-verifica-2.md",
              "revisore-legale": "riepiloghi/<slug>-legale.md",
              "editor-seo": "riepiloghi/<slug>-seo.md",
              "ricercatore-immagini": "riepiloghi/<slug>-foto.md",
              "controllore-rischio": "riepiloghi/<slug>.md"}
    for nome, f in atteso.items():
        assert f in agente(nome), (nome, f)


def test_editor_seo_slug_wordpress_non_cambia_i_file():
    t = agente("editor-seo")
    assert "slug di WordPress" in t and "nomi dei file non cambiano" in t


def test_redattore_non_esegue_script_e_usa_solo_risultati_forniti():
    t = agente("redattore")
    assert "usa solo i risultati forniti" in t and "non calcolare a mente" in t
    assert "python strumenti/calcoli.py" not in t
    assert "avvisi-standard.md" in t
    tools = {x.strip() for x in leggi_frontmatter(AGENTI_DIR / "redattore.md")["tools"].split(",")}
    assert tools == {"Read", "Write"}


def test_ricercatore_elenca_i_calcoli_richiesti_nella_scheda():
    assert "Calcoli richiesti" in agente("ricercatore-fonti")


def test_avvisi_standard_passano_controlli_py():
    righe = [r[2:] for r in leggi_file("avvisi-standard.md").splitlines() if r.startswith("- ")]
    assert len(righe) == 4
    testo = "parola " * 950 + "\n".join(righe)
    assert controlla_articolo(testo) == []
    solo_disclaimer = "parola " * 950 + righe[0]
    assert controlla_articolo(solo_disclaimer) == []
    assert any("affiliazione" in r for r in righe) and any("intelligenza artificiale" in r for r in righe)
    assert any("perdita del capitale" in r and "rendimenti passati" in r for r in righe)


def test_tabella_di_verifica_identica_nei_due_verificatori():
    for nome in ["verificatore-fonti", "secondo-verificatore"]:
        assert TABELLA_VERIFICA in agente(nome), nome
    assert "tipo fonte" in leggi_file("semaforo.md")
    assert "tipo fonte" in agente("controllore-rischio")


def test_verificatore_accetta_percorso_e_testo_online_per_la_rilettura():
    t = agente("verificatore-fonti")
    assert "testo dell'articolo online" in t and "percorso ESATTO" in t
    r = leggi_file(".claude/commands/rileggi-articoli.md")
    assert "riepiloghi/rilettura-AAAA-MM-<slug>-verifica.md" in r
    assert "testo dell'articolo online" in r and "bozza" not in r.lower()


def test_ricercatore_immagini_scrive_il_file_foto():
    tools = {x.strip() for x in leggi_frontmatter(AGENTI_DIR / "ricercatore-immagini.md")["tools"].split(",")}
    assert "Write" in tools
    t = agente("ricercatore-immagini")
    assert "link" in t and "licenza" in t and "autore" in t
    c = comando()
    assert "wp-admin" in c and "Matteo" in c
    tpl = leggi_file("riepiloghi/TEMPLATE.md")
    assert "## Foto" in tpl


def test_commit_e_push_anche_per_il_rosso():
    p = passi()[-1]
    for parte in ["schede-fonti/", "bozze/", "riepiloghi/", "registro-articoli.md", "main",
                  "ciclo editoriale <slug>", "credenziali", "Rosso"]:
        assert parte in p, parte
    assert "git push" in p


def test_piano_editoriale_e_selezione_del_primo_libero():
    piano = leggi_file("piano-editoriale.md").splitlines()
    tab = [r for r in piano if r.startswith("|")]
    assert tab[0] == "| argomento | stato |" and set(tab[1]) <= set("|- ")
    c = comando()
    assert "piano-editoriale.md" in c and 'primo "libero"' in c
    assert '"in-corso"' in c and '"usato"' in c


def test_dopo_il_si_salva_programma_poi_registro_mai_automatico():
    c = comando()
    dopo = c.split("Dopo il sì di Matteo")[1]
    i_salva = dopo.index("wp_bozza.py salva")
    i_prog = dopo.index("wp_bozza.py programma")
    i_reg = dopo.index("registro-articoli.md")
    assert i_salva < i_prog < i_reg
    assert "--approvo" in dopo and "AAAA-MM-GG" in dopo
    assert "mai automatic" in c


def test_template_ha_bozza_id_data_e_variante_rosso():
    tpl = leggi_file("riepiloghi/TEMPLATE.md")
    for riga in ["Bozza:", "ID WordPress:", "Data proposta (Europe/Rome):"]:
        assert riga in tpl
    assert "Variante Rosso" in tpl
    assert "sì pubblica" not in tpl.split("Variante Rosso")[1]
    p10 = passi()[indice_passo("Riepilogo")]
    assert "Rosso" in p10 and "senza" in p10 and "sì pubblica" in p10


def test_guardiano_soglia_900_parole():
    t = agente("guardiano-sito")
    assert "900 parole" in t and "600" not in t


def test_semaforo_esiti_sulla_bozza_finale_e_coerenza_con_controllore():
    frase = "gli esiti di controlli e legale devono riferirsi alla bozza finale"
    for t in [leggi_file("semaforo.md"), agente("controllore-rischio")]:
        assert frase in t and "se la bozza è cambiata dopo, rosso" in t
        assert "sha256" in t


def test_push_include_piano_ed_errori():
    c = comando()
    p11 = passi()[indice_passo("Commit")]
    dopo = c.split("Dopo il sì di Matteo")[1]
    for parte in ["piano-editoriale.md", "errori-ricorrenti.md"]:
        assert parte in p11 and parte in dopo.split("commit e push")[1], parte


def test_rosso_porta_a_bloccato_con_motivo():
    c = comando()
    assert '"bloccato"' in c and "motivo breve" in c
    assert 'Con un no o il silenzio, rimetti l\'argomento a "libero"' in c
    piano = leggi_file("piano-editoriale.md")
    assert "bloccato" in piano and "libero" in piano and "in-corso" in piano and "usato" in piano
    assert "| argomento | stato |" in piano


def test_mai_salva_o_programma_con_rosso_e_sha256_prima_di_salva():
    dopo = comando().split("Dopo il sì di Matteo")[1]
    assert "semaforo Rosso" in dopo and "anche se" in dopo and "si rifà il ciclo" in dopo
    i_sha = dopo.index("sha256")
    assert i_sha < dopo.index("wp_bozza.py salva")
    assert "approvat" in dopo


def test_controllore_riceve_le_due_impronte():
    p = passi()[indice_passo("controllore-rischio")]
    assert "impronta del passo 6" in p and "ricalcolata" in p


def test_editor_seo_description_dopo_i_verificatori():
    d = leggi_frontmatter(AGENTI_DIR / "editor-seo.md")["description"]
    assert "dopo la revisione legale" not in d
    assert "dopo i verificatori" in d and "prima di controlli e legale" in d
