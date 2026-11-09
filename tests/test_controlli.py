import json
import subprocess
import sys
from pathlib import Path

import pytest

from strumenti.controlli import controlla_articolo, link_rotti

RADICE = Path(__file__).resolve().parent.parent

BASE = "parola " * 950 + " Non è consulenza finanziaria."


def codici(testo):
    return [p.codice for p in controlla_articolo(testo)]


def test_articolo_valido_nessun_problema():
    assert controlla_articolo(BASE) == []


def test_testo_vuoto_non_va_in_errore():
    assert "PAROLE_POCHE" in codici("")


def test_disclaimer_maiuscolo_con_accento():
    t = "parola " * 950 + " NON È CONSULENZA FINANZIARIA."
    assert "DISCLAIMER_MANCANTE" not in codici(t)


def test_disclaimer_con_apostrofo_semplice():
    t = "parola " * 950 + " Non e' consulenza finanziaria."
    assert "DISCLAIMER_MANCANTE" not in codici(t)


def test_disclaimer_con_apostrofo_tipografico():
    t = "parola " * 950 + " Non e’ consulenza finanziaria."
    assert "DISCLAIMER_MANCANTE" not in codici(t)


def test_disclaimer_mancante():
    assert "DISCLAIMER_MANCANTE" in codici("parola " * 950)


def test_parole_poche():
    assert "PAROLE_POCHE" in codici("parola " * 850 + " Non è consulenza finanziaria.")


def test_link_amazon_senza_dichiarazione():
    t = BASE + " https://amzn.to/abc"
    assert "AFFILIATO_NON_DICHIARATO" in codici(t)


def test_link_amazon_con_dichiarazione():
    t = BASE + " https://amzn.to/abc Questo è un link di affiliazione: guadagno una commissione."
    assert "affiliati" not in t
    assert "AFFILIATO_NON_DICHIARATO" not in codici(t)


def test_link_amazon_con_dichiarazione_affiliati():
    t = BASE + " https://amzn.to/abc Sono link affiliati."
    assert "AFFILIATO_NON_DICHIARATO" not in codici(t)


def test_link_amzn_eu_senza_dichiarazione():
    assert "AFFILIATO_NON_DICHIARATO" in codici(BASE + " https://amzn.eu/d/abc")


def test_link_amzn_com_senza_dichiarazione():
    assert "AFFILIATO_NON_DICHIARATO" in codici(BASE + " https://amzn.com/dp/abc")


def test_messaggio_affiliato_dice_link_di_affiliazione():
    msg = [p.messaggio for p in controlla_articolo(BASE + " https://amzn.to/abc")
           if p.codice == "AFFILIATO_NON_DICHIARATO"][0]
    assert "link di affiliazione" in msg
    assert "link Amazon" not in msg


def test_disclaimer_con_accento_acuto():
    t = "parola " * 950 + " Non é consulenza finanziaria."
    assert "DISCLAIMER_MANCANTE" not in codici(t)


def test_promessa_di_rendimento():
    t = BASE + " Un rendimento garantito del 7%."
    assert "PROMESSA_RENDIMENTO" in codici(t)


def test_dato_personale_email():
    t = BASE + " scrivimi a mario@example.com"
    assert "DATO_PERSONALE" in codici(t)


def test_dato_personale_telefono():
    t = BASE + " chiamami al +39 333 1234567"
    assert "DATO_PERSONALE" in codici(t)


def test_link_rotti_con_requests_simulato(monkeypatch):
    monkeypatch.setattr("requests.head", lambda url, **k: type("R", (), {"status_code": 404})())
    assert link_rotti("vedi https://esempio.it/x") == ["https://esempio.it/x"]


def test_link_rotti_errore_di_rete_conta_come_rotto(monkeypatch):
    import requests

    def boom(url, **k):
        raise requests.ConnectionError("giù")

    monkeypatch.setattr("requests.head", boom)
    assert link_rotti("vedi https://esempio.it/x") == ["https://esempio.it/x"]


