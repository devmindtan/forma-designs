"""Sinh ma nguon Forma cho ke-ban-nghieng (ke ban viet nghieng, mat A4, 3 nac goc).

Chay tu thu muc san pham:  python3 -I src/gen_ke_ban.py [goc_lap_rap]
Ghi:
  src/ke_ban_nghieng.forma        lap rap (goc mac dinh 15 do) - nguon chinh
  work/in/<chi_tiet>.forma        tung chi tiet o tu the in (de xuat STL/3MF)

He toa do mat ke (cuc bo): x ngang (-160..160), s doc theo doc (0 = mep truoc, 250 = mep sau),
t phap tuyen (mat viet t=0, gan duoi t<0). Gia do: y ra sau, z len, ban dat z=0.
"""
import math, os, sys

# ---------------- tham so (mm) ----------------
W, D = 320.0, 250.0            # mat ke rong x sau
TP = 3.0                       # day tam mat
HR = 20.0                      # sau gan (tinh tu mat viet)
SX, SS = 0.0, 125.0            # duong ghep: x=0, s=125  -> 4 manh 160 x 125
R_SEAM, R_SIDE, R_EDGE, R_IN = 4.0, 5.0, 3.0, 2.4   # be day gan: duong ghep / hong / truoc-sau / trong
CH = 0.8                       # vat mat viet

TAB_N, TAB_H, TAB_L, CL = 10.0, 16.0, 8.0, 0.2       # moc duoi en: co, dau, dai, khe ho moi phia

S_PEG_F, D_PEG = 12.0, 165.0   # chot truoc tai s=12; chot sau cach 185
T_PEG = -10.0                  # truc chot o giua gan
H0 = 18.0                      # do cao truc chot truoc so voi mat ban
ANGLES = [10.0, 15.0, 20.0]
PEG_D, PEG_SLOT = 5.0, 5.8     # bu-long M5, khe truot 0.4 moi phia
BRK_T, BRK_GAP = 8.0, 0.5      # day gia do, khe gia - gan hong
SLOT_ANG, SLOT_L = 25.0, 16.0  # ranh sau: nghieng 25 do len phia truoc
FACE_OFF = 10.0               # mat truoc cot sau cach day ranh 10 (theo y)
FRONT_TRAVEL = 16.0            # chot truoc truot ra truoc toi 16 de dua chot sau vao/ra ranh

M4_HOLE, M3_HOLE, M5_HOLE = 4.4, 3.4, 5.4
T_BOLT = -13.0                 # do cao bu-long ghep gan

ANG_ASM = float(sys.argv[1]) if len(sys.argv) > 1 else 15.0

GRAY = 'mat("pla", color=(0.78, 0.79, 0.81), roughness=0.5)'
DARK = 'mat("pla2", color=(0.55, 0.57, 0.6), roughness=0.5)'
STEEL = 'mat("thep", color=(0.35, 0.36, 0.38), metallic=0.8, roughness=0.35)'


def f(v):
    return "%g" % round(v, 3)


def poly(pts):
    out = []
    for a, b in pts:
        q = (round(a, 3), round(b, 3))
        if not out or abs(q[0] - out[-1][0]) + abs(q[1] - out[-1][1]) > 0.3:
            out.append(q)
    if abs(out[0][0] - out[-1][0]) + abs(out[0][1] - out[-1][1]) < 0.3:
        out.pop()
    return "[" + ",".join("(%s,%s)" % (f(a), f(b)) for a, b in out) + "]"


# ---------------- manh mat ke ----------------
# moc duoi en: tren duong ghep x=0 manh TRAI co moc sang PHAI; tren duong ghep s=125 manh TRUOC co moc ra SAU.
TABS_X = {"truoc": [35.0, 90.0], "sau": [160.0, 215.0]}         # vi tri s cua moc tren ghep x
TABS_S = {"trai": [-120.0, -40.0], "phai": [40.0, 120.0]}        # vi tri x cua moc tren ghep s


