#!/bin/sh
# Přegeneruje KiCad projekt a obrázky z layout.py. Potřebuje KiCad 10 (pcbnew, kicad-cli) a rsvg-convert není nutný.
set -e
cd "$(dirname "$0")"
python3 gen_sch.py
python3 gen_pcb.py
python3 gen_svg.py
# 3D render s výchozím nastavením KiCadu (ať uživatelská konfigurace neskryje modely)
CFG=$(mktemp -d)
export KICAD_CONFIG_HOME="$CFG"
kicad-cli sch export svg -o . rc-clen.kicad_sch >/dev/null && mv rc-clen.svg schema.svg
kicad-cli pcb render -o render-3d.png --rotate '-55,0,-25' --perspective --quality high --background opaque -w 1400 -h 1000 --zoom 1.05 rc-clen.kicad_pcb >/dev/null
kicad-cli pcb render -o render-shora.png --side top --quality high --background opaque -w 1400 -h 1100 rc-clen.kicad_pcb >/dev/null
rm -rf "$CFG"
echo hotovo
