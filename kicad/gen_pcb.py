"""Vygeneruje desku rc-clen.kicad_pcb z layout.py.

Spuštění: python3 gen_pcb.py   (potřebuje KiCad 10 s modulem pcbnew)
"""
import math
import os
import sys
import uuid

import pcbnew

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from layout import COLS, ROWS, PITCH, BOARD_W, BOARD_H, MOUNT_IN, NETS, PARTS, LINKS, TEXT_TOP, TEXT_BOTTOM  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
FPDIR = "/usr/share/kicad/footprints"
X0, Y0 = 100.0, 60.0                     # levý horní roh desky v souřadnicích KiCadu (mm)
RES_LIFT = 10.0                          # výkonové odpory 10 mm nad deskou


def mm(v):
    return pcbnew.FromMM(v)


def hole(c, r):
    """Střed díry (c, r) v mm, KiCad má osu Y dolů."""
    return X0 + PITCH / 2 + c * PITCH, Y0 + BOARD_H - PITCH / 2 - r * PITCH


def vec(x, y):
    return pcbnew.VECTOR2I(mm(x), mm(y))


# ---------- kontrola odstupů: různé uzly aspoň o 2 díry (jedna prázdná mezi) ----------
def occupied():
    occ = {}
    for ref, _v, _fp, p1, p2, _n in PARTS:
        for c, r, net in (p1, p2):
            occ.setdefault((c, r), set()).add(net)
    for net, pts in LINKS:
        for (c0, r0), (c1, r1) in zip(pts, pts[1:]):
            n = max(abs(c1 - c0), abs(r1 - r0))
            for i in range(n + 1):
                occ.setdefault((c0 + (c1 - c0) * i // n, r0 + (r1 - r0) * i // n), set()).add(net)
    return occ


def check():
    occ = occupied()
    bad = []
    for (c, r), nets in occ.items():
        if len(nets) > 1:
            bad.append(f"díra {c},{r}: více uzlů {nets}")
        for (c2, r2), nets2 in occ.items():
            if (c2, r2) <= (c, r):
                continue
            if max(abs(c2 - c), abs(r2 - r)) < 2 and nets != nets2:
                bad.append(f"{c},{r} {nets} je hned vedle {c2},{r2} {nets2}")
    # rohy: hlava šroubu M3 (~Ø 6 mm) kolem montážní díry
    for (c, r), nets in occ.items():
        x, y = PITCH / 2 + c * PITCH, PITCH / 2 + r * PITCH
        for mx in (MOUNT_IN, BOARD_W - MOUNT_IN):
            for my in (MOUNT_IN, BOARD_H - MOUNT_IN):
                if math.hypot(x - mx, y - my) < 3.0 + 0.9:
                    bad.append(f"{c},{r} {nets} je pod hlavou šroubu")
    return occ, bad


# ---------- deska ----------
def load_fp(fullname):
    lib, name = fullname.split(":")
    fp = pcbnew.FootprintLoad(os.path.join(FPDIR, lib + ".pretty"), name)
    if fp is None:
        raise SystemExit(f"footprint nenalezen: {fullname}")
    fp.SetFPID(pcbnew.LIB_ID(lib, name))
    return fp


def place(board, fp, p1, p2):
    """Natočí a posune footprint tak, aby vývod 1 seděl na p1 a vývod 2 co nejblíž p2."""
    t1, t2 = hole(*p1[:2]), hole(*p2[:2])
    best = None
    for ang in (0, 90, 180, 270):
        fp.SetOrientationDegrees(ang)
        fp.SetPosition(vec(0, 0))
        pads = {p.GetNumber(): p for p in fp.Pads()}
        a, b = pads["1"].GetPosition(), pads["2"].GetPosition()
        dx, dy = t1[0] - pcbnew.ToMM(a.x), t1[1] - pcbnew.ToMM(a.y)
        err = math.hypot(pcbnew.ToMM(b.x) + dx - t2[0], pcbnew.ToMM(b.y) + dy - t2[1])
        if best is None or err < best[0] - 1e-6:
            best = (err, ang, dx, dy)
    err, ang, dx, dy = best
    fp.SetOrientationDegrees(ang)
    fp.SetPosition(vec(dx, dy))
    return err


def main():
    occ, bad = check()
    if bad:
        print("\n".join(bad))
        raise SystemExit("rozmístění porušuje odstupy")

    board = pcbnew.BOARD()
    nets = {}
    for name in NETS:
        n = pcbnew.NETINFO_ITEM(board, "/" + name)      # lokální jména ve schématu mají předponu /
        board.Add(n)
        nets[name] = n

    # obrys
    def edge(x0, y0, x1, y1):
        s = pcbnew.PCB_SHAPE(board)
        s.SetShape(pcbnew.SHAPE_T_SEGMENT)
        s.SetStart(vec(x0, y0)); s.SetEnd(vec(x1, y1))
        s.SetLayer(pcbnew.Edge_Cuts); s.SetWidth(mm(0.1))
        board.Add(s)
    edge(X0, Y0, X0 + BOARD_W, Y0); edge(X0 + BOARD_W, Y0, X0 + BOARD_W, Y0 + BOARD_H)
    edge(X0 + BOARD_W, Y0 + BOARD_H, X0, Y0 + BOARD_H); edge(X0, Y0 + BOARD_H, X0, Y0)

    used = []
    for ref, val, fpname, p1, p2, _note in PARTS:
        fp = load_fp(fpname)
        fp.SetReference(ref); fp.SetValue(val)
        # vazba na symbol ve schématu (stejné UUID jako v gen_sch.py)
        fp.SetPath(pcbnew.KIID_PATH("/" + str(uuid.uuid5(uuid.NAMESPACE_URL, "rc-clen/" + ref))))
        err = place(board, fp, p1, p2)
        if err > 0.3:
            print(f"pozor: {ref} vývod 2 je {err:.2f} mm od díry {p2[:2]}")
        for pad in fp.Pads():
            pad.SetNet(nets[p1[2] if pad.GetNumber() == "1" else p2[2]])
            pp = pad.GetPosition(); used.append((pcbnew.ToMM(pp.x), pcbnew.ToMM(pp.y)))
        fp.Value().SetVisible(False); fp.Reference().SetVisible(False)   # popisky viz TEXT_*
        board.Add(fp)

    # montážní díry
    for i, (mx, my) in enumerate([(MOUNT_IN, MOUNT_IN), (BOARD_W - MOUNT_IN, MOUNT_IN),
                                  (MOUNT_IN, BOARD_H - MOUNT_IN), (BOARD_W - MOUNT_IN, BOARD_H - MOUNT_IN)]):
        fp = load_fp("MountingHole:MountingHole_3.2mm_M3")
        fp.SetReference(f"H{i+1}"); fp.Reference().SetVisible(False)
        fp.SetPosition(vec(X0 + mx, Y0 + my))
        board.Add(fp)

    # díry univerzální desky (bez uzlu), kromě míst se součástkami a pod montážními dírami
    perf = pcbnew.FOOTPRINT(board)
    perf.SetReference("PB1"); perf.Reference().SetVisible(False); perf.SetValue("univerzální deska")
    perf.Value().SetVisible(False)
    perf.SetPosition(vec(X0, Y0))
    for c in range(COLS):
        for r in range(ROWS):
            x, y = hole(c, r)
            if any(math.hypot(x - ux, y - uy) < 1.3 for ux, uy in used):
                continue
            if any(math.hypot(x - X0 - mx, y - Y0 - my) < 3.4 for mx in (MOUNT_IN, BOARD_W - MOUNT_IN) for my in (MOUNT_IN, BOARD_H - MOUNT_IN)):
                continue
            p = pcbnew.PAD(perf)
            p.SetAttribute(pcbnew.PAD_ATTRIB_PTH)
            p.SetShape(pcbnew.PAD_SHAPE_CIRCLE)
            p.SetSize(pcbnew.VECTOR2I(mm(1.7), mm(1.7)))
            p.SetDrillSize(pcbnew.VECTOR2I(mm(1.0), mm(1.0)))
            p.SetLayerSet(pcbnew.PAD.PTHMask())
            p.SetNumber("")
            p.SetPosition(vec(x, y))
            if (c, r) in occ:                # ploška, přes kterou vede spoj, patří do jeho uzlu
                p.SetNet(nets[next(iter(occ[(c, r)]))])
            perf.Add(p)
    board.Add(perf)

    # spoje po spodní straně; otvor v masce nad spojem, aby byl v 3D pohledu vidět jako holý drát
    for net, pts in LINKS:
        for a, b in zip(pts, pts[1:]):
            t = pcbnew.PCB_TRACK(board)
            t.SetStart(vec(*hole(*a))); t.SetEnd(vec(*hole(*b)))
            t.SetWidth(mm(1.0)); t.SetLayer(pcbnew.B_Cu); t.SetNet(nets[net])
            board.Add(t)
            s = pcbnew.PCB_SHAPE(board)
            s.SetShape(pcbnew.SHAPE_T_SEGMENT)
            s.SetStart(vec(*hole(*a))); s.SetEnd(vec(*hole(*b)))
            s.SetLayer(pcbnew.B_Mask); s.SetWidth(mm(1.1))
            board.Add(s)

    # popisky: čísla děr a uzly
    def text(s, x, y, layer, size=1.0, mirror=False, bold=False):
        t = pcbnew.PCB_TEXT(board)
        t.SetText(s); t.SetPosition(vec(x, y)); t.SetLayer(layer)
        t.SetTextSize(pcbnew.VECTOR2I(mm(size), mm(size))); t.SetTextThickness(mm(size * (0.2 if bold else 0.15)))
        t.SetMirrored(mirror)
        board.Add(t)
    for layer, mir in ((pcbnew.F_SilkS, False), (pcbnew.B_SilkS, True)):
        for c in range(0, COLS, 5):
            text(str(c), hole(c, 0)[0], Y0 + BOARD_H + 1.6, layer, 1.0, mir)
            text(str(c), hole(c, 0)[0], Y0 - 1.6, layer, 1.0, mir)
        for r in range(0, ROWS, 5):
            text(str(r), X0 - 1.8, hole(0, r)[1], layer, 1.0, mir)
            text(str(r), X0 + BOARD_W + 1.8, hole(0, r)[1], layer, 1.0, mir)
    for layer, mir, items in ((pcbnew.F_SilkS, False, TEXT_TOP), (pcbnew.B_SilkS, True, TEXT_BOTTOM)):
        for s, c, r, size in items:
            text(s, *hole(c, r), layer, size, mir, True)

    out = os.path.join(HERE, "rc-clen.kicad_pcb")
    board.SetFileName(out)
    pcbnew.SaveBoard(out, board)
    # zvednutí 3D modelů výkonových odporů (přes API se offset neuloží spolehlivě)
    txt = open(out, encoding="utf-8").read()
    key = 'Resistor_THT.3dshapes/R_Axial_Power_L25.0mm_W9.0mm_P27.94mm.step"\n\t\t\t(offset\n\t\t\t\t(xyz 0 0 0)'
    n = txt.count(key)
    txt = txt.replace(key, key.replace("(xyz 0 0 0)", f"(xyz 0 0 {RES_LIFT:g})"))
    open(out, "w", encoding="utf-8").write(txt)
    if n != 4:
        print(f"pozor: zvednuto {n} modelů odporů místo 4")
    print("uloženo", out, "děr obsazeno:", len(occ))


if __name__ == "__main__":
    main()
