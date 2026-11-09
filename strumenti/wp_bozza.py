"""Salvataggio di bozze su WordPress via REST. Lo strumento non mette mai online un articolo.

Variabili d'ambiente: WP_SITE, WP_USER, WP_APP_PASSWORD (password applicazione), DRY_RUN=1.
Con DRY_RUN=1 non parte nessuna richiesta.
Le credenziali non vengono mai stampate, registrate o inserite nei messaggi d'errore.

Contratto di `programma`: `approvato=True` e' una dichiarazione del chiamante. Questo modulo
non puo' verificare che una persona abbia detto "si": la prova dell'approvazione umana sta
nell'orchestratore, che deve passare True solo dopo un'approvazione esplicita.
Come ulteriore difesa, `programma` richiede una data con offset esplicito, lontana almeno
10 minuti nel futuro, e controlla che WordPress risponda con stato "future" (mai "publish").
"""
import argparse
import html as html_lib
import os
import re
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path
from urllib.parse import urlparse

import requests

TIMEOUT = 30
VARIABILI = ("WP_SITE", "WP_USER", "WP_APP_PASSWORD")
MARGINE_MINIMO = timedelta(minutes=10)


def _dry_run():
    return os.environ.get("DRY_RUN") == "1"


def _intero_positivo(valore):
    return isinstance(valore, int) and not isinstance(valore, bool) and valore > 0


def _sito_valido(valore):
    """Restituisce l'URL normalizzato oppure solleva ValueError senza ripetere il valore."""
    errore = ValueError(
        "WP_SITE non valido: serve un indirizzo https con dominio, senza credenziali, "
        "parametri o frammenti (http solo per localhost)"
    )
    try:
        url = urlparse(valore)
        host = url.hostname
        if url.username is not None or url.password is not None or "@" in url.netloc:
            raise errore
    except ValueError:
        raise errore from None
    if not host or url.query or url.fragment or url.params:
        raise errore
    locale = host in ("localhost", "127.0.0.1") or host.endswith(".localhost")
    if url.scheme == "https" or (url.scheme == "http" and locale):
        return valore.rstrip("/")
    raise errore


def _credenziali():
    valori = {nome: os.environ.get(nome, "").strip() for nome in VARIABILI}
    mancanti = [nome for nome, v in valori.items() if not v]
    if mancanti:
        raise RuntimeError("Variabili d'ambiente mancanti: " + ", ".join(mancanti))
    sito = _sito_valido(valori["WP_SITE"])
    try:
        for segreto in (valori["WP_USER"], valori["WP_APP_PASSWORD"]):
            segreto.encode("latin-1")
    except UnicodeError:
        raise RuntimeError(
            "WP_USER o WP_APP_PASSWORD contengono caratteri non ammessi (solo latin-1)"
        ) from None
    return sito, (valori["WP_USER"], valori["WP_APP_PASSWORD"])


def _invia(url, auth, corpo, stato_atteso):
    """POST con autenticazione base; restituisce il JSON della risposta (un dict).

    Ogni errore diventa RuntimeError senza credenziali ne' corpo della risposta.
    """
    try:
        risposta = requests.post(
            url, json=corpo, auth=auth, timeout=TIMEOUT, allow_redirects=False
        )
        codice = risposta.status_code
        dati = risposta.json() if 200 <= codice < 300 else None
    except (requests.RequestException, ValueError) as errore:
        raise RuntimeError(f"Richiesta a WordPress non riuscita ({type(errore).__name__})") from None
    if not 200 <= codice < 300:
        raise RuntimeError(f"WordPress ha risposto con codice {codice}")
    if not isinstance(dati, dict):
        raise RuntimeError("Risposta di WordPress non valida")
    if dati.get("status") != stato_atteso:
        raise RuntimeError(
            f"WordPress non ha restituito lo stato '{stato_atteso}': controllare subito l'articolo"
        )
    return dati


def salva_bozza(titolo: str, html: str, categoria_id: int) -> int:
    """Crea un articolo con stato draft e ne restituisce l'id (-1 con DRY_RUN=1)."""
    if not isinstance(titolo, str) or not titolo.strip():
        raise ValueError("Il titolo non puo' essere vuoto")
    if not isinstance(html, str) or not html.strip():
        raise ValueError("Il contenuto non puo' essere vuoto")
    if not _intero_positivo(categoria_id):
        raise ValueError("categoria_id deve essere un intero maggiore di zero")
    if _dry_run():
        return -1
    sito, auth = _credenziali()
    corpo = {
        "title": titolo,
        "content": html,
        "status": "draft",
        "categories": [categoria_id],
    }
    dati = _invia(f"{sito}/wp-json/wp/v2/posts", auth, corpo, "draft")
    post_id = dati.get("id")
    if not _intero_positivo(post_id):
        raise RuntimeError("Risposta di WordPress senza id valido dell'articolo")
    return post_id


def _data_futura(data_iso):
    try:
        data = datetime.fromisoformat(data_iso)
    except (ValueError, TypeError):
        raise ValueError("Data non valida: usare il formato ISO, es. 2026-11-17T09:00:00+01:00") from None
    if data.tzinfo is None or data.utcoffset() is None:
        raise ValueError("La data deve indicare l'offset orario, es. 2026-11-17T09:00:00+01:00")
    if data < datetime.now(timezone.utc) + MARGINE_MINIMO:
        raise ValueError("La data deve essere almeno 10 minuti nel futuro")


