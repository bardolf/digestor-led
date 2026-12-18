"""Rozmístění RC členu na univerzální desce (jediný zdroj pravdy).

Díry se číslují (sloupec, řada) od 1, sloupec zleva a řada shora, při pohledu na stranu součástek
(bez mědi) se svorkovnicemi vlevo. Díra (1, 1) je vlevo nahoře.
Deska 28 × 22 děr, rozteč 2,54 mm, krabička nejvýš 90 mm dlouhá a 70 mm široká.
Vlevo svorky, pojistka, C1, vybíjecí odpory a nad nimi C2, vpravo čtyři výkonové odpory naležato pod sebou.
"""

COLS, ROWS, PITCH = 28, 22, 2.54
BOARD_W, BOARD_H = COLS * PITCH, ROWS * PITCH      # 71,12 × 55,88 mm
# montážní díry přesně v dírách rastru, převrtat na Ø 3,2 mm (hlava šroubu do Ø 6 mm)
MOUNT = [(2, 2), (27, 2), (2, 21), (27, 21)]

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
_RP = "Resistor_THT:R_Axial_Power_L20.0mm_W6.4mm_P25.40mm"   # rozteč 10 děr; skutečný odpor 22 × 10 × 10 mm

# součástky: ref, hodnota, footprint (knihovna:jméno), vývod 1 (c, r, uzel), vývod 2 (c, r, uzel), poznámka
PARTS = [
    ("X2", "N",       _X,  (2, 18, "N"),    (2, 16, "N"),    "svorkovnice 2pól 5 mm: N z desky digestoře + N zdroje"),
    ("X1", "L'",      _X,  (2, 14, "L'"),   (2, 12, "L'"),   "svorkovnice 2pól 5 mm: L′ z desky digestoře + L zdroje"),
    ("F1", "T200mA",  _F,  (6, 10, "L'"),   (6, 19, "LF"),   "pojistka 5 × 20 mm v držáku s krytem, díry převrtat na 1,5 mm"),
    ("C1", "390n X2", _C,  (10, 10, "M"),   (10, 19, "N"),   "odrušovač X2 275 V~ s označením 474M (0,47 µF), náš kus má 390 nF, rozteč 22,5 mm"),
    ("C2", "100n X2", _C2, (12, 7, "M"),    (8, 7, "N"),     "odrušovač 0,1 µF X2 275 V~, rozteč 10 mm, paralelně k C1, dohromady 490 nF"),
    ("R6", "470k",    _RB, (13, 13, "M"),   (13, 15, "RB"),  "vybíjecí, nastojato"),
    ("R5", "470k",    _RB, (13, 17, "RB"),  (13, 19, "N"),   "vybíjecí, nastojato"),
    ("R1", "100R 5W", _RP, (25, 4, "R12"),  (15, 4, "M"),    "naležato, 5 mm nad deskou"),
    ("R2", "100R 5W", _RP, (15, 9, "R23"),  (25, 9, "R12"),  "naležato, 5 mm nad deskou"),
    ("R3", "100R 5W", _RP, (25, 14, "R34"), (15, 14, "R23"), "naležato, 5 mm nad deskou"),
    ("R4", "100R 5W", _RP, (15, 19, "LF"),  (25, 19, "R34"), "naležato, 5 mm nad deskou"),
]

# spoje po spodní straně (holý drát / ohnutý vývod): uzel, body (c, r)
LINKS = [
    ("L'",  [(2, 14), (2, 12)]),
    ("L'",  [(2, 12), (4, 12), (4, 10), (6, 10)]),
    ("LF",  [(6, 19), (6, 21), (15, 21), (15, 19)]),
    ("N",   [(2, 18), (2, 16), (8, 16), (8, 19), (13, 19)]),
    ("N",   [(8, 16), (8, 7)]),
    ("M",   [(10, 10), (13, 10)]),
    ("M",   [(13, 13), (13, 4), (15, 4)]),
    ("M",   [(12, 7), (13, 7)]),
    ("RB",  [(13, 17), (13, 15)]),
    ("R12", [(25, 9), (25, 4)]),
    ("R23", [(15, 14), (15, 9)]),
    ("R34", [(25, 19), (25, 14)]),
]

# popisky na potisku: text, sloupec, řada, velikost (mm)
TEXT_TOP = [
    ("N", 4.5, 20.5, 1.9), ("L'", 4, 9, 2.2), ("F1", 6.2, 8.5, 1.8), ("C1", 10, 20.7, 1.9), ("C2", 10, 4.6, 1.9),
    ("R5", 14.4, 17.8, 1.5), ("R6", 14.4, 11.4, 1.5),
    ("R1", 20, 4, 1.9), ("R2", 20, 9, 1.9), ("R3", 20, 14, 1.9), ("R4", 20, 19, 1.9),
]
TEXT_BOTTOM = [
    ("N", 3, 17.1, 2.4), ("L'", 3, 13.4, 2.4), ("N", 9.3, 13, 2.4), ("LF", 11, 21.9, 2.4), ("M", 14.2, 5.4, 2.2),
    ("F1", 6, 17.5, 1.8), ("F1", 6, 11.5, 1.8), ("C1", 10, 17.5, 1.8), ("C1", 10, 11.5, 1.8), ("C2", 8, 5.4, 1.6), ("C2", 12, 5.4, 1.6),
    ("R5", 11.6, 17.4, 1.6), ("R6", 11.6, 14, 1.6),
    ("R1", 17.3, 2.7, 2.0), ("R2", 17.3, 7.7, 2.0), ("R3", 17.3, 12.7, 2.0), ("R4", 17.3, 17.7, 2.0),
    ("R1", 22.7, 2.7, 2.0), ("R2", 22.7, 7.7, 2.0), ("R3", 22.7, 12.7, 2.0), ("R4", 22.7, 17.7, 2.0),
]
