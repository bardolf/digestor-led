#!/bin/sh
# Přegeneruje STL, zkontroluje kolize a vyrenderuje náhled do README. Potřebuje OpenSCAD a ImageMagick.
set -e
cd "$(dirname "$0")"
TMP=$(mktemp -d)
trap 'rm -rf "$TMP"' EXIT

for p in telo viko; do
  openscad -D "part=\"$p\"" -o krabicka-$p.stl krabicka.scad 2>&1 | grep -E 'ERROR|WARNING' || true
done

# součástky ani víko nesmí do krabičky zasahovat (prázdný průnik = OpenSCAD hlásí "is empty")
for k in kolize kolize-viko; do
  openscad -D "part=\"$k\"" -o "$TMP/$k.stl" krabicka.scad 2>&1 | grep -q 'is empty' || { echo "kolize: $k"; exit 1; }
done
echo "bez kolizí"

shot() { openscad -D "part=\"$1\"" --colorscheme=Tomorrow --imgsize=2800,2000 --camera="$2" -o "$TMP/$1.png" krabicka.scad >/dev/null 2>&1; }
shot nahled 52,23,40,52,0,28,320
shot zavrena 52,23,16,62,0,325,290
for n in nahled zavrena; do magick "$TMP/$n.png" -fuzz 2% -trim +repage -resize 900x760 -background '#f8f8f8' -gravity center -extent 960x800 "$TMP/$n-s.png"; done
magick "$TMP/nahled-s.png" "$TMP/zavrena-s.png" +append -strip nahled.png
echo hotovo
