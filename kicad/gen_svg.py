"""Čitelné nákresy desky z layout.py: pohled shora (součástky) a zespodu (pájení, zrcadlově).

Spuštění: python3 gen_svg.py   -> deska-shora.svg, deska-zespodu.svg
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from layout import COLS, ROWS, PITCH, BOARD_W, BOARD_H, MOUNT_IN, NETS, PARTS, LINKS  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
P = 26                       # px na díru
K = P / PITCH                # px na mm
M = 70                       # okraj
W = 2 * M + COLS * P
LEG_H = 150
H = 2 * M + ROWS * P + LEG_H


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;")


def svg(bottom):
    def X(c):
        cc = (COLS - 1 - c) if bottom else c
        return M + P / 2 + cc * P

    def Y(r):
        return M + (ROWS - 1 - r) * P + P / 2

    def xmm(x):  # mm od levého okraje desky (pohled shora)
        return M + ((BOARD_W - x) if bottom else x) * K

    def ymm(y):  # mm od spodního okraje
        return M + (BOARD_H - y) * K

    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" font-family="Inter,Arial,sans-serif">',
         f'<rect width="{W}" height="{H}" fill="#fff"/>',
         f'<rect x="{M}" y="{M}" width="{COLS*P}" height="{ROWS*P}" fill="{"#e9d7a6" if bottom else "#f4e6bd"}" stroke="#8a6d1f" stroke-width="2"/>']
    # montážní díry + hlava šroubu
    for mx in (MOUNT_IN, BOARD_W - MOUNT_IN):
        for my in (MOUNT_IN, BOARD_H - MOUNT_IN):
            o.append(f'<circle cx="{xmm(mx)}" cy="{ymm(my)}" r="{1.6*K}" fill="#fff" stroke="#555"/>'
                     f'<circle cx="{xmm(mx)}" cy="{ymm(my)}" r="{3*K}" fill="none" stroke="#999" stroke-dasharray="3 3"/>')
    # díry
    for c in range(COLS):
        for r in range(ROWS):
            o.append(f'<circle cx="{X(c)}" cy="{Y(r)}" r="{0.85*K}" fill="#c9a44a"/><circle cx="{X(c)}" cy="{Y(r)}" r="{0.45*K}" fill="#fff"/>')
    # čísla
    for c in range(COLS):
        if c % 2 == 0 or c in (1, 5, 7, 9, 16, 28):
            for y in (M - 10, M + ROWS * P + 20):
                o.append(f'<text x="{X(c)}" y="{y}" font-size="12" text-anchor="middle" fill="#555">{c}</text>')
    for r in range(ROWS):
        for x, anchor in ((M - 10, "end"), (M + COLS * P + 10, "start")):
            o.append(f'<text x="{x}" y="{Y(r)+4}" font-size="12" text-anchor="{anchor}" fill="#555">{r}</text>')

    def body(ref, val, p1, p2):
        (c1, r1), (c2, r2) = p1[:2], p2[:2]
        if ref.startswith("X"):
            x0 = xmm(-0.8); x1 = xmm(7.6)
            y0, y1 = Y(r1 - 0.9) if r1 < r2 else Y(r2 - 0.9), Y(max(r1, r2) + 0.9)
            x0, x1 = sorted((x0, x1)); y0, y1 = sorted((y0, y1))
            return (x0, y0, x1, y1, "#4caf50", f"{ref} {val}")
        if ref in ("R5", "R6"):
            return None
        L, Wd = ((22, 10) if ref.startswith("R") else (13, 6))
        cx, cy = (X(c1) + X(c2)) / 2, (Y(r1) + Y(r2)) / 2
        fill = "#ffffff" if ref.startswith("R") else "#ffd84a"
        lab = f"{ref} {val}" + (" (10 mm nad deskou)" if ref.startswith("R") and not bottom else "")
        return (cx - L * K / 2, cy - Wd * K / 2, cx + L * K / 2, cy + Wd * K / 2, fill, lab)

    # součástky (shora plně, zespodu jen tenký obrys)
    for ref, val, _fp, p1, p2, _n in PARTS:
        b = body(ref, val, p1, p2)
        if b:
            x0, y0, x1, y1, fill, lab = b
            if bottom:
                o.append(f'<rect x="{x0}" y="{y0}" width="{x1-x0}" height="{y1-y0}" rx="4" fill="none" stroke="#777" stroke-dasharray="5 4"/>')
                o.append(f'<text x="{(x0+x1)/2}" y="{y0-4}" font-size="11" text-anchor="middle" fill="#666">{esc(lab)}</text>')
            else:
                o.append(f'<rect x="{x0}" y="{y0}" width="{x1-x0}" height="{y1-y0}" rx="5" fill="{fill}" fill-opacity="0.75" stroke="#333"/>')
                o.append(f'<text x="{(x0+x1)/2}" y="{(y0+y1)/2+5}" font-size="13" text-anchor="middle" font-weight="700">{esc(lab)}</text>')
        else:  # vybíjecí odpory nastojato: tělo nad vývodem 1
            c, r = p1[:2]
            o.append(f'<circle cx="{X(c)}" cy="{Y(r)}" r="{1.6*K}" fill="{"none" if bottom else "#d2a679"}" stroke="#333" stroke-width="1.5"/>')
            o.append(f'<text x="{(X(p1[0])+X(p2[0]))/2}" y="{Y(r) + (-12 if r == 12 else 20)}" font-size="11" text-anchor="middle" font-weight="700">{ref} {val}</text>')

    # spoje
    for net, pts in LINKS:
        d = " ".join(f"{X(c)},{Y(r)}" for c, r in pts)
        col = NETS[net][1]
        if bottom:
            o.append(f'<polyline points="{d}" fill="none" stroke="{col}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>')
        else:
            o.append(f'<polyline points="{d}" fill="none" stroke="{col}" stroke-width="3" stroke-dasharray="6 5" stroke-linecap="round" stroke-linejoin="round" opacity="0.8"/>')
    # vývody součástek
    for ref, _val, _fp, p1, p2, _n in PARTS:
        for i, (c, r, net) in enumerate((p1, p2)):
            col = NETS[net][1]
            o.append(f'<circle cx="{X(c)}" cy="{Y(r)}" r="{1.1*K}" fill="{col}" stroke="#000" stroke-width="1.2"/>')
            if bottom:
                o.append(f'<text x="{X(c)}" y="{Y(r)-1.6*K}" font-size="10" text-anchor="middle" fill="#000" font-weight="600">{ref}</text>')
    # názvy uzlů u nejdelšího úseku
    for net, pts in LINKS:
        (c0, r0), (c1, r1) = max(zip(pts, pts[1:]), key=lambda s: abs(s[1][0]-s[0][0]) + abs(s[1][1]-s[0][1]))
        x, y = (X(c0) + X(c1)) / 2, (Y(r0) + Y(r1)) / 2
        dx, dy = (14, 4) if c0 == c1 else (0, -9)
        name = "L′" if net == "L'" else net
        o.append(f'<text x="{x+dx}" y="{y+dy}" font-size="13" font-weight="800" fill="{NETS[net][1]}" text-anchor="{"start" if c0 == c1 else "middle"}" stroke="#fff" stroke-width="3" paint-order="stroke">{name}</text>')

    # strana se stěnou a kabely
    sx = (M - 45) if not bottom else (M + COLS * P + 45)
    o.append(f'<text x="{sx}" y="{Y(12)}" font-size="14" fill="#333" transform="rotate(-90 {sx} {Y(12)})" text-anchor="middle">stěna s kabely</text>')

    # legenda
    ly = M + ROWS * P + 50
    title = ("POHLED ZESPODU (strana pájení, zrcadlově). Plné čáry = holý drát / ohnutý vývod."
             if bottom else "POHLED SHORA (strana součástek). Čárkovaně = spoje vedou zespodu.")
    o.append(f'<text x="{M}" y="{ly-16}" font-size="14" font-weight="700">{title}</text>')
    seen = []
    for net, (desc, col) in NETS.items():
        if col in [c for _, c in seen]:
            continue
        seen.append((net, col))
        desc = "spoje mezi odpory R1–R4 (R12, R23, R34)" if net.startswith("R") and net != "RB" else desc
        i = len(seen) - 1
        yy = ly + 8 + i * 22
        o.append(f'<line x1="{M}" y1="{yy}" x2="{M+32}" y2="{yy}" stroke="{col}" stroke-width="6"/><text x="{M+42}" y="{yy+5}" font-size="13">{esc(desc)}</text>')
    o.append(f'<text x="{M+COLS*P}" y="{ly+8}" font-size="12" text-anchor="end" fill="#555">Díry číslované od 0, sloupec zleva (shora), řada zdola.</text>')
    o.append(f'<text x="{M+COLS*P}" y="{ly+26}" font-size="12" text-anchor="end" fill="#555">Mezi různými uzly vždy aspoň 1 prázdná díra.</text>')
    o.append(f'<text x="{M+COLS*P}" y="{ly+44}" font-size="12" text-anchor="end" fill="#555">Čárkované kruhy v rozích = hlava šroubu.</text>')
    o.append("</svg>")
    return "\n".join(o)


for name, bottom in (("deska-shora.svg", False), ("deska-zespodu.svg", True)):
    with open(os.path.join(HERE, name), "w", encoding="utf-8") as f:
        f.write(svg(bottom))
    print("uloženo", name)
