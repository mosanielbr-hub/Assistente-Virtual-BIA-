"""Restaura main_source.py a partir das partes compactadas."""
from pathlib import Path
import gzip

base = Path(__file__).resolve().parent
partes = sorted(base.glob("main_source.part*"))
fonte = base / "main_source.py"

if not partes:
    raise FileNotFoundError("Partes main_source.part* nao encontradas.")

compactado = b"".join(parte.read_bytes() for parte in partes)
fonte.write_bytes(gzip.decompress(compactado))
print(f"Codigo-fonte restaurado em: {fonte}")