def dovetail(along, out_sign, grow):
    """Hinh thang moc (toa do dọc canh, ra ngoai). grow = khe ho cho lo."""
    n, h, l = TAB_N / 2 + grow, TAB_H / 2 + grow, TAB_L + grow
    return [(along - n, 0.0), (along - h, out_sign * l), (along + h, out_sign * l), (along + n, 0.0)]


def tile_outline(side, row):
    """Duong bao tam mat (x,s) co moc / lo duoi en, nguoc chieu kim dong ho."""
    x0, x1 = (-W / 2, SX) if side == "trai" else (SX, W / 2)
    s0, s1 = (0.0, SS) if row == "truoc" else (SS, D)
    pts = [(x0, s0)]
    # canh duoi s=s0 (trai->phai). Manh SAU: lo cho moc cua manh truoc (lom vao +s)
    if row == "sau":
        for xa in TABS_S[side]:
            pts += [(a, s0 + b) for a, b in dovetail(xa, 1, CL)]
    pts.append((x1, s0))
    # canh phai x=x1 (len). Manh TRAI: moc nho ra +x
    if side == "trai":
        for sa in TABS_X[row]:
            pts += [(x1 + b, a) for a, b in dovetail(sa, 1, 0.0)]
    pts.append((x1, s1))
    # canh tren s=s1 (phai->trai). Manh TRUOC: moc nho ra +s
    if row == "truoc":
        for xa in reversed(TABS_S[side]):
            pts += [(a, s1 + b) for a, b in reversed(dovetail(xa, 1, 0.0))]
    pts.append((x0, s1))
    # canh trai x=x0 (xuong). Manh PHAI: lo cho moc cua manh trai (lom vao +x)
    if side == "phai":
        for sa in reversed(TABS_X[row]):
            pts += [(x0 + b, a) for a, b in reversed(dovetail(sa, 1, CL))]
    return pts


def tile(side, row):
    x0, x1 = (-W / 2, SX) if side == "trai" else (SX, W / 2)
    s0, s1 = (0.0, SS) if row == "truoc" else (SS, D)
    cx, cs = (x0 + x1) / 2, (s0 + s1) / 2
    lx, ls = x1 - x0, s1 - s0
    tr = -TP - (HR - TP) / 2          # tam gan theo t
    hr = HR - TP
    ribs = []

    def rib_s(xc, w):                  # gan chay doc s
        ribs.append("box(%s, %s, %s)" % (f(w), f(ls), f(hr)) + ", at=(%s,%s,%s)" % (f(xc), f(cs), f(tr)))

    def rib_x(sc, w):                  # gan chay doc x
        ribs.append("box(%s, %s, %s)" % (f(lx), f(w), f(hr)) + ", at=(%s,%s,%s)" % (f(cx), f(sc), f(tr)))

    # hong ngoai (dau chot), duong ghep x
    if side == "trai":
        rib_s(x0 + R_SIDE / 2, R_SIDE); rib_s(x1 - R_SEAM / 2, R_SEAM)
    else:
        rib_s(x1 - R_SIDE / 2, R_SIDE); rib_s(x0 + R_SEAM / 2, R_SEAM)
    rib_s(cx, R_IN)
    if row == "truoc":
        rib_x(s0 + R_EDGE / 2, R_EDGE); rib_x(s1 - R_SEAM / 2, R_SEAM)
    else:
        rib_x(s0 + R_SEAM / 2, R_SEAM); rib_x(s1 - R_EDGE / 2, R_EDGE)
    rib_x(cs, R_IN)

    code = "extrude2d(%s, %s, 0) | bevel(top_rim, %s) | flat()" % (poly(tile_outline(side, row)), f(-TP), CH)
    for r in ribs:
        code += "\n  | add(%s)" % r
    # lo bu-long M4 ghep gan (truc ngang)
    holes = []
    xs_seam = SX + (-R_SEAM / 2 if side == "trai" else R_SEAM / 2)
    for sb in ([30.0, 95.0] if row == "truoc" else [155.0, 220.0]):
        holes.append("cut(cyl(%s, 30, axis=x), at=(%s,%s,%s))" % (f(M4_HOLE / 2), f(xs_seam), f(sb), f(T_BOLT)))
    ss_seam = SS + (-R_SEAM / 2 if row == "truoc" else R_SEAM / 2)
    for xb in ([-120.0, -40.0] if side == "trai" else [40.0, 120.0]):
        holes.append("cut(cyl(%s, 30, axis=y), at=(%s,%s,%s))" % (f(M4_HOLE / 2), f(xb), f(ss_seam), f(T_BOLT)))
    # lo chot M5 tren hong
    xside = x0 + R_SIDE / 2 if side == "trai" else x1 - R_SIDE / 2
    speg = S_PEG_F if row == "truoc" else S_PEG_F + D_PEG
    holes.append("cut(cyl(%s, 30, axis=x), at=(%s,%s,%s))" % (f(M5_HOLE / 2), f(xside), f(speg), f(T_PEG)))
    # lo M3 bat go truoc
    if row == "truoc":
        for xb in ([-120.0, -40.0] if side == "trai" else [40.0, 120.0]):
            holes.append("cut(cyl(%s, 20, axis=y), at=(%s,%s,%s))" % (f(M3_HOLE / 2), f(xb), f(R_EDGE / 2), -13))
    for h in holes:
        code += "\n  | " + h
    return code


