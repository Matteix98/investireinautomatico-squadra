"""Fixture condivise: mock di requests.post (nessuna rete) e variabili WP finte."""
import pytest

import requests

SITO_FINTO = "https://sito-finto.example"
UTENTE_FINTO = "utente-finto"
PASSWORD_FINTA = "password-finta-0000"


class RispostaFinta:
    def __init__(self, status_code=200, corpo=None, testo=""):
        self.status_code = status_code
        self._corpo = corpo if corpo is not None else {}
        self.text = testo

    def json(self):
        return self._corpo


class PostFinto:
    """Sostituisce requests.post: registra le chiamate e restituisce una risposta fissa."""

    def __init__(self, risposta=None):
        # Senza risposta fissa, simula WordPress: restituisce lo stato richiesto.
        self.risposta = risposta
        self.calls = 0
        self.last_url = None
        self.last_json = None
        self.last_kwargs = None
        self.payloads = []

    def __call__(self, url, **kwargs):
        self.calls += 1
        self.last_url = url
        self.last_json = kwargs.get("json")
        self.last_kwargs = kwargs
        self.payloads.append(self.last_json)
        if self.risposta is not None:
            return self.risposta
        return RispostaFinta(201, {"id": 42, "status": self.last_json["status"]})


@pytest.fixture
def env_wp(monkeypatch):
    monkeypatch.setenv("WP_SITE", SITO_FINTO)
    monkeypatch.setenv("WP_USER", UTENTE_FINTO)
    monkeypatch.setenv("WP_APP_PASSWORD", PASSWORD_FINTA)
    monkeypatch.delenv("DRY_RUN", raising=False)


@pytest.fixture
def mock_post(monkeypatch):
    finto = PostFinto()
    monkeypatch.setattr(requests, "post", finto)
    return finto


@pytest.fixture
def mock_post_401(monkeypatch):
    finto = PostFinto(RispostaFinta(401, {"code": "rest_cannot_create"}, "non autorizzato"))
    monkeypatch.setattr(requests, "post", finto)
    return finto
