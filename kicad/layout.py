"""Rozmístění RC členu na univerzální desce (jediný zdroj pravdy).

Díry se číslují od 0: sloupec c zleva, řada r zdola (pohled shora, levý okraj je u stěny s kabely).
Deska 28 × 22 děr, rozteč 2,54 mm, krabička nejvýš 90 mm dlouhá a 70 mm široká.
Vlevo svorky, pojistka, C1, vybíjecí odpory a nad nimi C2, vpravo čtyři výkonové odpory naležato pod sebou.
"""

COLS, ROWS, PITCH = 28, 22, 2.54
BOARD_W, BOARD_H = COLS * PITCH, ROWS * PITCH      # 71,12 × 55,88 mm
# montážní díry přesně v dírách rastru, převrtat na Ø 3,2 mm (hlava šroubu do Ø 6 mm)
MOUNT = [(1, 1), (26, 1), (1, 20), (26, 20)]

# uzly: název -> popis
NETS = {
    "L'":  "L′ z triaku: svorka X1, pojistka F1",
    "LF":  "L′ za pojistkou: F1, konec R4",
    "N":   "N: svorka X2, kondenzátory C1 a C2, R5",
    "M":   "M: kondenzátory C1 a C2, R6, začátek R1",
    "R12": "spoj R1–R2",
    "R23": "spoj R2–R3",
    "R34": "spoj R3–R4",
    "RB":  "střed R5–R6",
}

_X = "TerminalBlock_Phoenix:TerminalBlock_Phoenix_MKDS-1,5-2-5.08_1x02_P5.08mm_Horizontal"
_F = "Fuse:Fuseholder_Cylinder-5x20mm_Stelvio-Kontek_PTF78_Horizontal_Open"
_C = "Capacitor_THT:C_Rect_L26.5mm_W7.0mm_P22.50mm_MKS4"
_C2 = "Capacitor_THT:C_Rect_L13.0mm_W6.0mm_P10.00mm_FKS3_FKP3_MKS4"
_RB = "Resistor_THT:R_Axial_DIN0207_L6.3mm_D2.5mm_P5.08mm_Vertical"
_RP = "Resistor_THT:R_Axial_Power_L25.0mm_W9.0mm_P27.94mm"

# součástky: ref, hodnota, footprint (knihovna:jméno), vývod 1 (c, r, uzel), vývod 2 (c, r, uzel), poznámka
PARTS = [
    ("X2", "N",       _X,  (1, 4, "N"),     (1, 6, "N"),     "svorkovnice 2pól 5 mm: N z desky digestoře + N zdroje"),
    ("X1", "L'",      _X,  (1, 8, "L'"),    (1, 10, "L'"),   "svorkovnice 2pól 5 mm: L′ z desky digestoře + L zdroje"),
    ("F1", "T200mA",  _F,  (5, 12, "L'"),   (5, 3, "LF"),    "pojistka 5 × 20 mm v držáku s krytem, díry převrtat na 1,5 mm"),
    ("C1", "390n X2", _C,  (9, 12, "M"),    (9, 3, "N"),     "odrušovač X2 275 V~ s označením 474M (0,47 µF), náš kus má 390 nF, rozteč 22,5 mm"),
    ("C2", "100n X2", _C2, (11, 15, "M"),   (7, 15, "N"),    "odrušovač 0,1 µF X2 275 V~, rozteč 10 mm, paralelně k C1, dohromady 490 nF"),
    ("R6", "470k",    _RB, (12, 9, "M"),    (12, 7, "RB"),   "vybíjecí, nastojato"),
    ("R5", "470k",    _RB, (12, 5, "RB"),   (12, 3, "N"),    "vybíjecí, nastojato"),
    ("R1", "100R 5W", _RP, (25, 18, "R12"), (14, 18, "M"),   "naležato, 5 mm nad deskou"),
    ("R2", "100R 5W", _RP, (14, 13, "R23"), (25, 13, "R12"), "naležato, 5 mm nad deskou"),
    ("R3", "100R 5W", _RP, (25, 8, "R34"),  (14, 8, "R23"),  "naležato, 5 mm nad deskou"),
    ("R4", "100R 5W", _RP, (14, 3, "LF"),   (25, 3, "R34"),  "naležato, 5 mm nad deskou"),
]

# spoje po spodní straně (holý drát / ohnutý vývod): uzel, body (c, r)
LINKS = [
    ("L'",  [(1, 8), (1, 10)]),
    ("L'",  [(1, 10), (3, 10), (3, 12), (5, 12)]),
    ("LF",  [(5, 3), (5, 1), (14, 1), (14, 3)]),
    ("N",   [(1, 4), (1, 6), (7, 6), (7, 3), (12, 3)]),
    ("N",   [(7, 6), (7, 15)]),
    ("M",   [(9, 12), (12, 12)]),
    ("M",   [(12, 9), (12, 18), (14, 18)]),
    ("M",   [(11, 15), (12, 15)]),
    ("RB",  [(12, 5), (12, 7)]),
    ("R12", [(25, 13), (25, 18)]),
    ("R23", [(14, 8), (14, 13)]),
    ("R34", [(25, 3), (25, 8)]),
]

# popisky na potisku: text, sloupec, řada, velikost (mm)
TEXT_TOP = [
    ("N", 3.5, 1.5, 1.9), ("L'", 3, 13, 2.2), ("F1", 5.2, 13.5, 1.8), ("C1", 9, 1.3, 1.9), ("C2", 9, 17.4, 1.9),
    ("R5", 13.4, 4.2, 1.5), ("R6", 13.4, 10.6, 1.5),
    ("R1", 19.5, 18, 1.9), ("R2", 19.5, 13, 1.9), ("R3", 19.5, 8, 1.9), ("R4", 19.5, 3, 1.9),
]
TEXT_BOTTOM = [
    ("N", 2, 4.9, 2.4), ("L'", 2, 8.6, 2.4), ("N", 8.3, 9, 2.4), ("LF", 10, 0.1, 2.4), ("M", 13.2, 16.6, 2.2),
    ("F1", 5, 4.5, 1.8), ("F1", 5, 10.5, 1.8), ("C1", 9, 4.5, 1.8), ("C1", 9, 10.5, 1.8), ("C2", 7, 16.6, 1.6), ("C2", 11, 16.6, 1.6),
    ("R5", 10.6, 4.6, 1.6), ("R6", 10.6, 8, 1.6),
    ("R1", 16.3, 19.3, 2.0), ("R2", 16.3, 14.3, 2.0), ("R3", 16.3, 9.3, 2.0), ("R4", 16.3, 4.3, 2.0),
    ("R1", 22.7, 19.3, 2.0), ("R2", 22.7, 14.3, 2.0), ("R3", 22.7, 9.3, 2.0), ("R4", 22.7, 4.3, 2.0),
]
