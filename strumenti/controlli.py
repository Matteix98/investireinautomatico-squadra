"""Controlli fissi (senza AI) sulle bozze degli articoli del blog.

Ogni bozza passa da qui prima che la veda una persona.
Uso da riga di comando:
    python strumenti/controlli.py <file.md> [--link]
Stampa un elenco JSON di problemi {codice, messaggio}.
Codice di uscita: 0 nessun problema, 1 almeno un problema, 2 uso errato o file non UTF-8.
Con --link controlla anche i link (richiede la rete) e segnala LINK_ROTTO.

Conteggio parole: si contano solo le parole del corpo. Sono esclusi il front-matter
iniziale (blocco tra due righe `---` all'inizio del file: titolo, meta description, fonti)
e tutti gli URL.
"""
import json
import re
import sys
import unicodedata
from dataclasses import dataclass
from pathlib import Path

MIN_PAROLE = 900
TIMEOUT_LINK = 10
STATI_RIPROVA_CON_GET = (403, 405, 503)
# Siti di foto che rispondono 403 ai programmi automatici anche se la pagina esiste:
# per questi un 403 non conta come link rotto (la pagina si controlla a mano).
DOMINI_BLOCCANO_BOT = ("pexels.com",)

FRASI_VIETATE = [
    "rendimento garantito",
    "guadagno garantito",
    "guadagno sicuro",
    "senza rischi",
    "non puoi perdere",
]
DISCLAIMER = "non e' consulenza finanziaria"
MARCATORI_AFFILIAZIONE = ("amazon.", "amzn.to", "amzn.eu", "amzn.com", "refnocode")

RE_EMAIL = re.compile(r"[\w.+-]+@[\w-]+(?:\.[\w-]+)+")
# Cellulari (3xx) e fissi (0x...) italiani, con prefisso +39 / 0039 facoltativo.
RE_TELEFONO = re.compile(
    r"(?<![\w+])(?:(?:\+|00)39[\s.-]?)?(?:3\d{2}[\s.-]?\d{3}[\s.-]?\d{3,4}|0\d{1,3}[\s.-]?\d{5,8})(?!\d)"
)
RE_URL = re.compile(r"https?://[^\s)\]>\"']+")
RE_FRONT_MATTER = re.compile(r"\A---[ \t]*\r?\n.*?\r?\n---[ \t]*(?:\r?\n|\Z)", re.S)
# HTML o script che non devono mai finire in un articolo.
RE_HTML_PERICOLOSO = re.compile(
    r"<\s*(?:script|iframe)|<[^>]*\bon\w+\s*=|javascript\s*:", re.I
)

USO = "Uso: python strumenti/controlli.py <file.md> [--link]"


@dataclass
class Problema:
    codice: str
    messaggio: str


def _normalizza(testo: str) -> str:
    """Minuscolo, spazi unificati; 'è', 'é' e apostrofi tipografici resi come "e'"."""
    t = unicodedata.normalize("NFC", testo).lower()
    for apostrofo in ("’", "‘", "ʼ", "`", "´"):
        t = t.replace(apostrofo, "'")
    t = t.replace("è", "e'").replace("é", "e'")
    return re.sub(r"\s+", " ", t)


def corpo_articolo(testo: str) -> str:
    """Testo senza BOM, front-matter iniziale (anche CRLF) e URL: e' la base del conteggio parole."""
    testo = testo.lstrip("\ufeff")
    return RE_URL.sub(" ", RE_FRONT_MATTER.sub("", testo, count=1))


def controlla_articolo(testo: str) -> list[Problema]:
    problemi = []
    norm = _normalizza(testo)

    parole = len(corpo_articolo(testo).split())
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

    if any(m in norm for m in MARCATORI_AFFILIAZIONE) and "affiliat" not in norm and "affiliaz" not in norm:
        problemi.append(Problema(
            "AFFILIATO_NON_DICHIARATO",
            "Ci sono link di affiliazione ma manca la dichiarazione di affiliazione.",
        ))

    for frase in FRASI_VIETATE:
        if frase in norm:
            problemi.append(Problema(
                "PROMESSA_RENDIMENTO",
                f"Frase vietata (promessa di rendimento): \"{frase}\".",
            ))

    if RE_HTML_PERICOLOSO.search(testo):
        problemi.append(Problema(
            "HTML_PERICOLOSO",
            "Nel testo ci sono tag o codice pericolosi (script, iframe, attributi on..., javascript:).",
        ))

    if RE_EMAIL.search(testo):
        problemi.append(Problema("DATO_PERSONALE", "Nel testo c'è un indirizzo email."))
    if RE_TELEFONO.search(testo):
        problemi.append(Problema("DATO_PERSONALE", "Nel testo c'è un numero di telefono."))

    return problemi


def link_rotti(testo: str) -> list[str]:
    """Restituisce i link con stato >= 400 o non raggiungibili (errore di rete).

    Se HEAD risponde 403, 405 o 503 (molti siti non lo gestiscono) si riprova con GET.
    """
    import requests  # import locale: i controlli offline non richiedono requests

    rotti = []
    for url in dict.fromkeys(u.rstrip(".,;:") for u in RE_URL.findall(testo)):
        try:
            stato = requests.head(url, timeout=TIMEOUT_LINK, allow_redirects=True).status_code
            if stato in STATI_RIPROVA_CON_GET:
                stato = requests.get(url, timeout=TIMEOUT_LINK, allow_redirects=True).status_code
            rotto = stato >= 400
            if stato == 403 and any(d in url.split("/")[2] for d in DOMINI_BLOCCANO_BOT):
                rotto = False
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
    try:
        testo = Path(args[0]).read_text(encoding="utf-8")
    except UnicodeDecodeError:
        print("Errore: il file non è codificato in UTF-8.", file=sys.stderr)
        return 2
    problemi = controlla_articolo(testo)
    if controlla_link:
        problemi += [Problema("LINK_ROTTO", f"Link rotto o irraggiungibile: {u}") for u in link_rotti(testo)]
    print(json.dumps([p.__dict__ for p in problemi], ensure_ascii=False, indent=2))
    return 1 if problemi else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
