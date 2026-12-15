"""Rozmístění RC členu na univerzální desce (jediný zdroj pravdy).

Díry se číslují od 0: sloupec c zleva, řada r zdola (pohled shora, levý okraj je u stěny s kabely).
Deska 30 × 24 děr, rozteč 2,54 mm.
"""

COLS, ROWS, PITCH = 30, 24, 2.54
BOARD_W, BOARD_H = COLS * PITCH, ROWS * PITCH      # 76,2 × 60,96 mm
MOUNT_IN = 3.5                                      # montážní díry 3,5 mm od okrajů

# uzly: název -> (popis, barva)
NETS = {
    "L'":  ("L′ z triaku: svorka X1, konec R4", "#d62728"),
    "N":   ("N: svorka X2, levé vývody C1–C4, R5", "#1f5fd6"),
    "M":   ("M: pravé vývody C1–C4, R6, začátek R1", "#2a9d3a"),
    "R12": ("spoj R1–R2", "#8e44ad"),
    "R23": ("spoj R2–R3", "#8e44ad"),
    "R34": ("spoj R3–R4", "#8e44ad"),
    "RB":  ("střed R5–R6", "#e67e22"),
}

# součástky: ref, hodnota, footprint (knihovna:jméno), vývod 1 (c, r, uzel), vývod 2 (c, r, uzel), poznámka
PARTS = [
    ("X2", "N",      "TerminalBlock_Phoenix:TerminalBlock_Phoenix_MKDS-1,5-2-5.08_1x02_P5.08mm_Horizontal", (1, 9, "N"),   (1, 11, "N"),   "svorkovnice 2pól 5 mm: N z desky digestoře + N zdroje"),
    ("X1", "L'",     "TerminalBlock_Phoenix:TerminalBlock_Phoenix_MKDS-1,5-2-5.08_1x02_P5.08mm_Horizontal", (1, 13, "L'"),  (1, 15, "L'"),  "svorkovnice 2pól 5 mm: L′ z desky digestoře + L zdroje"),
    ("C1", "100n X2", "Capacitor_THT:C_Rect_L13.0mm_W6.0mm_P10.00mm_FKS3_FKP3_MKS4", (5, 4, "N"),  (9, 4, "M"),  "odrušovač 0,1 µF X2 275 V~"),
    ("C2", "100n X2", "Capacitor_THT:C_Rect_L13.0mm_W6.0mm_P10.00mm_FKS3_FKP3_MKS4", (5, 9, "N"),  (9, 9, "M"),  ""),
    ("C3", "100n X2", "Capacitor_THT:C_Rect_L13.0mm_W6.0mm_P10.00mm_FKS3_FKP3_MKS4", (5, 14, "N"), (9, 14, "M"), ""),
    ("C4", "100n X2", "Capacitor_THT:C_Rect_L13.0mm_W6.0mm_P10.00mm_FKS3_FKP3_MKS4", (5, 19, "N"), (9, 19, "M"), ""),
    ("R5", "470k",   "Resistor_THT:R_Axial_DIN0207_L6.3mm_D2.5mm_P5.08mm_Vertical", (5, 11, "N"), (7, 11, "RB"), "vybíjecí, nastojato"),
    ("R6", "470k",   "Resistor_THT:R_Axial_DIN0207_L6.3mm_D2.5mm_P5.08mm_Vertical", (9, 12, "M"), (7, 12, "RB"), "vybíjecí, nastojato"),
    ("R1", "100R 5W", "Resistor_THT:R_Axial_Power_L25.0mm_W9.0mm_P30.48mm", (16, 4, "M"),   (28, 4, "R12"),  "10 mm nad deskou"),
    ("R2", "100R 5W", "Resistor_THT:R_Axial_Power_L25.0mm_W9.0mm_P30.48mm", (28, 9, "R12"), (16, 9, "R23"),  "10 mm nad deskou"),
    ("R3", "100R 5W", "Resistor_THT:R_Axial_Power_L25.0mm_W9.0mm_P30.48mm", (16, 14, "R23"), (28, 14, "R34"), "10 mm nad deskou"),
    ("R4", "100R 5W", "Resistor_THT:R_Axial_Power_L25.0mm_W9.0mm_P30.48mm", (28, 19, "R34"), (16, 19, "L'"), "10 mm nad deskou"),
]

# spoje po spodní straně (holý drát / ohnutý vývod): uzel, body (c, r)
LINKS = [
    ("N",   [(1, 9), (1, 11)]),
    ("N",   [(1, 9), (5, 9)]),
    ("N",   [(5, 4), (5, 19)]),
    ("M",   [(9, 4), (9, 19)]),
    ("M",   [(9, 4), (9, 2), (16, 2), (16, 4)]),
    ("RB",  [(7, 11), (7, 12)]),
    ("R12", [(28, 4), (28, 9)]),
    ("R23", [(16, 9), (16, 14)]),
    ("R34", [(28, 14), (28, 19)]),
    ("L'",  [(1, 13), (1, 15)]),
    ("L'",  [(1, 15), (2, 15), (2, 21), (16, 21), (16, 19)]),
]
