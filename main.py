"""Inicializador da BIA. Restaura o codigo-fonte compactado e inicia a aplicacao."""
from pathlib import Path
import gzip
import runpy

BASE_DIR = Path(__file__).resolve().parent
PARTES = sorted(BASE_DIR.glob("main_source.part*"))
ARQUIVO_FONTE = BASE_DIR / "main_source.py"

if not ARQUIVO_FONTE.exists():
    if not PARTES:
        raise FileNotFoundError(
            "Partes main_source.part* nao encontradas. Verifique se o repositorio foi clonado por completo."
        )
    codigo_compactado = b"".join(parte.read_bytes() for parte in PARTES)
    ARQUIVO_FONTE.write_bytes(gzip.decompress(codigo_compactado))

runpy.run_path(str(ARQUIVO_FONTE), run_name="__main__")