def test_link_rotti_link_funzionante(monkeypatch):
    monkeypatch.setattr("requests.head", lambda url, **k: type("R", (), {"status_code": 200})())
    assert link_rotti("vedi https://esempio.it/x") == []


def finto(stato_head, stato_get=None, chiamate=None):
    """Fake di requests.head/get che registrano le chiamate e NON ignorano i kwargs."""
    def risposta(codice):
        return type("R", (), {"status_code": codice})()

    def head(url, **k):
        if chiamate is not None:
            chiamate.append(("head", url, k))
        return risposta(stato_head)

    def get(url, **k):
        if chiamate is not None:
            chiamate.append(("get", url, k))
        return risposta(stato_get)

    return head, get


@pytest.mark.parametrize("stato", [403, 405, 503])
def test_link_rotti_head_rifiutato_ma_get_200_non_e_rotto(monkeypatch, stato):
    head, get = finto(stato, 200)
    monkeypatch.setattr("requests.head", head)
    monkeypatch.setattr("requests.get", get)
    assert link_rotti("vedi https://esempio.it/x") == []


def test_link_rotti_head_405_e_get_404_e_rotto(monkeypatch):
    head, get = finto(405, 404)
    monkeypatch.setattr("requests.head", head)
    monkeypatch.setattr("requests.get", get)
    assert link_rotti("vedi https://esempio.it/x") == ["https://esempio.it/x"]


def test_link_rotti_head_404_e_rotto_senza_get(monkeypatch):
    chiamate = []
    head, get = finto(404, 200, chiamate)
    monkeypatch.setattr("requests.head", head)
    monkeypatch.setattr("requests.get", get)
    assert link_rotti("vedi https://esempio.it/x") == ["https://esempio.it/x"]
    assert [c[0] for c in chiamate] == ["head"]


def test_link_rotti_passa_timeout_10(monkeypatch):
    chiamate = []
    head, get = finto(405, 200, chiamate)
    monkeypatch.setattr("requests.head", head)
    monkeypatch.setattr("requests.get", get)
    link_rotti("vedi https://esempio.it/x")
    assert [c[0] for c in chiamate] == ["head", "get"]
    assert all(c[2].get("timeout") == 10 for c in chiamate)


def test_link_rotti_get_con_errore_di_rete_e_rotto(monkeypatch):
    import requests

    def boom(url, **k):
        raise requests.ConnectionError("giù")

    head, _ = finto(405, 200)
    monkeypatch.setattr("requests.head", head)
    monkeypatch.setattr("requests.get", boom)
    assert link_rotti("vedi https://esempio.it/x") == ["https://esempio.it/x"]


def lancia(*args):
    return subprocess.run(
        [sys.executable, str(RADICE / "strumenti" / "controlli.py"), *args],
        capture_output=True, text=True, cwd=RADICE,
    )


def test_cli_con_problemi_esce_1(tmp_path):
    f = tmp_path / "x.md"
    f.write_text("poche parole", encoding="utf-8")
    r = lancia(str(f))
    assert r.returncode == 1
    assert "PAROLE_POCHE" in [p["codice"] for p in json.loads(r.stdout)]


def test_cli_senza_problemi_esce_0(tmp_path):
    f = tmp_path / "x.md"
    f.write_text(BASE, encoding="utf-8")
    r = lancia(str(f))
    assert r.returncode == 0
    assert json.loads(r.stdout) == []


def test_cli_file_mancante_esce_2(tmp_path):
    r = lancia(str(tmp_path / "non_esiste.md"))
    assert r.returncode == 2
    assert "Uso" in r.stderr


def test_cli_senza_argomenti_esce_2():
    assert lancia().returncode == 2


def test_cli_file_non_utf8_esce_2(tmp_path):
    f = tmp_path / "x.md"
    f.write_bytes("caffè".encode("latin-1"))
    r = lancia(str(f))
    assert r.returncode == 2
    assert "UTF-8" in r.stderr
    assert "Traceback" not in r.stderr