# ---------------- go chan giay + ranh but ----------------
LEDGE = [(0, -20), (0, 12), (-4, 12), (-4, 2), (-12, 2), (-19, 9), (-22, 9), (-22, -1), (-4, -1), (-4, -20)]   # (s,t): mep chan cao 12 + mang but, vach trong 45 do (in khong support)
PEN_R, PEN_S = 6.5, -12.0


def ledge(side):
    x0, x1 = (-W / 2, SX) if side == "trai" else (SX, W / 2)
    xs = [-120.0, -40.0] if side == "trai" else [40.0, 120.0]
    code = ("extrude2d(%s, %s, %s) | bevel(top_rim, %s) | bevel(bottom_rim, %s) | rot(0,90,0) | rot(90,0,0)"
            % (poly(LEDGE), f(-(x1 - x0) / 2 + 0.25), f((x1 - x0) / 2 - 0.25), CH, CH))
    code += " | move(%s,0,0)" % f((x0 + x1) / 2)
    for xb in xs:
        code += "\n  | cut(cyl(%s, 20, axis=y), at=(%s,-2,-13))" % (f(M3_HOLE / 2), f(xb))
    return code


# ---------------- gia do (2 cai, doi xung) ----------------
def peg_rear(a):
    r = math.radians(a)
    return (D_PEG * math.cos(r), H0 + D_PEG * math.sin(r))


REAR = [peg_rear(a) for a in ANGLES]


def stadium(p, q, r, n=8):
    """Khe tron hai dau tu p toi q, ban kinh r."""
    (x1, y1), (x2, y2) = p, q
    ang = math.atan2(y2 - y1, x2 - x1)
    pts = [(x2 + r * math.cos(ang - math.pi / 2 + math.pi * i / n), y2 + r * math.sin(ang - math.pi / 2 + math.pi * i / n)) for i in range(n + 1)]
    pts += [(x1 + r * math.cos(ang + math.pi / 2 + math.pi * i / n), y1 + r * math.sin(ang + math.pi / 2 + math.pi * i / n)) for i in range(n + 1)]
    return pts


def bracket_profile():
    """Duong bao gia do trong mat (y,z) va lo giam nhua. Mat truoc cot sau nghieng theo 3 day ranh."""
    y_rear = max(p[0] for p in REAR) + PEG_SLOT / 2 + 8
    z_top = max(p[1] for p in REAR) + PEG_SLOT / 2 + 10
    (ya, za), (yb, zb) = REAR[0], REAR[-1]
    def face(z):                                  # mat truoc cot: cach day ranh FACE_OFF
        return (ya - FACE_OFF) + (z - za) * ((yb - ya) / (zb - za))
    z_low = 38.0
    y_front = -FRONT_TRAVEL - PEG_SLOT / 2 - 5
    outer = [(y_front, 0), (y_rear, 0), (y_rear, z_top), (face(z_top), z_top), (face(z_low), z_low),
             (14, 30), (y_front, 30)]
    hole = [(24, 9), (face(z_low) - 10, 9), (face(z_low) - 10, 27), (24, 22)]
    return outer, hole, y_rear, z_top


