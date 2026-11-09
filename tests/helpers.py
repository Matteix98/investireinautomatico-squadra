from pathlib import Path


def leggi_frontmatter(percorso):
    """Legge il frontmatter (righe chiave: valore tra due '---') di un file .md."""
    righe = Path(percorso).read_text(encoding="utf-8").splitlines()
    assert righe and righe[0].strip() == "---", f"{percorso}: frontmatter mancante"
    meta = {}
    for riga in righe[1:]:
        if riga.strip() == "---":
            return meta
        if ":" in riga:
            chiave, _, valore = riga.partition(":")
            meta[chiave.strip()] = valore.strip()
    raise AssertionError(f"{percorso}: frontmatter non chiuso")
