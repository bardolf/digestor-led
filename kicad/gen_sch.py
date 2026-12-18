"""Vygeneruje schémata pro KiCad 10:

  rc-clen.kicad_sch    RC člen, svázaný s deskou rc-clen.kicad_pcb (hodnoty a footprinty z layout.py)
  zapojeni.kicad_sch   celý obvod: světelná část řídicí desky (triak, C13, L2, MOC3052), RC člen, zdroj, LED
  deska-digestore.kicad_sch   světelná část řídicí desky digestoře EAE-3T podrobně, s popisem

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

    def port(self, name, x, y, right=False):
        """Vývod listu; right=True míří doprava (popisek vpravo od drátu)."""
        x += self.ox
        ang, j = (0, "left") if right else (180, "right")
        self.items.append(f'(global_label "{name}" (shape input) (at {f(x)} {f(y)} {ang}) {eff(1.6, justify=j)} (uuid "{self.uid("g", name)}"))')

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


R, C, FU, XT = "Device:R", "Device:C", "Device:Fuse", "Connector:Screw_Terminal_01x02"


def rc_clen(s, x0, y_top, y_m, y_n):
    """Pojistka a čtyři odpory od L′ dolů k uzlu M, pod nimi kondenzátory C1, C2 a vybíjecí odpory k N."""
    xr, xc, xb = x0 + 20, x0, x0 + 36          # sloupec pojistky a odporů, kondenzátoru, vybíjecích odporů
    s.wire((xr, y_top), (xr, y_top + 3))
    s.sym(FU, "F1", xr, y_top + 6, VAL["F1"], fp=FP["F1"])
    for i, ref in enumerate(["R4", "R3", "R2", "R1"]):
        y = y_top + 14 + 8 * i
        s.sym(R, ref, xr, y, VAL[ref], fp=FP[ref])
        s.wire((xr, y - 5), (xr, y - 3))
    s.wire((xr, y_top + 41), (xr, y_m))
    s.wire((xc, y_m), (xb, y_m))
    s.sym(C, "C1", xc, y_m + 8, VAL["C1"], fp=FP["C1"])
    s.wire((xc, y_m), (xc, y_m + 5)); s.wire((xc, y_m + 11), (xc, y_n))
    s.sym(C, "C2", xc + 14, y_m + 8, VAL["C2"], fp=FP["C2"])
    s.wire((xc + 14, y_m), (xc + 14, y_m + 5)); s.wire((xc + 14, y_m + 11), (xc + 14, y_n))
    s.junc((xc + 14, y_m), (xc + 14, y_n))
    s.sym(R, "R6", xb, y_m + 4, VAL["R6"], fp=FP["R6"])
    s.sym(R, "R5", xb, y_m + 12, VAL["R5"], fp=FP["R5"])
    s.wire((xb, y_m), (xb, y_m + 1)); s.wire((xb, y_m + 7), (xb, y_m + 9)); s.wire((xb, y_m + 15), (xb, y_n))
    s.junc((xr, y_m))


# ---------- 1) RC člen ----------
s = Sheet("rc-clen", "RC člen pro TLPS-12-6", ox=14)
s.sym(XT, "X1", 30, 30, VAL["X1"], mirror=True, fp=FP["X1"], ref_at=(-4, -1), val_at=(-4, 1), just="right")
s.sym(XT, "X2", 30, 98, VAL["X2"], mirror=True, fp=FP["X2"], ref_at=(-4, -1), val_at=(-4, 1), just="right")
s.text("1: L′ z desky digestoře (za triakem)", 6, 27)
s.text("2: L zdroje TLPS-12-6", 6, 35)
s.text("1: N z desky digestoře", 6, 95)
s.text("2: N zdroje TLPS-12-6", 6, 103)
s.wire((34, 30), (40, 30)); s.wire((34, 32), (40, 32)); s.wire((40, 30), (40, 32)); s.wire((40, 30), (74, 30)); s.junc((40, 30))
s.label("L'", 44, 30)
rc_clen(s, 54, 30, 76, 92)
s.label("M", 80, 76); s.label("RB", 90, 84)
s.label("LF", 74, 40); s.label("R34", 74, 48); s.label("R23", 74, 56); s.label("R12", 74, 64)
s.wire((40, 92), (90, 92)); s.junc((54, 92))
s.wire((40, 92), (40, 98)); s.wire((34, 98), (40, 98)); s.wire((34, 100), (40, 100)); s.wire((40, 98), (40, 100)); s.junc((40, 98))
s.label("N", 44, 92)
s.text("RC člen paralelně ke vstupu zdroje TLPS-12-6", 6, 10, 2.0, bold=True)
s.text("F1: pojistka 5 × 20 mm T 200 mA / 250 V. Kdyby se C1 nebo C2 prorazil, topily by odpory 132 W, pojistka obvod přeruší.", 6, 14)
s.text("R1–R4: 100 Ω 5 W cementové v sérii, 5 mm nad deskou. Ztráta ~2,9 W celkem, ~0,73 W na kus.", 6, 16.5)
s.text("C1 + C2: odrušovače X2 275 V~ paralelně, 390 nF (474M, rozteč 22,5 mm) + 100 nF (rozteč 10 mm) = 490 nF.", 6, 19)
s.text("R5, R6: vybíjecí 2× 470 kΩ 0,6 W, vybijí C1 a C2 pod 34 V za ~1 s. Celé zapojení je na 230 V!", 6, 21.5)
s.save()

# ---------- 2) celý obvod ----------
s = Sheet("zapojeni", "Digestoř Amica OKC 951S: LED osvětlení")
L, N = 40, 102               # řady vodičů L a N
s.port("L 230 V~", 20, L); s.port("N 230 V~", 20, N)
# řídicí deska digestoře EAE-3T, světelná část (z fotek, ověřeno ohmmetrem kromě Rm)
s.box(26, 14, 84, 108)
s.text("Řídicí deska digestoře EAE-3T", 28, 18, 1.8, bold=True)
s.text("světelná část, ověřeno ohmmetrem 18. 12. 2026", 28, 21)
s.wire((20, L), (53, L))
s.sym("Triac_Thyristor:TIC226", "TRC1", 56, L, "BTA12-600BW", rot=90, pins=("1", "2", "3"), ref_at=(-3, -5), val_at=(-3, -3))
s.wire((59, L), (63, L))
s.sym("Device:L", "L2", 66, L, "4,6 mH 0,76 A", rot=90, ref_at=(-1.5, 3), val_at=(-1.5, 4.8))
s.wire((69, L), (158, L))
# C13 přes triak i cívku (klasický odrušovací filtr stmívače, bez odporu)
s.wire((46, L), (46, 30), (57, 30))
s.sym(C, "C13", 60, 30, "100n X2", rot=90, ref_at=(-4, -3), val_at=(1, -3))
s.wire((63, 30), (74, 30), (74, L))
s.junc((46, L), (74, L))
# odpor gate–A1 (SMD 102 = 1 kΩ)
s.sym(R, "Rg", 61, 47, "1k (102)", ref_at=(1.5, -0.5), val_at=(1.5, 1.5))
s.wire((61, 44), (61, L)); s.junc((61, L))
s.wire((58, 43), (58, 64)); s.wire((61, 50), (61, 52), (58, 52)); s.junc((58, 52))
# optotriak MOC3052: vývod 6 přes odpor na A2, vývod 4 na gate
s.sym("Relay_SolidState:MOC3010M", "U3", 44, 62, "MOC3052", pins=("1", "2", "3", "4", "5", "6"), ref_at=(-4, -6), val_at=(-4, -4.5))
s.sym(R, "Rm", 52, 51, "SMD 111", ref_at=(-1, -0.5), val_at=(-1, 1.5), just="right")
s.wire((52, 48), (52, L)); s.junc((52, L))
s.wire((52, 54), (52, 60), (50, 60))
s.wire((50, 64), (58, 64))
s.box(28, 72, 46, 80, dash=False)
s.text("mikrokontrolér", 29.5, 77)
s.wire((38, 60), (34, 60), (34, 72)); s.wire((38, 64), (36, 64), (36, 72))
s.text("svorka 230V", 21, L - 1.5, 1.2); s.text("svorka Z", 76, L - 1.5, 1.2)
s.wire((20, N), (158, N))
s.label("L'", 88, L)
# RC člen
s.box(92, 26, 148, 108)
s.text("RC člen (naše deska)", 94, 30, 1.8, bold=True)
rc_clen(s, 98, L, 86, N)
s.junc((118, L), (98, N), (134, N))
s.label("M", 124, 86)
# zdroj
s.box(158, 32, 182, 108, dash=False)
s.text("LED zdroj", 160, 64, 1.8, bold=True)
s.text("TLPS-12-6", 160, 68, 1.8, bold=True)
s.text("230 V~ / 12 V DC", 160, 72)
s.text("6 W", 160, 75)
s.text("L", 159, L + 1, 1.4); s.text("N", 159, N + 1, 1.4)
s.text("+", 179, 59, 1.6); s.text("–", 179, 85, 1.6)
# LED
s.wire((182, 58), (202, 58)); s.wire((182, 84), (202, 84))
for ref, x in (("D1", 190), ("D2", 202)):
    s.sym("Device:LED", ref, x, 71, "LED G4", rot=90, ref_at=(2.5, -1), val_at=(2.5, 1))
    s.wire((x, 58), (x, 68)); s.wire((x, 74), (x, 84))
s.junc((190, 58), (190, 84))
s.text("2× EMOS G4 1,9 W", 184, 88)
# vysvětlení
s.text("Svítí: triak spíná krátkým pulzem na začátku každé půlvlny. Nabíjecí proud C1 a C2 přes R1–R4 ho spolehlivě sepne.", 22, 116, 1.5)
s.text("Zhasnuto: triak je rozpojený, ale C13 (přes triak a cívku L2) propouští pár mA. C13 a C1 + C2 tvoří dělič: na zdroji zbude", 22, 120, 1.5)
s.text("230 V · 98 / (98 + 490) = 38 V~, což je málo na to, aby zdroj naskočil. Se samotným C1 (390 nF) bylo naměřeno 46 V~ a neblikalo.", 22, 123.5, 1.5)
s.text("Triak, C13, L2 a Rg na desce EAE-3T ověřeny ohmmetrem. Rm (SMD odpory s kódem 111) jen podle fotky, hodnota neověřená.", 22, 127.5, 1.5)
s.save()

# ---------- 3) řídicí deska digestoře, světelná část ----------
s = Sheet("deska-digestore", "Řídicí deska digestoře EAE-3T: spínání světel", ox=16)
L, N = 40, 88
s.box(18, 12, 104, 96)
s.text("Řídicí deska digestoře EAE-3T", 20, 16.5, 1.8, bold=True)
s.text("světelná část, ověřeno ohmmetrem 18. 12. 2026", 20, 19.5)
s.port("svorka 230V (L)", 8, L); s.port("svorka N", 8, N)
s.wire((8, L), (53, L))
s.junc((32, L), (46, L))
# triak a cívka v cestě proudu
s.sym("Triac_Thyristor:TIC226", "TRC1", 56, L, "BTA12-600BW", rot=90, pins=("1", "2", "3"), ref_at=(-3, -6), val_at=(-3, -4))
s.text("A2", 50.5, L - 1, 1.2); s.text("A1", 59.5, L - 1, 1.2); s.text("G", 58.7, L + 5, 1.2)
s.wire((59, L), (72, L)); s.junc((65, L))
s.sym("Device:L", "L2", 75, L, "4,6 mH / 0,76 A", rot=90, ref_at=(-1.5, 3), val_at=(-5, 4.8))
s.wire((78, L), (120, L)); s.junc((92, L))
# C13 přes triak i cívku
s.wire((32, L), (32, 26), (59, 26))
s.sym(C, "C13", 62, 26, "100 nF / 275 V X2", rot=90, ref_at=(-3.5, -3), val_at=(1.5, -3))
s.wire((65, 26), (92, 26), (92, L))
# Rm k optotriaku, Rg na gate
s.sym(R, "Rm", 46, 55, "SMD 111", ref_at=(-1.5, -0.5), val_at=(-1.5, 1.5), just="right")
s.wire((46, L), (46, 52)); s.wire((46, 58), (46, 70))
s.sym(R, "Rg", 65, 55, "1 kΩ (SMD 102)", ref_at=(1.5, -0.5), val_at=(1.5, 1.5))
s.wire((65, L), (65, 52)); s.wire((65, 58), (65, 63), (58, 63)); s.junc((58, 63))
s.wire((58, L + 3), (58, 74), (46, 74))
s.sym("Relay_SolidState:MOC3010M", "U3", 40, 72, "MOC3052", pins=("1", "2", "3", "4", "5", "6"), ref_at=(-4, -6), val_at=(-4, -4.5))
s.box(20, 66, 30, 78, dash=False)
s.text("MCU", 22, 71, 1.4, bold=True); s.text("TQFP-32", 21.2, 74.5, 1.1)
s.wire((34, 70), (30, 70)); s.wire((34, 74), (30, 74))
s.wire((8, N), (120, N))
s.text("Z", 105, L - 1.5, 1.6, bold=True)
# zátěž
s.box(120, 54, 160, 80, dash=False)
s.text("světla", 122, 59, 1.8, bold=True)
s.text("RC člen 4× 100 Ω + 490 nF", 122, 64)
s.text("zdroj TLPS-12-6, 2× LED G4", 122, 67.5)
s.text("(dřív trafo SHARK60", 122, 72); s.text("a 2× halogen 20 W)", 122, 75)
s.wire((120, L), (140, L), (140, 54)); s.wire((120, N), (140, N), (140, 80))
# popis
y = 104
for t in (
    "TRC1 BTA12-600BW: 600 V, 12 A, typ snubberless. Pouzdro TO-220 zepředu (popisem k sobě, nožičky dolů) zleva A1, A2, G.",
    "U3 MOC3052: optotriak bez spínání v nule. Mikrokontrolér jím dává do gate krátké pulzy v nastaveném úhlu půlvlny,",
    "   rozsvícení i zhasnutí trvá 5 s (fázové řízení). Rm omezuje proud pulzu, Rg drží gate na A1, aby triak nesepnul od rušení.",
    "   Na osazené desce ukáže ohmmetr mezi G a A1 jen asi 65 Ω: paralelně k Rg je přechod gate–A1 uvnitř triaku.",
    "C13 a L2 tvoří odrušovací filtr stmívače, odpor v sérii s C13 není. Při sepnutí triaku se C13 vybije přes L2,",
    "   ta omezí proud asi na 1,4 A. Zhasnuto: triak nevede, ale přes C13 teče asi 6 mA. Proto má RC člen 490 nF.",
    "Rm: dva SMD odpory s kódem 111 (110 Ω), zakreslené jen podle fotky. Ostatní spoje ověřeny ohmmetrem.",
):
    s.text(t, 8, y, 1.5)
    y += 3.5
s.save()
