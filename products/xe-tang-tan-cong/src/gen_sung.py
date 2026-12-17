#!/usr/bin/env python3
"""Sinh src/sung.forma (sung v2). Chay: python3 gen_sung.py [K=0] [out=sung.forma]
K = do lui cua piston/xe truot (mm) de quet kiem va cham; 0 = piston o phia truoc (da ban)."""
import math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
args = dict(a.split("=", 1) for a in sys.argv[1:])
K = float(args.get("K", 0))
OUT = args.get("out", os.path.join(HERE, "sung.forma"))
LAY = args.get("lay", "auto")   # vi tri lay ham: auto theo K

HDR = r"""# XE TANG TAN CONG — MODULE SUNG v2 (thiet ke lai toan bo, chi giu phan co chuc nang). Don vi mm.
# Truc nong: truc x (ban ve +x), tam nong y=0 z=0.
#
# VI SAO LAM LAI (nguoi dung 2026-12-16): v1.1.x giu piston qua ca chuoi banh rang (coc tren banh rang) + truc banh rang
#   khuyet do 1 ben -> chiu luc la nghieng, nhay rang, piston bi nha som truoc khi vuot qua bang dan.
#
# NGUYEN LY v2:
#   1. KEO: quay tay quay -> banh rang tay (12 rang m1.25, DUNG LAI) -> banh kep 36/12 (DUNG LAI, ban v1.1.4) -> banh keo moi
#      (24 rang m1.5 + doan 6 rang 12 rang m1.5) -> thanh rang duoi XE TRUOT -> thanh keo O8 -> piston lui 26, nen lo xo.
#      Ty so: 3 x 2 = 6. Luc lo xo ~66 N (gia dinh nhu v1) -> momen o tay quay ~0.1 N.m -> ngon tay ~5.5 N o tay quay r18.
#   2. GIU: khi xe truot lui 25.5 mm, LAY HAM (khoi truot dung, lo xo but bi day xuong) roi xuong truoc mat xe truot
#      -> giu piston. Banh rang keo them 0.5 roi het rang, NHA HAN -> piston chi do lay ham giu (banh rang khong giu).
#      Neu banh rang truot giua chung: lo xo chi dua piston ve, KHONG BAN.
#   3. BAN: KEO NUM DO tren dinh thap lay ham len ~6 mm -> xe truot + piston lao toi, ong day day vien dan vao nong,
#      khi nen thoi vien dan ra (nhu v1).
#   4. Quay tiep 1 vong tay quay = ~2.9 vong (doan khong rang di qua) roi lap lai. KHONG quay tiep khi lay ham dang giu
#      (rang dau se dam vao thanh rang) -> ban truoc roi moi quay.
#
# DO TRUC: moi truc la THEP O3 (khong vong bi), 2 dau cam vao 2 vach khung (lo O3.1). Banh rang quay tren truc (lo O3.3).
#   Truc T (tay quay): dau phai do banh rang tay (co O7 quay trong lo O7.5 vach phai), dau trai trong vach trai.
# XE TRUOT di trong ranh: vach trai (y -6.3), go phai cua nap (y 6.0), nap tren (z 10.3) -> banh rang day len thi nap do.
# HANH TRINH: 25.5 giu (26 keo). Mui ong day: toi x 32.5 (vien dan vao het nong), lui x 7.0 (sau mep bang dan 5.2).
# THONG SO GIA DINH (chua do): lo xo piston O13 day 1.5, dai 48 khi toi / 22.5 khi lui (v1: 48/28) -> neu bi dap het vong
#   thi bao lai; lo xo but bi O ngoai <= 5.5 cho lay ham.
#
# IN: khung de xuong ban; than truoc dung tren mat vach sau (x -65.5); xi lanh dau xuong ban; piston thanh keo xuong ban (con 45 do duoi dau);
#   xe truot up (rang huong len); nap up (thap len tren -> mat duoi xuong ban); banh keo dung (doan 6 rang xuong ban).
"""
FRONT = r"""dan = cyl(3.75, 3, segs=48) | align_z0(0) | bevel(bottom_rim, 0.3)
  | add(cyl(3.5, 6.01, segs=48) | align_z0(2.99))
  | add(revolve([(0,9),(3.5,9),(3.3,10.5),(2.7,11.8),(1.8,12.6),(0,13)], segs=48))
  | cut(cyl(2.0, 3, segs=40) | align_z0(-0.01))
  | mat("pla", color=(0.85, 0.55, 0.15), roughness=0.5)

nong = pipe(5, 3.85, 60) | align_z0(0)
  | add(pipe(6, 3.85, 8) | align_z0(0)) | add(pipe(6.5, 3.85, 6) | align_z0(54) | bevel(top_rim, 0.8))
  | cut(pipe(7, 6, 1) | align_z0(56)) | cut(pipe(7, 6, 1) | align_z0(58))
  | rot(0, 90, 0) | move(29, 0, 0)
  | move(-1.7, 0, 0)
  | mat("pla2", color=(0.55, 0.57, 0.6), roughness=0.5)

bang_dan = box(16, 10.3, 56.15) | move(20.5, 0, 24.925) | bevel(vertical, 1)
  | cut(box(13.6, 7.9, 56) | move(20.5, 0, 26.05))
  | cut(box(13.6, 6.4, 3) | move(20.5, 0, -2))
  | cut(box(4, 7.7, 7.2) | move(28, 0, 0.25) | add(cyl(3.85, 4, segs=40) | rot(0, 90, 0) | move(28, 0, 0)))
  | cut(box(4, 7.7, 7.2) | move(13, 0, 0.25) | add(cyl(3.85, 4, segs=40) | rot(0, 90, 0) | move(13, 0, 0)))
  | move(-1.5, 0, 0)
  | mat("pla", color=(0.3, 0.32, 0.35), roughness=0.5)
nap_bang = box(16, 10.3, 1.6) | move(20.5, 0, 53.8) | bevel(top_rim, 0.4)
  | add(box(13.2, 7.5, 2) | move(20.5, 0, 52))
  | add(cyl(2.9, 1.51, segs=32) | align_z0(49.5) | move(20.5, 0, 0) | bevel(bottom_rim, 0.4))
  | move(-1.5, 0, 0)
  | mat("pla", color=(0.3, 0.32, 0.35), roughness=0.5)
de_dan = box(13.2, 7.5, 3) | move(20.5, 0, 38.5) | bevel(vertical, 0.5)
  | add(cyl(2.9, 1.51, segs=32) | align_z0(39.99) | move(20.5, 0, 0) | bevel(top_rim, 0.4))
  | move(-1.5, 0, 0)
  | mat("pla2", color=(0.55, 0.57, 0.6), roughness=0.5)

"""
CRANK = r"""banh_rang_tay = gear(12, m=1.25, h=5) | align_z0(0)
  | add(cyl(3.5, 4.6, segs=40) | align_z0(4.99))
  | add(cyl(5, 1.8, segs=40) | align_z0(9.5))
  | add(cyl(4, 12.31, segs=6) | align_z0(11.29))
  | cut(cyl(1.65, 30, segs=32) | align_z0(-1))
  | rot(-90, 0, 0) | move(-93.5, 13.5, -44.5)
  | mat("pla", color=(0.78, 0.79, 0.81), roughness=0.5)
# TAY QUAY ROI (tay_quay): banh coc 18 rang + tay quay thon (dau O14 -> O10, bo vat 0.8) + tru O8 cao 2.3 co lo ren O2.7 cho NUM CAM rieng; lo luc giac (O ngoai 8.4, khe 0.2)
#   lap vao dau luc giac cua banh_rang_tay tu ben ngoai, ep xuong vai O10; vit M3 x 30 giu ca hai.
tay_quay = extrude2d([(8.73,6.82),(8.59,7.74),(8.36,8.66),(8.05,9.59),(7.64,10.52),(6.23,8.58),(5.87,9.40),(5.43,10.21),(4.90,11.00),(4.28,11.76),(3.58,12.50),(2.92,10.19),(2.30,10.84),(1.61,11.45),(0.84,12.01),(-0.00,12.52),(-0.91,12.97),(-0.74,10.57),(-1.54,10.97),(-2.40,11.31),(-3.32,11.57),(-4.28,11.76),(-5.29,11.88),(-4.31,9.68),(-5.20,9.78),(-6.13,9.80),(-7.08,9.74),(-8.05,9.59),(-9.03,9.35),(-7.36,7.63),(-8.23,7.41),(-9.11,7.12),(-9.98,6.73),(-10.84,6.26),(-11.68,5.70),(-9.53,4.65),(-10.27,4.15),(-10.99,3.57),(-11.68,2.91),(-12.33,2.17),(-12.93,1.36),(-10.54,1.11),(-11.07,0.39),(-11.55,-0.40),(-11.97,-1.26),(-12.33,-2.17),(-12.61,-3.14),(-10.29,-2.56),(-10.54,-3.42),(-10.72,-4.33),(-10.82,-5.28),(-10.84,-6.26),(-10.78,-7.27),(-8.79,-5.93),(-8.73,-6.82),(-8.59,-7.74),(-8.36,-8.66),(-8.05,-9.59),(-7.64,-10.52),(-6.23,-8.58),(-5.87,-9.40),(-5.43,-10.21),(-4.90,-11.00),(-4.28,-11.76),(-3.58,-12.50),(-2.92,-10.19),(-2.30,-10.84),(-1.61,-11.45),(-0.84,-12.01),(0.00,-12.52),(0.91,-12.97),(0.74,-10.57),(1.54,-10.97),(2.40,-11.31),(3.32,-11.57),(4.28,-11.76),(5.29,-11.88),(4.31,-9.68),(5.20,-9.78),(6.13,-9.80),(7.08,-9.74),(8.05,-9.59),(9.03,-9.35),(7.36,-7.63),(8.23,-7.41),(9.11,-7.12),(9.98,-6.73),(10.84,-6.26),(11.68,-5.70),(9.53,-4.65),(10.27,-4.15),(10.99,-3.57),(11.68,-2.91),(12.33,-2.17),(12.93,-1.36),(10.54,-1.11),(11.07,-0.39),(11.55,0.40),(11.97,1.26),(12.33,2.17),(12.61,3.14),(10.29,2.56),(10.54,3.42),(10.72,4.33),(10.82,5.28),(10.84,6.26),(10.78,7.27),(8.79,5.93)], 11.3, 16.9)
  | add(extrude2d([(6.96,-0.78),(7.00,0.20),(6.90,1.18),(6.67,2.13),(6.31,3.04),(5.82,3.89),(5.22,4.67),(4.51,5.35),(3.72,5.93),(2.86,6.39),(1.94,6.73),(0.98,6.93),(0.00,7.00),(-0.98,6.93),(-1.94,6.73),(-2.86,6.39),(-3.72,5.93),(-4.51,5.35),(-5.22,4.67),(-5.82,3.89),(-6.31,3.04),(-6.67,2.13),(-6.90,1.18),(-7.00,0.20),(-6.96,-0.78),(-4.97,-18.56),(-4.86,-19.15),(-4.69,-19.74),(-4.44,-20.29),(-4.13,-20.81),(-3.76,-21.29),(-3.33,-21.73),(-2.86,-22.10),(-2.34,-22.42),(-1.78,-22.67),(-1.20,-22.85),(-0.61,-22.96),(-0.00,-23.00),(0.61,-22.96),(1.20,-22.85),(1.78,-22.67),(2.34,-22.42),(2.86,-22.10),(3.33,-21.73),(3.76,-21.29),(4.13,-20.81),(4.44,-20.29),(4.69,-19.74),(4.86,-19.15),(4.97,-18.56)], 20.7, 23.7) | bevel(top_rim, 0.8))
  | add(cyl(6, 3.9, segs=48) | align_z0(16.85))
  | add(cyl(4, 2.4, segs=40) | align_z0(23.6) | move(0, -18, 0) | bevel(top_rim, 0.4))
  | cut(cyl(1.35, 7, segs=24) | align_z0(20) | move(0, -18, 0))
  | cut(cyl(4.2, 13, segs=6) | align_z0(11.2))
  | cut(cyl(1.7, 30, segs=32) | align_z0(-1))
  | rot(-90, 0, 0) | move(-93.5, 13.5, -44.5)
  | mat("pla2", color=(0.55, 0.57, 0.6), roughness=0.5)
# NUM CAM (num_cam): in rieng, quay TU DO quanh vit M3 x 16 vit vao tru ren tren canh tay quay (khe 0.2 duoi num).
#   Hinh trong O8.8 cao 12, lo O3.4 (vit M3 tron qua), hoc dau vit O6.2 sau 4 o dinh.
num_cam = revolve([(0,26.2),(3.4,26.2),(4.0,27.6),(4.4,30.0),(4.4,32.5),(4.1,35.5),(3.5,37.6),(2.6,38.2),(0,38.2)], segs=48)
  | cut(cyl(1.7, 14, segs=24) | align_z0(25))
  | cut(cyl(3.1, 5, segs=32) | align_z0(34.2))
  | move(0, -18, 0) | rot(-90, 0, 0) | move(-93.5, 13.5, -44.5)
  | mat("pla", color=(0.78, 0.79, 0.81), roughness=0.5)
"""
# ---- thong so ----
# KHE: khoang tam moi cap +0.2 so voi ban dau (rang bot chat); mat banh khac truc cach nhau >= 0.8 (nguoi dung 2026-12-17).
O = (-95.5, -17.2)     # truc banh keo (doan 6 rang + 24 rang m1.5)
KK = (-69.32, -26.26)   # truc banh kep (DUNG LAI v1.1.4): 12 rang m1.5 (phong 1.035) + 36 rang m1.25
T = (-93.48, -44.88)    # truc banh rang tay (DUNG LAI): 12 rang m1.25 + dau luc giac
R_SEG = 9.0            # ban kinh chia doan rang keo (12 rang m1.5)
PH_OUT = float(args.get("po", 9)); PH_KEP = float(args.get("pk", 24)); PH_TAY = float(args.get("pt", 2.7))
EX = float(args.get("ex", 0))   # quay them banh keo (do) khi xe truot dung yen (sau khi nha)
KR = float(args.get("KR", K))   # vi tri xe truot thuc (mac dinh = K)
a_out = PH_OUT - math.degrees(K / R_SEG) - EX          # dinh banh di ve -x khi K tang
a_kep = PH_KEP + (math.degrees(K / R_SEG) + EX) * 24 / 12
a_tay = PH_TAY - (math.degrees(K / R_SEG) + EX) * 24 / 12 * 36 / 12
SEG_KEEP = args.get("seg", "-112,55")                    # "a0,a1": giu rang trong cung goc (do, he toa do banh keo)

