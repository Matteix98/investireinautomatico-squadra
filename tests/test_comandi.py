import re
from pathlib import Path

from tests.helpers import leggi_frontmatter

RADICE = Path(__file__).resolve().parent.parent
COMANDO = RADICE / ".claude" / "commands" / "ciclo-editoriale.md"

AGENTI_CATENA = ["ricercatore-fonti", "redattore", "verificatore-fonti", "secondo-verificatore",
                 "revisore-legale", "editor-seo", "ricercatore-immagini", "controllore-rischio"]
AGENTI_TUTTI = [f.stem for f in (RADICE / ".claude" / "agents").glob("*.md")]

CATENA = ["ricercatore-fonti", "redattore", "verificatore-fonti", "secondo-verificatore",
          "strumenti/calcoli.py", "strumenti/controlli.py", "revisore-legale", "editor-seo",
          "ricercatore-immagini", "controllore-rischio"]


def comando():
    return COMANDO.read_text(encoding="utf-8")


def passi():
    """Restituisce i passi numerati del comando come lista di testi."""
    return re.findall(r"^\d+\.\s+(.*(?:\n(?!\d+\.\s|\n).*)*)", comando(), flags=re.M)


def indice_passo(parola):
    for i, p in enumerate(passi()):
        if parola in p:
            return i
    raise AssertionError(f"nessun passo cita {parola}")


def test_frontmatter_del_comando():
    meta = leggi_frontmatter(COMANDO)
    assert meta["description"]
    assert meta["argument-hint"]
    assert "$ARGUMENTS" in comando()


def test_comando_cita_tutti_gli_agenti_e_il_divieto():
    t = comando()
    for nome in ["ricercatore-fonti", "redattore", "verificatore-fonti", "secondo-verificatore",
                 "revisore-legale", "editor-seo", "ricercatore-immagini", "controllore-rischio"]:
        assert nome in t
    assert "NON pubblicare" in t


def test_ordine_dei_passi_della_catena():
    posizioni = [indice_passo(n) for n in CATENA]
    # i due verificatori e i due script stanno nello stesso passo: l'ordine e' non decrescente
    assert posizioni == sorted(posizioni)
    # passi distinti per le tappe sequenziali
    sequenziali = ["ricercatore-fonti", "redattore", "verificatore-fonti", "strumenti/calcoli.py",
                   "revisore-legale", "editor-seo", "ricercatore-immagini", "controllore-rischio"]
    indici = [indice_passo(n) for n in sequenziali]
    assert indici == sorted(set(indici)) and len(set(indici)) == len(indici)


def test_verificatori_indipendenti_nello_stesso_passo():
    assert indice_passo("verificatore-fonti") == indice_passo("secondo-verificatore")
    passo = passi()[indice_passo("secondo-verificatore")]
    assert "indipendent" in passo
    assert "slug-verifica-1.md" in passo and "slug-verifica-2.md" in passo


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


def test_il_comando_termina_con_il_riepilogo():
    ultimo_passo = passi()[-1]
    assert "riepiloghi/" in ultimo_passo
    assert "sì pubblica" in ultimo_passo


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
    for f in ["slug-verifica-1.md", "slug-verifica-2.md", "slug-legale.md"]:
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
    for f in ["slug-verifica-1.md", "slug-verifica-2.md", "slug-legale.md"]:
        assert f in c and f in sem()
    assert "rosso" in c.lower()
    assert "non presente nelle tabelle" in c and "non presente nelle tabelle" in sem()
    assert "ogni cifra, norma e data" in c and "ogni cifra, norma e data" in sem()


def test_revisore_legale_scrive_esito_e_non_modifica_i_fatti():
    meta = leggi_frontmatter(RADICE / ".claude" / "agents" / "revisore-legale.md")
    tools = {x.strip() for x in meta["tools"].split(",")}
    assert "Write" in tools and "Edit" not in tools
    t = leg()
    assert "riepiloghi/slug-legale.md" in t
    for e in ["OK", "avvisi mancanti", "da correggere"]:
        assert e in t
    assert "non modifichi cifre, aliquote, norme, date" in t


def test_editor_seo_non_cambia_i_fatti():
    t = (RADICE / ".claude" / "agents" / "editor-seo.md").read_text(encoding="utf-8")
    assert "non modifichi cifre, aliquote, norme, date" in t


def test_comando_legale_nel_ciclo_e_parallelo_verificatori():
    t = comando()
    p3 = passi()[indice_passo("verificatore-fonti")]
    assert "in parallelo" in p3 and "invariata" in p3 and "stop" in p3 and "rosso" in p3.lower()
    p5 = passi()[indice_passo("revisore-legale")]
    assert "slug-legale.md" in p5
    assert "ripeti dal passo 3" in t and "slug-legale" in t.split("Correzioni")[1]
    p8 = passi()[indice_passo("controllore-rischio")]
    assert "testo" in p8 and "output" in p8
    assert "ogni cifra, norma e data" in p8


def test_variante_rossa_senza_richiesta_di_sì():
    p9 = passi()[-1]
    assert "Rosso" in p9 and "senza" in p9 and "sì pubblica" in p9
    tpl = (RADICE / "riepiloghi" / "TEMPLATE.md").read_text(encoding="utf-8")
    assert "Variante Rosso" in tpl
    dopo = tpl.split("Variante Rosso")[1]
    assert "sì pubblica" not in dopo


RILEGGI = RADICE / ".claude" / "commands" / "rileggi-articoli.md"


def rileggi():
    return RILEGGI.read_text(encoding="utf-8")


def test_rileggi_articoli_usa_il_registro():
    t = Path(".claude/commands/rileggi-articoli.md").read_text()
    assert "registro-articoli.md" in t and "guardiano-sito" in t


def test_rileggi_frontmatter_e_fonti_ammesse():
    meta = leggi_frontmatter(RILEGGI)
    assert meta["description"]
    t = rileggi()
    assert "fonti-ammesse.md" in t
    assert (RADICE / "fonti-ammesse.md").is_file()


def test_rileggi_soglia_90_giorni_e_nessun_articolo():
    t = rileggi()
    assert "90 giorni" in t
    assert "nessun articolo da rileggere" in t


def test_rileggi_scrive_in_riepiloghi_rilettura_e_propone_correzioni():
    t = rileggi()
    assert "riepiloghi/rilettura-AAAA-MM.md" in t
    assert "non verificabile" in t
    assert "correzione" in t
    for parola in ["dato", "fonte", "data"]:
        assert parola in t


def test_rileggi_divieto_di_modificare_il_sito_come_ultima_riga():
    ultima = [r for r in rileggi().strip().splitlines() if r.strip()][-1]
    assert ultima == "NON modificare il sito: segnala soltanto a Matteo."


def test_rileggi_agenti_citati_esistono():
    t = rileggi()
    citati = re.findall(r"`([a-z]+-[a-z-]+)`", t)
    agenti = [n for n in citati if "/" not in n and not n.endswith(".md")]
    assert "guardiano-sito" in agenti
    for nome in agenti:
        assert nome in AGENTI_TUTTI, nome
        assert (RADICE / ".claude" / "agents" / f"{nome}.md").is_file(), nome
