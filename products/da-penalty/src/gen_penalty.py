#!/usr/bin/env python3
"""Sinh src/da_penalty.forma. Chay: python3 gen_penalty.py"""
import math, os
H = os.path.dirname(os.path.abspath(__file__))

def P(pts): return "[" + ",".join("(%.2f,%.2f)" % p for p in pts) + "]"
def rrect(x0, y0, x1, y1, r, n=6):
    pts = []
    for cx, cy, a0 in [(x1-r, y0+r, -90), (x1-r, y1-r, 0), (x0+r, y1-r, 90), (x0+r, y0+r, 180)]:
        for i in range(n+1):
            a = math.radians(a0 + 90*i/n); pts.append((cx+r*math.cos(a), cy+r*math.sin(a)))
    return pts
def circ(cx, cy, r, n=32): return [(cx+r*math.cos(2*math.pi*i/n), cy+r*math.sin(2*math.pi*i/n)) for i in range(n)]
def hull(pts):
    pts = sorted(set((round(x,3), round(y,3)) for x, y in pts))
    def cr(o, a, b): return (a[0]-o[0])*(b[1]-o[1]) - (a[1]-o[1])*(b[0]-o[0])
    lo, up = [], []
    for p in pts:
        while len(lo) >= 2 and cr(lo[-2], lo[-1], p) <= 0: lo.pop()
        lo.append(p)
    for p in reversed(pts):
        while len(up) >= 2 and cr(up[-2], up[-1], p) <= 0: up.pop()
        up.append(p)
    return lo[:-1] + up[:-1]

PIV = (-20.0, 0.0)          # truc xoay ngang (yaw) mam sut
AIM = 18.4                  # goc ngam trai/phai: tam bong toi y +-50 o khung thanh (x 150)
RD = 27.0                   # ban kinh vau nac (detent)
G = 150.0                   # vach khung thanh
DX = G - 130.0              # khung thanh doi so voi ban cu
YS = 40.0                   # duong ghep doc san (y)
XS = 45.0                   # duong ghep ngang san (x)
# MANG SUT nghieng (pitch) quanh truc y tai (PX, PZ): SET = chui mui 6 do (bong lan sat dat), BONG = ngoc mui len
PX, PZ = -15.0, 11.0          # TAM KHOP CAU (x, z), y 0
FZ = 20.0                   # day mang (mat duoi) khi nam ngang
ZB = FZ + 2 + 8             # tam bong / truc can sut khi nam ngang = 30
LOW, HIGH = 6.0, -11.0      # tu the hien thi (chui 6) / vi du ngoc 11 — khop cau cho moi goc giua      # goc rot(0, a, 0): + = chui mui, - = ngoc mui
def rotp(x, y, a):
    a = math.radians(a); dx, dy = x-PIV[0], y-PIV[1]
    return (PIV[0]+dx*math.cos(a)-dy*math.sin(a), PIV[1]+dx*math.sin(a)+dy*math.cos(a))
def pitch_z(x, z, a):       # diem (x,z) sau khi nghieng a (quy uoc rot(0,a,0): goc phi -> phi - a)
    r = math.radians(-a); dx, dz = x-PX, z-PZ
    return (PX + dx*math.cos(r) - dz*math.sin(r), PZ + dx*math.sin(r) + dz*math.cos(r))
TR_LOW = f"| move({-PX}, 0, {-PZ}) | rot(0, {LOW}, 0) | move({PX}, 0, {PZ})"
# con truot ke duoi mang: dinh = mat duoi mang tai x -44 khi chui mui
_, ZK = pitch_z(-44.0, FZ, LOW)
ZK = round(ZK - 0.6, 2)

notch = ""
for a in (-AIM, 0, AIM):
    x, y = rotp(PIV[0]-RD, 0, a)
    notch += f"  | cut(sphere(1.5) | move({x:.2f}, {y:.2f}, 0.3))\n"

T = 2.4                     # day san / day de
def dove(y, g=0.0, x0=130.0):          # duoi en huong +x tai mep x0
    return [(x0-1, y-4-g), (x0+8+g, y-6-g), (x0+8+g, y+6+g), (x0-1, y+4+g)]
