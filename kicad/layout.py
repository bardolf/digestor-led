"""Rozmístění RC členu na univerzální desce (jediný zdroj pravdy).

Díry se číslují od 0: sloupec c zleva, řada r zdola (pohled shora, levý okraj je u stěny s kabely).
Deska 34 × 14 děr, rozteč 2,54 mm: úzká a dlouhá, zleva svorky, kondenzátory, odpory.
"""

COLS, ROWS, PITCH = 34, 14, 2.54
BOARD_W, BOARD_H = COLS * PITCH, ROWS * PITCH      # 86,36 × 35,56 mm
MOUNT_IN = 3.0                                      # montážní díry 3 mm od okrajů (hlava šroubu ≤ 6 mm mine svorkovnici)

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
    ("X1", "L'",      _X,  (1, 8, "L'"),    (1, 10, "L'"),   "svorkovnice 2pól 5 mm: L′ z desky digestoře + L zdroje"),
    ("C1", "100n X2", _C,  (5, 4, "M"), (5, 0, "N"),     "odrušovač 0,1 µF X2 275 V~"),
    ("C2", "100n X2", _C,  (8, 4, "M"), (8, 0, "N"),     ""),
    ("C3", "100n X2", _C,  (5, 10, "M"), (5, 6, "N"),    ""),
    ("C4", "100n X2", _C,  (8, 10, "M"), (8, 6, "N"),    ""),
    ("R5", "470k",    _RB, (10, 2, "RB"), (10, 0, "N"),   "vybíjecí, nastojato"),
    ("R6", "470k",    _RB, (11, 4, "M"),    (11, 2, "RB"),   "vybíjecí, nastojato"),
    ("R1", "100R 5W", _RP, (14, 0, "R12"), (14, 11, "M"),  "10 mm nad deskou"),
    ("R2", "100R 5W", _RP, (19, 11, "R23"), (19, 0, "R12"), "10 mm nad deskou"),
    ("R3", "100R 5W", _RP, (24, 0, "R34"), (24, 11, "R23"),  "10 mm nad deskou"),
    ("R4", "100R 5W", _RP, (29, 11, "L'"), (29, 0, "R34"),  "10 mm nad deskou"),
]

# spoje po spodní straně (holý drát / ohnutý vývod): uzel, body (c, r)
LINKS = [
    ("N",   [(1, 4), (1, 6)]),
    ("N",   [(1, 6), (8, 6)]),
    ("N",   [(3, 6), (3, 0), (10, 0)]),
    ("M",   [(5, 4), (11, 4)]),
    ("M",   [(10, 4), (10, 10)]),
    ("M",   [(5, 10), (14, 10), (14, 11)]),
    ("RB",  [(10, 2), (11, 2)]),
    ("R12", [(14, 0), (19, 0)]),
    ("R23", [(19, 11), (24, 11)]),
    ("R34", [(24, 0), (29, 0)]),
    ("L'",  [(1, 8), (1, 10)]),
    ("L'",  [(1, 10), (3, 10), (3, 13), (29, 13), (29, 11)]),
]

# popisky na potisku: text, sloupec, řada, velikost (mm)
TEXT_TOP = [
    ("N", 3.3, 5, 1.8), ("L'", 3.3, 9, 1.8), ("C1-C4", 6.5, 12.2, 1.9), ("R5", 11.8, 0, 1.4), ("R6", 10.6, 5.6, 1.4),
    ("R1", 14, 12.4, 2.0), ("R2", 19, 12.4, 2.0), ("R3", 24, 12.4, 2.0), ("R4", 29, 12.4, 2.0),
]
TEXT_BOTTOM = [
    ("N", 2, 3.4, 2.4), ("L'", 2, 8.9, 2.4), ("N", 4, 1.5, 2.4), ("L'", 16.5, 12, 2.2), ("M", 11.5, 7.5, 2.6),
    ("C1", 5.2, 2.4, 1.8), ("C2", 8, 2.4, 1.8), ("C3", 5.2, 8, 1.8), ("C4", 8, 8, 1.8), ("R5", 11.8, 0.4, 1.6), ("R6", 12.8, 3.4, 1.6),
    ("R1", 14, 1.6, 2.0), ("R2", 19, 1.6, 2.0), ("R3", 24, 1.6, 2.0), ("R4", 29, 1.6, 2.0),
    ("R1", 15.5, 10.5, 2.0), ("R2", 19, 9.5, 2.0), ("R3", 24, 9.5, 2.0), ("R4", 29, 9.5, 2.0),
]
