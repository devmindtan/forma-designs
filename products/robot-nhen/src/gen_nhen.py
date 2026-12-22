# Sinh robot_nhen.forma — robot NHEN 4 chan, 12 servo SG90 (nguoi dung 2026-12-22: dang nhen, dep, khac mau).
# TRUC: z len. Chan dat theo goc PHI = 45/135/225/315; moi chan dung trong khung cuc bo (x = huong ra ngoai, y = tiep tuyen).
# 4 CHAN GIONG HET NHAU (chi quay quanh z) -> in 1 bo x 4.
# SERVO SG90 (GIA DINH - chua do): than 22.8 x 12.2 x 22.7; truc cach dau 5.9; tai 32.2 x 2.5 o 4.3..6.8 duoi mat tren; lo tai cach 27.6;
#   coi 1 tay: mat tren coi cao 8 so voi mat servo.
import sys, math
SL, SW, SH, SO = 22.8, 12.2, 22.7, 5.9
HORN, C = 8.0, 0.3
def f(v): return f"{v:.3f}"
def mv(p): return f"move({f(p[0])}, {f(p[1])}, {f(p[2])})"
def servo_local():
    cx = SL/2 - SO
    return (f"box({SL}, {SW}, {SH}) | move({f(cx)}, 0, {-SH/2}) | add(box(32.2, {SW}, 2.5) | move({f(cx)}, 0, -5.55))"
            f" | add(cyl(5.9, 4, segs=40) | align_z0(-0.01)) | add(cyl(2.4, 4, segs=24) | align_z0(3.99))")
def coi_local():
    return "cyl(3.6, 4, segs=32) | align_z0(4) | add(box(16, 5.5, 1.5) | move(6, 0, 7.25) | bevel(vertical, 2))"
def hoc_local(extra=6):
    cx = SL/2 - SO
    return (f"box({SL+2*C}, {SW+2*C}, {SH+2*C+extra}) | move({f(cx)}, 0, {f(-(SH+extra)/2)}) | add(cyl(6.4, 12, segs=40) | align_z0(-0.5))"
            f" | add(box({32.2+2*C}, {SW+2*C}, 3.1) | move({f(cx)}, 0, -5.55)) | add(box({32.2+2*C}, {SW+2*C}, 3.1) | move({f(cx)}, 0, -2.55))")
def vit_tai_local(L=8):
    cx = SL/2 - SO
    return f"cyl(0.8, {L}, segs=16) | align_z0({-6.8-L+0.01}) | move({f(cx+13.8)}, 0, 0) | add(cyl(0.8, {L}, segs=16) | align_z0({-6.8-L+0.01}) | move({f(cx-13.8)}, 0, 0))"
def lo_coi_local():
    return (f"cyl(0.8, 10, segs=16) | align_z0({HORN-1}) | move(7, 0, 0) | add(cyl(0.8, 10, segs=16) | align_z0({HORN-1}) | move(11, 0, 0))"
            f" | add(cyl(2.6, 30, segs=24) | align_z0({HORN-1}))")
R = {'+x': 'rot(0, 90, 0)', '-x': 'rot(0, -90, 0)', '+y': 'rot(-90, 0, 0)', '-y': 'rot(90, 0, 0)', '+z': 'rot(0, 0, 0)', '-z': 'rot(180, 0, 0)'}
def place(expr, d, p, spin=0): return f"({expr}) | rot(0, 0, {spin}) | {R[d]} | {mv(p)}"
def box2(lo, hi):
    c = [(a+b)/2 for a, b in zip(lo, hi)]; s = [b-a for a, b in zip(lo, hi)]
    return f"box({f(s[0])}, {f(s[1])}, {f(s[2])}) | {mv(c)}"
def quay_y(e, c, a): return f"({e}) | move({f(-c[0])}, {f(-c[1])}, {f(-c[2])}) | rot(0, {a}, 0) | {mv(c)}"
def plate_xz(pts, y0, y1):   # ban mong trong mat (x,z), day theo y tu y0..y1
    return f"extrude2d([{', '.join(f'({f(x)},{f(z)})' for x, z in pts)}], {f(-y1)}, {f(-y0)}) | rot(90, 0, 0)"
def cong(cl, w):
    """cl: list (x,z) duong tam, w: list be rong -> polygon kin (x,z)."""
    L_, R_ = [], []
    for i, (x, z) in enumerate(cl):
        a = cl[max(i-1, 0)]; b = cl[min(i+1, len(cl)-1)]
        dx, dz = b[0]-a[0], b[1]-a[1]; n = math.hypot(dx, dz); nx, nz = -dz/n, dx/n
        L_.append((x+nx*w[i]/2, z+nz*w[i]/2)); R_.append((x-nx*w[i]/2, z-nz*w[i]/2))
    return L_ + R_[::-1]
