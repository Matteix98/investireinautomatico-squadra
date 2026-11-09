import json
import subprocess
import sys
from pathlib import Path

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
    t = BASE + " https://amzn.to/abc Link di affiliazione: guadagno una commissione, sono link affiliati."
    assert "AFFILIATO_NON_DICHIARATO" not in codici(t)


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
