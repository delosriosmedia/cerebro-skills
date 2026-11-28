#!/usr/bin/env python3
"""Genera las imágenes de ejemplo de la galería con la API de Gemini (Nano Banana).

Cada imagen cuesta dinero. Sin --confirmar solo muestra modelo, cantidad y costo estimado.

Uso:
  python3 -I scripts/generar_muestras.py                 # plan y costo, sin generar
  python3 -I scripts/generar_muestras.py --confirmar     # genera las que faltan
  python3 -I scripts/generar_muestras.py --solo IM-14 --rehacer --confirmar

Necesita GEMINI_API_KEY en el entorno y Pillow para reducir las imágenes.
"""
import argparse
import base64
import io
import json
import os
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
PRECIO_USD = {  # por imagen de 1K, precios públicos de Google (2026-11)
    "gemini-3.1-flash-image": 0.067,
    "gemini-2.5-flash-image": 0.039,
    "gemini-3-pro-image": 0.134,
}


def prompt_lleno(estilo, muestra):
    texto = estilo["prompt"]
    for clave, valor in muestra.items():
        texto = texto.replace("{" + clave + "}", valor)
    return texto


def generar(modelo, prompt, clave):
    cuerpo = {
        "contents": [{"parts": [{"text": prompt}]}],
        "generationConfig": {"responseModalities": ["IMAGE"], "imageConfig": {"aspectRatio": "3:4"}},
    }
    req = urllib.request.Request(
        f"https://generativelanguage.googleapis.com/v1beta/models/{modelo}:generateContent",
        data=json.dumps(cuerpo).encode(),
        headers={"Content-Type": "application/json", "x-goog-api-key": clave},
    )
    with urllib.request.urlopen(req, timeout=180) as r:
        datos = json.load(r)
    for parte in datos["candidates"][0]["content"]["parts"]:
        if "inlineData" in parte:
            return base64.b64decode(parte["inlineData"]["data"])
    raise RuntimeError("la respuesta no trae imagen")


def guardar(png, destino):
    from PIL import Image
    img = Image.open(io.BytesIO(png)).convert("RGB")
    img.thumbnail((600, 800))
    img.save(destino, "JPEG", quality=82, optimize=True)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--modelo", default="gemini-3.1-flash-image")
    ap.add_argument("--solo", nargs="*", help="ids, por ejemplo IM-14 IM-20")
    ap.add_argument("--rehacer", action="store_true", help="vuelve a generar aunque exista el ejemplo")
    ap.add_argument("--confirmar", action="store_true", help="Angel aprobó el costo")
    a = ap.parse_args()

    datos = json.loads((RAIZ / "estilos.json").read_text(encoding="utf-8"))
    pendientes = []
    for e in datos["estilos"]:
        if a.solo and e["id"] not in a.solo:
            continue
        destino = RAIZ / "muestras" / f"{e['id']}.jpg"
        if destino.exists() and not a.rehacer:
            continue
        pendientes.append((e, destino))

    precio = PRECIO_USD.get(a.modelo, 0.07)
    print(f"Modelo: {a.modelo} · imágenes: {len(pendientes)} · costo estimado: US${precio * len(pendientes):.2f}")
    if not a.confirmar:
        print("Sin --confirmar no se genera nada. Muestra el plan a Angel y espera su sí.")
        return
    clave = os.environ.get("GEMINI_API_KEY")
    if not clave:
        sys.exit("Falta GEMINI_API_KEY")
    fallos = []
    for e, destino in pendientes:
        for intento in range(3):
            try:
                guardar(generar(a.modelo, prompt_lleno(e, datos["muestra"]), clave), destino)
                print("ok", e["id"], e["nombre"])
                break
            except (urllib.error.URLError, RuntimeError, KeyError) as err:
                print("reintento", e["id"], err)
                time.sleep(5 * (intento + 1))
        else:
            fallos.append(e["id"])
    print("Fallaron:", fallos or "ninguno")


if __name__ == "__main__":
    main()
