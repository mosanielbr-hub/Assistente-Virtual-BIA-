"""Expande main_source.py.gz para main_source.py, para inspecao ou edicao."""
from pathlib import Path
import gzip

base = Path(__file__).resolve().parent
compactado = base / "main_source.py.gz"
fonte = base / "main_source.py"

if not compactado.exists():
    raise FileNotFoundError("main_source.py.gz nao encontrado.")

fonte.write_bytes(gzip.decompress(compactado.read_bytes()))
print(f"Codigo-fonte restaurado em: {fonte}")
