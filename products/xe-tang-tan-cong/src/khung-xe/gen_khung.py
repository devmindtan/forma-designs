# Sinh khung xe tang tan cong. Chay: python3 gen_khung.py -> ghi khung_xe.forma (chi tiet) + ../work/xe_khung.forma (canh lap)
# TAN DUNG tu xe-tang-trinh-sat v2.1.0 (doc nguyen van tu releases/v2.1.0/source/banh_xich.forma, ban bat bien):
#   mat_xich (buoc 10.04, rong 20), banh_sao, banh_dan, banh_do, nap_truc, nap_sao.
import math, re, os
HERE = os.path.dirname(os.path.abspath(__file__))
SCOUT = os.path.join(HERE, "../../../xe-tang-trinh-sat/releases/v2.1.0/source/banh_xich.forma")

def take(src, name):  # lay dinh nghia 'name = ...' + cac dong '  |' theo sau
    lines = src.split("\n"); out = []; on = False
    for ln in lines:
        if re.match(rf"^{name} = ", ln): on = True; out.append(ln); continue
        if on:
            if ln.startswith("  "): out.append(ln)
            else: break
    return "\n".join(out)

sc = open(SCOUT).read()
reuse = "\n".join(take(sc, n) for n in ["_r", "_pl1", "_pl2", "_pl3", "mat_xich", "_hom", "banh_sao", "banh_dan", "banh_do", "nap_truc", "nap_sao"])

# ---------------- so lieu ----------------
WI, WT = 70.5, 4.0            # nua long than (motor 70 + 0.5), thanh
WO = WI + WT                   # 74.5
ZF, TF = 14.5, 2.5             # gam than, day san
ZT = 58.0                      # mep tren thanh (xich tren cao toi ~55.5 o banh dan)
XS, ZS = 0.0, 31.0             # banh sao (truc motor)
WHEELS = [39, 68.5, 98, 127.5, 157]; ZW = 17.5
XI, ZI = 189.0, 35.0           # banh dan: 48 mat xich (vong buoc 482.3 / 10.04 = 48.03)
YOUT = WO + 0.4 + 34           # mat ngoai moi banh = 108.9 (nhu trinh sat v2.1: moay-o banh dan 34 ty thanh khe 0.4)
VAU = YOUT - 28.6 - 0.3 - WO    # vau ngoai banh ti 5.5 (moay-o banh do 28.6, khe 0.3)
MOFF = 7.5                     # GIA DINH: truc ra JGA25 lech tam hop so 7.5 -> dat lech ngang ve truoc

P_out = [(-17,18.5),(-13,ZF),(165,ZF),(202,30),(202,40),(190,ZT),(-17,ZT)]
P_in  = [(-13,ZF+TF),(164,ZF+TF),(198,31.5),(198,39),(186.6,ZT+0.1),(-13,ZT+0.1)]
def poly(p): return "[" + ",".join(f"({a},{b})" for a,b in p) + "]"