# ---------------- kich thuoc ----------------
RB, T = 55.0, 2.5            # than tron R55, thanh 2.5
RC = 40.0                    # truc servo xoay hong (coxa, truc z) cach tam 40
ZB = -HORN - 0.2             # mat tren ga hong (duoi day than)
XF, ZF = RC + 10.0, ZB - 8.4 # truc servo dui (truc +y)
YF = 11.35                   # mat servo dui (than servo y = YF-22.7..YF, giua ~0)
LF, LT = 60.0, 80.0          # dui (truc-truc), cang chan (truc goi -> dau ban chan)
YP = YF + HORN               # mat trong ban dui
YT = YP - 23.2               # mat servo goi (truc huong -y, than y YT..YT+22.7)
YC = YT - HORN               # mat ngoai ban cang chan (phia trong)
A_F, A_T = [float(a.split('=')[1]) for a in sys.argv if a.startswith('af=')] or [-50.0], [float(a.split('=')[1]) for a in sys.argv if a.startswith('at=')] or [50.0]
A_F, A_T = A_F[0], A_T[0]   # tu the dung: dui nang 50 do, cang 50 (gap them de NGHI), cang chan thang dung
CP = '| mat("pla", color=(0.78, 0.79, 0.81), roughness=0.5)'
CP2 = '| mat("pla2", color=(0.55, 0.57, 0.6), roughness=0.5)'
CS = '| mat("servo", color=(0.2, 0.35, 0.75), roughness=0.6)'
CH = '| mat("coi", color=(0.95, 0.95, 0.95), roughness=0.6)'
CF = '| mat("cao_su", color=(0.15, 0.15, 0.17), roughness=0.9)'
def leg_parts():
    """Tra ve dict ten -> bieu thuc (khung chan cuc bo, tu the dung)."""
    P = {}
    pc = (RC, 0, 0)
    P['servo_xoay'] = (place(servo_local(), '-z', pc, 180), CS)
    P['coi_xoay'] = (place(coi_local(), '-z', pc, 180), CH)
    # GA HONG: tam ngang bat coi xoay (z ZB-3..ZB) + noi om servo dui (truc +y) treo duoi
    F = (XF, YF, ZF)
    cx0, cx1 = XF - SO - C - 2.2, XF + SL - SO + C + 2.2
    cy0 = YF - SH - C - 2.2
    vanh = (f"cyl(17.5, 3, segs=72) | align_z0({f(ZB-3)}) | move({RC}, 0, 0)"
            f" | add(cyl(17.5, {f(-2.8-ZB)}, segs=72) | align_z0({f(ZB-0.01)}) | move({RC}, 0, 0) | cut(cyl(14.8, 20, segs=72) | align_z0({f(ZB-1)}) | move({RC}, 0, 0)))"
            f" | bevel(top_rim, 0.6)")
    ga = (f"extrude2d([({f(RC-9)},-9),({f(cx1)},-9),({f(cx1)},9),({f(RC-9)},9)], {f(ZB-3)}, {f(ZB)}) | bevel(vertical, 4)"
          f" | add({box2((cx0, cy0, ZF-6.1-C-2.2), (cx1, YF-6.8, ZB-0.01))} | bevel(all, 4.0))"
          f" | add(cyl(8.2, {f(YF-6.8-cy0)}, segs=64) | rot(90, 0, 0) | {mv((XF, (YF-6.8+cy0)/2, ZF))} | bevel(all, 1.5))")
    ga = f"({ga}) | add({vanh})"
    ga = f"({ga}) | cut({place(hoc_local(), '+y', F, 0)}) | cut({place(vit_tai_local(), '+y', F, 0)}) | cut({place(lo_coi_local(), '-z', pc, 180)})"
    P['ga_hong'] = (ga, CP2)
    # NAP KHOP HONG: kep tai servo dui, bo kin phan than servo tren tai, chi chua boss truc (lo O13)
    nh = (f"{box2((cx0, YF-4.3, ZF-6.1-C-2.2), (cx1, YF-0.2, ZB-3.2))} | bevel(all, 1.5)"
          f" | add(cyl(8.2, 4.1, segs=64) | rot(90, 0, 0) | {mv((XF, YF-2.25, ZF))} | bevel(all, 1.0))"
          f" | cut(cyl(6.5, 10, segs=48) | rot(90, 0, 0) | {mv((XF, YF, ZF))}) | cut({place(vit_tai_local(30), '+y', (XF, YF+20, ZF), 0)}) | cut({place(hoc_local(0), '+y', F, 0)}) | cut({box2((RC-9.5, -9.5, ZB-3.4), (cx1+1, YF+1, ZB+1))})")
    P['nap_khop_hong'] = (nh, CP)
    P['servo_dui'] = (place(servo_local(), '+y', F, 0), CS)
    P['coi_dui'] = (place(coi_local(), '+y', F, 0), CH)
    # DUI (tu the thang: nam ngang theo +x): ban cong vut len, bat coi dui o goc, om servo goi o dau
    K = (XF + LF, YT, ZF)
    N_ = 24
    cl = [(XF - 9 + (LF+12)*i/N_, ZF - 7*math.sin(math.pi*min(max((i/N_*(LF+12)-9)/LF, 0), 1))) for i in range(N_+1)]
    wd = [17 - 4*math.sin(math.pi*i/N_) for i in range(N_+1)]
    du = plate_xz(cong(cl, wd), YP, YP+4)
    du += f" | add({box2((XF+LF-16.9-C-2.2, YT+6.8, ZF-6.1-C-2.2), (XF+LF+SO+C+2.2, YP+3.5, ZF+6.1+C+2.2))} | bevel(all, 5.5))"
    du += f" | add(cyl(11, {f(YP+3.5-(YT+6.8))}, segs=64) | rot(90, 0, 0) | {mv((XF+LF, (YP+3.5+YT+6.8)/2, ZF))} | bevel(all, 1.5))"
    du = f"({du}) | cut({place(hoc_local(), '-y', K, 180)}) | cut({place(vit_tai_local(), '-y', K, 180)}) | cut({place(lo_coi_local(), '+y', F, 0)})"
    P['dui'] = (quay_y(du, F, A_F), CP)
    # NAP KHOP GOI: kep tai servo goi, bo kin than servo, lo boss O13
    ng = (f"{box2((XF+LF-16.9-C-2.2, YT+0.2, ZF-6.1-C-2.2), (XF+LF+SO+C+2.2, YT+4.3, ZF+6.1+C+2.2))} | bevel(all, 1.5)"
          f" | add(cyl(11, 4.1, segs=64) | rot(90, 0, 0) | {mv((XF+LF, YT+2.25, ZF))} | bevel(all, 1.0))"
          f" | cut(cyl(6.5, 10, segs=48) | rot(90, 0, 0) | {mv((XF+LF, YT, ZF))}) | cut({place(vit_tai_local(30), '-y', (XF+LF, YT-20, ZF), 180)}) | cut({place(hoc_local(0), '-y', K, 180)})")
    P['nap_khop_goi'] = (quay_y(ng, F, A_F), CP)
    ng = f"{box2((XF+LF-16.9-C-2.2, YP+4, ZF-6.1-C-2.2), (XF+LF+SO+C+2.2, YP+6, ZF+6.1+C+2.2))} | bevel(all, 0.8) | cut({place(vit_tai_local(30), '-y', K, 180)})"
    P['servo_goi'] = (quay_y(place(servo_local(), '-y', K, 180), F, A_F), CS)
    # CANG CHAN (tu the thang: thang xuong tu goi): thon dan, dau cong ra ngoai nhu chan nhen, bi cao su o dau
    N_ = 30
    cl = [(XF+LF + 14*math.sin(math.pi*0.9*i/N_) - 4*i/N_, ZF + 2 - (LT+2)*i/N_) for i in range(N_+1)]
    wd = [18 - 12*(i/N_)**0.8 for i in range(N_+1)]
    cg = plate_xz(cong(cl, wd), YC-6, YC)
    _cg0 = cg
    cg += f" | add(cyl(9.5, 6, segs=48) | rot(90,0,0) | {mv((XF+LF, YC-3, ZF))})"
    cg = f"({cg}) | cut({place(lo_coi_local(), '-y', K, 180)})"
    P['cang_chan'] = (quay_y(quay_y(cg, K, A_T), F, A_F), CP)
    P['coi_goi'] = (quay_y(quay_y(place(coi_local(), '-y', K, 180), K, A_T), F, A_F), CH)
    foot = f"sphere(5.5, segs=32) | {mv((XF+LF+0.3, YC-3, ZF-LT-2.5))} | cut(box(14, 14, 6) | {mv((XF+LF+0.3, YC-3, ZF-LT+3))}) | cut({_cg0})"
    P['dem_chan'] = (quay_y(quay_y(foot, K, A_T), F, A_F), CF)
    return P
