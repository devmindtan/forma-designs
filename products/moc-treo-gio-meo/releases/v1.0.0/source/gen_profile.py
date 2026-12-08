"""Sinh bien dang cho moc-treo-gio-meo v0.3 va ghi src/moc_treo_gio_meo.forma.

Chay: python3 -I src/gen_profile.py   (tu thu muc san pham)
Toa do: tuong y=0, mat meo huong -y, Z len. Don vi mm.
"""
import math, os

# ---------- tham so ----------
PT = 6.0                       # do day mat meo
HC, HR = 50.0, 30.0            # tam / ban kinh dau meo (x=0, z=HC)
EAR = [(6, 77), (25, 88), (29, 58)]   # tai phai (x,z); tai trai doi xung
B = 14.0                       # be rong moc (theo x)
Z0, T = 20.0, 12.0             # day canh moc, do day canh (z 20..32)
RF = 7.0                       # bo lom goc tren (>= 0.5*T)
Y_IN, Y_OUT = -33.0, -43.0     # mat trong / ngoai cua thanh chan
Z_TIP = 50.0                   # dinh thanh chan
RI = 4.0                       # bo trong goc canh-chan
RO = 8.0                       # bo ngoai goc duoi
CH = 0.8                       # vat deu 0.8 x 45 cho moi canh lo


def arc(cx, cy, r, a0, a1, n=8):
    return [(cx + r * math.cos(a0 + (a1 - a0) * i / n), cy + r * math.sin(a0 + (a1 - a0) * i / n)) for i in range(n + 1)]


def seg_circle(p, q):
    """Giao diem doan p->q voi duong tron dau meo (t nho nhat trong [0,1])."""
    (x1, z1), (x2, z2) = p, q
    dx, dz = x2 - x1, z2 - z1
    fx, fz = x1, z1 - HC
    a, b, c = dx * dx + dz * dz, 2 * (fx * dx + fz * dz), fx * fx + fz * fz - HR * HR
    d = math.sqrt(b * b - 4 * a * c)
    ts = [t for t in ((-b - d) / (2 * a), (-b + d) / (2 * a)) if 0 <= t <= 1]
    t = min(ts)
    return (x1 + t * dx, z1 + t * dz)


def cat_outline():
    """Duong bao dau + 2 tai, nguoc chieu kim dong ho trong mat (x,z)."""
    a_ear_base = math.atan2(EAR[2][1] - HC, EAR[2][0])          # chan tai ngoai (tren duong tron)
    p_in = seg_circle(EAR[1], EAR[0])                            # canh trong cua tai cat duong tron
    a_in = math.atan2(p_in[1] - HC, p_in[0])
    pts = []
    pts += arc(0, HC, HR, -math.pi / 2, a_ear_base, 24)          # day -> chan tai phai
    pts += [EAR[1], p_in]                                        # dinh tai phai -> giao diem
    pts += arc(0, HC, HR, a_in, math.pi - a_in, 10)              # dinh dau giua hai tai
    pts += [(-p_in[0], p_in[1]), (-EAR[1][0], EAR[1][1])]        # tai trai
    pts += arc(0, HC, HR, math.pi - a_ear_base, 1.5 * math.pi, 24)
    return pts


def hook_outline():
    """Bien dang chu J trong mat (y,z); xuyen vao mat meo toi y=0."""
    zt = Z0 + T
    pts = [(0, Z0)]
    pts += arc(Y_OUT + RO, Z0 + RO, RO, -math.pi / 2, -math.pi, 8)            # goc ngoai duoi
    pts += [(Y_OUT, Z_TIP - 3), (Y_OUT + 3, Z_TIP), (Y_IN - 0, Z_TIP)]       # dinh thanh chan (vat 3)
    pts += arc(Y_IN + RI, zt + RI, RI, math.pi, 1.5 * math.pi, 6)                    # bo trong canh-chan
    pts += arc(-PT - RF, zt + RF, RF, -math.pi / 2, 0, 10)                    # bo lom goc tren R7
    pts += [(0, zt + RF)]
    out = []
    for y, z in pts:
        p = (round(y, 3), round(z, 3))
        if not out or abs(p[0] - out[-1][0]) + abs(p[1] - out[-1][1]) > 0.3:
            out.append(p)
    return out


def poly(pts):
    out = []
    for a, b in pts:
        q = (round(a, 3), round(b, 3))
        if not out or abs(q[0] - out[-1][0]) + abs(q[1] - out[-1][1]) > 0.3:
            out.append(q)
    if abs(out[0][0] - out[-1][0]) + abs(out[0][1] - out[-1][1]) < 0.3:
        out.pop()
    pts = out
    return "[" + ",".join("(%g,%g)" % (round(a, 3), round(b, 3)) for a, b in pts) + "]"