def doveY(x, g=0.0, y0=YS):            # duoi en huong +y tai mep y0
    return [(x-4-g, y0-1), (x-6-g, y0+8+g), (x+6+g, y0+8+g), (x+4+g, y0-1)]
def tongue(pts): return f"  | add(extrude2d({P(pts)}, -{T}, 0))\n"
def pocket(pts): return f"  | cut(extrude2d({P(pts)}, -5, 1))\n"

def tile(name, x0, x1, y0, y1, extra):
    L, W = x1-x0, y1-y0
    t = f"{name} = box({L}, {W}, {T}) | move({(x0+x1)/2}, {(y0+y1)/2}, -{T/2}) | bevel(vertical, 2)\n"
    if y1 >= 100: t += f"  | add(box({L}, 1.6, 10) | move({(x0+x1)/2}, 99.2, 5) | bevel(top_rim, 0.6))\n"
    if y0 <= -100: t += f"  | add(box({L}, 1.6, 10) | move({(x0+x1)/2}, -99.2, 5) | bevel(top_rim, 0.6))\n"
    return t + extra + '  | mat("pla", color=(0.78, 0.79, 0.81), roughness=0.5)\n'

hood_holes = "".join(f"  | cut(cyl(1.35, 10, segs=24) | move({x}, {y}, 0))\n" for x in (-38, 6) for y in (31, -31))
t1 = tile("san_1", -55, XS, -100, YS,
    tongue(dove(-60, 0, XS)) + tongue(dove(0, 0, XS)) + tongue(doveY(0)) +
    f"  | cut(cyl(1.35, 10, segs=24) | move({PX}, 12, 0)) | cut(cyl(1.35, 10, segs=24) | move({PX}, -12, 0))\n" + hood_holes)
t2 = tile("san_2", -55, XS, YS, 100, tongue(dove(70, 0, XS)) + pocket(doveY(0, 0.15)))
t3 = tile("san_3", XS, G, -100, YS,
    pocket(dove(-60, 0.15, XS)) + pocket(dove(0, 0.15, XS)) + tongue(dove(-60, 0, G)) + tongue(dove(20, 0, G)) + tongue(doveY(100)))
t4 = tile("san_4", XS, G, YS, 100, pocket(dove(70, 0.15, XS)) + pocket(doveY(100, 0.15)) + tongue(dove(70, 0, G)))

# thu mon: truc o CHAN (y 0, z ZP), nghieng +-70. Mep duoi cach san >= 0.5: h <= (ZP - 0.5 + 0.34 d)/0.94
ZP = 3.7
def kprof():
    L = []
    for d, h in [(0, 4.0), (8, 4.5), (16, 9.0), (24, 12.0), (32, 15.0), (50, 15.0), (55, 11.0)]:
        L.append((h, ZP + d)); L.insert(0, (-h, ZP + d))
    return L
km = circ(0, ZP, 5.5, 40)
kb = rrect(-9, ZP + 30, 9, ZP + 53, 3)
kl = kprof()
# luoi khung thanh: o 5 x 5, nan 1.5 (buoc 6.5), z 2..62
HG = 72.0                    # cao mieng thanh
ZL = [2 + 6.5*k for k in range(12) if 2 + 6.5*k + 5 <= HG - 1.5]
net = ""
for z in ZL:
    for k in range(24):
        y = -74.75 + 6.5*k
        if abs(y) < 9 and z < 9: continue
        net += f"  | cut(box(4, 5, 5) | move({154.6+DX}, {y:.2f}, {z+2.5:.2f}))\n"
    for sy in (1, -1):
        for k in range(3):
            x = 139 + DX + 6*k
            net += f"  | cut(box(4.5, 4, 5) | move({x:.2f}, {sy*82}, {z+2.5:.2f}))\n"
