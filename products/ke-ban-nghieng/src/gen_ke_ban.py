"""Sinh ma nguon Forma cho ke-ban-nghieng v0.2 (ke ban viet nghieng, mat A4, 3 nac goc).

v0.2: mat viet KHONG co gi nho len (tru go chan giay 4 mm bo tron); toan bo chan nam DUOI mat:
  2 ray de (ban le truoc) + 2 chan chong (ban le duoi mat, dau chan tua vao 3 hoc tren ray) + thanh giang sau.
  Hai diem do o x = +-80 -> nhip giua 160 + cong-xon 80 moi ben (v0.1: nhip 329).

Chay tu thu muc san pham:  python3 -I src/gen_ke_ban.py [goc_lap_rap]
Ghi:
  src/ke_ban_nghieng.forma        lap rap (goc mac dinh 15 do) - nguon chinh
  work/in/<chi_tiet>.forma        tung chi tiet o tu the in (de xuat STL/3MF)

Toa do mat ke (cuc bo): x ngang (-160..160), s doc theo doc (0 = mep truoc, 250 = mep sau),
t phap tuyen (mat viet t=0, gan duoi t<0). The gioi: y ra sau, z len, ban dat z=0.
"""
import math, os, sys

# ---------------- tham so (mm) ----------------
W, D = 320.0, 250.0            # mat ke rong x sau
TP = 3.0                       # day tam mat
HR = 20.0                      # sau gan (tinh tu mat viet)
SX, SS = 0.0, 125.0            # duong ghep: x=0, s=125 -> 4 manh 160 x 125
R_SEAM, R_SIDE, R_EDGE, R_IN = 4.0, 5.0, 3.0, 2.4   # gan: ghep / hong (lam dam chiu luc) / truoc-sau / trong
CH = 0.8                       # vat

TAB_N, TAB_H, TAB_L, CL = 10.0, 16.0, 8.0, 0.2       # moc duoi en: co, dau, dai, khe ho moi phia

S_HINGE, S_PROP = 12.0, 147.0  # ban le truoc / ban le chan chong (theo s); tranh gan ngang s=125 va 187.5
T_PIN = -10.0                  # truc chot o giua gan
H0 = 20.0                      # do cao truc ban le truoc so voi mat ban
ANGLES = [10.0, 15.0, 20.0]
LP = 58.0                      # chan chong: tam chot -> tam dau chan
PROP_W, PROP_T = 12.0, 8.0     # chan chong rong / day
ZF = 10.0                      # tam dau chan khi nam trong hoc
GAP = 0.5                      # khe giua chi tiet xoay va gan dam
RAIL_W, RAIL_Y0, RAIL_Y1 = 14.0, -7.0, 200.0
EAR_R = 6.5                    # tai ban le: duoi mat tam (t=-3) o cach chot 7
RAIL_H_FRONT, RAIL_H_REAR = 4.0, 16.0
TIE_T, TIE_Y = 6.0, (189.0, 200.0)     # thanh giang sau: day, khoang y
NUT_AF, NUT_H = 7.2, 3.4               # oc M4

M4_HOLE, M3_HOLE, M5_HOLE = 4.4, 3.4, 5.4
T_BOLT = -13.0                 # do cao bu-long ghep gan

ANG_ASM = float(sys.argv[1]) if len(sys.argv) > 1 else 15.0

GRAY = 'mat("pla", color=(0.78, 0.79, 0.81), roughness=0.5)'
DARK = 'mat("pla2", color=(0.55, 0.57, 0.6), roughness=0.5)'
STEEL = 'mat("thep", color=(0.35, 0.36, 0.38), metallic=0.8, roughness=0.35)'
YZ = "rot(0,90,0) | rot(90,0,0)"   # extrude2d (px,py) -> (y,z), dun theo x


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


def arc(cx, cy, r, a0, a1, n=8):
    return [(cx + r * math.cos(a0 + (a1 - a0) * i / n), cy + r * math.sin(a0 + (a1 - a0) * i / n)) for i in range(n + 1)]


def stadium(p, q, r, n=8):
    (x1, y1), (x2, y2) = p, q
    ang = math.atan2(y2 - y1, x2 - x1)
    return arc(x2, y2, r, ang - math.pi / 2, ang + math.pi / 2, n) + arc(x1, y1, r, ang + math.pi / 2, ang + 1.5 * math.pi, n)


def circle(c, r, n=16):
    return arc(c[0], c[1], r, 0, 2 * math.pi * (n - 1) / n, n - 1)


