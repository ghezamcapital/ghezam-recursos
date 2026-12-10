#!/usr/bin/env python3
# Ejemplo de uso de la API de Screenshot Happy.
# Uso: SCREENSHOT_API_KEY=tu_clave python3 screenshot-happy-ejemplo.py https://example.com salida.png
# Clave gratis (200 capturas al mes, sin tarjeta):
#   https://tienda.ghezamcapital.com/productos/screenshot-happy/github/?o=github
# Documentación: https://screenshot-api-production-ffd7.up.railway.app/docs
#
# MIT License
#
# Copyright (c) 2026 GheZam Capital
#
# Permission is hereby granted, free of charge, to any person obtaining a copy
# of this software and associated documentation files (the "Software"), to deal
# in the Software without restriction, including without limitation the rights
# to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
# copies of the Software, and to permit persons to whom the Software is
# furnished to do so, subject to the following conditions:
#
# The above copyright notice and this permission notice shall be included in all
# copies or substantial portions of the Software.
#
# THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
# IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
# FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
# AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
# LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
# OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
# SOFTWARE.
#
# Declaración de IA: ejemplo elaborado con ayuda de IA y revisado.
import os
import sys
import urllib.parse
import urllib.request

API = "https://screenshot-api-production-ffd7.up.railway.app/screenshot"


def capturar(url, destino, ancho=1280, alto=800, formato="png"):
    consulta = urllib.parse.urlencode(
        {"url": url, "width": ancho, "height": alto, "format": formato}
    )
    peticion = urllib.request.Request(
        f"{API}?{consulta}", headers={"x-api-key": os.environ["SCREENSHOT_API_KEY"]}
    )
    with urllib.request.urlopen(peticion, timeout=30) as respuesta:
        with open(destino, "wb") as archivo:
            archivo.write(respuesta.read())


if __name__ == "__main__":
    if len(sys.argv) != 3 or "SCREENSHOT_API_KEY" not in os.environ:
        sys.exit(
            "Uso: SCREENSHOT_API_KEY=clave python3 screenshot-happy-ejemplo.py URL salida.png"
        )
    capturar(sys.argv[1], sys.argv[2])
    print("Guardada en", sys.argv[2])
