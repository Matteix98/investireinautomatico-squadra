"""Strumento di calcolo per gli esempi numerici degli articoli.

Gli esempi negli articoli devono essere calcolati dal codice, non dal modello.
Uso da riga di comando:
    python strumenti/calcoli.py interesse <capitale> <anni> <tasso_annuo>
    python strumenti/calcoli.py pac <rata_mensile> <anni> <rendimento_annuo>
    python strumenti/calcoli.py bollo <valore> <aliquota>
    python strumenti/calcoli.py pacbollo <rata_mensile> <anni> <rendimento_annuo> <aliquota_bollo>
I tassi vanno espressi in forma decimale (5% = 0.05).
"""
import sys

USO = (
    "Uso:\n"
    "  python strumenti/calcoli.py interesse <capitale> <anni> <tasso_annuo>\n"
    "  python strumenti/calcoli.py pac <rata_mensile> <anni> <rendimento_annuo>\n"
    "  python strumenti/calcoli.py bollo <valore> <aliquota>\n"
    "  python strumenti/calcoli.py pacbollo <rata_mensile> <anni> <rendimento_annuo> <aliquota_bollo>\n"
    "I tassi sono decimali (5% = 0.05)."
)


def interesse_composto(capitale: float, anni: int, tasso_annuo: float) -> float:
    """Montante di un capitale con capitalizzazione annuale."""
    return round(capitale * (1 + tasso_annuo) ** anni, 2)


def pac_valore_finale(rata_mensile: float, anni: int, rendimento_annuo: float) -> float:
    """Valore finale di un PAC con rate versate a fine mese.

    Usa il tasso mensile equivalente (1+r)^(1/12)-1. Con rendimento zero
    il valore finale è semplicemente la somma delle rate.
    """
    mesi = anni * 12
    if rendimento_annuo == 0:
        return round(rata_mensile * mesi, 2)
    r = (1 + rendimento_annuo) ** (1 / 12) - 1
    return round(rata_mensile * (((1 + r) ** mesi - 1) / r), 2)


def bollo_conto_titoli(valore: float, aliquota: float) -> float:
    """Imposta di bollo. L'aliquota arriva sempre dal chiamante (fonte ufficiale)."""
    return round(valore * aliquota, 2)


def pac_con_bollo(rata_mensile: float, anni: int, rendimento_annuo: float, aliquota_bollo: float) -> float:
    """Valore finale di un PAC con bollo sottratto a fine di ogni anno (compreso l'ultimo).

    Convenzioni: rendimento annuo effettivo convertito in tasso mensile
    (1+r)^(1/12)-1, versamenti a fine mese, bollo = aliquota x valore a fine anno.
    """
    r = (1 + rendimento_annuo) ** (1 / 12) - 1
    valore = 0.0
    for mese in range(1, anni * 12 + 1):
        valore = valore * (1 + r) + rata_mensile
        if mese % 12 == 0:
            valore *= 1 - aliquota_bollo
    return round(valore, 2)


def _principale(argv: list[str]) -> int:
    comandi = {
        "interesse": (interesse_composto, (float, int, float)),
        "pac": (pac_valore_finale, (float, int, float)),
        "bollo": (bollo_conto_titoli, (float, float)),
        "pacbollo": (pac_con_bollo, (float, int, float, float)),
    }
    if not argv or argv[0] not in comandi:
        print(USO, file=sys.stderr)
        return 2
    funzione, tipi = comandi[argv[0]]
    valori = argv[1:]
    if len(valori) != len(tipi):
        print(USO, file=sys.stderr)
        return 2
    try:
        args = [tipo(v) for tipo, v in zip(tipi, valori)]
    except ValueError:
        print(USO, file=sys.stderr)
        return 2
    print(funzione(*args))
    return 0


if __name__ == "__main__":
    sys.exit(_principale(sys.argv[1:]))