def f(x): return f"{x:.3f}".rstrip("0").rstrip(".")
def place(expr, c, y0, ang):
    """expr dung doc truc z (z=0 la mat bat dau), dat truc theo +y tai y0, xoay ang quanh y, dat tam c=(x,z)."""
    return f"{expr} | rot(-90, 0, 0) | rot(0, {f(ang)}, 0) | move({f(c[0])}, {f(y0)}, {f(c[1])})"

L = []
L.append(HDR)
L.append(f"# Sinh tu gen_sung.py (K={f(K)}). Truc O {O}, K {KK}, T {T}.\n")

# ---------------- dan, nong, bang dan (giu tu v1, doi vi tri) ----------------
L.append("# ---------- VIEN DAN, NONG, BANG DAN (giu kich thuoc v1 da chay) ----------")
L.append(FRONT)
L.append(f"vien = dan | rot(0, 90, 0) | move({12.5 if KR >= 25.5 else 32.6}, 0, 0)\n")

# ---------------- xi lanh, nap, piston ----------------
L.append("""# ---------- XI LANH O22/O18 + DAU (x 0..6), lo ong day O6.2, hoc O-ring 6x2 mo phia truoc (vach than giu) ----------
xi_lanh = pipe(11, 9, 60.3) | align_z0(0) | rot(0, 90, 0) | move(-60.3, 0, 0)
  | add(cyl(11, 6, segs=64) | align_z0(0) | rot(0, 90, 0))
  | cut(cyl(3.1, 20, segs=40) | rot(0, 90, 0))
  | cut(cyl(4.7, 2.71, segs=40) | align_z0(0) | rot(0, 90, 0) | move(3.3, 0, 0))
  | mat("pla", color=(0.65, 0.75, 0.85), roughness=0.4)
# NAP XI LANH: nut O17.7 sau 4 + vanh O22 day 2, lo O8.6 cho thanh keo; vach sau than chan vanh.
nap_xi_lanh = cyl(8.85, 4, segs=64) | align_z0(0) | add(cyl(11, 2, segs=64) | align_z0(-2))
  | cut(cyl(4.3, 20, segs=40)) | rot(0, 90, 0) | move(-60.3, 0, 0)
  | mat("pla2", color=(0.55, 0.57, 0.6), roughness=0.5)
# PISTON (1 khoi): ong day O6 long O3 (x -0.3..32.5) + dau O17 ranh O-ring 14x2.4 + con 45 do + THANH KEO O8 toi x -74.5,
#   lo chot O3.2 ngang (y) tai x -70.5 noi xe truot. Lo xo O13 ngoi tren con (mep ngoai ~x -8.3).
piston = revolve([(0,-74.5),(4,-74.5),(4,-10.8),(8.5,-6.3),(8.5,-0.3),(3,-0.3),(3,32.1),(2.6,32.5),(0,32.5)], segs=64)
  | cut(pipe(9.5, 7.05, 3) | align_z0(-4.8))
  | cut(cyl(1.5, 34, segs=32) | align_z0(-0.29))
  | cut(cyl(0.6, 8, segs=16) | rot(90, 0, 0) | move(0, 0, 0.9))
  | cut(cyl(1.6, 10, segs=24) | rot(90, 0, 0) | move(0, 0, -70.5))
  | rot(0, 90, 0)
  | mat("pla2", color=(0.55, 0.57, 0.6), roughness=0.5)
""")
L.append(f"pis = piston | move({f(-KR)}, 0, 0)\ndel(\"piston\")\n")

