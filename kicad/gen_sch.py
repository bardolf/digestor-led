"""Vygeneruje schémata pro KiCad 10:

  rc-clen.kicad_sch    RC člen, svázaný s deskou rc-clen.kicad_pcb (hodnoty a footprinty z layout.py)
  zapojeni.kicad_sch   celý obvod: řídicí deska digestoře s triakem a snubberem, RC člen, zdroj, LED

Spuštění: python3 gen_sch.py
"""
import os
import sys
import uuid

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from layout import PARTS  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
SYMDIR = "/usr/share/kicad/symbols"
U = 1.27                     # rastr schématu (mm)
FP = {ref: fp for ref, _v, fp, *_ in PARTS}
VAL = {ref: v for ref, v, *_ in PARTS}


def extract(lib, name):
    t = open(os.path.join(SYMDIR, lib + ".kicad_sym"), encoding="utf-8").read()
    i = t.find(f'(symbol "{name}"')
    d = 0
    for j in range(i, len(t)):
        d += (t[j] == "(") - (t[j] == ")")
        if d == 0:
            return t[i:j + 1].replace(f'(symbol "{name}"', f'(symbol "{lib}:{name}"', 1)
    raise SystemExit(f"symbol {lib}:{name} nenalezen")


def f(v):
    return f"{v * U:.4f}".rstrip("0").rstrip(".")


def eff(size=1.27, hide=False, justify=None, bold=False):
    j = f" (justify {justify})" if justify else ""
    h = " (hide yes)" if hide else ""
    b = " (bold yes)" if bold else ""
    return f"(effects (font (size {size} {size}){b}){j}{h})"


class Sheet:
    def __init__(self, name, title, ox=0):
        self.name, self.title, self.ox = name, title, ox
        self.root = str(uuid.uuid5(uuid.NAMESPACE_URL, "digestor-led/" + name))
        self.libs, self.items = [], []

    def uid(self, *k):
        return str(uuid.uuid5(uuid.NAMESPACE_URL, self.name + "/" + "/".join(map(str, k))))

    def sym(self, lib_id, ref, x, y, val, rot=0, mirror=False, pins=("1", "2"), fp="", ref_at=(3, -1), val_at=(3, 1), just="left"):
        """Symbol; ref_at a val_at jsou polohy popisků vůči středu."""
        if lib_id not in self.libs:
            self.libs.append(lib_id)
        x += self.ox
        # text otočeného symbolu: úhel 90 ho v KiCadu vrátí do vodorovné polohy
        ta = 90 if rot in (90, 270) else 0
        if ta:                                        # a zarovnání se přitom otočí
            just = {"left": "right", "right": "left"}[just]
        m = " (mirror y)" if mirror else ""
        pin_s = " ".join(f'(pin "{p}" (uuid "{self.uid(ref, "pin", p)}"))' for p in pins)
        self.items.append(f'''(symbol (lib_id "{lib_id}") (at {f(x)} {f(y)} {rot}){m} (unit 1) (body_style 1) (exclude_from_sim no) (in_bom yes) (on_board yes) (in_pos_files yes) (dnp no)
  (uuid "{self.uid(ref)}")
  (property "Reference" "{ref}" (at {f(x + ref_at[0])} {f(y + ref_at[1])} {ta}) {eff(justify=just)})
  (property "Value" "{val}" (at {f(x + val_at[0])} {f(y + val_at[1])} {ta}) {eff(justify=just)})
  (property "Footprint" "{fp}" (at {f(x)} {f(y)} 0) {eff(hide=True)})
  (property "Datasheet" "" (at {f(x)} {f(y)} 0) {eff(hide=True)})
  {pin_s}
  (instances (project "{self.name}" (path "/{self.root}" (reference "{ref}") (unit 1)))))''')

    def wire(self, *pts):
        pts = [(x + self.ox, y) for x, y in pts]
        for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
            self.items.append(f'(wire (pts (xy {f(x0)} {f(y0)}) (xy {f(x1)} {f(y1)})) (stroke (width 0) (type default)) (uuid "{self.uid("w", x0, y0, x1, y1)}"))')

    def junc(self, *pts):
        for x, y in pts:
            x += self.ox
            self.items.append(f'(junction (at {f(x)} {f(y)}) (diameter 0) (color 0 0 0 0) (uuid "{self.uid("j", x, y)}"))')

    def label(self, name, x, y):
        x += self.ox
        self.items.append(f'(label "{name}" (at {f(x)} {f(y)} 0) {eff(justify="left bottom")} (uuid "{self.uid("l", name, x, y)}"))')

    def port(self, name, x, y):
        x += self.ox
        self.items.append(f'(global_label "{name}" (shape input) (at {f(x)} {f(y)} 180) {eff(1.6, justify="right")} (uuid "{self.uid("g", name)}"))')

    def text(self, s, x, y, size=1.27, bold=False):
        x += self.ox
        s = s.replace('"', '\\"')
        self.items.append(f'(text "{s}" (exclude_from_sim no) (at {f(x)} {f(y)} 0) {eff(size, justify="left bottom", bold=bold)} (uuid "{self.uid("t", x, y)}"))')

    def box(self, x0, y0, x1, y1, dash=True):
        x0 += self.ox; x1 += self.ox
        self.items.append(f'(rectangle (start {f(x0)} {f(y0)}) (end {f(x1)} {f(y1)}) (stroke (width 0.25) (type {"dash" if dash else "solid"})) (fill (type none)) (uuid "{self.uid("b", x0, y0)}"))')

    def save(self):
        lib = "\n".join(extract(*i.split(":")) for i in self.libs)
        # u triaku schovat čísla vývodů, v malém symbolu překážejí
        lib = lib.replace('(symbol "Triac_Thyristor:TIC226"', '(symbol "Triac_Thyristor:TIC226" (pin_numbers (hide yes))', 1)
        nl = "\n"
        path = os.path.join(HERE, self.name + ".kicad_sch")
        with open(path, "w", encoding="utf-8") as h:
            h.write(f'''(kicad_sch (version 20260306) (generator "eeschema") (generator_version "10.0")
(uuid "{self.root}")
(paper "A4")
(title_block (title "{self.title}") (company "digestor-led"))
(lib_symbols
{lib}
)
{nl.join(self.items)}
(sheet_instances (path "/" (page "1")))
(embedded_fonts no)
)
''')
        print("uloženo", path)