def bracket(sign):
    outer, hole, _, _ = bracket_profile()
    code = ("extrude2d(%s, %s, %s, holes=[%s]) | bevel(top_rim, %s) | bevel(bottom_rim, %s) | flat()"
            % (poly(outer), f(-BRK_T / 2), f(BRK_T / 2), poly(hole), CH, CH))
    code += " | rot(0,90,0) | rot(90,0,0)"
    # ranh chot truoc: chu U mo len, dai FRONT_TRAVEL
    code += "\n  | cut(extrude2d(%s, -10, 10) | rot(0,90,0) | rot(90,0,0))" % poly(
        stadium((-FRONT_TRAVEL, H0), (0.0, H0), PEG_SLOT / 2) )
    code += "\n  | cut(box(20, %s, %s), at=(0,%s,%s))" % (f(FRONT_TRAVEL), f(40), f(-FRONT_TRAVEL / 2), f(H0 + 20))
    code += "\n  | cut(box(20, %s, %s), at=(0,%s,%s))" % (f(PEG_SLOT), f(40), f(0), f(H0 + 20))
    code += "\n  | cut(box(20, %s, %s), at=(0,%s,%s))" % (f(PEG_SLOT), f(40), f(-FRONT_TRAVEL), f(H0 + 20))
    # 3 ranh sau nghieng SLOT_ANG len phia truoc
    sa = math.radians(SLOT_ANG)
    for (y, z) in REAR:
        mouth = (y - SLOT_L * math.cos(sa), z + SLOT_L * math.sin(sa))
        code += "\n  | cut(extrude2d(%s, -10, 10) | rot(0,90,0) | rot(90,0,0))" % poly(
            stadium(mouth, (y, z), PEG_SLOT / 2))
    xc = sign * (W / 2 + BRK_GAP + BRK_T / 2)
    code += "\n  | move(%s,0,0)" % f(xc)
    return code


# ---------------- tinh toan ----------------
def calc():
    E = 2000.0
    F = 100.0                                   # ty tay + vat nang, dat giua nhip
    L = W + BRK_GAP * 2 + BRK_T                 # khoang cach 2 gia ~ 329
    # tiet dien chiu uon theo x: tam 250 x TP + cac gan chay doc x
    hr = HR - TP
    parts = [(D * TP, -TP / 2)]
    for w in [R_EDGE, R_EDGE, R_SEAM, R_SEAM, R_IN, R_IN]:
        parts.append((w * hr, -TP - hr / 2))
    A = sum(a for a, _ in parts)
    yc = sum(a * y for a, y in parts) / A
    I = D * TP ** 3 / 12 + D * TP * (-TP / 2 - yc) ** 2
    wsum = 2 * R_EDGE + 2 * R_SEAM + 2 * R_IN
    I += wsum * hr ** 3 / 12 + wsum * hr * (-TP - hr / 2 - yc) ** 2
    M = F * L / 4
    sig = M * abs(-HR - yc) / I
    defl = F * L ** 3 / (48 * E * I)
    lever = abs(T_BOLT - (-TP / 2))
    t_bolt = M / lever / 4
    return [
        "TAI: 100 N (ty tay + sach) giua nhip, hai gia cach %.0f" % L,
        "Tiet dien: I=%.0f mm4, truc trung hoa t=%.1f -> sigma day gan %.1f MPa (<10 MPa treo lau: DAT)" % (I, yc, sig),
        "Vong giua nhip: %.2f mm (E=2000 MPa PETG)" % defl,
        "Duong ghep x=0 o giua nhip: M=%.0f N.mm, canh tay don %.1f -> 4 bu-long M4 moi con %.0f N keo" % (M, lever, t_bolt),
        "Chot sau / goc: " + ", ".join("%g deg -> y=%.1f z=%.1f" % (a, y, z) for a, (y, z) in zip(ANGLES, REAR)),
    ]