# ---------------- xe truot ----------------
teeth = [-96.5 + i * math.pi * 1.5 for i in range(7)]
rang = " ".join(f"| add(_rang | move({f(x)}, 0, 0))" for x in teeth)
L.append(f"""# ---------- XE TRUOT: khoi 32 x 11.4 x 16 di trong ranh; thanh rang 7 rang m1.5 rong 8 o day; mat truoc (x -66.5) la mat LAY HAM chan ----------
_rang = extrude2d([(-1.76,-5.9),(-0.63,-9.1),(0.63,-9.1),(1.76,-5.9)], -4, 4) | rot(90, 0, 0)
xe_truot = box(32, 11.4, 16) | move(-82.5, 0, 2) {rang}
  | cut(cyl(4.15, 9.5, segs=40) | align_z0(0) | rot(0, 90, 0) | move(-76, 0, 0))
  | cut(cyl(1.55, 14, segs=24) | rot(90, 0, 0) | move(-70.5, 0, 0))
  | move({f(-KR)}, 0, 0)
  | mat("pla", color=(0.85, 0.45, 0.2), roughness=0.5)
""")

# ---------------- banh keo ----------------
seg_cut = ""
if SEG_KEEP:
    a0, a1 = map(float, SEG_KEEP.split(","))
    # cat bo rang ngoai cung [a0,a1] (do, quanh z, tinh tu +x): da giac quat ban kinh 12 cho phan bo
    pts = [(0.0, 0.0)]
    n = 24
    span = 360 - (a1 - a0)
    for i in range(n + 1):
        a = math.radians(a1 + span * i / n)
        pts.append((round(13 * math.cos(a), 3), round(13 * math.sin(a), 3)))
    seg_cut = (f"\n  | cut(extrude2d({pts}, -9.2, 4.5) | cut(cyl(7.0, 18, segs=48)))")
