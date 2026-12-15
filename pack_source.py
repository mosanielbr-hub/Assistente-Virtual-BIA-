"""Compacta main_source.py para atualizar o arquivo versionado."""
from pathlib import Path
import gzip

base = Path(__file__).resolve().parent
fonte = base / "main_source.py"
compactado = base / "main_source.py.gz"

if not fonte.exists():
    raise FileNotFoundError("main_source.py nao encontrado. Execute python restore_source.py primeiro.")

compactado.write_bytes(gzip.compress(fonte.read_bytes(), compresslevel=9, mtime=0))
print(f"Fonte compactada em: {compactado}")