# ---------------- manh mat ke ----------------
TABS_X = {"truoc": [35.0, 90.0], "sau": [160.0, 215.0]}
TABS_S = {"trai": [-120.0, -40.0], "phai": [40.0, 120.0]}


def dovetail(along, out_sign, grow):
    n, h, l = TAB_N / 2 + grow, TAB_H / 2 + grow, TAB_L + grow
    return [(along - n, 0.0), (along - h, out_sign * l), (along + h, out_sign * l), (along + n, 0.0)]


def tile_outline(side, row):
    x0, x1 = (-W / 2, SX) if side == "trai" else (SX, W / 2)
    s0, s1 = (0.0, SS) if row == "truoc" else (SS, D)
    pts = [(x0, s0)]
    if row == "sau":
        for xa in TABS_S[side]:
            pts += [(a, s0 + b) for a, b in dovetail(xa, 1, CL)]
    pts.append((x1, s0))
    if side == "trai":
        for sa in TABS_X[row]:
            pts += [(x1 + b, a) for a, b in dovetail(sa, 1, 0.0)]
    pts.append((x1, s1))
    if row == "truoc":
        for xa in reversed(TABS_S[side]):
            pts += [(a, s1 + b) for a, b in reversed(dovetail(xa, 1, 0.0))]
    pts.append((x0, s1))
    if side == "phai":
        for sa in reversed(TABS_X[row]):
            pts += [(x0 + b, a) for a, b in reversed(dovetail(sa, 1, CL))]
    return pts


def tile(side, row):
    x0, x1 = (-W / 2, SX) if side == "trai" else (SX, W / 2)
    s0, s1 = (0.0, SS) if row == "truoc" else (SS, D)
    cx, cs = (x0 + x1) / 2, (s0 + s1) / 2
    lx, ls = x1 - x0, s1 - s0
    tr, hr = -TP - (HR - TP) / 2, HR - TP
    ribs = []

    def rib_s(xc, w):
        ribs.append("box(%s, %s, %s), at=(%s,%s,%s)" % (f(w), f(ls), f(hr), f(xc), f(cs), f(tr)))

    def rib_x(sc, w):
        ribs.append("box(%s, %s, %s), at=(%s,%s,%s)" % (f(lx), f(w), f(hr), f(cx), f(sc), f(tr)))

    sg = -1 if side == "trai" else 1
    rib_s(sg * (W / 2 - R_SIDE / 2), R_SIDE)
    rib_s(sg * R_SEAM / 2, R_SEAM)
    rib_s(sg * W / 4, R_IN)
    if row == "truoc":
        rib_x(s0 + R_EDGE / 2, R_EDGE); rib_x(s1 - R_SEAM / 2, R_SEAM)
    else:
        rib_x(s0 + R_SEAM / 2, R_SEAM); rib_x(s1 - R_EDGE / 2, R_EDGE)
    rib_x(cs, R_IN)

    code = "extrude2d(%s, %s, 0) | bevel(top_rim, %s) | flat()" % (poly(tile_outline(side, row)), f(-TP), CH)
    for r in ribs:
        code += "\n  | add(%s)" % r
    holes = []
    for sb in ([30.0, 95.0] if row == "truoc" else [180.0, 220.0]):          # 180: tranh hoc vau chot chan chong (s 139..172)
        holes.append("cyl(%s, 30, axis=x), at=(%s,%s,%s)" % (f(M4_HOLE / 2), f(sg * R_SEAM / 2), f(sb), f(T_BOLT)))
    ssm = SS - R_SEAM / 2 if row == "truoc" else SS + R_SEAM / 2
    for xb in ([-120.0, -40.0] if side == "trai" else [40.0, 120.0]):
        holes.append("cyl(%s, 30, axis=y), at=(%s,%s,%s)" % (f(M4_HOLE / 2), f(xb), f(ssm), f(T_BOLT)))
    sp = S_HINGE if row == "truoc" else S_PROP
    # vau giua: khoet gan ghep quanh chot (cho tai ray giua / chan chong giua lot vao), dap vau day 5 ngay ben canh
    s_lo, s_hi = (sp - 8, sp + 10) if row == "truoc" else (sp - 14, sp + 25)
    vau_in = PROP_T / 2 + GAP / 2 + 0.05
    code += "\n  | cut(box(%s, %s, %s), at=(%s,%s,%s))" % (f(vau_in + 0.1), f(s_hi - s_lo), f(hr + 0.2), f(sg * (vau_in - 0.05) / 2), f((s_lo + s_hi) / 2), f(tr - 0.1))
    code += "\n  | add(box(5, %s, %s), at=(%s,%s,%s))" % (f(s_hi - s_lo), f(hr), f(sg * (vau_in + 2.5)), f((s_lo + s_hi) / 2), f(tr))
    for xh in (sg * (W / 2 - R_SIDE / 2), sg * (vau_in + 2.5)):          # chot M5 qua gan hong + vau giua
        holes.append("cyl(%s, 30, axis=x), at=(%s,%s,%s)" % (f(M5_HOLE / 2), f(xh), f(sp), f(T_PIN)))
    if row == "truoc":
        for xb in ([-120.0, -40.0] if side == "trai" else [40.0, 120.0]):
            holes.append("cyl(%s, 20, axis=y), at=(%s,%s,-13)" % (f(M3_HOLE / 2), f(xb), f(R_EDGE / 2)))
    for h in holes:
        code += "\n  | cut(%s)" % h
    return code