R, C, XT = "Device:R", "Device:C", "Connector:Screw_Terminal_01x02"


def rc_clen(s, x0, y_top, y_m, y_n):
    """Čtyři odpory od L′ dolů k uzlu M, pod nimi kondenzátory a vybíjecí odpory k N."""
    for i, ref in enumerate(["R4", "R3", "R2", "R1"]):
        y = y_top + 6 + 8 * i
        s.sym(R, ref, x0 + 36, y, VAL[ref], fp=FP[ref])
        if i:
            s.wire((x0 + 36, y - 5), (x0 + 36, y - 3))
    s.wire((x0 + 36, y_top), (x0 + 36, y_top + 3))
    s.wire((x0 + 36, y_top + 33), (x0 + 36, y_m))
    s.wire((x0, y_m), (x0 + 52, y_m))
    for i, ref in enumerate(["C1", "C2", "C3", "C4"]):
        x = x0 + 12 * i
        s.sym(C, ref, x, y_m + 8, VAL[ref], fp=FP[ref])
        s.wire((x, y_m), (x, y_m + 5)); s.wire((x, y_m + 11), (x, y_n))
    s.sym(R, "R6", x0 + 52, y_m + 4, VAL["R6"], fp=FP["R6"])
    s.sym(R, "R5", x0 + 52, y_m + 12, VAL["R5"], fp=FP["R5"])
    s.wire((x0 + 52, y_m), (x0 + 52, y_m + 1)); s.wire((x0 + 52, y_m + 7), (x0 + 52, y_m + 9)); s.wire((x0 + 52, y_m + 15), (x0 + 52, y_n))
    s.junc((x0 + 12, y_m), (x0 + 24, y_m), (x0 + 36, y_m), (x0 + 12, y_n), (x0 + 24, y_n), (x0 + 36, y_n))


