"""Inicializador da BIA. Expande o codigo-fonte compactado e inicia a aplicacao."""
from pathlib import Path
import gzip
import runpy

BASE_DIR = Path(__file__).resolve().parent
ARQUIVO_COMPACTADO = BASE_DIR / "main_source.py.gz"
ARQUIVO_FONTE = BASE_DIR / "main_source.py"

if not ARQUIVO_FONTE.exists():
    if not ARQUIVO_COMPACTADO.exists():
        raise FileNotFoundError(
            "Nao encontrei main_source.py.gz. Verifique se o repositorio foi clonado por completo."
        )
    ARQUIVO_FONTE.write_bytes(gzip.decompress(ARQUIVO_COMPACTADO.read_bytes()))

runpy.run_path(str(ARQUIVO_FONTE), run_name="__main__")