# ---------------- go chan giay (4 mm, bo tron) + mang but THAP hon mat viet ----------------
LEDGE = [(0, -20), (0, 3), (-1, 4), (-3, 4), (-4, 3), (-4, -9), (-10, -9), (-17, -2), (-20, -2), (-20, -12),
         (-4, -12), (-4, -20)]          # (s,t); mang but rong 13, sau ~7, mieng thap hon mat viet 2 mm


def ledge(side):
    x0, x1 = (-W / 2, SX) if side == "trai" else (SX, W / 2)
    code = ("extrude2d(%s, %s, %s) | %s | move(%s,0,0)"
            % (poly(LEDGE), f(-(x1 - x0) / 2 + 0.25), f((x1 - x0) / 2 - 0.25), YZ, f((x0 + x1) / 2)))
    for xb in ([-120.0, -40.0] if side == "trai" else [40.0, 120.0]):
        code += "\n  | cut(cyl(%s, 20, axis=y), at=(%s,-2,-13))" % (f(M3_HOLE / 2), f(xb))
    return code


# ---------------- hinh hoc ban le / chan chong ----------------
D_HP = S_PROP - S_HINGE


def prop_top(a):
    r = math.radians(a)
    return (D_HP * math.cos(r), H0 + D_HP * math.sin(r))


def prop_foot(a):
    py, pz = prop_top(a)
    return (py + math.sqrt(LP ** 2 - (pz - ZF) ** 2), ZF)


FEET = [prop_foot(a) for a in ANGLES]
# 3 diem do: hai mep (ray ngang bang mep mat) + giua. Moi diem: (ten, x mat gan, huong tai, x0 ray, x1 ray)
_xs = W / 2 - R_SIDE                       # mat trong gan hong
SUPPORTS = [
    ("trai", -_xs, 1, -W / 2, -_xs + GAP + PROP_T),
    ("giua", 0.0, 0, -RAIL_W / 2, RAIL_W / 2),          # ray giua DOI XUNG quanh x=0; tai nam giua 2 vau (chac 2 mat cat)
    ("phai", _xs, -1, _xs - GAP - PROP_T, W / 2),
]


def ear_x(sup):
    """Tam theo x cua tai ban le / chan chong."""
    _, xf, d, _, _ = sup
    if d == 0:
        return 0.0
    return xf + d * (GAP + PROP_T / 2)