L = []
L.append(f"""# KHUNG XE TANG TAN CONG — nhap 2 (2026-12-16, nhanh xe-tang-tan-cong/khung-xe). SINH TU gen_khung.py, KHONG SUA TAY.
# Toa do: x doc xe (banh sao sau x 0), y trai, z len, dat z 0. Don vi mm.
# LINH KIEN DA CHOT (kich thuoc GIA DINH, do lai khi co hang): 2 x JGA25-370 encoder (O25 x 70, truc D O4 / det 3.5 dai 12, lech tam 7.5),
#   TB6612 (20 x 20), ESP32 D1 mini (39 x 31), pin 2 x 18650 hop 77 x 41 x 20, INA219 (26 x 21), MPU6050 (21 x 16), VL53L0X (25 x 13), buck 5V (43 x 21).
# BO CUC: 2 motor DONG TRUC ngang o duoi (long than 141 = 2 x 70 + 1) -> xe rong ~232 (ca nap truc), dai ~233: chan rong -> kho lat, can bang tot.
#   Pin nam san giua xe duoi vong thap (trong tam thap, giua). Mach o 2 ben pin; buck/INA/MPU o mui.
# XICH: 5 banh ti x {WHEELS} z {ZW}, banh sao x 0 z 31, banh dan x 189 z 35 -> 48 mat/ben (2 x 48 = 96 mat xich, in nhu trinh sat).
# TRUC BANH: thep O3 cut, cam vao lo kin O3.2 sau 14 trong vau thanh (khong xuyen than). Nap truc giu dau ngoai (nhu trinh sat).
# MOTOR: nam trong NOI (noi_motor) + DAI (dai_motor) bat 4 vit M3 x 16; noi bat san 2 vit M3 x 8 tu duoi. Mat hop so ap mat trong thanh.
#   -> KHONG can biet lo vit mat motor (chua co ban ve). Truc qua lo O14 cua thanh; khop noi moi truc_noi_jga (lo D O4.3 / 3.8).
# NAP THAN (nap_than): tam 3 tren mep thanh, co canh (sponson) phu len xich toi y +-109.5; lo vong thap O80 tai x 95; 6 vit M3 x 10.
# IN: than dung tren san (219 x 149 x 44 — vua ban 220); noi/dai nam; nap up; khop noi dung.
# CHI TIEU: cac cap chi tiet giao = 0; than/nap/noi/dai kin, 1 khoi; than <= 220 x 220; xich tren cach nap >= 2.
""")
L.append(reuse)
# truc noi cho JGA25: ngoai giong truc_noi TT (lap vua banh_sao), lo D moi
L.append("""truc_noi_jga = cyl(4.25, 19.2, segs=64) | align_z0(0) | intersect(box(7, 20, 40)) | bevel(top_rim, 0.4)
  | cut(cyl(2.15, 12, segs=48) | align_z0(7.4) | intersect(box(3.8, 10, 40)))
  | cut(cyl(1.35, 6, segs=24) | align_z0(-0.1))
  | mat("pla2", color=(0.55, 0.57, 0.6), roughness=0.5)""")
# than
t = [f"than = extrude2d({poly(P_out)}, {-WO}, {WO}) | rot(90,0,0)",
     f"  | cut(extrude2d({poly(P_in)}, {-WI}, {WI}) | rot(90,0,0))"]
# vau truc banh (trong + ngoai)
for x, z in [(w, ZW) for w in WHEELS] + [(XI, ZI)]:
    for s in (1, -1):
        t.append(f"  | add(box(10, 8, {z+5.5-ZF:.2f}) | move({x}, {s*(WI-4+0.01)}, {(ZF+z+5.5)/2:.2f}))")
        if x != XI: t.append(f"  | add(cyl(4, {VAU:.2f}, segs=40) | rot(90,0,0) | move({x}, {s*(WO+VAU/2-0.01):.2f}, {z}))")
        t.append(f"  | cut(cyl(1.6, 14, segs=24) | rot(90,0,0) | move({x}, {s*(WO+(VAU if x != XI else 0)-7):.2f}, {z}))")
# lo truc motor
t.append(f"  | cut(cyl(7, 200, segs=64) | rot(90,0,0) | move({XS}, 0, {ZS}))")
# cot vit nap
for x in (30, 95, 160):
    for s in (1, -1):
        t.append(f"  | add(box(8, 6, {ZT-ZF-TF}) | move({x}, {s*(WI-3+0.01)}, {(ZF+TF+ZT)/2}))")
        t.append(f"  | cut(cyl(1.35, 12, segs=24) | move({x}, {s*(WI-3.5)}, {ZT-6+0.01}))")
# cho pin: 4 vau goc (pin 77 x 41, khe 0.5)
for sx in (1, -1):
    for sy in (1, -1):
        t.append(f"  | add(box(3, 3, 8) | move({95+sx*40.5}, {sy*22}, {ZF+TF+4-0.01}))")
# tru mach (lo O2.4 tu tao ren M2.5/M3, cao 5) — vi tri lo GIA DINH (cach mep 2.5)
def posts(cx, cy, w, h):
    for sx in (1, -1):
        for sy in (1, -1):
            px, py = cx + sx*(w/2-2.5), cy + sy*(h/2-2.5)
            t.append(f"  | add(cyl(3, 5, segs=24) | align_z0({ZF+TF-0.01}) | move({px}, {py}, 0))")
            t.append(f"  | cut(cyl(1.2, 6, segs=16) | align_z0({ZF+TF+0.5}) | move({px}, {py}, 0))")
