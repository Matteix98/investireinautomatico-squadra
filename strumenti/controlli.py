"""Controlli fissi (senza AI) sulle bozze degli articoli del blog.

Ogni bozza passa da qui prima che la veda una persona.
Uso da riga di comando:
    python strumenti/controlli.py <file.md> [--link]
Stampa un elenco JSON di problemi {codice, messaggio}.
Codice di uscita: 0 nessun problema, 1 almeno un problema, 2 uso errato.
Con --link controlla anche i link (richiede la rete) e segnala LINK_ROTTO.
"""
import json
import re
import sys
import unicodedata
from dataclasses import dataclass
from pathlib import Path

import requests

MIN_PAROLE = 900
TIMEOUT_LINK = 10

FRASI_VIETATE = [
    "rendimento garantito",
    "guadagno garantito",
    "guadagno sicuro",
    "senza rischi",
    "non puoi perdere",
]
DISCLAIMER = "non e' consulenza finanziaria"
MARCATORI_AFFILIAZIONE = ("amazon.", "amzn.to", "refnocode")

RE_EMAIL = re.compile(r"[\w.+-]+@[\w-]+(?:\.[\w-]+)+")
# Cellulari (3xx) e fissi (0x...) italiani, con prefisso +39 / 0039 facoltativo.
RE_TELEFONO = re.compile(
    r"(?<![\w+])(?:(?:\+|00)39[\s.-]?)?(?:3\d{2}[\s.-]?\d{3}[\s.-]?\d{3,4}|0\d{1,3}[\s.-]?\d{5,8})(?!\d)"
)
RE_URL = re.compile(r"https?://[^\s)\]>\"']+")

USO = "Uso: python strumenti/controlli.py <file.md> [--link]"


@dataclass
class Problema:
    codice: str
    messaggio: str


def _normalizza(testo: str) -> str:
    """Minuscolo, spazi unificati, 'è' e apostrofi tipografici resi come "e'"."""
    t = unicodedata.normalize("NFC", testo).lower()
    for apostrofo in ("’", "‘", "ʼ", "`", "´"):
        t = t.replace(apostrofo, "'")
    t = t.replace("è", "e'")
    return re.sub(r"\s+", " ", t)


def controlla_articolo(testo: str) -> list[Problema]:
    problemi = []
    norm = _normalizza(testo)

    parole = len(testo.split())
    if parole < MIN_PAROLE:
        problemi.append(Problema(
            "PAROLE_POCHE",
            f"L'articolo ha {parole} parole, ne servono almeno {MIN_PAROLE}.",
        ))

    if DISCLAIMER not in norm:
        problemi.append(Problema(
            "DISCLAIMER_MANCANTE",
            "Manca la frase \"Non è consulenza finanziaria\".",
        ))

    if any(m in norm for m in MARCATORI_AFFILIAZIONE) and "affiliat" not in norm:
        problemi.append(Problema(
            "AFFILIATO_NON_DICHIARATO",
            "Ci sono link Amazon ma manca la dichiarazione di affiliazione.",
        ))

    for frase in FRASI_VIETATE:
        if frase in norm:
            problemi.append(Problema(
                "PROMESSA_RENDIMENTO",
                f"Frase vietata (promessa di rendimento): \"{frase}\".",
            ))

    if RE_EMAIL.search(testo):
        problemi.append(Problema("DATO_PERSONALE", "Nel testo c'è un indirizzo email."))
    if RE_TELEFONO.search(testo):
        problemi.append(Problema("DATO_PERSONALE", "Nel testo c'è un numero di telefono."))

    return problemi


def link_rotti(testo: str) -> list[str]:
    """Restituisce i link con stato >= 400 o non raggiungibili (errore di rete)."""
    rotti = []
    for url in dict.fromkeys(u.rstrip(".,;:") for u in RE_URL.findall(testo)):
        try:
            rotto = requests.head(url, timeout=TIMEOUT_LINK, allow_redirects=True).status_code >= 400
        except requests.RequestException:
            rotto = True
        if rotto:
            rotti.append(url)
    return rotti


def main(argv: list[str]) -> int:
    controlla_link = "--link" in argv
    args = [a for a in argv if a != "--link"]
    if len(args) != 1 or not Path(args[0]).is_file():
        print(USO, file=sys.stderr)
        return 2
    testo = Path(args[0]).read_text(encoding="utf-8")
    problemi = controlla_articolo(testo)
    if controlla_link:
        problemi += [Problema("LINK_ROTTO", f"Link rotto o irraggiungibile: {u}") for u in link_rotti(testo)]
    print(json.dumps([p.__dict__ for p in problemi], ensure_ascii=False, indent=2))
    return 1 if problemi else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
