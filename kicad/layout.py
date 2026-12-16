"""Rozmístění RC členu na univerzální desce (jediný zdroj pravdy).

Díry se číslují od 0: sloupec c zleva, řada r zdola (pohled shora, levý okraj je u stěny s kabely).
Deska 34 × 15 děr, rozteč 2,54 mm: úzká a dlouhá, zleva svorky, pojistka, kondenzátor, odpory.
"""

COLS, ROWS, PITCH = 34, 15, 2.54
BOARD_W, BOARD_H = COLS * PITCH, ROWS * PITCH      # 86,36 × 38,1 mm
# montážní díry přesně v dírách rastru, převrtat na Ø 3,2 mm (hlava šroubu do Ø 6 mm)
MOUNT = [(1, 1), (32, 1), (1, 13), (32, 13)]

# uzly: název -> popis
NETS = {
    "L'":  "L′ z triaku: svorka X1, pojistka F1",
    "LF":  "L′ za pojistkou: F1, konec R4",
    "N":   "N: svorka X2, kondenzátor, R5",
    "M":   "M: kondenzátor, R6, začátek R1",
    "R12": "spoj R1–R2",
    "R23": "spoj R2–R3",
    "R34": "spoj R3–R4",
    "RB":  "střed R5–R6",
}

_X = "TerminalBlock_Phoenix:TerminalBlock_Phoenix_MKDS-1,5-2-5.08_1x02_P5.08mm_Horizontal"
_F = "Fuse:Fuseholder_Cylinder-5x20mm_Stelvio-Kontek_PTF78_Horizontal_Open"
_C = "Capacitor_THT:C_Rect_L26.5mm_W7.0mm_P22.50mm_MKS4"
_RB = "Resistor_THT:R_Axial_DIN0207_L6.3mm_D2.5mm_P5.08mm_Vertical"
_RP = "Resistor_THT:R_Axial_Power_L25.0mm_W9.0mm_P27.94mm"

# součástky: ref, hodnota, footprint (knihovna:jméno), vývod 1 (c, r, uzel), vývod 2 (c, r, uzel), poznámka
PARTS = [
    ("X2", "N",       _X,  (1, 4, "N"),     (1, 6, "N"),     "svorkovnice 2pól 5 mm: N z desky digestoře + N zdroje"),
    ("X1", "L'",      _X,  (1, 8, "L'"),    (1, 10, "L'"),    "svorkovnice 2pól 5 mm: L′ z desky digestoře + L zdroje"),
    ("F1", "T200mA",  _F,  (5, 12, "L'"),   (5, 3, "LF"),    "pojistka 5 × 20 mm v držáku s krytem, díry převrtat na 1,5 mm"),
    ("C1", "470n X2", _C,  (9, 2, "M"),     (9, 11, "N"),    "odrušovač 0,47 µF X2 275 V~, rozteč 22,5 mm"),
    ("R6", "470k",    _RB, (11, 2, "M"),    (11, 4, "RB"),   "vybíjecí, nastojato"),
    ("R5", "470k",    _RB, (11, 6, "RB"),   (11, 8, "N"),    "vybíjecí, nastojato"),
    ("R1", "100R 5W", _RP, (14, 13, "R12"), (14, 2, "M"),    "5 mm nad deskou"),
    ("R2", "100R 5W", _RP, (19, 2, "R23"),  (19, 13, "R12"), "5 mm nad deskou"),
    ("R3", "100R 5W", _RP, (24, 13, "R34"), (24, 2, "R23"),  "5 mm nad deskou"),
    ("R4", "100R 5W", _RP, (29, 2, "LF"),   (29, 13, "R34"), "5 mm nad deskou"),
]

# spoje po spodní straně (holý drát / ohnutý vývod): uzel, body (c, r)
LINKS = [
    ("L'",  [(1, 8), (1, 10)]),
    ("L'",  [(1, 10), (3, 10), (3, 12), (5, 12)]),
    ("LF",  [(5, 3), (5, 0), (29, 0), (29, 2)]),
    ("N",   [(1, 4), (1, 6), (7, 6), (7, 11), (11, 11), (11, 8)]),
    ("M",   [(9, 2), (14, 2)]),
    ("RB",  [(11, 4), (11, 6)]),
    ("R12", [(14, 13), (19, 13)]),
    ("R23", [(19, 2), (24, 2)]),
    ("R34", [(24, 13), (29, 13)]),
]

# popisky na potisku: text, sloupec, řada, velikost (mm)
TEXT_TOP = [
    ("N", 3.5, 1.5, 1.9), ("L'", 3, 13, 2.2), ("F1", 5.2, 13.5, 1.8), ("C1", 9, 13, 1.9), ("R6", 11, 0.5, 1.5), ("R5", 11, 9.5, 1.5),
    ("R1", 14, 0.5, 1.9), ("R2", 19, 0.5, 1.9), ("R3", 24, 0.5, 1.9), ("R4", 29, 0.5, 1.9),
]
TEXT_BOTTOM = [
    ("N", 2, 4.9, 2.4), ("L'", 2, 8.6, 2.4), ("N", 8, 8.5, 2.4), ("LF", 17, 1, 2.6), ("M", 12, 3.4, 2.4),
    ("F1", 5, 4.5, 1.8), ("F1", 5, 10.5, 1.8), ("C1", 9, 3.5, 1.8), ("C1", 9, 9.5, 1.8), ("R6", 12.5, 5.5, 1.6), ("R5", 12.5, 7.5, 1.6),
    ("R1", 14, 3.5, 2.0), ("R2", 19, 3.5, 2.0), ("R3", 24, 3.5, 2.0), ("R4", 29, 3.5, 2.0),
    ("R1", 14, 11.5, 2.0), ("R2", 19, 11.5, 2.0), ("R3", 24, 11.5, 2.0), ("R4", 29, 11.5, 2.0),
]