L = []
for i, phi in enumerate((45, 135, 225, 315)):
    for k, (e, col) in leg_parts().items():
        L.append(f"{k}_{i+1} = ({e}) | rot(0, 0, {phi}) {col}")
# THAN: tru tron R55 (day + thanh, cao 26), 4 hoc servo xoay + gia do tai; SAN PIN (z 26); NAP VOM
th = f"cyl({RB}, 26, segs=96) | align_z0({-T}) | cut(cyl({RB-T}, 30, segs=96) | align_z0(0))"
for phi in (45, 135, 225, 315):
    th += f"\n  | add(({box2((RC-16.9-C-2, -9, -0.1), (RC+SO+C+2, 9, 4.3-C))}) | cut({place(hoc_local(), '-z', (RC, 0, 0), 180)}) | cut({place(vit_tai_local(10), '-z', (RC,0,0), 180)}) | rot(0, 0, {phi}))"
    th += f"\n  | add(cyl(14.4, 3.7, segs=72) | align_z0(-6.1) | move({RC}, 0, 0) | cut(cyl(9.5, 10, segs=48) | align_z0(-7) | move({RC}, 0, 0)) | bevel(bottom_rim, 0.5) | rot(0, 0, {phi}))"
    th += f"\n  | cut({place(hoc_local(), '-z', (RC, 0, 0), 180)} | rot(0, 0, {phi}))"
