"""Vygeneruje schéma rc-clen.kicad_sch (KiCad 10).

Spuštění: python3 gen_sch.py
Reference a footprinty odpovídají layout.py, takže deska jde v KiCadu svázat se schématem.
"""
import os
import sys
import uuid

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from layout import PARTS  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
SYMDIR = "/usr/share/kicad/symbols"
U = 1.27                     # rastr schématu
OX = 14                      # posun všeho doprava (v rastrech), aby nic nebylo v rámečku
ROOT = str(uuid.uuid5(uuid.NAMESPACE_URL, "digestor-led/rc-clen"))
FP = {ref: fp for ref, _v, fp, *_ in PARTS}
VAL = {ref: v for ref, v, *_ in PARTS}


def uid(*k):
    return str(uuid.uuid5(uuid.NAMESPACE_URL, "rc-clen/" + "/".join(map(str, k))))


def extract(lib, name):
    t = open(os.path.join(SYMDIR, lib + ".kicad_sym"), encoding="utf-8").read()
    i = t.find(f'(symbol "{name}"')
    d = 0
    for j in range(i, len(t)):
        if t[j] == "(":
            d += 1
        elif t[j] == ")":
            d -= 1
            if d == 0:
                return t[i:j + 1].replace(f'(symbol "{name}"', f'(symbol "{lib}:{name}"', 1)
    raise SystemExit(f"symbol {lib}:{name} nenalezen")


def f(v):
    return f"{v * U:.4f}".rstrip("0").rstrip(".")


def eff(size=1.27, hide=False, justify=None):
    j = f" (justify {justify})" if justify else ""
    h = " (hide yes)" if hide else ""
    return f"(effects (font (size {size} {size})){j}{h})"


out = []
wires, juncs, labels, texts = [], [], [], []


def sym(lib_id, ref, x, y, mirror=False, val=None):
    val = val if val is not None else VAL[ref]
    x += OX
    m = " (mirror y)" if mirror else ""
    lx = x + (-4 if mirror else 3)
    pins = " ".join(f'(pin "{p}" (uuid "{uid(ref, "pin", p)}"))' for p in ("1", "2"))
    out.append(f'''(symbol (lib_id "{lib_id}") (at {f(x)} {f(y)} 0){m} (unit 1) (body_style 1) (exclude_from_sim no) (in_bom yes) (on_board yes) (in_pos_files yes) (dnp no)
  (uuid "{uid(ref)}")
  (property "Reference" "{ref}" (at {f(lx)} {f(y - 1)} 0) {eff(justify="left" if not mirror else "right")})
  (property "Value" "{val}" (at {f(lx)} {f(y + 1)} 0) {eff(justify="left" if not mirror else "right")})
  (property "Footprint" "{FP[ref]}" (at {f(x)} {f(y)} 0) {eff(hide=True)})
  (property "Datasheet" "" (at {f(x)} {f(y)} 0) {eff(hide=True)})
  {pins}
  (instances (project "rc-clen" (path "/{ROOT}" (reference "{ref}") (unit 1)))))''')


def wire(*pts):
    pts = [(x + OX, y) for x, y in pts]
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        wires.append(f'(wire (pts (xy {f(x0)} {f(y0)}) (xy {f(x1)} {f(y1)})) (stroke (width 0) (type default)) (uuid "{uid("w", x0, y0, x1, y1)}"))')


def junc(x, y):
    x += OX
    juncs.append(f'(junction (at {f(x)} {f(y)}) (diameter 0) (color 0 0 0 0) (uuid "{uid("j", x, y)}"))')


def label(name, x, y):
    x += OX
    labels.append(f'(label "{name}" (at {f(x)} {f(y)} 0) {eff(justify="left bottom")} (uuid "{uid("l", name, x, y)}"))')


def text(s, x, y, size=1.27):
    x += OX
    s = s.replace('"', '\\"')
    texts.append(f'(text "{s}" (exclude_from_sim no) (at {f(x)} {f(y)} 0) {eff(size, justify="left bottom")} (uuid "{uid("t", x, y)}"))')


