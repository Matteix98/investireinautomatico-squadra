import re
from pathlib import Path

from tests.helpers import leggi_frontmatter

RADICE = Path(__file__).resolve().parent.parent
COMANDO = RADICE / ".claude" / "commands" / "ciclo-editoriale.md"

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
    for nome in re.findall(r"`(\.claude/agents/[\w.-]+\.md)`", t):
        assert (RADICE / nome).is_file(), nome
    for nome in ["ricercatore-fonti", "redattore", "verificatore-fonti", "secondo-verificatore",
                 "revisore-legale", "editor-seo", "ricercatore-immagini", "controllore-rischio"]:
        assert (RADICE / ".claude" / "agents" / f"{nome}.md").is_file()
    for f in ["strumenti/calcoli.py", "strumenti/controlli.py", "semaforo.md",
              "errori-ricorrenti.md", "registro-articoli.md", "riepiloghi/TEMPLATE.md"]:
        assert f in t or f.startswith("registro") or f.startswith("errori")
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


def test_registri_hanno_solo_le_colonne_previste():
    r = (RADICE / "registro-articoli.md").read_text(encoding="utf-8")
    assert "| slug | titolo | data pubblicazione | ultimo controllo fonti |" in r
    righe_tabella = [x for x in r.splitlines() if x.startswith("|")]
    assert len(righe_tabella) == 2  # intestazione e separatore, nessun dato
    e = (RADICE / "errori-ricorrenti.md").read_text(encoding="utf-8")
    assert e.startswith("#")