def rail(sup):
    """Ray de (y,z): thap o truoc (duoi mat), cao o sau (3 hoc chan chong); tai ban le sat gan."""
    _, _, _, x0, x1 = sup
    xc, wr = (x0 + x1) / 2, x1 - x0
    y_step = min(p[0] for p in FEET) - 25
    prof = [(RAIL_Y0, 0), (RAIL_Y1, 0), (RAIL_Y1, RAIL_H_REAR), (y_step, RAIL_H_REAR),
            (y_step - 20, RAIL_H_FRONT), (RAIL_Y0, RAIL_H_FRONT)]
    xe = ear_x(sup)
    code = "extrude2d(%s, %s, %s) | bevel(top_rim, %s) | bevel(bottom_rim, %s) | %s | move(%s,0,0)" % (
        poly(prof), f(-wr / 2), f(wr / 2), CH, CH, YZ, f(xc))
    ear = [(1, 0), (14, 0)] + arc(0, H0, EAR_R, math.radians(-20), math.pi, 14)   # chan tai lui ra sau, tranh gan truoc khi nghieng 20
    code += "\n  | add(extrude2d(%s, %s, %s, holes=[%s]) | %s | move(%s,0,0))" % (
        poly(ear), f(-PROP_T / 2), f(PROP_T / 2), poly(circle((0, H0), M5_HOLE / 2)), YZ, f(xe))
    for a, (yf, zf) in zip(ANGLES, FEET):
        py, pz = prop_top(a)
        L = math.hypot(py - yf, pz - zf)
        tip = (yf + (py - yf) * 30 / L, zf + (pz - zf) * 30 / L)     # hoc theo huong chan chong
        code += "\n  | cut(extrude2d(%s, %s, %s) | %s | move(%s,0,0))" % (
            poly(stadium((yf, zf), tip, 6.3)), f(-PROP_T / 2 - 0.3), f(PROP_T / 2 + 0.3), YZ, f(xe))
    code += "\n  | cut(box(%s, %s, %s), at=(%s,%s,0))" % (f(wr + 2), f(TIE_Y[1] - TIE_Y[0] + 0.4), f(TIE_T * 2), f(xc), f(sum(TIE_Y) / 2))
    for part in (["trai", "phai"] if sup[0] == "giua" else [None]):
        code += "\n  | cut(cyl(%s, 60), at=(%s,%s,10))" % (f(M4_HOLE / 2), f(tie_hole_x(sup, part)), f(sum(TIE_Y) / 2))
    return code


def tie_hole_x(sup, part=None):
    """Lo M4 thanh giang o tam ray; ray giua co 2 lo (moi thanh giang mot lo)."""
    xc = (sup[3] + sup[4]) / 2
    if sup[0] != "giua" or part is None:
        return xc
    return xc - 3.5 if part == "trai" else xc + 3.5


def prop_local():
    """Chan chong: chot tai (0,0), dau chan tai (0,-LP) trong mat (y,z)."""
    return "extrude2d(%s, %s, %s, holes=[%s]) | bevel(top_rim, %s) | bevel(bottom_rim, %s) | %s" % (
        poly(stadium((0, 0), (0, -LP), PROP_W / 2)), f(-PROP_T / 2), f(PROP_T / 2),
        poly(circle((0, 0), M5_HOLE / 2)), CH, CH, YZ)


def prop_pose(a, sup):
    (py, pz), (fy, fz) = prop_top(a), prop_foot(a)
    ang = math.degrees(math.atan2(fz - pz, fy - py)) + 90.0     # (0,-1) -> huong chan
    return "rot(%s,0,0) | move(%s,%s,%s)" % (f(ang), f(ear_x(sup)), f(py), f(pz))


def tie(sa, sb, part):
    """Thanh giang sau noi ray sa -> sb (nam trong bac lot duoi ray); hai thanh chia doi ray giua."""
    mid = (SUPPORTS[1][3] + SUPPORTS[1][4]) / 2
    x0, x1 = (sa[3], mid - 0.2) if part == "trai" else (mid + 0.2, sb[4])
    yc = sum(TIE_Y) / 2
    code = "box(%s, %s, %s) | align_z0(0) | move(%s,%s,0) | bevel(vertical, 3, segs=3)" % (
        f(x1 - x0), f(TIE_Y[1] - TIE_Y[0]), f(TIE_T), f((x0 + x1) / 2), f(yc))
    for sup in (sa, sb):
        x = tie_hole_x(sup, part)
        code += "\n  | cut(cyl(%s, 20), at=(%s,%s,0))" % (f(M4_HOLE / 2), f(x), f(yc))
        code += "\n  | cut(cyl(%s, %s, segs=6), at=(%s,%s,0))" % (f(NUT_AF / math.sqrt(3)), f(NUT_H * 2), f(x), f(yc))
    return code