# ---- rozmístění (v jednotkách rastru 1,27 mm) ----
# svorky: Screw_Terminal zrcadlené, vývody vpravo na x+4
sym("Connector:Screw_Terminal_01x02", "X1", 30, 30, mirror=True, val="L′")
sym("Connector:Screw_Terminal_01x02", "X2", 30, 90, mirror=True, val="N")
text("1: L′ z desky digestoře (za triakem)", 6, 27)
text("2: L zdroje TLPS-12-6", 6, 34)
text("1: N z desky digestoře", 6, 87)
text("2: N zdroje TLPS-12-6", 6, 94)

# L′: X1 vývody -> svislá spojka x=40 -> kolejnice y=30 doprava k R4
wire((34, 30), (40, 30)); wire((34, 32), (40, 32)); wire((40, 30), (40, 32))
wire((40, 30), (80, 30)); junc(40, 30)
label("L'", 44, 30)

# řetěz R4..R1 svisle na x=80
for i, ref in enumerate(["R4", "R3", "R2", "R1"]):
    y = 36 + 8 * i                       # vývody y-3, y+3
    sym("Device:R", ref, 80, y)
wire((80, 30), (80, 33))
for i in range(3):
    wire((80, 39 + 8 * i), (80, 41 + 8 * i))
# M kolejnice y=68
wire((80, 63), (80, 68))
wire((50, 68), (94, 68))
for x in (60, 70, 80):
    junc(x, 68)
label("M", 86, 68)

# kondenzátory C1..C4 mezi M a N (kolejnice N y=84)
for i, ref in enumerate(["C1", "C2", "C3", "C4"]):
    x = 50 + 10 * i
    sym("Device:C", ref, x, 76)
    wire((x, 68), (x, 73)); wire((x, 79), (x, 84))

# vybíjecí R6 (od M), R5 (k N) na x=94
sym("Device:R", "R6", 94, 72)
sym("Device:R", "R5", 94, 80)
wire((94, 68), (94, 69)); wire((94, 75), (94, 77)); wire((94, 83), (94, 84))
label("RB", 94, 76)

# N kolejnice y=84 -> X2
wire((40, 84), (94, 84))
for x in (50, 60, 70, 80):
    junc(x, 84)
wire((40, 84), (40, 90)); wire((34, 90), (40, 90)); wire((34, 92), (40, 92)); wire((40, 90), (40, 92)); junc(40, 90)
label("N", 44, 84)

# popisky spojů mezi odpory (stejné názvy jako na desce)
label("R34", 80, 40); label("R23", 80, 48); label("R12", 80, 56)

text("RC člen paralelně ke vstupu zdroje TLPS-12-6 (digestoř Amica OKC 951S)", 6, 12, 2.0)
text("R1–R4: 100 Ω 5 W cementové v sérii, 10 mm nad deskou. Ztráta ~2 W celkem, ~0,5 W na kus.", 6, 16)
text("C1–C4: odrušovač 0,1 µF X2 275 V~ (400 nF), musí být ~4× víc než snubber desky (~100 nF).", 6, 18)
text("R5, R6: vybíjecí 2× 470 kΩ 0,6 W (každý snese ~250 V), vybijí C pod 34 V za ~1 s.", 6, 20)
text("Pozor: celé zapojení je na 230 V.", 6, 22)

lib = "\n".join(extract(l, n) for l, n in (("Device", "R"), ("Device", "C"), ("Connector", "Screw_Terminal_01x02")))
doc = f'''(kicad_sch (version 20260306) (generator "eeschema") (generator_version "10.0")
(uuid "{ROOT}")
(paper "A4")
(title_block (title "RC člen pro TLPS-12-6") (company "digestor-led"))
(lib_symbols
{lib}
)
{chr(10).join(juncs)}
{chr(10).join(wires)}
{chr(10).join(labels)}
{chr(10).join(texts)}
{chr(10).join(out)}
(sheet_instances (path "/" (page "1")))
(embedded_fonts no)
)
'''
path = os.path.join(HERE, "rc-clen.kicad_sch")
open(path, "w", encoding="utf-8").write(doc)
print("uloženo", path)