th += "\n  | cut(box(30, 10, 6) | move(0, 0, 0) | bevel(vertical, 3))"
th += f"\n  | cut(cyl({RB+1}, 1.2, segs=96) | align_z0(8) | cut(cyl({RB-1}, 2, segs=96) | align_z0(7.8)))"     # lo luon day
L.append(f"than = {th} {CP2}")
for k_, (yy, zz, rr) in enumerate(((9, 33, 4.5), (-9, 33, 4.5), (19, 31, 2.8), (-19, 31, 2.8))):
    xx = math.sqrt(max(RB**2 - yy**2 - ((zz-36)/0.42)**2, 0)) if zz > 36 else math.sqrt(RB**2 - yy**2)
    L.append(f"mat_{k_+1} = sphere({rr}, segs=32) | move({f(xx-rr*0.4)}, {yy}, {zz}) | mat(\"mat\", color=(0.75, 0.1, 0.1), roughness=0.2)")
L.append(f"san_pin = cyl({RB-T-0.4}, 2.4, segs=96) | align_z0(23.5) | cut(box(16, 30, 10) | move(-30, 0, 24) | bevel(vertical, 3)) {CP}")
L.append(f"pin_18650 = {box2((-38.5,-20.5,26),(38.5,20.5,46))} | mat(\"pin\", color=(0.2,0.6,0.3), roughness=0.6)")
_mat = " | ".join(f"cut(sphere({rr+0.15}, segs=32) | move({f(math.sqrt(RB**2-yy**2)-rr*0.4)}, {yy}, {zz}))" for yy, zz, rr in ((9, 33, 4.5), (-9, 33, 4.5), (19, 31, 2.8), (-19, 31, 2.8)))
_NO = f"cyl({RB}, 12.8, segs=96) | align_z0(23.2) | add(sphere({RB}, segs=96) | scale(1, 1, 0.42) | move(0, 0, 36))"
_NI = f"cyl({RB-T}, 13.7, segs=96) | align_z0(22.6) | add(sphere({RB-T}, segs=88) | rot(0,0,5.3) | scale(1, 1, {(0.42*RB-T)/(RB-T):.4f}) | move(0, 0, 36))"
L.append(f"nap_vom = {_NO} | intersect(box(300, 300, 100) | move(0, 0, 73.5)) | cut({_NI}) | {_mat} {CP}")
head = """# ROBOT NHEN 4 CHAN — SINH TU gen_nhen.py (nhap 1, 2026-12-22). 12 servo SG90 (GIA DINH), ESP32-S3 + PCA9685 + MPU6050, 2 x 18650.
# Moi chan: servo XOAY (truc z, trong than) -> ga hong -> servo DUI (truc tiep tuyen) -> dui nang 45 do -> servo GOI -> cang chan thang xuong.
"""
open(([a for a in sys.argv[1:] if "=" not in a] or ["robot_nhen.forma"])[0], "w").write(head + "\n".join(L) + "\n")
