"""Rozmístění RC členu na univerzální desce (jediný zdroj pravdy).

Díry se číslují od 0: sloupec c zleva, řada r zdola (pohled shora, levý okraj je u stěny s kabely).
Deska 34 × 15 děr, rozteč 2,54 mm: úzká a dlouhá, zleva svorky, kondenzátory, odpory.
"""

COLS, ROWS, PITCH = 34, 15, 2.54
BOARD_W, BOARD_H = COLS * PITCH, ROWS * PITCH      # 86,36 × 38,1 mm
# montážní díry přesně v dírách rastru, převrtat na Ø 3,2 mm (hlava šroubu do Ø 6 mm)
MOUNT = [(1, 1), (32, 1), (1, 13), (32, 13)]

# uzly: název -> popis
NETS = {
    "L'":  "L′ z triaku: svorka X1, konec R4",
    "N":   "N: svorka X2, kondenzátory, R5",
    "M":   "M: kondenzátory, R6, začátek R1",
    "R12": "spoj R1–R2",
    "R23": "spoj R2–R3",
    "R34": "spoj R3–R4",
    "RB":  "střed R5–R6",
}

_X = "TerminalBlock_Phoenix:TerminalBlock_Phoenix_MKDS-1,5-2-5.08_1x02_P5.08mm_Horizontal"
_C = "Capacitor_THT:C_Rect_L13.0mm_W6.0mm_P10.00mm_FKS3_FKP3_MKS4"
_RB = "Resistor_THT:R_Axial_DIN0207_L6.3mm_D2.5mm_P5.08mm_Vertical"
_RP = "Resistor_THT:R_Axial_Power_L25.0mm_W9.0mm_P27.94mm"

# součástky: ref, hodnota, footprint (knihovna:jméno), vývod 1 (c, r, uzel), vývod 2 (c, r, uzel), poznámka
PARTS = [
    ("X2", "N",       _X,  (1, 4, "N"),     (1, 6, "N"),     "svorkovnice 2pól 5 mm: N z desky digestoře + N zdroje"),
    ("X1", "L'",      _X,  (1, 8, "L'"),    (1, 10, "L'"),    "svorkovnice 2pól 5 mm: L′ z desky digestoře + L zdroje"),
    ("C1", "100n X2", _C,  (5, 5, "M"), (5, 1, "N"),     "odrušovač 0,1 µF X2 275 V~"),
    ("C2", "100n X2", _C,  (8, 5, "M"), (8, 1, "N"),     ""),
    ("C3", "100n X2", _C,  (5, 11, "M"), (5, 7, "N"),    ""),
    ("C4", "100n X2", _C,  (8, 11, "M"), (8, 7, "N"),    ""),
    ("R5", "470k",    _RB, (10, 3, "RB"), (10, 1, "N"),   "vybíjecí, nastojato"),
    ("R6", "470k",    _RB, (11, 5, "M"),    (11, 3, "RB"),   "vybíjecí, nastojato"),
    ("R1", "100R 5W", _RP, (14, 1, "R12"), (14, 12, "M"),  "10 mm nad deskou"),
    ("R2", "100R 5W", _RP, (19, 12, "R23"), (19, 1, "R12"), "10 mm nad deskou"),
    ("R3", "100R 5W", _RP, (24, 1, "R34"), (24, 12, "R23"),  "10 mm nad deskou"),
    ("R4", "100R 5W", _RP, (29, 12, "L'"), (29, 1, "R34"),  "10 mm nad deskou"),
]

# spoje po spodní straně (holý drát / ohnutý vývod): uzel, body (c, r)
LINKS = [
    ("N",   [(1, 4), (1, 6), (3, 6)]),
    ("N",   [(8, 7), (3, 7), (3, 1), (10, 1)]),
    ("M",   [(5, 5), (11, 5)]),
    ("M",   [(10, 5), (10, 11)]),
    ("M",   [(5, 11), (14, 11), (14, 12)]),
    ("RB",  [(10, 3), (11, 3)]),
    ("R12", [(14, 1), (19, 1)]),
    ("R23", [(19, 12), (24, 12)]),
    ("R34", [(24, 1), (29, 1)]),
    ("L'",  [(1, 8), (1, 10)]),
    ("L'",  [(1, 10), (3, 10), (3, 14), (29, 14), (29, 12)]),
]

# popisky na potisku: text, sloupec, řada, velikost (mm)
TEXT_TOP = [
    ("N", 3.3, 5, 1.8), ("L'", 3.3, 9, 1.8), ("C1-C4", 6.5, 13.2, 1.9), ("R5", 11.8, 1, 1.4), ("R6", 11, 6.5, 1.4),
    ("R1", 14, 13.4, 2.0), ("R2", 19, 13.4, 2.0), ("R3", 24, 13.4, 2.0), ("R4", 29, 13.4, 2.0),
]
TEXT_BOTTOM = [
    ("N", 2, 5, 2.4), ("L'", 2, 9, 2.4), ("N", 4, 2.5, 2.4), ("L'", 16.5, 13, 2.2), ("M", 11.5, 8.5, 2.6),
    ("C1", 5.2, 3.4, 1.8), ("C2", 8, 3.4, 1.8), ("C3", 5.2, 9, 1.8), ("C4", 8, 9, 1.8), ("R5", 11.8, 1.4, 1.6), ("R6", 12.8, 4.4, 1.6),
    ("R1", 14, 2.6, 2.0), ("R2", 19, 2.6, 2.0), ("R3", 24, 2.6, 2.0), ("R4", 29, 2.6, 2.0),
    ("R1", 15.5, 11.5, 2.0), ("R2", 19, 10.5, 2.0), ("R3", 24, 10.5, 2.0), ("R4", 29, 10.5, 2.0),
]