def programma(post_id: int, data_iso: str, approvato: bool) -> None:
    """Programma una bozza gia' esistente. Richiede l'approvazione esplicita (approvato is True)."""
    if approvato is not True:
        raise PermissionError("Programmazione non approvata: nessuna richiesta inviata")
    if not _intero_positivo(post_id):
        raise ValueError("post_id deve essere un intero maggiore di zero")
    _data_futura(data_iso)
    if _dry_run():
        return None
    sito, auth = _credenziali()
    _invia(
        f"{sito}/wp-json/wp/v2/posts/{post_id}",
        auth,
        {"status": "future", "date": data_iso},
        "future",
    )
    return None


RE_FRONT_MATTER = re.compile(r"\A---[ \t]*\r?\n.*?\r?\n---[ \t]*(?:\r?\n|\Z)", re.S)
RE_H1 = re.compile(r"^#[ \t]+.*(?:\r?\n|\Z)", re.M)
RE_LINK = re.compile(r'<a href="([^"]*)"[^>]*>(.*?)</a>', re.S)
RE_IMG = re.compile(r'<img\b[^>]*?\bsrc="([^"]*)"[^>]*>', re.S)
SCHEMI_AMMESSI = ("http", "https", "mailto")


def _schema_ammesso(url: str) -> bool:
    """False se l'indirizzo ha uno schema diverso da http, https, mailto (anche offuscato)."""
    pulito = re.sub(r"[\x00-\x20]+", "", html_lib.unescape(url))
    trovato = re.match(r"([A-Za-z][A-Za-z0-9+.-]*):", pulito)
    return trovato is None or trovato.group(1).lower() in SCHEMI_AMMESSI


def _escape_html_grezzo(testo: str) -> str:
    """Rende inerte l'HTML grezzo: '<' e '>' diventano entita'. Resta valida la citazione '> '."""
    righe = []
    for riga in testo.split("\n"):
        prefisso = re.match(r"(?:[ ]{0,3}>[ ]?)*", riga).group(0)
        resto = riga[len(prefisso):].replace("<", "&lt;").replace(">", "&gt;")
        righe.append(prefisso + resto)
    return "\n".join(righe)


def markdown_in_html(testo: str) -> str:
    """Converte la bozza Markdown in HTML sicuro.

    Toglie BOM, front-matter (titolo, meta, elenco fonti) e il primo H1 (il titolo arriva da
    --titolo), rende inerte l'HTML grezzo e toglie i link con schemi diversi da http/https/mailto
    lasciando il testo.
    """
    import markdown  # import locale: serve solo alla conversione

    corpo = RE_FRONT_MATTER.sub("", testo.lstrip("\ufeff"), count=1)
    corpo = RE_H1.sub("", corpo, count=1)
    corpo = _escape_html_grezzo(corpo.replace("\r\n", "\n"))
    risultato = markdown.markdown(corpo, extensions=["tables"])
    risultato = RE_IMG.sub(lambda m: m.group(0) if _schema_ammesso(m.group(1)) else "", risultato)
    return RE_LINK.sub(lambda m: m.group(0) if _schema_ammesso(m.group(1)) else m.group(2), risultato)


def _parser():
    parser = argparse.ArgumentParser(
        prog="wp_bozza.py",
        description="Salva bozze su WordPress e le programma. Non pubblica mai direttamente.",
    )
    sub = parser.add_subparsers(dest="comando", required=True)
    s = sub.add_parser("salva", help="salva una bozza (stato draft)")
    s.add_argument("--titolo", required=True)
    s.add_argument("--file", required=True, help="bozza Markdown, es. bozze/<slug>.md")
    s.add_argument("--categoria", required=True, type=int)
    g = sub.add_parser("programma", help="programma una bozza gia' salvata")
    g.add_argument("--id", required=True, type=int)
    g.add_argument("--data", required=True, help="data ISO con offset, es. 2026-11-17T07:00:00+01:00")
    g.add_argument("--approvo", action="store_true",
                   help="solo dopo il si' esplicito di Matteo")
    return parser


def main(argv=None) -> int:
    args = _parser().parse_args(argv)
    try:
        if args.comando == "salva":
            percorso = Path(args.file)
            if not percorso.is_file():
                raise ValueError(f"File non trovato: {args.file}")
            try:
                testo = percorso.read_text(encoding="utf-8")
            except UnicodeDecodeError:
                raise ValueError("Il file non e' codificato in UTF-8") from None
            post_id = salva_bozza(args.titolo, markdown_in_html(testo), args.categoria)
            print(post_id)
        else:
            programma(args.id, args.data, args.approvo)
            print("Programmazione eseguita (o simulata con DRY_RUN=1).")
    except PermissionError:
        print("Programmazione non approvata: aggiungere --approvo solo dopo il si' esplicito "
              "di Matteo. Nessuna richiesta inviata.", file=sys.stderr)
        return 1
    except (ValueError, RuntimeError) as errore:
        print(f"Errore: {errore}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