BOARDS = {"esp32": (49.5, 45.5, 39, 31), "tb6612": (40, -45, 20, 20), "buck": (140, 45, 43, 21), "ina219": (145, -45, 26, 21), "mpu6050": (150, 0, 21, 16)}
for k, (cx, cy, w, h) in BOARDS.items(): posts(cx, cy, w, h)
# lo noi bat noi motor (2 x M3 tu duoi)
for y in (-40, 40):
    t.append(f"  | cut(cyl(1.7, 10, segs=24) | move({MOFF}, {y}, {ZF+1}))")
    t.append(f"  | cut(cyl(3.1, 2.5, segs=24) | align_z0({ZF-0.01}) | move({MOFF}, {y}, 0))")
# mat truoc: cua so VL53L0X + 2 den pha O5; mat sau: cong tac O6 + USB-C 10 x 4
t.append(f"  | cut(box(10, 14, 6) | move(200, 0, 35))")
for s in (1, -1):
    t.append(f"  | cut(cyl(2.6, 20, segs=24) | rot(0,90,0) | move(196, {s*45}, 49))")
t.append(f"  | cut(cyl(3, 10, segs=24) | rot(0,90,0) | move(-15, 40, 45))")
t.append(f"  | cut(box(10, 10, 4) | move(-15, -40, 45))")
t.append('  | mat("pla", color=(0.78, 0.79, 0.81), roughness=0.5)')
L.append("\n".join(t))
# noi + dai motor
ZA = ZS; RM = 12.8   # truc than motor z 31 (lech ngang 7.5 nen cung cao)
L.append(f"""noi_motor = box(30, {2*WI-3}, {ZA-ZF-TF}) | move({MOFF}, 0, {(ZF+TF+ZA)/2})
  | cut(cyl({RM}, 200, segs=96) | rot(90,0,0) | move({MOFF}, 0, {ZA}))
  | cut(box(30.2, 24, 12) | move({MOFF}, 0, {ZA}))
  | cut(cyl(1.35, 12, segs=24) | align_z0({ZA-11}) | move({MOFF-12}, 45, 0)) | cut(cyl(1.35, 12, segs=24) | align_z0({ZA-11}) | move({MOFF+12}, 45, 0))
  | cut(cyl(1.35, 12, segs=24) | align_z0({ZA-11}) | move({MOFF-12}, -45, 0)) | cut(cyl(1.35, 12, segs=24) | align_z0({ZA-11}) | move({MOFF+12}, -45, 0))
  | cut(cyl(1.35, 10, segs=24) | align_z0({ZF+TF-1}) | move({MOFF}, 40, 0)) | cut(cyl(1.35, 10, segs=24) | align_z0({ZF+TF-1}) | move({MOFF}, -40, 0))
  | mat("pla2", color=(0.55, 0.57, 0.6), roughness=0.5)
dai_motor = box(30, {2*WI-3}, {RM+3}) | move({MOFF}, 0, {ZA+(RM+3)/2})
  | cut(cyl({RM}, 200, segs=96) | rot(90,0,0) | move({MOFF}, 0, {ZA}))
  | cut(box(30.2, 24, {2*RM}) | move({MOFF}, 0, {ZA}))
  | cut(cyl(1.7, 40, segs=24) | move({MOFF-12}, 45, {ZA})) | cut(cyl(1.7, 40, segs=24) | move({MOFF+12}, 45, {ZA}))
  | cut(cyl(1.7, 40, segs=24) | move({MOFF-12}, -45, {ZA})) | cut(cyl(1.7, 40, segs=24) | move({MOFF+12}, -45, {ZA}))
  | mat("pla2", color=(0.55, 0.57, 0.6), roughness=0.5)""")