def test_cli_link_irraggiungibile_segnala_link_rotto(tmp_path):
    f = tmp_path / "x.md"
    f.write_text(BASE + " vedi http://dominio-che-non-esiste.invalid/x", encoding="utf-8")
    r = lancia(str(f), "--link")
    assert r.returncode == 1
    problemi = json.loads(r.stdout)
    assert "LINK_ROTTO" in [p["codice"] for p in problemi]


def _articolo_con_n_parole(n):
    corpo = "Non è consulenza finanziaria."  # 4 parole
    return "parola " * (n - 4) + corpo


def test_cli_confine_899_parole_segnala(tmp_path):
    f = tmp_path / "x.md"
    f.write_text(_articolo_con_n_parole(899), encoding="utf-8")
    r = lancia(str(f))
    assert r.returncode == 1
    assert "PAROLE_POCHE" in [p["codice"] for p in json.loads(r.stdout)]


def test_cli_confine_900_parole_ok(tmp_path):
    f = tmp_path / "x.md"
    f.write_text(_articolo_con_n_parole(900), encoding="utf-8")
    r = lancia(str(f))
    assert r.returncode == 0
    assert json.loads(r.stdout) == []


def test_controlli_offline_funzionano_senza_requests():
    codice = (
        "import sys; sys.modules['requests'] = None; "
        "from strumenti.controlli import controlla_articolo; "
        "print(len(controlla_articolo('x')))"
    )
    r = subprocess.run([sys.executable, "-c", codice], capture_output=True, text=True, cwd=RADICE)
    assert r.returncode == 0, r.stderr


# --- conteggio parole: esclude front-matter e URL ---

def _conta_poche(testo):
    return [p for p in controlla_articolo(testo) if p.codice == "PAROLE_POCHE"]


def test_conteggio_esclude_il_front_matter():
    fm = "---\ntitolo: T\nmeta_description: " + "descrizione " * 100 + "\nfonti:\n  - https://a.it\n---\n"
    corpo = "parola " * 880 + " Non è consulenza finanziaria."
    assert _conta_poche(fm + corpo)  # 880 parole di corpo: poche, anche se con l'intestazione sarebbero > 900
    assert not _conta_poche(fm + "parola " * 950 + " Non è consulenza finanziaria.")


def test_conteggio_esclude_gli_url():
    url = " ".join(f"https://esempio.it/p{i}" for i in range(100))
    assert _conta_poche("parola " * 850 + url + " Non è consulenza finanziaria.")


def test_conteggio_senza_front_matter_resta_uguale():
    assert not _conta_poche(BASE)


# --- HTML pericoloso, CRLF e BOM ---

@pytest.mark.parametrize("frammento", [
    "<script>alert(1)</script>", "<SCRIPT src=x>", "< iframe src=x>", "<iframe src=x></iframe>",
    '<a href="x" onclick="f()">x</a>', "<img src=x onerror=alert(1)>", "[x](javascript:alert(1))",
    "JavaScript:alert(1)",
])
def test_html_pericoloso(frammento):
    assert "HTML_PERICOLOSO" in codici(BASE + " " + frammento)


def test_html_innocuo_non_segnalato():
    assert "HTML_PERICOLOSO" not in codici(BASE + " Un testo con a < b e c > d, e la parola online = vero.")


def test_conteggio_front_matter_crlf():
    fm = "---\r\ntitolo: T\r\nmeta: " + "descrizione " * 100 + "\r\n---\r\n"
    assert _conta_poche(fm + "parola " * 880 + " Non è consulenza finanziaria.")
    assert not _conta_poche(fm + "parola " * 950 + " Non è consulenza finanziaria.")


def test_conteggio_front_matter_con_bom():
    fm = "﻿---\ntitolo: T\nmeta: " + "descrizione " * 100 + "\n---\n"
    assert _conta_poche(fm + "parola " * 880 + " Non è consulenza finanziaria.")
