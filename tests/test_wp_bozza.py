from datetime import datetime, timedelta, timezone

import pytest
import requests

from strumenti.wp_bozza import programma, salva_bozza
from tests.conftest import PASSWORD_FINTA, SITO_FINTO, UTENTE_FINTO, PostFinto, RispostaFinta


def futura(minuti=60, ore_offset=1):
    """Data ISO con offset esplicito, calcolata rispetto a 'ora'."""
    fuso = timezone(timedelta(hours=ore_offset))
    ora = datetime.now(timezone.utc) + timedelta(minutes=minuti)
    return ora.astimezone(fuso).replace(microsecond=0).isoformat()


def installa(monkeypatch, risposta):
    finto = PostFinto(risposta)
    monkeypatch.setattr(requests, "post", finto)
    return finto


# --- salva_bozza: comportamento base ---

def test_salva_bozza_invia_sempre_draft(mock_post, env_wp):
    assert salva_bozza("T", "<p>x</p>", 3) == 42
    assert mock_post.last_json["status"] == "draft"
    assert mock_post.last_json["title"] == "T"
    assert mock_post.last_json["content"] == "<p>x</p>"
    assert mock_post.last_json["categories"] == [3]
    assert mock_post.last_url == SITO_FINTO + "/wp-json/wp/v2/posts"
    assert mock_post.last_kwargs["auth"] == (UTENTE_FINTO, PASSWORD_FINTA)


def test_sito_con_slash_finale(mock_post, env_wp, monkeypatch):
    monkeypatch.setenv("WP_SITE", SITO_FINTO + "/")
    salva_bozza("T", "<p>x</p>", 3)
    assert mock_post.last_url == SITO_FINTO + "/wp-json/wp/v2/posts"


@pytest.mark.parametrize("variabile", ["WP_SITE", "WP_USER", "WP_APP_PASSWORD"])
def test_credenziali_mancanti(variabile, mock_post, env_wp, monkeypatch):
    monkeypatch.delenv(variabile, raising=False)
    with pytest.raises(RuntimeError):
        salva_bozza("T", "<p>x</p>", 3)
    assert mock_post.calls == 0


# --- errori ed esposizione dei segreti ---

def test_risposta_401_ferma_tutto(mock_post_401, env_wp):
    with pytest.raises(RuntimeError) as e:
        salva_bozza("T", "<p>x</p>", 3)
    assert "401" in str(e.value)


def test_errore_non_espone_credenziali_ne_corpo(env_wp, monkeypatch):
    segreto = "SEGRETO-NEL-CORPO"
    for risposta in (
        RispostaFinta(401, {"detail": segreto}, f"{segreto} {PASSWORD_FINTA} {UTENTE_FINTO}"),
        RispostaFinta(201, {"id": 42, "status": "publish", "extra": segreto}, segreto),
    ):
        installa(monkeypatch, risposta)
        with pytest.raises(RuntimeError) as e:
            salva_bozza("T", "<p>x</p>", 3)
        messaggio = str(e.value) + repr(e.value) + repr(e.value.args)
        for valore in (segreto, PASSWORD_FINTA, UTENTE_FINTO):
            assert valore not in messaggio


def test_errore_di_rete_non_espone_credenziali(env_wp, monkeypatch):
    def esplode(url, **kwargs):
        raise requests.ConnectionError(f"boom {kwargs['auth'][1]}")

    monkeypatch.setattr(requests, "post", esplode)
    with pytest.raises(RuntimeError) as e:
        salva_bozza("T", "<p>x</p>", 3)
    assert PASSWORD_FINTA not in str(e.value) + repr(e.value)
    assert e.value.__cause__ is None
    assert e.value.__suppress_context__


def test_password_non_latin1_non_trapela(mock_post, env_wp, monkeypatch):
    password = "pass’word-finta"
    monkeypatch.setenv("WP_APP_PASSWORD", password)
    with pytest.raises(RuntimeError) as e:
        salva_bozza("T", "<p>x</p>", 3)
    assert password not in str(e.value) + repr(e.value) + repr(e.value.args)
    assert e.value.__cause__ is None


def test_unicode_error_dalla_libreria_non_trapela(env_wp, monkeypatch):
    def esplode(url, **kwargs):
        raise UnicodeEncodeError("latin-1", kwargs["auth"][1], 0, 1, "non codificabile")

    monkeypatch.setattr(requests, "post", esplode)
    with pytest.raises(RuntimeError) as e:
        salva_bozza("T", "<p>x</p>", 3)
    assert PASSWORD_FINTA not in str(e.value) + repr(e.value) + repr(e.value.args)
    assert e.value.__cause__ is None


