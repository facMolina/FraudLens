"""Arma la presentación del Final en un solo HTML que se abre sin internet.

Mete adentro del archivo la fuente IBM Plex (Sans y Mono), los logos, los posters y los dos videos.

Uso, desde la raíz del repo:
    python3 docs/02-entregables/presentacion-final/fuente/armar_offline.py
Genera docs/02-entregables/presentacion-final/FraudLens-Final-9-12.html
"""
import base64
import os
import re

AQUI = os.path.dirname(os.path.abspath(__file__))
FUENTES = os.path.normpath(os.path.join(AQUI, "..", "..", "..", "05-producto", "identidad", "fuentes"))
SALIDA = os.path.normpath(os.path.join(AQUI, "..", "FraudLens-Final-9-12.html"))

MIME = {".mp4": "video/mp4", ".jpg": "image/jpeg", ".png": "image/png"}


def b64(ruta):
    with open(ruta, "rb") as f:
        return base64.b64encode(f.read()).decode()


def main():
    with open(os.path.join(AQUI, "index.html"), encoding="utf-8") as f:
        s = f.read()

    # 1. Sin Google Fonts: la fuente va embebida
    s = re.sub(r'<link rel="preconnect"[^>]*>\n', "", s)
    s = re.sub(r'<link href="https://fonts.googleapis.com[^>]*>\n', "", s)
    caras = ""
    for peso, nombre in [(400, "Regular"), (500, "Medium"), (600, "SemiBold"), (700, "Bold")]:
        datos = b64(os.path.join(FUENTES, f"IBMPlexSans-{nombre}.ttf"))
        caras += (f"@font-face{{font-family:'IBM Plex Sans';font-weight:{peso};font-style:normal;"
                  f"src:url(data:font/ttf;base64,{datos}) format('truetype')}}\n")
    for peso, nombre in [(500, "Medium"), (600, "SemiBold")]:
        datos = b64(os.path.join(FUENTES, f"IBMPlexMono-{nombre}.woff2"))
        caras += (f"@font-face{{font-family:'IBM Plex Mono';font-weight:{peso};font-style:normal;"
                  f"src:url(data:font/woff2;base64,{datos}) format('woff2')}}\n")
    assert "/*FONTS*/" in s
    s = s.replace("/*FONTS*/", caras, 1)

    # 2. Imágenes y videos referenciados con src="..." relativos
    def embeber(m):
        ruta = m.group(1)
        if ruta.startswith(("data:", "http")):
            return m.group(0)
        completa = os.path.normpath(os.path.join(AQUI, ruta))
        mime = MIME[os.path.splitext(completa)[1].lower()]
        return f'{m.group(0)[:m.group(0).index("=") + 1]}"data:{mime};base64,{b64(completa)}"'

    s = re.sub(r'(?:src|poster)="([^"]+\.(?:mp4|jpg|png))"', embeber, s)
    assert "googleapis" not in s

    # 3. Documento completo (el artifact agrega este esqueleto solo; acá va a mano)
    s = s.replace('<meta name="claude:viewport-fit-sides" content="cover">\n', "")
    titulo, resto = s.split("\n", 1)
    html = ('<!doctype html>\n<html lang="es">\n<head>\n<meta charset="utf-8">\n'
            '<meta name="viewport" content="width=device-width,initial-scale=1">\n'
            f"{titulo}\n</head>\n<body>\n{resto}\n</body>\n</html>\n")
    with open(SALIDA, "w", encoding="utf-8") as f:
        f.write(html)
    print(f"{SALIDA} · {len(html) / 1e6:.1f} MB")


if __name__ == "__main__":
    main()