L.append(f"""# ---------- BANH KEO (moi): doan 6 rang (12 rang m1.5, rong 10.3, y -6..4.3) + 24 rang m1.5 (y 7..13) + cac moay-o; lo O3.3 quay tren truc thep O3 ----------
banh_keo = gear(12, m=1.5, h=13) | align_z0(-8.7){seg_cut}
  | add(cyl(9.5, 2.72, segs=64) | align_z0(4.29))
  | add(gear(24, m=1.5, h=5.5) | align_z0(7))
  | cut(cyl(1.65, 40, segs=32))
  | rot(-90, 0, 0) | rot(0, {f(a_out)}, 0) | move({f(O[0])}, 0, {f(O[1])})
  | mat("pla", color=(0.3, 0.6, 0.9), roughness=0.5)
""")
# kep (dung lai v1.1.4) + tay (dung lai)
L.append(f"""# ---------- BANH KEP (DUNG LAI, in tu v1.1.4): 12 rang m1.5 phong 1.035 (y 7..13) + 36 rang m1.25 (y 13.5..18.5) ----------
banh_rang_kep = gear(12, m=1.5, h=6) | scale(1.035, 1.035, 1) | align_z0(0) | add(cyl(7.5, 0.52, segs=48) | align_z0(5.99)) | add(gear(36, m=1.25, h=5) | align_z0(6.49))
  | cut(cyl(1.65, 20, segs=32) | align_z0(-1))
  | rot(-90, 0, 0) | rot(0, {f(a_kep)}, 0) | move({f(KK[0])}, 7, {f(KK[1])})
  | mat("pla", color=(0.78, 0.79, 0.81), roughness=0.5)
ong_o = pipe(2.5, 1.65, 6.5) | align_z0(0) | rot(-90, 0, 0) | move({f(O[0])}, 12.5, {f(O[1])}) | mat("pla2", color=(0.55, 0.57, 0.6), roughness=0.5)
ong_k = pipe(2.5, 1.65, 15.4) | align_z0(0) | rot(-90, 0, 0) | move({f(KK[0])}, -8.7, {f(KK[1])}) | mat("pla2", color=(0.55, 0.57, 0.6), roughness=0.5)
ong_t = pipe(2.5, 1.65, 21.9) | align_z0(0) | rot(-90, 0, 0) | move({f(T[0])}, -8.7, {f(T[1])}) | mat("pla2", color=(0.55, 0.57, 0.6), roughness=0.5)
""")
crank = CRANK
crank = crank.replace(f"rot(-90, 0, 0) | move(-93.5, 13.5, -44.5)", f"rot(-90, 0, 0) | rot(0, {f(a_tay)}, 0) | move({f(T[0])}, 13.5, {f(T[1])})")
L.append("# ---------- BANH RANG TAY + TAY QUAY + NUM CAM (DUNG LAI tu v1.1.3) ----------")
L.append(crank)
# truc thep
L.append(f"""# ---------- TRUC THEP O3 (mua) ----------
truc_o = cyl(1.5, 34.8, segs=24) | align_z0(0) | rot(-90, 0, 0) | move({f(O[0])}, -12, {f(O[1])}) | mat("thep", color=(0.6, 0.6, 0.65))
truc_k = cyl(1.5, 34.8, segs=24) | align_z0(0) | rot(-90, 0, 0) | move({f(KK[0])}, -12, {f(KK[1])}) | mat("thep", color=(0.6, 0.6, 0.65))
truc_t = cyl(1.5, 42, segs=24) | align_z0(0) | rot(-90, 0, 0) | move({f(T[0])}, -12, {f(T[1])}) | mat("thep", color=(0.6, 0.6, 0.65))
chot_keo = cyl(1.5, 11.4, segs=24) | rot(90, 0, 0) | move({f(-70.5 - KR)}, 0, 0) | mat("thep", color=(0.6, 0.6, 0.65))
""")
# lay ham
lift = 5.5 if (LAY == "auto" and KR < 25.5) else 0
L.append(f"""# ---------- LAY HAM: khoi 5 x 8 truot dung trong thap cua nap; lo xo but bi (quanh can O4) day xuong; num do vit M3x8 tren dinh ----------
#   Nghi (khong co xe truot): day khoi z 4.5 (tren thanh keo 0.5), num tua mai thap z 30. Xe truot o duoi: khoi nang 5.5.
lay_ham = box(6, 8, 11.5) | move(-88.8, 0, 10.25) | add(cyl(2, 14.01, segs=32) | align_z0(15.99) | move(-88.8, 0, 0))
  | cut(cyl(1.25, 7, segs=24) | align_z0(24) | move(-88.8, 0, 0))
  | move(0, 0, {f(lift)})
  | mat("pla2", color=(0.55, 0.57, 0.6), roughness=0.5)
num_ban = cyl(5, 4, segs=40) | align_z0(30) | bevel(top_rim, 0.8)
  | cut(cyl(1.7, 10, segs=24)) | cut(cyl(3.1, 3, segs=32) | align_z0(31.6))
  | move(-88.8, 0, {f(lift)})
  | mat("pla", color=(0.85, 0.1, 0.1), roughness=0.4)
""")
# than + nap + dai
def YZ(pts, x0, x1):
    """bien dang trong mat (y,z), dun doc truc x tu x0 toi x1."""
    return f"extrude2d({pts}, {x0}, {x1}) | rot(90, 0, 0) | rot(0, 0, 90)"

