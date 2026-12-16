"""Vloží aktuální obrázky z KiCadu do ../rc-triak.html (stránka musí být jeden soubor bez příloh).

Obrázek se pozná podle atributu data-file; schéma zůstává PNG, rendery se zmenší na JPEG.
Spuštění: python3 embed_html.py   (volá ho build.sh, potřebuje ImageMagick)
"""
import base64
import os
import re
import subprocess

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PAGE = os.path.join(ROOT, "rc-triak.html")


def data_uri(rel):
    src = os.path.join(ROOT, rel)
    if "render" in rel:
        kind, args = "jpeg", ["-resize", "1200x", "-quality", "84", "jpg:-"]
    else:
        kind, args = "png", ["-colors", "32", "png8:-"]
    out = subprocess.run(["magick", src, "-strip", *args], check=True, capture_output=True).stdout
    return f"data:image/{kind};base64," + base64.b64encode(out).decode()


t = open(PAGE, encoding="utf-8").read()
t, n = re.subn(r'(<img data-file="([^"]+)" src=")[^"]*"', lambda m: m[1] + data_uri(m[2]) + '"', t)
open(PAGE, "w", encoding="utf-8").write(t)
print(f"vloženo obrázků: {n}, stránka má {len(t) // 1024} kB")