# ---------- tinh toan ----------
W, SF = 5 * 9.81, 3
y_load = -30.0                       # quai gio nam sat thanh chan
y_crit = -PT - RF                    # het bo lom: tiet dien canh thuan 12 x 14
M_root = W * SF * (abs(y_load) - PT)
M_crit = W * SF * (abs(y_load) - abs(y_crit))
sig_crit = 6 * M_crit / (B * T ** 2)
depth_root = T + RF                  # tiet dien tai mat meo (canh + bo lom)
sig_root = 6 * M_root / (B * depth_root ** 2)
calc = [
    "TAI: 5 kg (49 N) x SF3 = 147 N, diem dat quai y=%.0f" % y_load,
    "Mat meo (tiet dien %.0f x %.0f): M=%.0f N.mm  sigma=%.1f MPa" % (B, depth_root, M_root, sig_root),
    "Het bo lom y=%.0f (tiet dien %.0f x %.0f): M=%.0f N.mm  sigma=%.1f MPa (treo thuong %.1f)" % (y_crit, B, T, M_crit, sig_crit, sig_crit / SF),
    "Gioi han: <=15 MPa co SF, <=10 MPa treo lau (PLA/PETG in XY) -> DAT",
    "Khau yeu nhat: vit + tac ke (3 vit M4, 147 N chia ~3 -> ~50 N/vit keo nho, chu yeu cat)",
]

forma = f'''units("mm")
# Moc treo gio hinh meo v0.3 - BAT VIT TUONG. Sinh tu src/gen_profile.py (sua tham so o do, chay lai).
# Toa do: tuong y=0, mat meo huong -y.
# HUONG IN: NAM NGHIENG (canh dau meo x=+30 xuong ban) - bien dang moc nam trong mat lop.
#   Can tree support + brim. PETG, 4-5 wall, gyroid 40-50%.
# {calc[0]}
# {calc[1]}
# {calc[2]}
# {calc[3]}
# {calc[4]}
# BO LOM goc tren R{RF:g} (>= 0.5 t = {T/2:g}); bo trong goc canh-chan R{RI:g}; bo ngoai R{RO:g}.
# VAT: deu {CH} x 45 do moi canh lo cua mat meo va moc (bevel top_rim/bottom_rim tren bien dang dun).
# LO VIT: D4.4, hoc chim D9 sau 1 (tran + 2 lo duoi ma).
plate = extrude2d({poly(cat_outline())}, 0, {PT:g}) | bevel(top_rim, {CH}) | bevel(bottom_rim, {CH}) | rot(90,0,0) | flat()
  | cut(cyl(2.2, 20, axis=y), at=[(0,-3,68),(-17,-3,30),(17,-3,30)])
  | cut(cyl(4.5, 3, axis=y), at=[(0,-6.5,68),(-17,-6.5,30),(17,-6.5,30)])
  | mat("pla", color=(0.78, 0.79, 0.81), roughness=0.5)
hook = extrude2d({poly(hook_outline())}, {-B/2:g}, {B/2:g}) | bevel(top_rim, {CH}) | bevel(bottom_rim, {CH})
  | rot(0,90,0) | rot(90,0,0)
  | mat("pla", color=(0.78, 0.79, 0.81), roughness=0.5)
eyes = sphere(3.5) | scale(1,0.5,1.2) | move(-11,-6.5,53) | add(sphere(3.5) | scale(1,0.5,1.2) | move(11,-6.5,53))
  | mat("dark", color=(0.15,0.12,0.12), roughness=0.4)
shine = sphere(1.1) | move(-9.8,-8.3,55) | add(sphere(1.1) | move(12.2,-8.3,55)) | mat("white", color=(1,1,1))
nose = sphere(2.5) | scale(1.3,0.6,1) | move(0,-6.5,45) | mat("pink", color=(0.95,0.5,0.6))
cheeks = cyl(4.5, 1, axis=y) | move(-19,-6.3,44) | add(cyl(4.5,1,axis=y) | move(19,-6.3,44)) | mat("blush", color=(1.0,0.7,0.75))
_ein = extrude2d([(-24,63),(-22,80),(-11,74)], 5.6, 7) | rot(90,0,0)
ears_in = _ein | add(_ein | rot(0,0,180) | move(0,-12.6,0)) | mat("blush2", color=(1.0,0.72,0.78))
# Ban in 1 mau (dat lam part cuoi khi xuat):
# print_one = plate | add(hook) | add(eyes) | add(nose) | add(cheeks) | add(ears_in) | rot(0,-90,0) | align_z0(0)
'''

here = os.path.dirname(os.path.abspath(__file__))
open(os.path.join(here, "moc_treo_gio_meo.forma"), "w").write(forma)
print("\n".join(calc))
