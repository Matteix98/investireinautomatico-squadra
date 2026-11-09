"""Salvataggio di bozze su WordPress via REST. Lo strumento non mette mai online un articolo.

Variabili d'ambiente: WP_SITE, WP_USER, WP_APP_PASSWORD (password applicazione), DRY_RUN=1.
Con DRY_RUN=1 non parte nessuna richiesta.
Le credenziali non vengono mai stampate, registrate o inserite nei messaggi d'errore.
"""
import os
from datetime import datetime

import requests

TIMEOUT = 30
VARIABILI = ("WP_SITE", "WP_USER", "WP_APP_PASSWORD")


def _dry_run():
    return os.environ.get("DRY_RUN") == "1"


def _credenziali():
    valori = {nome: os.environ.get(nome, "").strip() for nome in VARIABILI}
    mancanti = [nome for nome, v in valori.items() if not v]
    if mancanti:
        raise RuntimeError("Variabili d'ambiente mancanti: " + ", ".join(mancanti))
    sito = valori["WP_SITE"].rstrip("/")
    if not sito.startswith(("https://", "http://")):
        raise RuntimeError("WP_SITE deve iniziare con https:// o http://")
    return sito, (valori["WP_USER"], valori["WP_APP_PASSWORD"])


def _invia(url, auth, corpo):
    """POST con autenticazione base; ogni errore diventa RuntimeError senza dati sensibili."""
    try:
        risposta = requests.post(
            url, json=corpo, auth=auth, timeout=TIMEOUT, allow_redirects=False
        )
    except requests.RequestException as errore:
        raise RuntimeError(f"Richiesta a WordPress non riuscita ({type(errore).__name__})") from None
    if not 200 <= risposta.status_code < 300:
        raise RuntimeError(f"WordPress ha risposto con codice {risposta.status_code}")
    return risposta


def salva_bozza(titolo: str, html: str, categoria_id: int) -> int:
    """Crea un articolo con stato draft e ne restituisce l'id (-1 con DRY_RUN=1)."""
    if _dry_run():
        return -1
    sito, auth = _credenziali()
    corpo = {
        "title": titolo,
        "content": html,
        "status": "draft",
        "categories": [categoria_id],
    }
    risposta = _invia(f"{sito}/wp-json/wp/v2/posts", auth, corpo)
    try:
        post_id = risposta.json()["id"]
    except (ValueError, KeyError, TypeError):
        raise RuntimeError("Risposta di WordPress senza id dell'articolo") from None
    return int(post_id)


def programma(post_id: int, data_iso: str, approvato: bool) -> None:
    """Programma una bozza gia' esistente. Richiede l'approvazione esplicita (approvato is True)."""
    if approvato is not True:
        raise PermissionError("Programmazione non approvata: nessuna richiesta inviata")
    datetime.fromisoformat(data_iso)  # ValueError se la data non e' valida
    if _dry_run():
        return None
    sito, auth = _credenziali()
    _invia(
        f"{sito}/wp-json/wp/v2/posts/{int(post_id)}",
        auth,
        {"status": "future", "date": data_iso},
    )
    return None