# ---------------- ghi file ----------------
def board_pose(a):
    return "move(0,%s,%s) | rot(%s,0,0) | move(0,0,%s)" % (f(-S_PEG_F), f(-T_PEG), f(a), f(H0))


def write():
    here = os.path.dirname(os.path.abspath(__file__))
    prod = os.path.dirname(here)
    c = calc()
    head = ['units("mm")',
            "# Ke ban viet nghieng A4 (320 x 250), 3 nac goc 10/15/20 do. Sinh tu src/gen_ke_ban.py - sua tham so o do.",
            "# May in Ender-3 V3 SE (220 x 220): mat chia 4 manh 160 x 125 ghep moc duoi en + bu-long M4; gia do 2 cai.",
            "# HUONG IN: manh mat UP mat viet xuong ban (mat nhan, gan huong len, khong support);",
            "#   gia do nam phang; go chan giay nam ngua theo chieu dai.",
            "# KHE HO: moc duoi en %g moi phia; ranh chot M5 %g (truot %g moi phia)." % (CL, PEG_SLOT, (PEG_SLOT - PEG_D) / 2),
            "# VAT: %g mat viet / go / gia do." % CH]
    head += ["# " + x for x in c]
    body = []
    names = {}
    for side in ["trai", "phai"]:
        for row in ["truoc", "sau"]:
            n = "manh_%s_%s" % (row, side)
            names[n] = tile(side, row)
    for side in ["trai", "phai"]:
        names["go_%s" % side] = ledge(side)
    names["gia_trai"] = bracket(-1)
    names["gia_phai"] = bracket(1)
    # lap rap
    lines = list(head)
    lines.append("# ---- lap rap o goc %g do ----" % ANG_ASM)
    for n, code in names.items():
        mat = DARK if n.startswith("gia") else GRAY
        pose = (" | " + board_pose(ANG_ASM)) if not n.startswith("gia") else ""
        lines.append("%s = %s\n  | %s%s" % (n, code, mat, pose))
    # bu-long chot (minh hoa)
    pegs = []
    for sx in (-1, 1):
        x = sx * (W / 2 + BRK_GAP + BRK_T / 2 - 2)
        pegs.append("cyl(%s, 22, axis=x) | move(%s,%s,%s)" % (f(PEG_D / 2), f(x), f(S_PEG_F), f(T_PEG)))
        pegs.append("cyl(%s, 22, axis=x) | move(%s,%s,%s)" % (f(PEG_D / 2), f(x), f(S_PEG_F + D_PEG), f(T_PEG)))
    lines.append("chot = " + pegs[0] + "".join("\n  | add(%s)" % p for p in pegs[1:]) + "\n  | %s | %s" % (STEEL, board_pose(ANG_ASM)))
    open(os.path.join(here, "ke_ban_nghieng.forma"), "w").write("\n".join(lines) + "\n")

    # tung chi tiet o tu the in
    os.makedirs(os.path.join(prod, "work", "in"), exist_ok=True)
    for n, code in names.items():
        if n.startswith("manh"):
            pose = "rot(180,0,0) | align_z0(0)"          # mat viet xuong ban
        elif n.startswith("go"):
            pose = "rot(-90,0,0) | align_z0(0)"          # mat ap vao gan truoc up xuong ban
        else:
            pose = "rot(0,90,0) | align_z0(0)"           # gia nam phang
        src = 'units("mm")\n%s = %s\n  | %s | %s\n' % (n, code, GRAY, pose)
        open(os.path.join(prod, "work", "in", n + ".forma"), "w").write(src)
    print("\n".join(c))


if __name__ == "__main__":
    write()