# nap than
nap_pts = [(-17,-WO),(-17,WO),(-10,WO),(-10,109.5),(175,109.5),(175,WO),(190,WO),(190,-WO),(175,-WO),(175,-109.5),(-10,-109.5),(-10,-WO)]
n = [f"nap_than = extrude2d({poly(nap_pts)}, {ZT}, {ZT+3}) | bevel(top_rim, 0.8)",
     f"  | cut(cyl(40, 20, segs=128) | move(95, 0, {ZT}))"]
for x in (30, 95, 160):
    for s in (1, -1):
        n.append(f"  | cut(cyl(1.7, 20, segs=24) | move({x}, {s*(WI-3.5)}, {ZT}))")
n.append('  | mat("pla", color=(0.78, 0.79, 0.81), roughness=0.5)')
L.append("\n".join(n))
open(os.path.join(HERE, "khung_xe.forma"), "w").write("\n".join(L) + "\n")

# ---------------- canh lap ----------------
def envelope(rs):
    C = [(XS, ZS, 16.26)] + [(w, ZW, 10.5) for w in WHEELS] + [(XI, ZI, 16.0)]
    pts = []
    for (x, z, r) in C:
        for k in range(72):
            a = 2*math.pi*k/72; pts.append((round(x+(r+rs)*math.cos(a), 2), round(z+(r+rs)*math.sin(a), 2)))
    pts = sorted(set(pts))
    cr = lambda o, a, b: (a[0]-o[0])*(b[1]-o[1])-(a[1]-o[1])*(b[0]-o[0])
    lo, up = [], []
    for p in pts:
        while len(lo) >= 2 and cr(lo[-2], lo[-1], p) <= 0: lo.pop()
        lo.append(p)
    for p in reversed(pts):
        while len(up) >= 2 and cr(up[-2], up[-1], p) <= 0: up.pop()
        up.append(p)
    return lo[:-1] + up[:-1]
S = [open(os.path.join(HERE, "khung_xe.forma")).read(), "# --- canh lap ---"]
for side, s in (("t", 1), ("p", -1)):
    r = "rot(90,0,0)" if s == 1 else "rot(-90,0,0)"
    yo = s*YOUT
    for i, w in enumerate(WHEELS):
        S.append(f"bd_{side}{i+1} = banh_do | {r} | move({w}, {yo}, {ZW})")
        S.append(f"nt_{side}{i+1} = nap_truc | {'rot(-90,0,0)' if s==1 else 'rot(90,0,0)'} | move({w}, {yo+s*0.3}, {ZW})")
    S.append(f"bs_{side} = banh_sao | {r} | move({XS}, {yo}, {ZS})")
    S.append(f"bdan_{side} = banh_dan | {r} | move({XI}, {yo}, {ZI})")
    S.append(f"tn_{side} = truc_noi_jga | move(0, 0, 19) | {r} | move({XS}, {yo}, {ZS})")
    S.append(f"motor_{side} = cyl(12.5, 70, segs=64) | rot(90,0,0) | move({MOFF}, {s*35.5}, {ZS}) | mat(\"motor\", color=(0.85,0.7,0.3), roughness=0.4)")
    # bao xich (khoi gia): vong ngoai pitch+4.5, trong pitch-2.5, rong y 82.8..102.8
    S.append(f"xich_{side} = extrude2d({poly(envelope(4.5))}, {-10}, {10}) | cut(extrude2d({poly(envelope(-2.6))}, -11, 11)) | rot(90,0,0) | move(0, {s*(YOUT-12)}, 0) | mat(\"xich\", color=(0.2,0.2,0.2), roughness=0.9)")
S.append(f"pin = box(77, 41, 20) | move(95, 0, {ZF+TF+10}) | mat(\"pin\", color=(0.2,0.45,0.85))")
for k, (cx, cy, w, h) in BOARDS.items():
    S.append(f"m_{k} = box({w}, {h}, 1.6) | move({cx}, {cy}, {ZF+TF+5.8}) | mat(\"mach\", color=(0.1,0.4,0.2))")
S += ['del("mat_xich")', 'del("banh_sao")', 'del("banh_dan")', 'del("banh_do")', 'del("nap_truc")', 'del("nap_sao")', 'del("truc_noi_jga")']
open(os.path.join(HERE, "../../work/khung-xe/xe_khung.forma"), "w").write("\n".join(S) + "\n")
