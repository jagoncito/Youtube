"""Recupera los dos vídeos y el audio desde una copia local de la entrega 009."""
import gzip
import hashlib
import json
from pathlib import Path

root = Path(__file__).resolve().parent

def comprobar(datos, ficha):
    if (len(datos) != ficha["bytes"] or
            hashlib.sha256(datos).hexdigest() != ficha["sha256"]):
        raise ValueError("Revisa el archivo " + ficha["name"])

for ficha in json.loads((root / "manifest.json").read_text(encoding="utf-8"))["media"]:
    archivo = root / Path(ficha["name"]).name
    if "parts" in ficha and not archivo.exists():
        datos = bytearray()
        for parte in ficha["parts"]:
            bloque = (root / "partes" / Path(parte["name"]).name).read_bytes()
            comprobar(bloque, parte)
            datos.extend(bloque)
        if ficha["key"] == "audio":
            datos = gzip.decompress(datos)
        comprobar(datos, ficha)
        with archivo.open("xb") as salida:
            salida.write(datos)
    comprobar(archivo.read_bytes(), ficha)
    print("Verificado", archivo.name)