JOINT = [(-11, -25), (-11, -45), (20.8, -53), (20.8, 5)]   # vit M3 bat than truoc vao dau vach khung (y, z)
L.append("""# ---------- KHUNG HOP SO (in de xuong ban): de z -59..-55, vach trai y -13..-9 (+ go dan huong xe truot toi y -6.3, z -6..10.3), vach phai y 19.3..22.8, cao toi z 10.3 ----------
#   Lo truc: vach trai lo kin sau 3 (truc khong tuot), vach phai lo O3 ep (truc dut tu phai). 4 lo moi M3 o dau 2 vach (x -65.5) bat THAN TRUOC.
khung = box(60.5, 35.8, 4) | move(-95.75, 4.9, -57)
  | add(box(60.5, 4, 65.8) | move(-95.75, -11, -22.6))
  | add(box(60.5, 2.75, 16.3) | move(-95.75, -7.675, 2.15))
  | add(box(60.5, 3.5, 65.8) | move(-95.75, 21.05, -22.6))
""" + "".join(
    f"  | cut(cyl(1.5, 3.01, segs=24) | align_z0(0) | rot(90, 0, 0) | move({f(c[0])}, -8.99, {f(c[1])}))\n" for c in (O, KK, T)) +
    "".join(f"  | cut(cyl(1.5, 4.2, segs=24) | rot(90, 0, 0) | move({f(c[0])}, 20.8, {f(c[1])}))\n" for c in (O, KK)) +
    f"  | cut(cyl(3.75, 4.2, segs=40) | rot(90, 0, 0) | move({f(T[0])}, 20.8, {f(T[1])}))\n" +
    "".join(f"  | cut(cyl(1.25, 9, segs=16) | align_z0(1.5) | move({x}, {y}, 0))\n" for x in (-120, -88.8, -78) for y in (-11, 20.8)) +
    "".join(f"  | cut(cyl(1.25, 10, segs=16) | align_z0(0) | rot(0, 90, 0) | move(-75.5, {y}, {z}))\n" for y, z in JOINT) +
"""  | mat("pla", color=(0.42, 0.45, 0.4), roughness=0.6)
# ---------- THAN TRUOC (1 khoi, in DUNG tren mat sau x -65.5): vach sau + mang xi lanh + vach truoc + gieng bang dan + de nong ----------
#   Vach sau x -65.5..-62.3: chan vanh nap xi lanh, lo O9 + ranh ho tren cho thanh keo, chan xe truot khi ban;
#   2 dai nho (y 13..22.8) tren/duoi de vit vao vach phai (tranh banh 36 rang). 4 vit M3 x 12 vao dau 2 vach khung.
#   Mang nua duoi (y +-13, z -14..0), vach truoc x 6..11 (giu O-ring dau xi lanh, lo O6.4), gieng bang dan, de nong O12.2.
than_truoc = box(3.2, 26, 73) | move(-63.9, 0, -22.5)
  | add(extrude2d([(-0.1,-0.1),(6.01,-0.1),(6.01,13),(-6,13),(-6,5.9)], -13, -11.15) | rot(90, 0, 0)) | add(extrude2d([(-0.1,-0.1),(6.01,-0.1),(6.01,13),(-6,13),(-6,5.9)], 11.15, 13) | rot(90, 0, 0))
  | add(box(3.2, 9.9, 8) | move(-63.9, 17.85, -55)) | add(box(3.2, 9.9, 14) | move(-63.9, 17.85, 7))
  | add(box(68.3, 26, 14) | move(-28.15, 0, -7))
  | add(extrude2d([(-38,12.5),(-22,12.5),(-22,20),(-30.5,20)], -6, 0)) | add(extrude2d([(-38,-12.5),(-30.5,-20),(-22,-20),(-22,-12.5)], -6, 0))
  | add(box(5, 26, 27) | move(8.5, 0, -0.5))
  | add(box(16, 17, 22) | move(19, 0, -3))
  | add(box(9, 16, 22) | move(31.5, 0, -3))
  | cut(cyl(11.15, 68.4, segs=72) | align_z0(0) | rot(0, 90, 0) | move(-62.31, 0, 0))
  | cut(cyl(4.5, 10, segs=40) | rot(0, 90, 0) | move(-64, 0, 0)) | cut(box(5, 9, 15) | move(-63.9, 0, 7.5))
  | cut(box(4.4, 7.2, 24.5) | move(-63.8, 10, -26.25))
  | cut(cyl(1.25, 7, segs=16) | align_z0(-6.5) | move(-30, 16, 0)) | cut(cyl(1.25, 7, segs=16) | align_z0(-6.5) | move(-30, -16, 0))
  | cut(cyl(3.2, 10, segs=40) | rot(0, 90, 0) | move(8.5, 0, 0))
  | cut(box(16.4, 10.7, 20) | move(19, 0, 6.5))
  | cut(cyl(6.1, 9.1, segs=48) | align_z0(0) | rot(0, 90, 0) | move(27.2, 0, 0))
  | cut(cyl(3.9, 17.6, segs=40) | align_z0(0) | rot(0, 90, 0) | move(10.5, 0, 0))
""" + "".join(f"  | cut(cyl(1.7, 8, segs=16) | rot(0, 90, 0) | move(-63.9, {y}, {z}))\n" for y, z in JOINT) +
"""  | mat("pla", color=(0.42, 0.45, 0.4), roughness=0.6)
# NAP HOP SO: tam z 10.3..13.3 + go dan huong phai day 3 (y 6..9, z 3..10.3, tren dinh banh 24 rang) + lo 5.4 x 8.4 cho lay ham; 4 vit M3 x 12. In UP (mat tren xuong ban).
nap = box(60.5, 35.8, 3) | move(-95.75, 4.9, 11.8)
  | add(box(59.5, 3, 7.4) | move(-96, 7.5, 6.65))
  | cut(box(6.4, 8.4, 5) | move(-88.8, 0, 11.8))
""" + "".join(f"  | cut(cyl(1.7, 5, segs=16) | align_z0(10) | move({x}, {y}, 0))\n" for x in (-120, -88.8, -78) for y in (-11, 20.8)) +
"""  | mat("pla", color=(0.42, 0.45, 0.4), roughness=0.6)
# THAP LAY HAM (in rieng, de xuong ban): de 8.6 x 33.1 day 3 + thap 8.6 x 11.6 toi z 30, khoang 5.4 x 8.4, mai z 28..30 lo O4.6.
#   2 vit M3 x 16 xuyen de + nap vao dinh 2 vach -> luc giu piston (~66 N) truyen thang vao vach than.
thap_ham = box(9.6, 35.8, 3) | move(-88.8, 4.9, 14.8)
  | add(box(9.6, 11.6, 13.51) | move(-88.8, 0, 23.05))
  | cut(box(6.4, 8.4, 15) | move(-88.8, 0, 20.3))
  | cut(cyl(2.3, 5, segs=32) | align_z0(27) | move(-88.8, 0, 0))
  | cut(cyl(1.7, 8, segs=16) | move(-88.8, -11, 14)) | cut(cyl(1.7, 8, segs=16) | move(-88.8, 20.8, 14))
  | mat("pla", color=(0.42, 0.45, 0.4), roughness=0.6)
# DAI XI LANH: vong nua tren O22.4/O29 dai 16 + 2 chan day 4, vit M3 x 10 vao 2 tai than (x -30, y +-16).
dai_xi_lanh = pipe(14.5, 11.2, 16) | align_z0(0) | rot(0, 90, 0) | move(-38, 0, 0) | cut(box(18, 34, 16) | move(-30, 0, -8))
  | add(extrude2d([(-38,12.5),(-22,12.5),(-22,20),(-30.5,20)], 0, 4)) | add(extrude2d([(-38,-12.5),(-30.5,-20),(-22,-20),(-22,-12.5)], 0, 4))
  | cut(cyl(1.7, 8, segs=16) | move(-30, 16, 0)) | cut(cyl(1.7, 8, segs=16) | move(-30, -16, 0))
  | mat("pla2", color=(0.55, 0.57, 0.6), roughness=0.5)
""")
L.append('del("dan")\n')
open(OUT, "w").write("\n".join(L))
print("wrote", OUT, "K", K, "a_out", round(a_out, 2), "a_kep", round(a_kep, 2), "a_tay", round(a_tay, 2))