# ---------------- tinh toan ----------------
def calc():
    E, F = 2000.0, 150.0
    hr = HR - TP
    wsum = 2 * R_EDGE + 2 * R_SEAM + 2 * R_IN
    yc = (D * TP * (-TP / 2) + wsum * hr * (-TP - hr / 2)) / (D * TP + wsum * hr)
    I = D * TP ** 3 / 12 + D * TP * (-TP / 2 - yc) ** 2 + wsum * hr ** 3 / 12 + wsum * hr * (-TP - hr / 2 - yc) ** 2
    span, cant = abs(ear_x(SUPPORTS[1]) - ear_x(SUPPORTS[0])), W / 2 - abs(ear_x(SUPPORTS[2]))
    M_mid, M_cant = F * span / 4, F * cant
    sig = max(M_mid, M_cant) * abs(-HR - yc) / I
    d_mid = F * span ** 3 / (48 * E * I)
    d_cant = F * cant ** 3 / (3 * E * I)
    out = [
        "TAI THIET KE: 150 N (ty ca hai tay + an but), dat o cho xau nhat",
        "Mat: I=%.0f mm4; giua nhip %g M=%.0f; mep ngoai cong-xon %g M=%.0f N.mm" % (I, span, M_mid, cant, M_cant),
        "sigma lon nhat %.1f MPa (<10 MPa: DAT); vong giua %.2f mm, mep ngoai %.2f mm" % (sig, d_mid, d_cant),
        "Bu-long M4 duong ghep giua: %.0f N keo moi con" % (M_mid / abs(T_BOLT + TP / 2) / 4),
    ]
    for a, (fy, fz) in zip(ANGLES, FEET):  # 3 chan: chan giua chiu ~ 5/8 tai (dam lien tuc 2 nhip) -> dung N/2 an toan
        py, pz = prop_top(a)
        r = math.radians(a)
        lever_load = (125 - S_HINGE) * math.cos(r)          # tai dat giua mat
        L = math.hypot(py - fy, pz - fz)
        ux, uz = (py - fy) / L, (pz - fz) / L                # don vi tu chan -> dinh
        arm = abs(py * uz - (pz - H0) * ux)
        N = F * lever_load / arm / 2
        out.append("%g deg: dau chan y=%.1f; luc chan chong %.0f N/chan (nen %.1f MPa), day ngang hoc %.0f N"
                   % (a, fy, N, N / (PROP_W * PROP_T), N * abs(ux)))
    return out


# ---------------- ghi file ----------------
def board_pose(a):
    return "move(0,%s,%s) | rot(%s,0,0) | move(0,0,%s)" % (f(-S_HINGE), f(-T_PIN), f(a), f(H0))


