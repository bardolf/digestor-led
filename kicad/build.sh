#!/bin/sh
# Přegeneruje KiCad projekt a obrázky z layout.py a desku zkontroluje.
# Potřebuje KiCad 10 s 3D modely (Fedora: dnf install kicad kicad-packages3d), rsvg-convert a ImageMagick.
set -e
cd "$(dirname "$0")"
# výchozí nastavení KiCadu, ať uživatelská konfigurace neskryje modely
TMP=$(mktemp -d)
trap 'rm -rf "$TMP"' EXIT
export KICAD_CONFIG_HOME="$TMP/cfg"
mkdir -p "$KICAD_CONFIG_HOME"

python3 gen_sch.py
python3 gen_pcb.py

# kontrola: zkraty, odstupy mědi, nepropojené vývody, shoda se schématem
# (hlášení o ploškách pod součástkami a u kraje jsou u univerzální desky normální)
kicad-cli pcb drc --schematic-parity --severity-all --format json -o "$TMP/drc.json" rc-clen.kicad_pcb >/dev/null
python3 - "$TMP/drc.json" <<'PY'
import json, sys
d = json.load(open(sys.argv[1]))
bad = [v for v in d["violations"] if v["type"] in ("shorting_items", "clearance", "tracks_crossing", "hole_clearance")]
# prázdné plošky hned vedle vrtané díry pro šroub nevadí
bad = [v for v in bad if not any("<no net>" in i["description"] and "PTH pad" in i["description"] and "NPTH" not in i["description"] for i in v["items"])]
bad += d["unconnected_items"] + [v for v in d["schematic_parity"] if v["type"] != "extra_footprint"]
for v in bad:
    print(v["type"], v["description"], [i["description"] for i in v["items"]])
sys.exit("deska neprošla kontrolou" if bad else 0)
PY
echo "kontrola desky v pořádku"

# schémata
for n in zapojeni rc-clen deska-digestore; do
  kicad-cli sch export svg --exclude-drawing-sheet --no-background-color -o "$TMP" $n.kicad_sch >/dev/null
  rsvg-convert -b white -d 200 -p 200 "$TMP/$n.svg" -o "$TMP/$n.png"
done
magick "$TMP/zapojeni.png" -trim +repage -bordercolor white -border 30 -strip zapojeni.png
magick "$TMP/rc-clen.png" -trim +repage -bordercolor white -border 30 -strip schema.png
magick "$TMP/deska-digestore.png" -trim +repage -bordercolor white -border 30 -strip deska-digestore.png

# plánky s čísly děr (shora, zespodu zrcadlově), tmavý potisk na bílém pozadí
mkdir -p "$KICAD_CONFIG_HOME/10.0/colors"
cat > "$KICAD_CONFIG_HOME/10.0/colors/plan.json" <<'JSON'
{"meta": {"name": "plan", "version": 5},
 "board": {"f_silks": "rgb(20, 20, 20)", "b_silks": "rgb(20, 20, 20)", "edge_cuts": "rgb(120, 120, 120)",
           "copper": {"f": "rgb(214, 160, 60)", "b": "rgb(214, 160, 60)"}}}
JSON
plan() { # název, vrstvy, další volby
  out=$1; layers=$2; shift 2
  kicad-cli pcb export svg --theme plan --layers "$layers" --page-size-mode 0 --exclude-drawing-sheet --mode-single "$@" -o "$TMP/$out.svg" rc-clen.kicad_pcb >/dev/null
  rsvg-convert -b white -d 450 -p 450 "$TMP/$out.svg" -o "$TMP/$out.png"
  magick "$TMP/$out.png" -trim +repage -bordercolor white -border 20 -strip "$out.png"
}
plan plan-shora F.Cu,F.Silkscreen,Edge.Cuts
plan plan-zespodu B.Cu,B.Silkscreen,Edge.Cuts --mirror

# 3D pohledy
render() { kicad-cli pcb render --quality high --background opaque "$@" rc-clen.kicad_pcb >/dev/null; }
render -o render-3d.png --rotate '-50,0,20' --perspective -w 1600 -h 1000 --zoom 1.0
render -o render-zespodu.png --side bottom -w 1400 -h 1120 --zoom 1.15

# obrázky do interaktivní stránky
python3 embed_html.py
echo hotovo