# ---------- 1) RC člen ----------
s = Sheet("rc-clen", "RC člen pro TLPS-12-6", ox=14)
s.sym(XT, "X1", 30, 30, VAL["X1"], mirror=True, fp=FP["X1"], ref_at=(-4, -1), val_at=(-4, 1), just="right")
s.sym(XT, "X2", 30, 90, VAL["X2"], mirror=True, fp=FP["X2"], ref_at=(-4, -1), val_at=(-4, 1), just="right")
s.text("1: L′ z desky digestoře (za triakem)", 6, 27)
s.text("2: L zdroje TLPS-12-6", 6, 35)
s.text("1: N z desky digestoře", 6, 87)
s.text("2: N zdroje TLPS-12-6", 6, 95)
s.wire((34, 30), (40, 30)); s.wire((34, 32), (40, 32)); s.wire((40, 30), (40, 32)); s.wire((40, 30), (86, 30)); s.junc((40, 30))
s.label("L'", 44, 30)
rc_clen(s, 50, 30, 68, 84)
s.label("M", 92, 68); s.label("RB", 102, 76)
s.label("R34", 86, 40); s.label("R23", 86, 48); s.label("R12", 86, 56)
s.wire((40, 84), (102, 84)); s.junc((50, 84))
s.wire((40, 84), (40, 90)); s.wire((34, 90), (40, 90)); s.wire((34, 92), (40, 92)); s.wire((40, 90), (40, 92)); s.junc((40, 90))
s.label("N", 44, 84)
s.text("RC člen paralelně ke vstupu zdroje TLPS-12-6", 6, 12, 2.0, bold=True)
s.text("R1–R4: 100 Ω 5 W cementové v sérii, 10 mm nad deskou. Ztráta ~2 W celkem, ~0,5 W na kus.", 6, 16)
s.text("C1–C4: odrušovač 0,1 µF X2 275 V~, dohromady 400 nF.", 6, 18.5)
s.text("R5, R6: vybíjecí 2× 470 kΩ 0,6 W, vybijí C1–C4 pod 34 V za ~1 s. Celé zapojení je na 230 V!", 6, 21)
s.save()

# ---------- 2) celý obvod ----------
s = Sheet("zapojeni", "Digestoř Amica OKC 951S: LED osvětlení")
L, N = 40, 94                # řady vodičů L a N
s.port("L 230 V~", 20, L); s.port("N 230 V~", 20, N)
# řídicí deska digestoře
s.box(26, 18, 84, 100)
s.text("Řídicí deska digestoře", 28, 22, 1.8, bold=True)
s.wire((20, L), (53, L))
s.sym("Triac_Thyristor:TIC226", "Q1", 56, L, "triak", rot=90, pins=("1", "2", "3"), ref_at=(-8, 4), val_at=(-8, 6))
s.wire((59, L), (174, L))
s.wire((44, L), (44, 30), (46, 30))
s.sym(R, "Rs", 49, 30, "?", rot=90, ref_at=(-1, -3), val_at=(-0.5, 3))
s.wire((52, 30), (58, 30))
s.sym(C, "Cs", 61, 30, "~100 nF", rot=90, ref_at=(-1, -4), val_at=(-3, 5))
s.wire((64, 30), (68, 30), (68, L))
s.junc((44, L), (68, L))
s.text("snubber", 70, 31, 1.4)
s.wire((58, 43), (58, 54))
s.box(42, 54, 76, 66, dash=False)
s.text("řízení: krátké pulzy do gate,", 43.5, 59)
s.text("rozsvěcí a zhasíná 5 s", 43.5, 62.5)
s.wire((20, N), (174, N))
s.label("L'", 88, L)
# RC člen
s.box(92, 26, 164, 100)
s.text("RC člen (naše deska)", 94, 30, 1.8, bold=True)
rc_clen(s, 98, L, 78, N)
s.junc((134, L), (98, N), (150, N))
s.label("M", 140, 78)
# zdroj
s.box(174, 32, 198, 100, dash=False)
s.text("LED zdroj", 176, 60, 1.8, bold=True)
s.text("TLPS-12-6", 176, 64, 1.8, bold=True)
s.text("230 V~ / 12 V DC", 176, 68)
s.text("6 W", 176, 71)
s.text("L", 175, L + 1, 1.4); s.text("N", 175, N + 1, 1.4)
s.text("+", 195, 55, 1.6); s.text("–", 195, 81, 1.6)
# LED
s.wire((198, 54), (218, 54)); s.wire((198, 80), (218, 80))
for ref, x in (("D1", 206), ("D2", 218)):
    s.sym("Device:LED", ref, x, 67, "LED G4", rot=90, ref_at=(2.5, -1), val_at=(2.5, 1))
    s.wire((x, 54), (x, 64)); s.wire((x, 70), (x, 80))
s.junc((206, 54), (206, 80))
s.text("2× EMOS G4 1,9 W", 200, 84)
# vysvětlení
s.text("Svítí: triak spíná krátkým pulzem na začátku každé půlvlny. Nabíjecí proud C1–C4 přes R1–R4 ho spolehlivě sepne.", 22, 108, 1.5)
s.text("Zhasnuto: triak je rozpojený, ale Rs + Cs propouští pár mA. Cs a C1–C4 tvoří dělič: na zdroji zbude", 22, 112, 1.5)
s.text("230 V · 100 / (100 + 400) = 46 V~, což je málo na to, aby zdroj naskočil. Naměřeno 46 V~.", 22, 115.5, 1.5)
s.text("Cs je spočítaný z naměřeného napětí. Rs a typ triaku neznáme, výsledek děliče na nich prakticky nezávisí.", 22, 119.5, 1.5)
s.save()
