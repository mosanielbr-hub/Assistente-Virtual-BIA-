"""Compacta e divide main_source.py nos arquivos versionados."""
from pathlib import Path
import gzip

base = Path(__file__).resolve().parent
fonte = base / "main_source.py"

if not fonte.exists():
    raise FileNotFoundError("main_source.py nao encontrado. Execute python restore_source.py primeiro.")

compactado = gzip.compress(fonte.read_bytes(), compresslevel=9, mtime=0)
tamanho_parte = (len(compactado) + 2) // 3

for indice in range(3):
    inicio = indice * tamanho_parte
    fim = min(len(compactado), (indice + 1) * tamanho_parte)
    (base / f"main_source.part{indice + 1:02d}").write_bytes(compactado[inicio:fim])

for arquivo in base.glob("main_source.part*"):
    if arquivo.name not in {f"main_source.part{i:02d}" for i in range(1, 4)}:
        arquivo.unlink()

print("Fonte compactada em 3 partes. Adicione main_source.part01, part02 e part03 ao Git.")