def test_redirect_non_seguiti_e_trattati_come_errore(env_wp, monkeypatch):
    finto = installa(monkeypatch, RispostaFinta(301, {}))
    with pytest.raises(RuntimeError):
        salva_bozza("T", "<p>x</p>", 3)
    assert finto.last_kwargs["allow_redirects"] is False


def test_risposta_senza_id(env_wp, monkeypatch):
    installa(monkeypatch, RispostaFinta(201, {"status": "draft"}))
    with pytest.raises(RuntimeError):
        salva_bozza("T", "<p>x</p>", 3)


@pytest.mark.parametrize("identificativo", [0, -5, "abc", None, True])
def test_id_risposta_non_valido(identificativo, env_wp, monkeypatch):
    installa(monkeypatch, RispostaFinta(201, {"id": identificativo, "status": "draft"}))
    with pytest.raises(RuntimeError):
        salva_bozza("T", "<p>x</p>", 3)


def test_risposta_non_json(env_wp, monkeypatch):
    class NonJson(RispostaFinta):
        def json(self):
            raise ValueError("non e' json")

    installa(monkeypatch, NonJson(201, {}, "<html>"))
    with pytest.raises(RuntimeError):
        salva_bozza("T", "<p>x</p>", 3)
    installa(monkeypatch, NonJson(200, {}, "<html>"))
    with pytest.raises(RuntimeError):
        programma(42, futura(), approvato=True)


def test_risposta_json_non_oggetto(env_wp, monkeypatch):
    installa(monkeypatch, RispostaFinta(201, [1, 2]))
    with pytest.raises(RuntimeError):
        salva_bozza("T", "<p>x</p>", 3)


# --- C1: mai pubblicare ---

@pytest.mark.parametrize("stato", ["publish", "pending", "private", None])
def test_salva_bozza_stato_diverso_da_draft_e_errore(stato, env_wp, monkeypatch):
    installa(monkeypatch, RispostaFinta(201, {"id": 42, "status": stato}))
    with pytest.raises(RuntimeError):
        salva_bozza("T", "<p>x</p>", 3)


@pytest.mark.parametrize("stato", ["publish", "draft", "pending", None])
def test_programma_stato_diverso_da_future_e_errore(stato, env_wp, monkeypatch):
    installa(monkeypatch, RispostaFinta(200, {"id": 42, "status": stato}))
    with pytest.raises(RuntimeError):
        programma(42, futura(), approvato=True)


def test_programma_senza_approvazione_non_fa_richieste(mock_post, env_wp):
    with pytest.raises(PermissionError):
        programma(42, futura(), approvato=False)
    assert mock_post.calls == 0


def test_programma_approvato_deve_essere_true_esatto(mock_post, env_wp):
    with pytest.raises(PermissionError):
        programma(42, futura(), approvato="si")
    assert mock_post.calls == 0


def test_programma_approvato_imposta_future_e_data(mock_post, env_wp):
    data = futura()
    assert programma(42, data, approvato=True) is None
    assert mock_post.last_url == SITO_FINTO + "/wp-json/wp/v2/posts/42"
    assert mock_post.last_json == {"status": "future", "date": data}


def test_programma_data_senza_offset_rifiutata(mock_post, env_wp):
    senza_offset = (datetime.now() + timedelta(hours=2)).replace(microsecond=0).isoformat()
    with pytest.raises(ValueError) as e:
        programma(42, senza_offset, approvato=True)
    assert "offset" in str(e.value)
    assert mock_post.calls == 0


@pytest.mark.parametrize("data", ["domani", "", "2026-13-45T99:00:00+01:00"])
def test_programma_data_non_valida(data, mock_post, env_wp):
    with pytest.raises(ValueError):
        programma(42, data, approvato=True)
    assert mock_post.calls == 0


def test_programma_data_passata_rifiutata(mock_post, env_wp):
    with pytest.raises(ValueError):
        programma(42, futura(minuti=-60), approvato=True)
    assert mock_post.calls == 0


def test_programma_data_troppo_vicina_rifiutata(mock_post, env_wp):
    with pytest.raises(ValueError):
        programma(42, futura(minuti=5), approvato=True)
    assert mock_post.calls == 0


def test_programma_data_oltre_dieci_minuti_accettata(mock_post, env_wp):
    programma(42, futura(minuti=15), approvato=True)
    assert mock_post.calls == 1