src = f'''# DA PENALTY — tro choi da phat de ban (nhap dau, nhanh da-penalty/thiet-ke)
# Don vi mm. San rong 200 (y +-100), dai 205. Truc: x tu cho nguoi da (x<0) toi khung thanh (x 150), y ngang, z len. Mat san z 0.
#
# LINH KIEN MUA (GIA DINH theo so lieu pho bien — chua do that, can nguoi dung xac nhan):
#   - Bong: IN 2 nua (bong_a, bong_b) dan lai, O16, nhe ~1.3 g (nguoi dung: bi sat/ve qua nang va manh).
#   BAN CO: khong servo / joystick / Nano. Thu mon dieu khien bang can gat phia sau khung thanh.
#   - Lo xo nen can sut: trong >= 5.4, ngoai <= 9, dai tu do ~25, day 0.6.
#   - Vit: M3 x 8 (xoay mam, nap che, mai), M3 x 10 + long den (can gat).
#
# CHI TIEU NGHIEM THU:
#   C1 Bong lot giua cac thanh mang sut (khe 1/phia), can sut cham sau bong luc nghi.
#   C2 Mam xoay tu do (toi ~+-{AIM:.0f} do, bong toi y +-50 = sat cot, mieng 150) x 2 do cao (chui {LOW} / ngoc {-HIGH} do) = 6 goc.
#   C3 Nap che: tu phia khung thanh khong thay mang (chi thay khe mieng truoc); mam xoay het nac khong cham nap.
#   C4 Thu mon xoay quanh truc o CHAN (truc D + can gat phia sau, CO hoan toan) +-70 do: khong cham cot, thanh ben, mai, san; nghieng 70 chan bong goc duoi (y 50), ~45 do chan goc tren.
#   C5 Moi cap chi tiet giao = 0 (tru vit vao lo ren).
#   C7 Bong in: 2 nua khop go dinh vi, khong giao nhau; tong O16.
#   C6 In duoc: kin 1 khoi; thanh >= 1.2 cho cho chiu luc; khong overhang > 45 theo huong in ghi duoi.
#
# HUONG IN: san_1..4, de_thanh, mai_thanh, de_khop, mang_sut (nam ngang), chot_cau (mat cat day bi xuong): mat day xuong. nap_che: dung (noc bac cau 44).
#   thu_mon: nam, mat truoc xuong. mai_thanh: phang. can_sut: dung, num xuong. dau_sut: mat phang xuong.

# ---------- SAN: 4 tam day {T}, ghep duoi en tha tu tren xuong. Duong ghep x {XS}, y {YS} (tranh truc xoay + nac o y 0) ----------
#   san_1 100 x 140 (cho da: truc mam, 3 nac, 4 lo vit nap che), san_2 100 x 60, san_3 105 x 140, san_4 105 x 60.
{t1}{t2}{t3}{t4}
# ---------- KHOP CAU: mang sut xoay TU DO moi huong (trai/phai + len/xuong), ma sat giu goc ----------
#   de_khop: de tron r14 (2 vit M3 x 8 xuong san_1) + coc cau ngam bi O16: long r7.9 (ep 0.1 -> ma sat giu goc),
#     mieng coc tai z {PZ}+2.5 (bom bi 18 do tren xich dao) -> mieng r7.6, 6 ranh xe -> 6 ngon dai ~10, day 1.6:
#     vao bi: ngon mo 0.4 -> eps = 1.5*1.6*0.4/10^2 = 1.0% (PLA <= 2%).
#   chot_cau: bi O16 + co O6 len toi day mang (z {FZ}), lo O2.7 sau 8: vit M3 x 10 tu trong mang xuong (lo O3.4 tren day mang).
#     In: mat phang day bi (cat 1.5) xuong ban, can support nho.
#   Tam khop ({PX}, 0, {PZ}). Gioi han: co O6 cham mieng coc o ~+-30 do; nap che chan trai/phai ~+-25 do.
de_khop = cyl(14, 3, segs=64) | align_z0(0) | move({PX}, 0, 0) | bevel(top_rim, 0.8)
  | add(cyl(9.5, {PZ + 2.5 - 3}, segs=64) | align_z0(3) | move({PX}, 0, 0))
  | cut(sphere(7.9, segs=64) | move({PX}, 0, {PZ}))
  | cut(cyl(7.6, 10, segs=48) | align_z0({PZ}) | move({PX}, 0, 0))
  | cut(box(1.2, 30, 10) | move({PX}, 0, {PZ + 2.5})) | cut(box(1.2, 30, 10) | rot(0, 0, 60) | move({PX}, 0, {PZ + 2.5}))
  | cut(box(1.2, 30, 10) | rot(0, 0, -60) | move({PX}, 0, {PZ + 2.5}))
  | cut(cyl(1.7, 10, segs=24) | move({PX}, 12, 0)) | cut(cyl(1.7, 10, segs=24) | move({PX}, -12, 0))
  | mat("pla2", color=(0.55, 0.57, 0.6), roughness=0.5)
chot_cau = sphere(8, segs=64) | move({PX}, 0, {PZ}) | cut(box(20, 20, 3) | move({PX}, 0, {PZ - 8}))
  | add(cyl(3, {FZ - PZ}, segs=40) | align_z0({PZ}) | move({PX}, 0, 0))
  | cut(cyl(1.35, 8, segs=24) | align_z0({FZ - 8}) | move({PX}, 0, 0))
  {TR_LOW}
  | mat("tm", color=(0.95, 0.55, 0.15), roughness=0.5)
# MANG SUT: + 2 NGON KEP bong o mui (dam cong-xon x -6..4, day 0.6, vau trong x 0.5..2.5 toi y +-7.7 ngang xich dao bong):
#   bong r8 -> ep 0.3 moi ben, doi xung -> giu bong khi chui mui, khong lech huong. Sut: ngon mo 0.3 -> eps = 1.5*0.6*0.3/10^2 = 0.3%.
mang_sut = box(56, 22, 2) | move(-22, 0, {FZ + 1})
  | add(box(42, 2, 8) | move(-29, 10, {FZ + 6})) | add(box(42, 2, 8) | move(-29, -10, {FZ + 6}))
  | add(box(2, 2, 12) | move(-7, 10, {FZ + 8})) | add(box(2, 2, 12) | move(-7, -10, {FZ + 8}))
  | add(box(10, 0.6, 8) | move(-1, 9.7, {FZ + 10})) | add(box(10, 0.6, 8) | move(-1, -9.7, {FZ + 10}))
  | add(box(2, 1.7, 4) | move(1.5, 8.55, {FZ + 10}) | bevel(vertical, 0.6)) | add(box(2, 1.7, 4) | move(1.5, -8.55, {FZ + 10}) | bevel(vertical, 0.6))
  | add(box(3, 22, 16) | move(-48.5, 0, {FZ + 8})) | add(box(2, 22, 14) | move(-33, 0, {FZ + 9}))
  | bevel(top_rim, 0.5)
  | cut(cyl(2.9, 30, segs=32) | rot(0, 90, 0) | move(-40, 0, {ZB}))
  | cut(cyl(1.7, 6, segs=24) | move({PX}, 0, {FZ + 1}))
  {TR_LOW}
  | mat("pla", color=(0.78, 0.79, 0.81), roughness=0.5)

# ---------- CAN SUT (can_sut) + DAU SUT (dau_sut) + lo xo, theo mang ----------
can_sut = cyl(2.5, 42, segs=32) | align_z0(0) | rot(0, 90, 0) | move(-54, 0, {ZB})
  | add(cyl(6, 8, segs=48) | align_z0(0) | rot(0, 90, 0) | move(-58, 0, {ZB}) | bevel(top_rim, 1) | bevel(bottom_rim, 1))
  {TR_LOW}
  | mat("pla", color=(0.78, 0.79, 0.81), roughness=0.5)
dau_sut = cyl(5, 4, segs=48) | align_z0(0) | rot(0, 90, 0) | move(-12, 0, {ZB}) | bevel(top_rim, 0.6)
  | cut(cyl(2.6, 3.2, segs=32) | align_z0(0) | rot(0, 90, 0) | move(-12.01, 0, {ZB}))
  {TR_LOW}
  | mat("pla2", color=(0.55, 0.57, 0.6), roughness=0.5)
lo_xo = tube([{",".join("(%.2f,%.2f,%.2f)" % (-32+20*i/96, 3.6*math.cos(2*math.pi*i/12), ZB+3.6*math.sin(2*math.pi*i/12)) for i in range(97))}], 0.3)
  {TR_LOW}
  | mat("thep", color=(0.6, 0.6, 0.65))
# BONG IN: 2 nua cau O16 rong, dan lai. Nua A (long r5.8) co go dinh vi cao 1 (r 5.8..6.45) lot vao long nua B (r 6.6, khe 0.15). ~1.4 g.
bong_a = sphere(8, segs=64) | cut(box(20, 20, 10) | move(0, 0, -5)) | cut(sphere(5.8, segs=48))
  | add(pipe(6.45, 5.8, 1) | align_z0(-1))
  | rot(180, 0, 0) | move(0, 0, {ZB}) {TR_LOW} | mat("bong", color=(0.95, 0.95, 0.95), roughness=0.4)
bong_b = sphere(8, segs=64) | cut(box(20, 20, 10) | move(0, 0, -5)) | cut(sphere(6.6, segs=48))
  | move(0, 0, {ZB}) {TR_LOW} | mat("bong2", color=(0.15, 0.15, 0.18), roughness=0.4)

# ---------- NAP CHE (nap_che): x -48..16, y +-28, cao 48; ho phia sau (nguoi da). Khe truoc y +-21, z 18..46 vua 6 duong bong. Lo nap bong O18. ----------
nap_che = box(64, 56, 48) | move(-16, 0, 24) | bevel(vertical, 3)
  | cut(box(62, 52, 46) | move(-17, 0, 23))
  | cut(box(10, 42, 28) | move(15, 0, 32))
  | cut(cyl(9.5, 10, segs=48) | move(0, 0, 46))
  | add(box(10, 8, 2.5) | move(-38, 31, 1.25) | bevel(vertical, 1)) | add(box(10, 8, 2.5) | move(-38, -31, 1.25) | bevel(vertical, 1))
  | add(box(10, 8, 2.5) | move(6, 31, 1.25) | bevel(vertical, 1)) | add(box(10, 8, 2.5) | move(6, -31, 1.25) | bevel(vertical, 1))
  | cut(cyl(1.7, 10, segs=24) | move(-38, 31, 0)) | cut(cyl(1.7, 10, segs=24) | move(-38, -31, 0))
  | cut(cyl(1.7, 10, segs=24) | move(6, 31, 0)) | cut(cyl(1.7, 10, segs=24) | move(6, -31, 0))
  | mat("pla", color=(0.78, 0.79, 0.81), roughness=0.5)

# ---------- DE KHUNG THANH (de_thanh): x {G}..{G+38.5}; mieng thanh 150 x {HG:.0f}; luoi sau + 2 luoi ben; 2 goi truc thu mon ----------
de_thanh = box(38.5, 170, 2.4) | move({149.25+DX}, 0, -1.2) | bevel(vertical, 4)
{pocket(dove(-60, 0.15, G))}{pocket(dove(20, 0.15, G))}{pocket(dove(70, 0.15, G))}  | add(box(6, 6, {HG}) | move({133+DX}, 78, {HG/2})) | add(box(6, 6, {HG}) | move({133+DX}, -78, {HG/2}))
  | add(box(18.6, 2, {HG}) | move({145.3+DX}, 82, {HG/2})) | add(box(18.6, 2, {HG}) | move({145.3+DX}, -82, {HG/2}))
  | add(box(1.2, 166, {HG}) | move({154.6+DX}, 0, {HG/2}))
  | add(box(4, 4, {HG}) | move({152+DX}, 81, {HG/2})) | add(box(4, 4, {HG}) | move({152+DX}, -81, {HG/2}))
  | cut(cyl(1.35, 12, segs=24) | move({133+DX}, 78, {HG-4})) | cut(cyl(1.35, 12, segs=24) | move({133+DX}, -78, {HG-4}))
  | cut(cyl(1.35, 12, segs=24) | move({152+DX}, 81, {HG-4})) | cut(cyl(1.35, 12, segs=24) | move({152+DX}, -81, {HG-4}))
  | cut(box(5, 14, 20) | move({138.25+DX}, 0, 0))
  | add(box(4, 16, 9.5) | move({142.5+DX}, 0, 4.75) | bevel(top_rim, 1.5)) | add(box(4, 16, 9.5) | move({166.5+DX}, 0, 4.75) | bevel(top_rim, 1.5))
  | cut(cyl(3.2, 40, segs=40) | rot(0, 90, 0) | move({155+DX}, 0, {ZP}))
{net}  | cut(box(4, 12, 9) | move({154.6+DX}, 0, 4.5))
  | mat("pla", color=(0.78, 0.79, 0.81), roughness=0.5)

# ---------- MAI THANH (mai_thanh): xa ngang + 2 thanh ben, ho giua; z {HG}..{HG+2} ----------
mai_thanh = extrude2d([({130+DX},-83),({156+DX},-83),({156+DX},83),({130+DX},83)], {HG}, {HG+2}, holes=[[({136+DX},-75),({153.5+DX},-75),({153.5+DX},75),({136+DX},75)]]) | bevel(top_rim, 0.6)
  | cut(cyl(1.7, 6, segs=24) | move({133+DX}, 78, {HG+1})) | cut(cyl(1.7, 6, segs=24) | move({133+DX}, -78, {HG+1}))
  | cut(cyl(1.7, 6, segs=24) | move({152+DX}, 81, {HG+1})) | cut(cyl(1.7, 6, segs=24) | move({152+DX}, -81, {HG+1}))
  | mat("pla2", color=(0.55, 0.57, 0.6), roughness=0.5)

# ---------- THU MON (thu_mon): tam day 3 (x 137..140), truc o chan (y 0, z {ZP}); lo D (O6.3, mat phang z +2.2) lap truc, dan keo ----------
thu_mon = extrude2d({P(km)}, 0, 3) | add(extrude2d({P(kl)}, 0, 3)) | add(extrude2d({P(kb)}, 0, 3))
  | add(extrude2d({P(circ(0, ZP + 58, 8))}, 0, 3))
  | bevel(top_rim, 0.6)
  | rot(90, 0, 0) | rot(0, 0, 90) | move({137+DX}, 0, 0)
  | cut(cyl(3.15, 10, segs=40) | rot(0, 90, 0) | move({138+DX}, 0, {ZP}) | cut(box(12, 10, 4) | move(138, 0, {ZP} + 2.2 + 2)))
  | mat("tm", color=(0.95, 0.55, 0.15), roughness=0.5)

# ---------- TRUC THU MON (truc_tm): truc D O6 (mat phang tren, cach tam 2.2) x 137..174.5, qua 2 goi O6.4 (x 140.5..144.5, 164.5..168.5)
#   In NAM tren mat phang D. Dau sau lo O2.5 sau 8 cho vit M3 x 10 giu can gat.
truc_tm = cyl(3, 37.5, segs=40) | align_z0(0) | rot(0, 90, 0) | move({137+DX}, 0, {ZP}) | cut(box(50, 10, 4) | move({156+DX}, 0, {ZP} + 2.2 + 2))
  | cut(cyl(1.25, 8, segs=20) | align_z0(0) | rot(0, -90, 0) | move({174.5+DX}, 0, {ZP}))
  | mat("pla2", color=(0.55, 0.57, 0.6), roughness=0.5)
# ---------- CAN GAT (can_gat): moay O11 x 169..175.5 (day moay z -1.8, cao hon mat ban 0.6) lo D, tay dung 6 x 6, num cau O14 tam z 26 (thap hon thu mon 39). Nghieng can trai/phai = thu mon do trai/phai.
#   Day sau 1 (x 174.5..175.5) lo O3.4: vit M3 x 10 + long den ep can vao dau truc. In: nam, mat x 175.5 xuong.
can_gat = cyl(5.5, 6.5, segs=48) | align_z0(0) | rot(0, 90, 0) | move({169+DX}, 0, {ZP})
  | add(box(6, 6, 18) | move({172.25+DX}, 0, {ZP} + 9))
  | add(sphere(7) | move({172.25+DX}, 0, 26))
  | cut(cyl(3.15, 5.6, segs=40) | rot(0, 90, 0) | move({171.7+DX}, 0, {ZP}) | cut(box(12, 10, 4) | move({171.7+DX}, 0, {ZP} + 2.2 + 2)))
  | cut(cyl(1.7, 4, segs=24) | rot(0, 90, 0) | move({175+DX}, 0, {ZP}))
  | mat("tm", color=(0.95, 0.55, 0.15), roughness=0.5)
'''
open(os.path.join(H, "da_penalty.forma"), "w").write(src)
print("ok")
