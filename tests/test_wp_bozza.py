import pytest
import requests

from strumenti.wp_bozza import programma, salva_bozza
from tests.conftest import PASSWORD_FINTA, SITO_FINTO, UTENTE_FINTO, PostFinto, RispostaFinta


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


def test_risposta_401_ferma_tutto(mock_post_401, env_wp):
    with pytest.raises(RuntimeError) as e:
        salva_bozza("T", "<p>x</p>", 3)
    assert "401" in str(e.value)


def test_errore_non_espone_credenziali(mock_post_401, env_wp):
    with pytest.raises(RuntimeError) as e:
        salva_bozza("T", "<p>x</p>", 3)
    messaggio = str(e.value) + repr(e.value)
    assert PASSWORD_FINTA not in messaggio
    assert UTENTE_FINTO not in messaggio


def test_errore_di_rete_non_espone_credenziali(env_wp, monkeypatch):
    def esplode(url, **kwargs):
        raise requests.ConnectionError(f"boom {kwargs['auth'][1]}")

    monkeypatch.setattr(requests, "post", esplode)
    with pytest.raises(RuntimeError) as e:
        salva_bozza("T", "<p>x</p>", 3)
    assert PASSWORD_FINTA not in str(e.value) + repr(e.value)
    assert e.value.__cause__ is None
    assert e.value.__suppress_context__


def test_redirect_non_seguiti_e_trattati_come_errore(env_wp, monkeypatch):
    finto = PostFinto(RispostaFinta(301, {}))
    monkeypatch.setattr(requests, "post", finto)
    with pytest.raises(RuntimeError):
        salva_bozza("T", "<p>x</p>", 3)
    assert finto.last_kwargs["allow_redirects"] is False


def test_risposta_senza_id(env_wp, monkeypatch):
    monkeypatch.setattr(requests, "post", PostFinto(RispostaFinta(201, {})))
    with pytest.raises(RuntimeError):
        salva_bozza("T", "<p>x</p>", 3)


def test_programma_senza_approvazione_non_fa_richieste(mock_post, env_wp):
    with pytest.raises(PermissionError):
        programma(42, "2026-11-17T07:00:00", approvato=False)
    assert mock_post.calls == 0


def test_programma_approvato_imposta_future_e_data(mock_post, env_wp):
    assert programma(42, "2026-11-17T07:00:00", approvato=True) is None
    assert mock_post.last_url == SITO_FINTO + "/wp-json/wp/v2/posts/42"
    assert mock_post.last_json == {"status": "future", "date": "2026-11-17T07:00:00"}


def test_programma_approvato_deve_essere_true_esatto(mock_post, env_wp):
    with pytest.raises(PermissionError):
        programma(42, "2026-11-17T07:00:00", approvato="si")
    assert mock_post.calls == 0


def test_programma_data_non_valida(mock_post, env_wp):
    with pytest.raises(ValueError):
        programma(42, "domani", approvato=True)
    assert mock_post.calls == 0


def test_programma_errore_http(mock_post_401, env_wp):
    with pytest.raises(RuntimeError) as e:
        programma(42, "2026-11-17T07:00:00", approvato=True)
    assert "401" in str(e.value)
    assert PASSWORD_FINTA not in str(e.value)


def test_dry_run_non_fa_richieste(mock_post, env_wp, monkeypatch):
    monkeypatch.setenv("DRY_RUN", "1")
    assert salva_bozza("T", "<p>x</p>", 3) == -1
    assert mock_post.calls == 0


def test_dry_run_programma_non_fa_richieste(mock_post, env_wp, monkeypatch):
    monkeypatch.setenv("DRY_RUN", "1")
    assert programma(42, "2026-11-17T07:00:00", approvato=True) is None
    assert mock_post.calls == 0


def test_dry_run_programma_senza_approvazione_resta_vietato(mock_post, env_wp, monkeypatch):
    monkeypatch.setenv("DRY_RUN", "1")
    with pytest.raises(PermissionError):
        programma(42, "2026-11-17T07:00:00", approvato=False)


def test_nessuno_stato_publish_nel_modulo():
    from pathlib import Path

    sorgente = (Path(__file__).resolve().parent.parent / "strumenti" / "wp_bozza.py").read_text(encoding="utf-8")
    assert "publish" not in sorgente