def test_programma_offset_diversi_confrontati_in_utc(mock_post, env_wp):
    programma(42, futura(minuti=60, ore_offset=-8), approvato=True)
    assert mock_post.calls == 1
    with pytest.raises(ValueError):
        programma(42, futura(minuti=5, ore_offset=9), approvato=True)


@pytest.mark.parametrize("post_id", [0, -1, True, "42", None])
def test_programma_post_id_non_valido(post_id, mock_post, env_wp):
    with pytest.raises(ValueError):
        programma(post_id, futura(), approvato=True)
    assert mock_post.calls == 0


def test_programma_errore_http(mock_post_401, env_wp):
    with pytest.raises(RuntimeError) as e:
        programma(42, futura(), approvato=True)
    assert "401" in str(e.value)
    assert PASSWORD_FINTA not in str(e.value)


def test_nessuna_richiesta_ha_stato_diverso_da_draft_o_future(mock_post, env_wp):
    salva_bozza("T", "<p>x</p>", 3)
    programma(42, futura(), approvato=True)
    assert [p["status"] for p in mock_post.payloads] == ["draft", "future"]
    assert all(p["status"] in ("draft", "future") for p in mock_post.payloads)


# --- DRY_RUN ---

def test_dry_run_non_fa_richieste(mock_post, env_wp, monkeypatch):
    monkeypatch.setenv("DRY_RUN", "1")
    assert salva_bozza("T", "<p>x</p>", 3) == -1
    assert mock_post.calls == 0


def test_dry_run_programma_non_fa_richieste(mock_post, env_wp, monkeypatch):
    monkeypatch.setenv("DRY_RUN", "1")
    assert programma(42, futura(), approvato=True) is None
    assert mock_post.calls == 0


def test_dry_run_programma_senza_approvazione_resta_vietato(mock_post, env_wp, monkeypatch):
    monkeypatch.setenv("DRY_RUN", "1")
    with pytest.raises(PermissionError):
        programma(42, futura(), approvato=False)


# --- I1: validazione di WP_SITE ---

@pytest.mark.parametrize(
    "sito",
    [
        "http://sito-finto.example",
        "https://",
        "https:///percorso",
        "https://utente:segreto@sito-finto.example",
        "https://utente@sito-finto.example",
        "https://sito-finto.example?x=1",
        "https://sito-finto.example#frammento",
        "ftp://sito-finto.example",
        "sito-finto.example",
        "http://localhost.example.com",
        "https://[::1",
    ],
)
def test_wp_site_non_valido(sito, mock_post, env_wp, monkeypatch):
    monkeypatch.setenv("WP_SITE", sito)
    with pytest.raises(ValueError) as e:
        salva_bozza("T", "<p>x</p>", 3)
    assert sito not in str(e.value) + repr(e.value)
    assert "segreto" not in str(e.value)
    assert mock_post.calls == 0


@pytest.mark.parametrize(
    "sito",
    ["http://localhost:8080", "http://127.0.0.1", "http://blog.localhost", "https://sito-finto.example/blog/"],
)
def test_wp_site_valido(sito, mock_post, env_wp, monkeypatch):
    monkeypatch.setenv("WP_SITE", sito)
    assert salva_bozza("T", "<p>x</p>", 3) == 42
    assert mock_post.last_url == sito.rstrip("/") + "/wp-json/wp/v2/posts"


# --- I3: validazione degli argomenti ---

@pytest.mark.parametrize("titolo,html", [("", "<p>x</p>"), ("   ", "<p>x</p>"), ("T", ""), ("T", " \n ")])
def test_titolo_o_html_vuoti(titolo, html, mock_post, env_wp):
    with pytest.raises(ValueError):
        salva_bozza(titolo, html, 3)
    assert mock_post.calls == 0


@pytest.mark.parametrize("categoria", [0, -1, True, "3", None, 3.0])
def test_categoria_non_valida(categoria, mock_post, env_wp):
    with pytest.raises(ValueError):
        salva_bozza("T", "<p>x</p>", categoria)
    assert mock_post.calls == 0


# --- Markdown -> HTML e riga di comando ---

import subprocess
import sys
from pathlib import Path

from strumenti.wp_bozza import main, markdown_in_html

BOZZA = "---\ntitolo: T\nfonti:\n  - https://fonte.it\n---\n# Titolo\n\nUn **testo** di prova.\n\n## Sezione\n\n- uno\n- due\n"


def test_markdown_in_html_toglie_front_matter_e_converte():
    html = markdown_in_html(BOZZA)
    assert "fonte.it" not in html and "titolo: T" not in html
    assert "<strong>testo</strong>" in html and "<h2>Sezione</h2>" in html and "<li>uno</li>" in html


