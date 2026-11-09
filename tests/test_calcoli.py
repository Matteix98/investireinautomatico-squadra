import subprocess
import sys
from pathlib import Path

from strumenti.calcoli import interesse_composto, pac_valore_finale, bollo_conto_titoli

RADICE = Path(__file__).resolve().parent.parent


def test_interesse_composto():
    assert interesse_composto(1000, 10, 0.05) == 1628.89


def test_pac_con_rendimento():
    assert pac_valore_finale(100, 10, 0.05) == 15436.32


def test_pac_rendimento_zero():
    assert pac_valore_finale(100, 10, 0.0) == 12000.0


def test_bollo_usa_aliquota_passata():
    assert bollo_conto_titoli(10000, 0.002) == 20.0


def _cli(*args):
    return subprocess.run(
        [sys.executable, str(RADICE / "strumenti" / "calcoli.py"), *args],
        capture_output=True, text=True, cwd=RADICE,
    )


def test_cli_pac():
    r = _cli("pac", "100", "10", "0.05")
    assert r.returncode == 0
    assert r.stdout.strip() == "15436.32"


def test_cli_interesse_e_bollo():
    assert _cli("interesse", "1000", "10", "0.05").stdout.strip() == "1628.89"
    assert _cli("bollo", "10000", "0.002").stdout.strip() == "20.0"


def test_cli_argomenti_non_validi():
    for args in [(), ("pac", "100"), ("pac", "a", "10", "0.05"), ("xyz", "1")]:
        r = _cli(*args)
        assert r.returncode == 2
        assert "Uso" in r.stderr
