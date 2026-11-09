from pathlib import Path

from tests.helpers import leggi_frontmatter

RADICE = Path(__file__).resolve().parent.parent
AGENTI = RADICE / ".claude" / "agents"

NOMI = {"ricercatore-fonti", "redattore", "verificatore-fonti", "secondo-verificatore",
        "revisore-legale", "editor-seo", "ricercatore-immagini", "controllore-rischio",
        "guardiano-sito"}


def leggi(nome):
    return (AGENTI / f"{nome}.md").read_text(encoding="utf-8")


def test_nove_agenti_con_frontmatter_valido():
    trovati = set()
    for f in AGENTI.glob("*.md"):
        meta = leggi_frontmatter(f)
        assert meta["name"] == f.stem
        assert meta["description"] and meta["tools"]
        trovati.add(f.stem)
    assert trovati == NOMI


def test_redattore_usa_solo_la_scheda_fonti():
    t = leggi("redattore")
    assert "schede-fonti" in t
    assert "errori-ricorrenti.md" in t
    assert "[DA VERIFICARE]" in t
    assert "fine mese" in t


def test_fonti_ammesse_elenca_i_domini_ufficiali():
    t = (RADICE / "fonti-ammesse.md").read_text(encoding="utf-8")
    for dominio in ["agenziaentrate.gov.it", "normattiva.it", "gazzettaufficiale.it",
                    "consob.it", "bancaditalia.it", "istat.it", "mef.gov.it",
                    "ecb.europa.eu", "KID", "factsheet"]:
        assert dominio in t


def test_agenti_di_ricerca_e_verifica_leggono_fonti_ammesse():
    for nome in ["ricercatore-fonti", "verificatore-fonti", "secondo-verificatore"]:
        assert "fonti-ammesse.md" in leggi(nome)


def test_ricercatore_scrive_la_scheda():
    t = leggi("ricercatore-fonti")
    assert "schede-fonti/" in t
    assert "frase esatta" in t


def test_verificatori_indipendenti_e_fonte_irraggiungibile():
    v1 = leggi("verificatore-fonti")
    assert "riepiloghi/" in v1 and "-verifica-1.md" in v1
    assert "non verificabile" in v1
    v2 = leggi("secondo-verificatore")
    assert "-verifica-2.md" in v2
    assert "verifica-1" in v2 and "non leggere" in v2.lower()


def test_controllore_rischio():
    t = leggi("controllore-rischio")
    meta = leggi_frontmatter(AGENTI / "controllore-rischio.md")
    assert meta["tools"] == "Read, Write"
    for parola in ["semaforo.md", "controlli.py", "calcoli.py", "riepiloghi/"]:
        assert parola in t


def tools_di(nome):
    meta = leggi_frontmatter(AGENTI / f"{nome}.md")
    return {t.strip() for t in meta["tools"].split(",")}


def test_verificatori_non_modificano_la_bozza():
    assert "Edit" not in tools_di("verificatore-fonti")
    assert "Edit" not in tools_di("secondo-verificatore")
    assert "Write" in tools_di("secondo-verificatore")


def test_indipendenza_dei_verificatori():
    v2 = leggi("secondo-verificatore")
    assert "Non leggere `riepiloghi/<slug>-verifica-1.md`" in v2
    assert "in parallelo" not in v2
    assert "non vede il giudizio del primo" in v2
    v1 = leggi("verificatore-fonti")
    assert "verifica-2" not in v1
    assert "Correggi nella bozza" not in v1


def test_nessun_agente_con_tool_mcp_o_wordpress():
    for nome in NOMI:
        for t in tools_di(nome):
            assert not t.startswith("mcp__"), (nome, t)
            assert "wordpress" not in t.lower() and "wp_bozza" not in t.lower(), (nome, t)


def test_redattore_ha_solo_read_e_write():
    assert tools_di("redattore") == {"Read", "Write"}


def test_redattore_toglie_i_dati_fiscali_fuori_scheda():
    t = leggi("redattore")
    assert "aliquote, norme, scadenze" in t and "si TOGLIE" in t
    assert "stesso slug" in t


def test_ricercatore_slug_e_date():
    t = leggi("ricercatore-fonti")
    assert "stesso slug" in t
    assert "data della fonte e la data odierna" in t
    assert "aggiornata ad oggi" not in t


def test_controllore_rosso_se_manca_una_verifica():
    t = leggi("controllore-rischio")
    assert "Se manca `riepiloghi/<slug>-verifica-1.md` o `riepiloghi/<slug>-verifica-2.md`" in t
    assert "rosso" in t and "non pubblicabile" in t