def test_cli_salva_invia_html_come_bozza(mock_post, env_wp, tmp_path, capsys):
    f = tmp_path / "b.md"
    f.write_text(BOZZA, encoding="utf-8")
    assert main(["salva", "--titolo", "Il titolo", "--file", str(f), "--categoria", "3"]) == 0
    assert mock_post.last_json["status"] == "draft"
    assert "<strong>testo</strong>" in mock_post.last_json["content"]
    assert "42" in capsys.readouterr().out


def test_cli_salva_file_mancante(mock_post, env_wp, capsys):
    assert main(["salva", "--titolo", "T", "--file", "non-esiste.md", "--categoria", "3"]) != 0
    assert mock_post.calls == 0
    assert capsys.readouterr().err


def test_cli_programma_senza_approvo_rifiuta_in_italiano(mock_post, env_wp, capsys):
    assert main(["programma", "--id", "5", "--data", futura()]) != 0
    assert mock_post.calls == 0
    assert "approv" in capsys.readouterr().err.lower()


def test_cli_programma_con_approvo(mock_post, env_wp):
    assert main(["programma", "--id", "5", "--data", futura(), "--approvo"]) == 0
    assert mock_post.last_json["status"] == "future"
    assert mock_post.last_url.endswith("/posts/5")


def test_cli_dry_run_nessuna_richiesta(mock_post, env_wp, monkeypatch, tmp_path, capsys):
    monkeypatch.setenv("DRY_RUN", "1")
    f = tmp_path / "b.md"
    f.write_text(BOZZA, encoding="utf-8")
    assert main(["salva", "--titolo", "T", "--file", str(f), "--categoria", "3"]) == 0
    assert main(["programma", "--id", "5", "--data", futura(), "--approvo"]) == 0
    assert mock_post.calls == 0


def test_cli_come_modulo_senza_approvo_non_parte_nessuna_richiesta():
    radice = Path(__file__).resolve().parent.parent
    r = subprocess.run([sys.executable, "strumenti/wp_bozza.py", "programma", "--id", "1",
                        "--data", futura()], cwd=radice, capture_output=True, text=True,
                       env={"PATH": "/usr/bin:/bin", "PYTHONPATH": str(radice)})
    assert r.returncode != 0 and "approv" in r.stderr.lower()


# --- sicurezza della conversione, H1, BOM, CRLF, tabelle ---

def test_html_grezzo_viene_neutralizzato():
    html = markdown_in_html("# T\n\nCiao <script>alert(1)</script> e <img src=x onerror=alert(1)> fine.\n")
    assert "<script" not in html and "<img" not in html
    assert "&lt;script&gt;" in html


def test_link_con_schemi_pericolosi_restano_solo_testo():
    md = ("# T\n\n[x](javascript:alert(1)) [y](JaVaScRiPt:alert(1)) [z](data:text/html;base64,AAA) "
          "[w](vbscript:x) ![i](javascript:alert(1)) [ok](https://esempio.it) [m](mailto:a@b.it)\n")
    html = markdown_in_html(md)
    assert "javascript" not in html.lower() and "data:text" not in html and "vbscript" not in html
    assert ">x<" not in html or "href" not in html.split(">x<")[0][-40:]
    assert 'href="https://esempio.it"' in html and 'href="mailto:a@b.it"' in html
    assert "x" in html and "y" in html


def test_link_con_schema_offuscato_con_entita():
    html = markdown_in_html("# T\n\n[x](&#106;avascript:alert(1))\n")
    assert "avascript" not in html


def test_blockquote_resta_valido():
    assert "<blockquote>" in markdown_in_html("# T\n\n> citazione\n")


def test_primo_h1_viene_tolto_dal_corpo():
    html = markdown_in_html("---\ntitolo: T\n---\n# Il titolo\n\nTesto.\n\n## Sezione\n")
    assert "Il titolo" not in html and "<h1>" not in html
    assert "<h2>Sezione</h2>" in html and "Testo." in html


def test_front_matter_crlf_e_bom():
    md = "﻿---\r\ntitolo: T\r\nfonti:\r\n  - https://fonte.it\r\n---\r\n# T\r\n\r\nCorpo.\r\n"
    html = markdown_in_html(md)
    assert "fonte.it" not in html and "titolo" not in html and "Corpo." in html


def test_tabelle_markdown():
    html = markdown_in_html("# T\n\n| a | b |\n|---|---|\n| 1 | 2 |\n")
    assert "<table>" in html