def write():
    here = os.path.dirname(os.path.abspath(__file__))
    prod = os.path.dirname(here)
    c = calc()
    head = ['units("mm")',
            "# Ke ban viet nghieng A4 (320 x 250) v0.2, 3 nac 10/15/20 do. Sinh tu src/gen_ke_ban.py - sua tham so o do.",
            "# Mat viet phang hoan toan (chi go chan giay 4 mm bo tron); ray, ban le, chan chong nam DUOI mat.",
            "# Ender-3 V3 SE (220 x 220): mat 4 manh 160 x 125 (moc duoi en + M4); 3 ray 207 (2 ray ngang bang mep mat + 1 ray giua); 2 thanh giang.",
            "# HUONG IN: manh mat up mat viet xuong ban; go up mat sau xuong ban; ray, chan chong, giang nam phang.",
            "# KHE HO: duoi en %g/phia; chi tiet xoay - dam %g; hoc chan chong 0.3/phia." % (CL, GAP),
            "# VAT: %g." % CH]
    head += ["# " + x for x in c]
    names = {}
    for side in ["trai", "phai"]:
        for row in ["truoc", "sau"]:
            names["manh_%s_%s" % (row, side)] = (tile(side, row), GRAY, "board")
    for side in ["trai", "phai"]:
        names["go_%s" % side] = (ledge(side), GRAY, "board")
    for sup in SUPPORTS:
        names["ray_%s" % sup[0]] = (rail(sup), DARK, "world")
    for sup in SUPPORTS:
        names["chan_chong_%s" % sup[0]] = (prop_local(), DARK, sup)
    names["giang_trai"] = (tie(SUPPORTS[0], SUPPORTS[1], "trai"), DARK, "world")
    names["giang_phai"] = (tie(SUPPORTS[1], SUPPORTS[2], "phai"), DARK, "world")

    lines = list(head) + ["# ---- lap rap o goc %g do ----" % ANG_ASM]
    for n, (code, mat, kind) in names.items():
        if kind == "board":
            pose = " | " + board_pose(ANG_ASM)
        elif kind == "world":
            pose = ""
        else:
            pose = " | " + prop_pose(ANG_ASM, kind)
        lines.append("%s = %s\n  | %s%s" % (n, code, mat, pose))
    pins = []
    for sup in SUPPORTS:
        x = ear_x(sup)
        pins.append("cyl(2.5, 24, axis=x) | move(%s,%s,%s)" % (f(x), f(S_HINGE), f(T_PIN)))
        pins.append("cyl(2.5, 24, axis=x) | move(%s,%s,%s)" % (f(x), f(S_PROP), f(T_PIN)))
    lines.append("chot = " + pins[0] + "".join("\n  | add(%s)" % p for p in pins[1:]) + "\n  | %s | %s" % (STEEL, board_pose(ANG_ASM)))
    open(os.path.join(here, "ke_ban_nghieng.forma"), "w").write("\n".join(lines) + "\n")

    # work/in/forma/*.forma (nguon xuat) -> work/in/stl/, work/in/3mf/ (xuat bang lenh trong README)
    d = os.path.join(prod, "work", "in", "forma")
    os.makedirs(d, exist_ok=True)
    for old in os.listdir(d):                      # chi xoa .forma cu; STL/3MF nam o thu muc rieng
        if old.endswith(".forma"):
            os.remove(os.path.join(d, old))
    prints = {"manh_truoc_trai": "rot(180,0,0)", "manh_truoc_phai": "rot(180,0,0)",
              "manh_sau_trai": "rot(180,0,0)", "manh_sau_phai": "rot(180,0,0)",
              "go_trai": "rot(-90,0,0)", "go_phai": "rot(-90,0,0)",
              "ray_trai": "rot(0,0,0)", "ray_giua": "rot(0,0,0)", "ray_phai": "rot(0,0,0)",
              "chan_chong": "rot(0,90,0)", "giang": "rot(0,0,0)"}   # giang: 2 thanh giong het nhau (doi xung) -> in 2 lan
    for n, pose in prints.items():
        code = names[{"chan_chong": "chan_chong_phai", "giang": "giang_phai"}.get(n, n)][0]
        src = 'units("mm")\n%s = %s\n  | %s | %s | align_z0(0)\n' % (n, code, GRAY, pose)
        open(os.path.join(d, n + ".forma"), "w").write(src)

    # anh tach roi: xep luoi theo nhom, moi chi tiet mot so (khop bang trong README)
    pal = {"manh": (0.78, 0.79, 0.81), "go": (0.95, 0.75, 0.45), "ray": (0.45, 0.6, 0.85),
           "chan": (0.9, 0.5, 0.45), "giang": (0.55, 0.75, 0.55)}
    layout = [  # (ten, dat nam theo x?, x, y)   hang tren -> duoi
        ("manh_truoc_trai", 0, 0, 0), ("manh_truoc_phai", 0, 190, 0), ("manh_sau_trai", 0, 370, 0), ("manh_sau_phai", 0, 560, 0),
        ("go_trai", 0, 0, -70), ("go_phai", 0, 190, -70), ("giang_trai", 0, 370, -70), ("giang_phai", 0, 560, -70),
        ("ray_trai", 1, 0, -145), ("ray_giua", 1, 240, -145), ("ray_phai", 1, 480, -145),
        ("chan_chong_trai", 0, 0, -190), ("chan_chong_giua", 0, 240, -190), ("chan_chong_phai", 0, 480, -190),
    ]
    poses = dict(prints, giang_trai="rot(0,0,0)", giang_phai="rot(0,0,0)", chan_chong_trai="rot(0,90,0)", chan_chong_giua="rot(0,90,0)", chan_chong_phai="rot(0,90,0)")
    lines = ['units("mm")']
    for k, (n, turn, x, y) in enumerate(layout, 1):
        col = pal[[g for g in pal if n.startswith(g)][0]]
        rz = " | rot(0,0,90) | rot(-90,0,0) | align_z0(0)" if turn else ""   # ray: nam nghieng de thay bien dang
        lines.append('%s = %s\n  | mat("%s", color=(%g,%g,%g), roughness=0.5) | %s | align_z0(0)%s | align(x, min, %s) | align(y, min, %s)'
                     % (n, names[n][0], n, col[0], col[1], col[2], poses[n], rz, f(x), f(y)))
        lines.append('so_%d = text3d("%d", height=14, depth=1.5) | mat("so", color=(0.15,0.15,0.18)) | align_z0(0) | align(x, max, %s) | align(y, min, %s)'
                     % (k, k, f(x - 6), f(y)))
    open(os.path.join(prod, "work", "tach_roi.forma"), "w").write("\n".join(lines) + "\n")
    print("\n".join(c))


if __name__ == "__main__":
    write()
