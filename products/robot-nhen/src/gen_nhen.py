# Sinh robot_nhen.forma — robot NHEN 4 chan, 12 servo SG90 (nguoi dung 2026-12-22: dang nhen, dep, khac mau).
# TRUC: z len. Chan dat theo goc PHI = 45/135/225/315; moi chan dung trong khung cuc bo (x = huong ra ngoai, y = tiep tuyen).
# 4 CHAN GIONG HET NHAU (chi quay quanh z) -> in 1 bo x 4.
# SERVO SG90 (nguoi dung 2026-12-24: 22.2 x 11.8 x 32 tong cao toi dinh truc -> than cao 32 - 7.8 = 24.2; do tren anh that 23.6..24.4; truoc 22.7 SAI, in thu servo nho ~2): than 22.8 x 12.2 x 24.2; truc cach dau 5.9; tai 32.2 x 2.5 o 4.3..6.8 duoi mat tren; lo tai cach 27.6;
#   coi 1 tay: mat tren coi cao 8 so voi mat servo.
import sys, math
SL, SW, SH, SO = 22.8, 12.2, 24.2, 5.9
DAY = 1.2   # khe duoi day servo: servo TUA BANG TAI len bac bat vit, day hoc khong duoc cham (hoc sau hon v1.4.1 dung 2.3)
VOM2, RV2 = 14.5 - SO, 3.0   # VOM NHO canh vom truc (nguoi dung do 2026-12-28: tong 2 vom dai 14.5 — ban dau noi nham 19.5; tinh tu dau than gan truc -> dau xa cach truc 8.6); R 3.0 GIA DINH
HORN, C = 8.0, 0.4   # C: khe hoc servo moi phia (0.3 -> 0.4: nguoi dung 2026-12-22, may in sai so lon)
def f(v): return f"{v:.3f}"
def mv(p): return f"move({f(p[0])}, {f(p[1])}, {f(p[2])})"
def vom_nho_local(k, z0, z1):
    """Vom nho (bau duc tu truc toi VOM2), noi deu k moi phia."""
    return ex2(hull2((0, 0), RV2+k, (VOM2-RV2, 0), RV2+k, 32), z0, z1)
def servo_local():
    cx = SL/2 - SO
    return (f"box({SL}, {SW}, {SH}) | move({f(cx)}, 0, {-SH/2}) | add(box(32.2, {SW}, 2.5) | move({f(cx)}, 0, -5.55))"
            f" | add(cyl(5.9, 4.4, segs=40) | align_z0(-0.01)) | add({vom_nho_local(0, -0.01, 4.39)}) | add(gear(teeth=21, module=0.215, h=4) | move(0, 0, 5.99))")
def vit_xoay_local(lo=True):
    """SERVO XOAY treo nguoc trong than, tai tua len DE (nguoi dung 2026-12-23: servo chua co gi co dinh — lo vit cu khoan NGUOC len khong khi).
    lo=True: lo moi O1.6 xuyen de (cuc bo z -4.4..0.3 = the gioi xuong qua de); False: 2 vit M2x6 (dau tren tai)."""
    cx = SL/2 - SO
    if lo: return " | ".join(f"cyl(0.8, 4.7, segs=16) | align_z0(-4.4) | move({f(cx+d)}, 0, 0)" for d in (13.8, -13.8)).replace(" | cyl", " | add(cyl", 1) + ")"
    return " | ".join(f"{'add(' if i else ''}cyl(1.0, 6, segs=16) | align_z0(-6.8) | move({f(cx+d)}, 0, 0) | add(cyl(1.9, 1.4, segs=20) | align_z0(-8.2) | move({f(cx+d)}, 0, 0)){')' if i else ''}" for i, d in enumerate((13.8, -13.8)))
def coi_local():
    return "cyl(3.75, 4, segs=32) | align_z0(4) | add(box(16, 5.5, 1.5) | move(6, 0, 7.25) | bevel(vertical, 2))"
def hoc_local(extra=6):
    cx = SL/2 - SO
    return (f"box({SL+2*C}, {SW+2*C}, {f(SH+DAY+C+extra)}) | move({f(cx)}, 0, {f((C-SH-DAY-extra)/2)}) | add(cyl(6.4, 12, segs=40) | align_z0(-0.5))"
            f" | add(box({32.2+2*C}, {SW+2*C}, 3.1) | move({f(cx)}, 0, -5.55)) | add(box({32.2+2*C}, {SW+2*C}, 8.1) | move({f(cx)}, 0, -3.05))")
def vit_tai_local(L=8):
    cx = SL/2 - SO
    return f"cyl(0.8, {L}, segs=16) | align_z0({-6.8-L+0.01}) | move({f(cx+13.8)}, 0, 0) | add(cyl(0.8, {L}, segs=16) | align_z0({-6.8-L+0.01}) | move({f(cx-13.8)}, 0, 0))"
def khe_day_local(sgn=1, L=22, dx=0.0):
    """KHE THOAT DAY servo (day SG90 ra o DAU GAN TRUC — nguoi dung, sat day than; day det 3 soi ~3.2 x 1.1).
    Khe 6.5 x 6.5 quanh cho day ra (>= 1.5 mm moi phia cho sai so may in), keo dai L theo y cuc bo (sgn) de xuyen ra ngoai vo."""
    x0 = -SO + dx   # day SG90 ra o DAU GAN TRUC (nguoi dung 2026-12-23; truoc dat nham dau xa truc)
    y0, y1 = (-3.25, L) if sgn > 0 else (-L, 3.25)
    return f"cyl(4.6, {f(y1-y0)}, segs=40) | rot(90, 0, 0) | move({f(x0)}, {f((y0+y1)/2)}, {f(-SH+3.6)})"   # TRON O9.2 (nguoi dung 2026-12-23: gon hon lo vuong)   # 9 x 9: dau cam 3 chan ~8 (nguoi dung 2026-12-23) lot qua
KEP = "box(6, 12.7, 7.3) | move(0, 0, 2.85) | cut(box(8, 9.5, 4.5) | move(0, 0, 2.65))"
def _dat(e, px, pz, th, yc): return f"({e}) | rot(0, {f(-th)}, 0) | move({f(px)}, {f(yc)}, {f(pz)})"
def khuyen_day(px, pz, th, yc):
    """HOC DAT KEP DAY (nguoi dung 2026-12-23: khuyen vom in lien kho in -> IN ROI roi dan): hoc 6.4 x 13.1 sau 0.8 tren mat chi tiet,
    kep day (KEP) ngoi vao hoc + nho keo. Dung voi cut()."""
    return _dat("box(6.6, 13.3, 1.6) | move(0, 0, -0.4)", px, pz, th, yc)
def kep_day(px, pz, th, yc):
    """KEP DAY in roi: de 6 x 12.7 day 1.2 (0.8 nam trong hoc), long 9.5 x 4.5 (dau cam 7.6 x 2.5 luon qua), thanh 1.6.
    In NAM NGHIENG (truc x dung): bien dang chu nhat rong in thang, khong support."""
    return _dat(KEP, px, pz, th, yc)
# CANG CO SAN SG90 (nguoi dung 2026-12-23: may in khong du net de in then hoa — truc in ra 4.9 < 5, chat): dung CANG 1 TAY
#   di kem servo, bat vit vao chi tiet. CANG (GIA DINH, chua do): so dung: xem Z_COI + coi_local (moay o z 4.4..9.5, tay z 6.3..8.2); cac so z cu o duoi la lich su. Tay dai 15.25 tu tam
#   (dau tron R2.5, goc R3.75 — DO), moay o cao 7.5 (z 4..11.5, GIA DINH day moay o tua tren vai truc z4), tay cang tu day moay o +2 (DO), day 2.0 (z 9.5..11.5, nguoi dung do 2026-12-23);
#   moay o xuyen qua lo O8.2. Ma dui/ma cang: MAT PHANG day toi z 5.4, hoc tay cang khoet thang vao mat (giong ga hong — nguoi dung 2026-12-23, truoc la de noi). Vanh day than ha 0.5 (z -5.6) de tay cang khop hong quay khong quet. Khop hong: tay cang huong RA NGOAI doc ga hong (vao trong cham vanh R14.8). Chi tiet co HOC om tay cang (+0.4/phia, sau 2.0) -> truyen momen qua hoc,
#   2 lo moi O1.5 (x 9, 13) cho vit tu ren di kem servo, lo O5.4 xuyen tam de van vit tam qua.
#   Lap: vit cang vao chi tiet (2 vit) -> an cang len truc servo -> vit tam qua lo O5.4.
Z_COI = 9.5   # dinh moay o cang so voi mat servo (truoc 11.5 SAI: nham duong kinh moay o 7.5 thanh chieu cao)
CR0, CR1, CL = 3.75, 2.5, 15.25   # nguoi dung do 2026-12-23: moay o O7.5, dau O5, dai tong 21.5   # tay cang: R goc, R dau, tam dau cach tam truc
def coi_local(a=0):
    # DO TREN ANH CANG THAT (2026-12-24, ti le theo than 22.7 / tai 32.2; khop tong cao 32 cua trang ban): moay o z 4.4..9.5 (cao ~5.1), tay z 6.3..8.2.
    return (f"(cyl(3.75, {f(Z_COI-4.45)}, segs=32) | align_z0(4.45) | add({ex2(hull2((0, 0), CR0-0.05, (CL, 0), CR1, 32), 6.3, 8.25)}))"
            f" | cut(cyl(1.0, 20, segs=12) | move(0, 0, 0)) | rot(0, 0, {a})")
def de_coi_local(a=0, z1=8.3, z0=5.4, m=2.8):
    """De om cang (them vao chi tiet): vien quanh tay cang, z 6.6..z1."""
    return f"{ex2(hull2((0, 0), CR0+m, (CL, 0), CR1+m, 40), z0, z1)} | rot(0, 0, {a})"
def lo_coi_local(a=0):
    """KHOA BANG VIT TAM (nguoi dung 2026-12-23, anh cang that: tay cang BANG mat tren moay o): hoc om ca moay o + tay cang (+0.4/phia)
    sau toi z Z_COI = dinh moay o -> chi tiet TY LEN mat cang; vit tam M2 xuyen day hoc (lo O2.6, day 2.0) vao truc servo, ep chi tiet
    xuong cang; tay cang trong hoc chong xoay. Tren day: lo O5.4 cho dau vit + tua vit. Khong con 2 lo vit nho."""
    k = 0.4
    return (f"{ex2(hull2((0, 0), CR0+k, (CL, 0), CR1+k, 40), 3.5, Z_COI)} | add(cyl(1.3, 3, segs=20) | align_z0({f(Z_COI-0.5)}))"
            f" | add(cyl(2.7, 40, segs=24) | align_z0({f(Z_COI+2.0)})) | rot(0, 0, {a})")
def lo_day_thong_local():
    """LO DAY GA HONG THONG LEN (nguoi dung 2026-12-23: duc xuyen ngay cho day ra thay vi lo tron rieng tren mat): noi dai ranh luon
    (rong 4.9 theo x, 9.5 theo y — dau cam ~8 x 2.5 lot) thang len mat tren VA xuyen ra MAT SAU ga hong (phia day servo, nguoi dung 2026-12-23), bo vat 1.5 cac canh dung."""
    x0 = -SO
    return f"{box2((x0-C-4.5, -4.75, -SH-DAY), (x0+2.0, 16, -SH+9.0))}"   # SERVO LAT (2026-12-23): day ra dau truc = dau NGOAI ga -> GIENG DUNG 4.9+ x 9.5 tu ranh luon len mat tren (dau cam lot), thanh ngoai 2.0
def ranh_lap_local(sau=4.5):
    """RANH LUON DAY KHI LAP servo vao hoc (nguoi dung 2026-12-23: day ra o day servo vuong, khong nhet servo vao duoc):
    ranh doc thanh dau GAN truc, tu khe thoat day len toi mieng hoc; 9.5 x 4.5 (nguoi dung: lot ca DAU CAM 7.6 x 2.5, du ~0.9/phia)."""
    x0 = -SO   # dau gan truc (noi day ra)
    return f"{box2((x0-C-sau, -4.75, -SH-DAY), (x0+0.5, 4.75, 1.0))}"
def mieng_tai_local():
    """MO HAN dau ngoai khe tai (nguoi dung 2026-12-24: 'cho mong dinh nay la sao'): tai servo toi 10.6, vo tron R11 -> vach con ~0; cat thong ra ngoai cho sach."""
    return box2((-16, -SW/2-C, -7.1), (-10.3, SW/2+C, 2.0))
def thanh_tai_local():
    """THANH NGANG DO TAI NGOAI (nguoi dung 2026-12-23: 'lam cai ngang qua de bat oc' — ranh luon day da an het nhua duoi tai phia truc):
    bac LIEN het be ngang hoc, ngay duoi tai servo (khe 0.3), day 6.5 cho vit M2 x 8. Khong chua ranh day (nguoi dung: da co lo lon ben duoi)."""
    return box2((-11.2, -SW/2-C-0.3, -13.6), (-SO - C + 0.02, SW/2+C+0.3, -7.1))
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
def hull2(c1, r1, c2, r2, n=48):
    """bao loi 2 hinh tron trong mat xy -> polygon."""
    pts = []
    for (cx, cy, r) in ((c1[0], c1[1], r1), (c2[0], c2[1], r2)):
        for k in range(n):
            a = 2*math.pi*k/n; pts.append((cx + r*math.cos(a), cy + r*math.sin(a)))
    # gift wrapping
    pts = sorted(set((round(x, 4), round(y, 4)) for x, y in pts))
    def cr(o, a, b): return (a[0]-o[0])*(b[1]-o[1]) - (a[1]-o[1])*(b[0]-o[0])
    lo, up = [], []
    for q in pts:
        while len(lo) >= 2 and cr(lo[-2], lo[-1], q) <= 0: lo.pop()
        lo.append(q)
    for q in reversed(pts):
        while len(up) >= 2 and cr(up[-2], up[-1], q) <= 0: up.pop()
        up.append(q)
    return lo[:-1] + up[:-1]
def ex2(pts, z0, z1): return f"extrude2d([{', '.join(f'({f(x)},{f(y)})' for x, y in pts)}], {f(z0)}, {f(z1)})"
# ---------------- kich thuoc ----------------
RB, T = 55.0, 2.5            # than tron R55, thanh 2.5
RC = 40.0                    # truc servo xoay hong (coxa, truc z) cach tam 40
ZB = -HORN - 0.2             # mat tren ga hong (duoi day than)
XF, ZF = RC + 24.0, ZB - 12.2 # (nguoi dung 2026-12-23: ga hong NGAN, truc dui lui vao 8, ha 3.8 de servo dui chui duoi cang xoay; dui dai them 8) truoc RC+28, ZB-8.4 # truc servo dui (truc +y) — dua ra ngoai mep than (R55) de dui nang/xoay khong vuong than (nguoi dung 2026-12-22)
YF = 11.35                   # mat servo dui (than servo y = YF-22.7..YF, giua ~0)
LF, LT = 68.0, 87.0          # dui (truc-truc), cang chan (truc goi -> dau mui)
YP = YF + HORN               # mat trong ban dui
def _ye():
    cx1 = XF + SO + C + 8.0; cy0 = YF - SH - DAY - 2.2
    cyc = (cy0 + YF - 0.3)/2; ry = (YF - 0.3 - cy0)/2; t = min(1.0, (XF - RC)/((cx1 - ry) - RC))   # servo lat: truc ngoai tam tron dau -> mep sau = day tron
    return (-17.5)*(1-t) + (cyc - ry)*t - 0.4
YT = ((_ye() - 4.9) + (YF + HORN + 4))/2 - 13.5   # mat servo goi: hop servo goi (YT+0.3..YK+3.5) nam GIUA cang U hong (YE-4.9..YP+4) — nguoi dung 2026-12-22
YK = YT + 23.2               # moc MAT NGOAI lung dui (giu nguyen tu v1.4.1 de cang_chan khong doi); day hoc servo = YK + 2.2
A_COI = 120                   # tay cang servo goi chech 30 do ra ngoai so voi truc cang -> dem om tay cang nam gon trong ma
RK = 11.0                    # v1.0.2: MOI mat tron o khop goi DONG TAM truc goi, cung ban kinh (truoc hop servo r9 lech tam 6.5 -> bac khuyet)
YC = YT - HORN               # mat ngoai ban cang chan (phia trong)
A_F, A_T = [float(a.split('=')[1]) for a in sys.argv if a.startswith('af=')] or [-30.0], [float(a.split('=')[1]) for a in sys.argv if a.startswith('at=')] or [30.0]
A_F, A_T = A_F[0], A_T[0]   # tu the dung: dui nang 50 do, cang 50 (gap them de NGHI), cang chan thang dung
CP = '| mat("pla", color=(0.78, 0.79, 0.81), roughness=0.5)'
CP2 = '| mat("pla2", color=(0.55, 0.57, 0.6), roughness=0.5)'
CS = '| mat("servo", color=(0.2, 0.35, 0.75), roughness=0.6)'
CV = '| mat("vit", color=(0.35, 0.35, 0.38), roughness=0.3)'
CK = '| mat("kep", color=(0.2, 0.6, 0.9), roughness=0.5)'
CH = '| mat("coi", color=(0.95, 0.95, 0.95), roughness=0.6)'
CF = '| mat("cao_su", color=(0.15, 0.15, 0.17), roughness=0.9)'
def leg_parts(A_F=A_F, A_T=A_T, yaw=0.0):
    """Tra ve dict ten -> bieu thuc (khung chan cuc bo, tu the dung)."""
    P = {}
    pc = (RC, 0, 0)
    P['servo_xoay'] = (place(servo_local(), '-z', pc, 180), CS)
    P['vit_m2_xoay'] = (place(vit_xoay_local(False), '-z', pc, 180), CV)
    # GA HONG: tam ngang bat coi xoay (z ZB-3..ZB) + noi om servo dui (truc +y) treo duoi
    F = (XF, YF, ZF)
    cx0, cx1 = XF - SL/2 + SO - 16.1 - C - 2.0, XF + SO + C + 8.0   # (gieng day 4.9 + thanh 2.0) SERVO DUI LAT NGUOC (nguoi dung 2026-12-23): than servo huong VAO hong, truc o DAU NGOAI -> ga ket thuc ngay sau truc
    cy0 = YF - SH - DAY - 2.2
    cyc = (cy0 + YF - 0.3)/2; ry = (YF - 0.3 - cy0)/2              # bao KIN than servo dui toi mat truc (nguoi dung 2026-12-22)
    H = hull2((RC, 0), 17.5, (cx1 - ry, cyc), ry)
    zb0 = ZF - 6.1 - C - 2.2
    ga = (f"{ex2(H, zb0, ZB)} | intersect({box2((0, -60, zb0-1), (120, YF-0.3, ZB+1))})"
          f" | add(cone(17.5, 19.0, 1.5, segs=72) | move({RC}, 0, {f(ZB-0.74)}))"   # VANH R19 (nguoi dung 2026-12-23: thu nho, lo day cham vanh; hoc tay cang R18.15 -> thanh 0.85) truoc R20.6 (nguoi dung 2026-12-23: tay cang dai 21.5 cat thung vanh R17.5) + con 45 do duoi vanh: in khong support
          f" | add(cyl(19.0, {f(-2.8-ZB)}, segs=72) | align_z0({f(ZB-0.01)}) | move({RC}, 0, 0) | cut(cyl(14.8, 20, segs=72) | align_z0({f(ZB-1)}) | move({RC}, 0, 0)) | bevel(top_rim, 0.6))"
          f" | add(cyl(14.85, {f(-6.5-ZB+0.01)}, segs=72) | align_z0({f(ZB-0.01)}) | move({RC}, 0, 0))"
          )
    _trg = f"cyl({f(ry-1.3)}, 90, segs=96) | move({f(cx1-ry)}, {f(cyc)}, {f(ZF)}) | add({box2((0, -60, ZF-45), (cx1-ry, 60, ZF+45))}) | intersect({box2((0, _ye()+0.9, ZF-46), (200, 100, ZF+46))})"   # ranh day chi khoet toi cach mat ngoai 1.3
    ga = f"({ga}) | cut({place(hoc_local(0), '+y', F, 180)}) | cut({place(vit_tai_local(), '+y', F, 180)}) | cut(({place(lo_day_thong_local(), '+y', F, 180)} | add({place(ranh_lap_local(), '+y', F, 180)})) | intersect({_trg})) | cut({place(mieng_tai_local(), '+y', F, 180)}) | add({place(thanh_tai_local(), '+y', F, 180)}) | cut({place(vit_tai_local(), '+y', F, 180)}) | add({place(de_coi_local(180, z0=5.9), '-z', pc, 180)}) | cut({place(lo_coi_local(180), '-z', pc, 180)})"
    # KHE DAY servo dui thoat LEN mat tren ga hong (nguoi dung 2026-12-23: day ra dau gan truc; duoi day bi can dat khi nam) -> di an duoi day than vao lo day than; khong can kep
    # mep sau ga hong tai x=XF (tiep tuyen 2 duong tron cua vien thuoc) -> vi tri ma sau cang U dui
    _x2 = cx1 - ry; _t = min(1.0, (XF - RC)/(_x2 - RC))
    global YE
    YE = (-17.5)*(1-_t) + (cyc - ry)*_t - 0.4
    ga = f"({ga}) | intersect({ex2([(0, -60), (49, -60), (49, YE-3.1), (51.5, YE-0.6), (130, YE-0.6), (130, 60), (0, 60)], -60, 10)})"   # servo lat: mep sau phang tai YE-0.6 (khe 0.3 voi ma sau dui), ca phan bau cua tron hong
    ga += f" | add(cyl(5, 3.0, segs=48) | rot(90, 0, 0) | {mv((XF, YE+1.0, ZF))})"                      # vai chot sau (mat ty YE-0.5)
    ga += f" | cut(cyl(1.3, 9, segs=24) | rot(90, 0, 0) | {mv((XF, YE+4.0, ZF))})"                     # lo moi vit M3 (truc xoay)
    P['ga_hong'] = (ga, CP2)
    # NAP KHOP HONG: kep tai servo dui, bo kin phan than servo tren tai, chi chua boss truc (lo O13)
    nh = (f"{ex2(H, zb0, ZB)} | intersect({box2((0, YF-4.3, zb0-1), (120, YF-0.2, ZF+6.1+C-0.1))})"
          f" | cut(cyl(6.5, 10, segs=48) | rot(90, 0, 0) | {mv((XF, YF, ZF))}) | cut({place(vit_tai_local(30), '+y', (XF, YF+20, ZF), 180)}) | cut({place(hoc_local(0), '+y', F, 180)})"
          f" | cut(cyl(14.8, 20, segs=72) | align_z0({f(ZB-3.5)}) | move({RC}, 0, 0))")
    P['servo_dui'] = (place(servo_local(), '+y', F, 180), CS)
    P['coi_xoay'] = (place(coi_local(180), '-z', pc, 180), CH)
    # DUI (tu the thang: nam ngang theo +x): ban cong vut len, bat coi dui o goc, om servo goi o dau
    K = (XF + LF, YT, ZF)
    # DUI (gon, theo mau): thanh thang dang vien thuoc F -> K + hop servo goi bo tron o dau, khong chi tiet thua
    # dui doi xung (nguoi dung 2026-12-22): ma truoc ngan F -> cau noi, than dui moc tu GIUA cau noi, om hop servo goi
    du = plate_xz(hull2((XF, ZF), 10, (XF+30.5, ZF), 7), YP, YP+4)
    _N = 16; _cl = [(XF+30.5 + (LF-44.5)*i/_N, ZF + 7*math.sin(math.pi*i/_N)) for i in range(_N+1)]      # v1.0.1: dau vom nam GON trong cau noi tron r4.5 (truoc lech 1.5 mm -> 2 goc vuong loi ra)      # vom cong len (dang chan nhen)
    du += f" | add({plate_xz(cong(_cl, [8.4 + 7.6*(i/_N)**1.5 for i in range(_N+1)]), YT+0.3, YK+3.5)})"
    _yc = (YT + 0.3 + YK + 3.5)/2
    for _i in (_N//2,):   # kep day o DINH vom (mat ngang: kep dung thang, sat mat — nguoi dung 2026-12-23)  # 1 khuyen tren mat tren vom dui (day servo goi chay ve hong)
        (_x0, _z0), (_x1, _z1) = _cl[_i-1], _cl[_i+1]; _th = math.degrees(math.atan2(_z1-_z0, _x1-_x0)); _w = 8.4 + 7.6*(_i/_N)**1.5
        _nx, _nz = -math.sin(math.radians(_th)), math.cos(math.radians(_th))
        du += f" | cut({khuyen_day(_cl[_i][0] + _nx*(_w/2), _cl[_i][1] + _nz*(_w/2), _th, _yc)})"
        _kd = kep_day(_cl[_i][0] + _nx*(_w/2), _cl[_i][1] + _nz*(_w/2), _th, _yc)
    du += f" | add({plate_xz(hull2((XF+LF-17.5, ZF), 9.0, (XF+LF, ZF), RK), YT+0.3, YK+3.5)})"
    du += f" | add({plate_xz(hull2((XF+LF-8, ZF), 9.0, (XF+LF, ZF), RK), YK+2.9, YK+4.1)})"
    # cang U (theo mau): ma sau quay quanh vit M3 dong truc o lung servo dui + cau noi ngoai tam quet ga hong
    du += f" | add({plate_xz(hull2((XF, ZF), 10, (XF+30.5, ZF), 7), YE-5.5, YE-0.9)})"
    du += f" | add({plate_xz(hull2((XF+30.5, ZF+2.5), 4.5, (XF+30.5, ZF-2.5), 4.5), YE-5.5, YP+4)})"
    du += f" | add(cyl(5, 2.0, segs=48) | rot(90, 0, 0) | {mv((XF+LF, YK+4.0, ZF))})"                # vai chot goi (mat YP+5)
    du = f"({du}) | cut(cyl(1.8, 8, segs=24) | rot(90, 0, 0) | {mv((XF, YE-3, ZF))}) | cut(cyl(3.1, 2.8, segs=32) | rot(90, 0, 0) | {mv((XF, YE-4.7, ZF))}) | cut(cyl(1.3, 10, segs=24) | rot(90, 0, 0) | {mv((XF+LF, YK, ZF))})"
    du = f"({du}) | cut({place(hoc_local(0), '-y', K, 180)}) | cut({place(khe_day_local(-1, dx=1.5), '-y', K, 180)}) | cut({place(ranh_lap_local(), '-y', K, 180)} | intersect(cyl({f(RK-1.3)}, 90, segs=96) | rot(90, 0, 0) | {mv(K)})) | cut({place(mieng_tai_local(), '-y', K, 180)}) | add({place(thanh_tai_local(), '-y', K, 180)} | intersect(cyl({f(RK-0.05)}, 80, segs=96) | rot(90, 0, 0) | {mv(K)})) | cut({place(vit_tai_local(), '-y', K, 180)}) | add({plate_xz(hull2((XF, ZF), 10, (XF+30.5, ZF), 7), YF+5.4, YP+0.01)}) | cut({place(lo_coi_local(), '+y', F, 0)})"
    # TACH MA TRUOC (nguoi dung 2026-12-22: cang U lien khoi khong lap duoc vao truc servo + kho in):
    # ma_dui = ma truoc + moay o then hoa (an vao truc servo dui theo truc y), bat vao dau cau noi bang 2 vit M2.5 x 12 (nguoi dung co san): lo ma O2.9, hoc dau O5.2, lo moi O2.1.
    _sm = f"{box2((XF-20, YP, ZF-20), (XF+45, YP+10, ZF+20))} | add(cyl(7, {f(YP-YF-3.5)}, segs=48) | align_z0(0) | rot(-90, 0, 0) | {mv((XF, YF+3.5, ZF))}) | add({plate_xz(hull2((XF, ZF), 10.3, (XF+30.5, ZF), 7.3), YF+5.1, YP+0.02)})"
    _vt = " | ".join(f"add(cyl(1.8, {f(YP+6-YF-4.5)}, segs=20) | align_z0(0) | rot(-90, 0, 0) | {mv((XF+30.5, YF+4.5, ZF+dz))}) | add(cyl(3.1, 3, segs=24) | align_z0(0) | rot(-90, 0, 0) | {mv((XF+30.5, YP+2.5, ZF+dz))})" for dz in (0,))
    _vm = " | ".join(f"add(cyl(1.25, 10.6, segs=16) | align_z0(0) | rot(-90, 0, 0) | {mv((XF+30.5, YP-10.5, ZF+dz))})" for dz in (0,))
    P['kep_day_dui'] = (quay_y(_kd, F, A_F), CK)
    _v3 = lambda y0, y1, yh0, yh1, x, z: f"cyl(1.5, {f(y1-y0)}, segs=16) | align_z0(0) | rot(-90, 0, 0) | {mv((x, y0, z))} | add(cyl(2.75, {f(yh1-yh0)}, segs=24) | align_z0(0) | rot(-90, 0, 0) | {mv((x, yh0, z))})"
    P['vit_m3_dui'] = (quay_y(_v3(YE-3.3, YE+2.7, YE-5.3, YE-3.3, XF, ZF), F, A_F), CV)
    # CHOT CHONG XOAY (nguoi dung 2026-12-23: 1 vit M3 -> ma co the xoay): go bau duc 10.2 x 5.2 cao 1.5 tren dau cau noi, hoc +0.3 trong ma (khe >= 0.3 - nguoi dung 2026-12-23)
    _tn = plate_xz(hull2((XF+30.5, ZF+2.5), 2.6, (XF+30.5, ZF-2.5), 2.6), YF+5.09, YF+6.6)
    _tp = plate_xz(hull2((XF+30.5, ZF+2.5), 2.8, (XF+30.5, ZF-2.5), 2.9), YF+5.0, YF+6.9)
    # TACH MA SAU (nguoi dung 2026-12-25: cat roi cho de in, khong can oc, co khac dinh vi, DAN KEO): cat ngang mat mieng hoc servo goi (YT+0.3)
    #   -> dui nam phang tren ban. Khac bau duc 5.2 x 10.2 cao 4 tren ma sau, hoc sau 4.4 trong cau noi, khe 0.3/phia; mieng hoc loe 0.4 (chong phinh lop dau).
    #   Ma sau doi xung -> 1 file dung cho ca 4 chan.
    _yc0 = YT + 0.3
    _ss = box2((XF-20, YE-10, ZF-20), (XF+45, _yc0, ZF+20))
    _kh = lambda r_, y0, y1: plate_xz(hull2((XF+30.5, ZF+2.5), r_, (XF+30.5, ZF-2.5), r_), y0, y1)
    P['ma_dui_sau'] = (quay_y(f"({du}) | intersect({_ss}) | add({_kh(2.6, _yc0-0.5, _yc0+4)})", F, A_F), CP)
    du = f"({du}) | cut({_ss}) | cut({_kh(2.9, _yc0-0.5, _yc0+4.4)}) | cut({_kh(3.3, _yc0-0.5, _yc0+0.5)})"
    P['dui'] = (quay_y(f"({du}) | cut({_sm}) | add({_tn}) | cut(box(0.01, 0.01, 0.01) | move(0, 0, -500) | {_vm})", F, A_F), CP)
    P['ma_dui'] = (quay_y(f"({du}) | intersect({_sm}) | cut({_tp}) | cut(box(0.01, 0.01, 0.01) | move(0, 0, -500) | {_vt})", F, A_F), CP)
    # NAP KHOP GOI: kep tai servo goi, bo kin than servo, lo boss O13
    ng = (f"{box2((XF+LF-16.9-C-2.2, YT+0.2, ZF-6.1-C-2.2), (XF+LF+SO+C+2.2, YT+4.3, ZF+6.1+C+2.2))} | bevel(all, 1.5)"
          f" | add(cyl(11, 4.1, segs=64) | rot(90, 0, 0) | {mv((XF+LF, YT+2.25, ZF))} | bevel(all, 1.0))"
          f" | cut(cyl(6.5, 10, segs=48) | rot(90, 0, 0) | {mv((XF+LF, YT, ZF))}) | cut({place(vit_tai_local(30), '-y', (XF+LF, YT-20, ZF), 180)}) | cut({place(hoc_local(0), '-y', K, 180)})")
    ng = f"{box2((XF+LF-16.9-C-2.2, YP+4, ZF-6.1-C-2.2), (XF+LF+SO+C+2.2, YP+6, ZF+6.1+C+2.2))} | bevel(all, 0.8) | cut({place(vit_tai_local(30), '-y', K, 180)})"
    P['servo_goi'] = (quay_y(place(servo_local(), '-y', K, 180), F, A_F), CS)
    P['coi_dui'] = (quay_y(place(coi_local(), '+y', F, 0), F, A_F), CH)
    P['coi_goi'] = (quay_y(quay_y(place(coi_local(A_COI), '-y', K, 180), K, A_T), F, A_F), CH)
    # CANG CHAN (tu the thang: thang xuong tu goi): thon dan, dau cong ra ngoai nhu chan nhen, bi cao su o dau
    # CANG CHAN (gon, theo mau): thanh THANG thon dan tu goi xuong mui, dung thi thang dung
    XQ, ZQ = XF+LF + 12, ZF - 29   # tam vit M3x16 ghep ma_cang: phia NGOAI, tranh duong dui quet khi gap goi 80 do
    # cang chan U doi xung: 2 ma ngan om servo goi, cau noi o ZQ, cang chan moc tu GIUA cau noi (nguoi dung 2026-12-22)
    YM = (YC - 9 + YK + 9.4)/2
    _yc_m = (YC-8.8 + YK+9.4)/2
    # CANG THAN GIAP (nguoi dung chon lai 2026-12-23 sau khi thu dang luoi vat): MOT loft bat giac truc goi -> mui, bap to o goi, hoc servo khoet vao trong.
    #   d = do sau duoi truc goi (mm). _CX: duong tam x; _WX: be rong x; _BY: nua be ngang y (24.15 = het 2 ma kep truc).
    #   Hoc: tru R25.5 quanh truc goi (duoi hop servo dui r 24.9, khe 0.6) + mo phia tren d=22, mieng hoc vong cung (giua sau 24.6).
    #   Mui: vai o d=DV, loi cam vao mui roi (dem_chan) thut 1.4 (khe 0.3 -> vo 1.1), mat ngoai mui phang lien voi cang.
    DV, DL, DM, RM = 70.0, 80.5, 82.0, 5.0
    #   Vien ngang (nguoi dung 2026-12-23: 'nhin ngang nhu bi xen'): _NG/_TR chay MOT net cong tu vong goi xuong mui, khong con vat ma.
    #   _TR nam ngoai duong dui quet khi gap goi 80 do; trong long hoc R25.5 (duoi hop servo dui r 24.9).
    _NG = [(-1, 10.9), (3, 11.1), (10, 13), (20, 16.9), (30, 19.3), (40, 19.8), (50, 19.2), (62, 18.5), (74, 18), (87, 18)]
    _TR = [(-1, -10.9), (3, -11), (10, -8.5), (16, -3.8), (22, 1.5), (25, 4.2), (28, 5.7), (33, 6.0), (40, 5.8), (50, 6.2), (62, 7.4), (74, 8), (87, 8)]
    _BY = [(-1, 24.15), (24, 24.15), (34, 20.8), (44, 13.5), (54, 8), (66, 5.6), (87, 5)]
    def _noi(P_, d):   # noi suy Hermite
        n = len(P_); m = [(P_[min(k+1, n-1)][1]-P_[max(k-1, 0)][1])/(P_[min(k+1, n-1)][0]-P_[max(k-1, 0)][0]) for k in range(n)]
        m[-1] = m[-2] = 0
        for k in range(n-1):
            (a, va), (b, vb) = P_[k], P_[k+1]
            if d <= b or k == n-2:
                h = b-a; u = (d-a)/h
                return va*(2*u**3-3*u*u+1) + h*m[k]*(u**3-2*u*u+u) + vb*(3*u*u-2*u**3) + h*m[k+1]*(u**3-u*u)
    _ym = (YC-9 + YK+9.4)/2
    def _loft(d0, d1, thut=0.0, n=44, bo=False, tr=None, ng=None, by=24.15):   # thut: lui deu moi phia; bo: vuot tron dau mui theo cung elip tu DM
        _sec = []
        for q in range(n+1):
            d = d0 + (d1-d0)*q/n; k = 1.0
            if bo and d > DM: k = max(math.sqrt(max(0, 1-((d-DM)/RM)**2)), 0.12)
            xi, xo = _noi(tr or _TR, d), _noi(ng or _NG, d); cx = XF+LF+(xi+xo)/2
            w, b = ((xo-xi)/2 - thut)*k, (min(_noi(_BY, d) if not tr else by, by) - thut)*k
            u = min(max((d-20)/30, 0), 1); _my = _ym + ((YM-_ym)*u if not tr else 0)
            c = min(0.3 + 2.2*min(max(d/20, 0), 1) + 3.5*u, 0.85*min(w, b))      # ban kinh bo goc mat cat
            _p = []
            for sx, sy, a0 in ((1, 1, 0), (-1, 1, 90), (-1, -1, 180), (1, -1, 270)):
                for m in range(6):
                    a = math.radians(a0 + 18*m); _p.append((cx + sx*(w-c) + c*math.cos(a), _my + sy*(b-c) + c*math.sin(a)))
            _sec.append(f"({f(ZF-d)}, [{', '.join(f'({f(a)},{f(e)})' for a, e in _p)}])")
        return f"loft([{', '.join(reversed(_sec))}])"
    _tr = [(XF+LF + RK*math.cos(2*math.pi*k/96), ZF + RK*math.sin(2*math.pi*k/96)) for k in range(96)]
    _w = YK+5.4-(YC-3)
    _mieng = f"cyl(78, 80, segs=128) | rot(0, 90, 0) | {mv((XF+LF, _ym, ZF-24.6+78))} | intersect({box2((XF+LF-39, YC-20, ZF-30), (XF+LF+39, YK+20, ZF-21.9))})"
    _khe = plate_xz(hull2((XF+LF+12.2, ZF-43), 2.7, (XF+LF+13.0, ZF-54), 1.8), YC-20, YK+20)   # khe giam khoi xuyen ngang
    cg = (f"{_loft(-1, DV)} | add({_loft(DV-3, DL, 1.4, 12)}) | add({plate_xz(_tr, YC-9, YK+9.4)})"
          f" | cut(cyl(25.5, {f(_w)}, segs=96) | rot(90, 0, 0) | {mv((XF+LF, YC-3+_w/2, ZF))})"
          f" | cut({box2((XF+LF-40, YC-3, ZF-22), (XF+LF+40, YK+5.4, ZF+30))}) | cut({_mieng}) | cut({_khe})")
    cg += f" | cut(cyl(1.8, 8, segs=24) | rot(90, 0, 0) | {mv((XF+LF, YK+8.5, ZF))})"   # O3.6 THONG het ma: cang XOAY quanh vit, ren chi an vao dui (truoc bit 1.6 mm -> vit ghi khop; nguoi dung nhac 2026-12-23)
    cg += f" | cut(cyl(3.1, 2.8, segs=32) | rot(90, 0, 0) | {mv((XF+LF, YK+8.6, ZF))})"   # hoc chim dau vit M3 (nguoi dung: khong de dau vit nho ra)
    cg += f" | add(cyl(5.5, 3.5, segs=48) | rot(90,0,0) | {mv((XF+LF, YC-1.4, ZF))})"   # chi bang day ma (YC-9..YC-3); truoc 9.3 -> loi 3.15 vao trong thanh go hinh luoi liem (nguoi dung 2026-12-22)
    cg = f"({cg}) | add({plate_xz(hull2((XF+LF, ZF), RK-0.13, (XF+LF+7.75, ZF-13.4), 7.0), YC-3.4, YT-5.4)}) | cut({place(lo_coi_local(A_COI), '-y', K, 180)})"
    # ma_cang = ma truoc om cang servo goi, bat vao than bang 1 vit M3x16: lo ma O3.6, hoc dau O6.2, lo moi O2.5
    # ma_cang = ban ma (y < YC-3) + dem giot nuoc om kin tay cang servo + THEN bau duc sau 2.6 quanh vit (chong xoay, khe 0.3)
    def _tach(ho):   # ho = 0.3: khoang khoet trong cang; 0: phan thuoc ma_cang
        return (f"{plate_xz(hull2((XF+LF, ZF), RK+ho, (XF+LF+7.75, ZF-13.4), 7.0+ho), YC-3.2, YT-5.4+ho)}"
                f" | add({plate_xz(hull2((XQ-0.8, ZQ+0.8), 3.4+ho, (XQ+1.4, ZQ-1.6), 3.4+ho), YC-3.2, YT-8.4+ho)})"
                f" | add({box2((XF+LF-30, YC-12, ZF-34), (XF+LF+30, YC-3, ZF+20))}) | add(cyl(12, {f(YT-4-(YC-12))}, segs=64) | align_z0(0) | rot(-90, 0, 0) | {mv((XF+LF, YC-12, ZF))} | cut({box2((XF+LF-30, YC-3, ZF-20), (XF+LF+30, YT, ZF-9))}))")
    _sc, _sm = _tach(0.3), _tach(0.0)
    _ct = " | ".join(f"add(cyl(1.8, 14, segs=20) | align_z0(0) | rot(-90, 0, 0) | {mv((XQ+dx, YC-10, ZQ))}) | add(cyl(3.1, 4.6, segs=24) | align_z0(0) | rot(-90, 0, 0) | {mv((XQ+dx, YC-10, ZQ))})" for dx in (0,))
    _cm = " | ".join(f"add(cyl(1.25, 15, segs=16) | align_z0(0) | rot(-90, 0, 0) | {mv((XQ+dx, YC-3.1, ZQ))})" for dx in (0,))
    P['cang_chan'] = (quay_y(quay_y(f"({cg}) | cut({_sc}) | cut(box(0.01, 0.01, 0.01) | move(0, 0, -500) | {_cm})", K, A_T), F, A_F), CP)
    P['ma_cang'] = (quay_y(quay_y(f"({cg}) | intersect({_sm}) | cut(box(0.01, 0.01, 0.01) | move(0, 0, -500) | {_ct})", K, A_T), F, A_F), CP)
    P['vit_m3_goi'] = (quay_y(quay_y(_v3(YK+2.3, YK+7.3, YK+7.3, YK+9.3, XF+LF, ZF), K, A_T), F, A_F), CV)
    # MUI CHAN (dem_chan, PETG — nguoi dung chi co PETG): vo mat ngoai lien dang cang, dau bo tron; long = loi cang + khe 0.3 moi phia, day long cach 0.3
    foot = f"{_loft(DV, DM+RM, 0, 40, True)} | cut({_loft(DV-1, DL+0.3, 1.1, 14)})"
    P['dem_chan'] = (quay_y(quay_y(foot, K, A_T), F, A_F), CF)
    P['dem_chan_in'] = (f"({foot}) | move({f(-XF-LF-13)}, {f(-YM)}, {f(-ZF+DV)}) | rot(180, 0, 0)", CF)   # huong in: mieng ong xuong ban, dau tron len
    if yaw:   # xoay hong quanh truc servo xoay (servo_xoay dung yen trong than)
        P = {k: ((f"({e}) | move({-RC}, 0, 0) | rot(0, 0, {yaw:.3f}) | move({RC}, 0, 0)" if k not in ('servo_xoay', 'vit_m2_xoay') else e), c) for k, (e, c) in P.items()}
    return P
L = []
import json as _js
POSE = [_js.loads(a.split('=', 1)[1]) for a in sys.argv if a.startswith('pose=')]   # pose=[[yaw,af,at] x4] (mo phong)
for i, phi in enumerate((45, 135, 225, 315)):
    _lp = leg_parts(POSE[0][i][1], POSE[0][i][2], POSE[0][i][0]) if POSE else leg_parts()
    for k, (e, col) in [kv for kv in _lp.items() if not kv[0].endswith("_in")]:
        mi = " | scale(1, -1, 1)" if phi > 180 else ""      # chan ben phai = doi xung guong chan ben trai (khong xoay chong chong)
        L.append(f"{k}_{i+1} = ({e}){mi} | rot(0, 0, {phi}) {col}")
# THAN: tru tron R55 (day + thanh, cao 26), 4 hoc servo xoay + gia do tai; SAN PIN (z 26); NAP VOM
th = f"cyl({RB}, 26, segs=96) | align_z0({-T}) | cut(cyl({RB-T}, 30, segs=96) | align_z0(0))"
HOC_THAN = f'box({SL+2*C}, {SW+2*C}, {SH+2*C+6}) | move({f(SL/2-SO)}, 0, {f(-(SH+6)/2)}) | add(cyl(6.4, 12, segs=40) | align_z0(-0.5)) | add(box({32.2+2*C}, {SW+2*C}, 3.3) | move({f(SL/2-SO)}, 0, -5.55))'   # khe tai: the gioi z 3.9..7.2, KHONG khoet xuong de
for phi in (45, 135, 225, 315):
    # DE servo xoay phu CA 2 tai (nguoi dung 2026-12-23: vit 1 tai lo ra ngoai de)
    th += f"\n  | add(({box2((RC-SL/2+SO-16.6, -9, -0.1), (RC-SL/2+SO+16.6, 9, 4.3-C))}) | cut({place(HOC_THAN, '-z', (RC, 0, 0), 180)}) | cut({place(vit_xoay_local(), '-z', (RC,0,0), 180)}) | rot(0, 0, {phi}))"
    # VANH CO O27.6 trong long ga hong O29.6: khe 1.0/phia (nguoi dung in thu 2026-12-28: O28.8 khe 0.4 chat); vanh ngan 0.5 (day -5.1): khe dung voi ga hong 0.8. Day than PHANG (nguoi dung khong can ranh lom), khe voi mep vanh ga hong 0.3
    th += f"\n  | add(cyl(13.8, 2.7, segs=72) | align_z0(-5.1) | move({RC}, 0, 0) | cut(cyl(9.5, 10, segs=48) | align_z0(-7) | move({RC}, 0, 0)) | bevel(bottom_rim, 0.5) | rot(0, 0, {phi}))"
    th += f"\n  | cut({place(HOC_THAN, '-z', (RC, 0, 0), 180)} | rot(0, 0, {phi}))"
    # KHE VOM NHO: thong day, khe 0.7/phia -> dau khe r 9.3, nam gon trong long vanh co r 9.5 (vanh giu nguyen vong)
    th += f"\n  | cut({place(vom_nho_local(0.7, -0.5, 2.8), '-z', (RC, 0, 0), 180)} | rot(0, 0, {phi}))"
for th_ in (0, 90, 270):   # (180 bit: nguoi dung 2026-12-23 day chan sau khong di duong nay) LO DAY: 1 lo bau duc TRON 20 x 8 GIUA 2 chan ke nhau (nguoi dung 2026-12-23: 2 lo r32 +-35 do chong nhau thanh nhon nhon), r32, cach truc hong 28.5; 2 chan x 2 day + dau cam 7.6 x 2.5 lot
    _a = math.radians(th_)
    th += f"\n  | cut(box(12, 8, 10) | add(cyl(4, 10, segs=40) | align_z0(-5) | move(6, 0, 0)) | add(cyl(4, 10, segs=40) | align_z0(-5) | move(-6, 0, 0)) | rot(0, 0, {th_ + 90}) | move({f(32*math.cos(_a))}, {f(32*math.sin(_a))}, 0))"
th += "\n  | cut(box(30, 10, 6) | move(0, 0, 0) | bevel(vertical, 3))"
th += f"\n  | cut(cyl({RB+1}, 1.2, segs=96) | align_z0(8) | cut(cyl({RB-1}, 2, segs=96) | align_z0(7.8)))"     # lo luon day
# KHOA XOAY NAP VOM (nguoi dung 2026-12-22 chon "xoay khoa"): nap co vay R50.4..52.2 (khe 0.3 voi thanh trong R52.5) thong
# xuong than z 19.5..23.5, 3 vau 6 x 1.6 x 1.6 lo ra R53.6. Than: 3 ranh L khoet vao thanh toi R53.9 (con vo 1.1 >= 0.8):
# dung (vao tu mieng, goc LUG-15) + ngang 15 do (z 19.3..21.4, tran treo 1.6 in duoc). Up nap lech -15 do, xoay +15 do la khoa.
A_CT = ([float(x.split('=')[1]) for x in sys.argv if x.startswith('act=')] or [162.0])[0]   # goc dat cong tac: 152 DAM vao servo xoay chan 135 (kiem 2026-12-24)
LUG, SWING = (0.0, 120.0, 240.0), 15.0   # 0/120/240: chua phia sau (180) cho cong sac + cong tac
def _vau(ang, r0, r1, z0, z1, w):
    return f"box({f(r1-r0)}, {f(w)}, {f(z1-z0)}) | move({f((r0+r1)/2)}, 0, {f((z0+z1)/2)}) | rot(0, 0, {f(ang)})"
for _a in LUG:
    th += f"\n  | cut({_vau(_a-SWING, 52.2, 53.9, 19.2, 24.0, 6.8)})"
    for _k in range(7):
        th += f" | cut({_vau(_a-SWING+_k*SWING/6, 52.2, 53.9, 19.2, 21.4, 6.8)})"
def _bd(rr, w, x0, x1, z):   # thanh bau duc (stadium) theo truc x: be rong w (y), cao 2rr (z), tam z
    c = lambda y: f"cyl({rr}, {f(x1-x0)}, segs=32) | align_z0(0) | rot(0, 90, 0) | move({f(x0)}, {f(y)}, {f(z)})"
    return f"{c(w/2-rr)} | add({c(rr-w/2)}) | add({box2((x0, rr-w/2, z-rr), (x1, w/2-rr, z+rr))})"
ZU = 13.2   # tam cong USB-C (ban mach z 10..11.6, cong 3.26 cao)
# CONG SAC BANG MAT NGOAI (nguoi dung 2026-12-23): hoc trong thanh toi r 54.2 (con vo 0.8) quanh mach, mach sat vo,
# dau cong USB-C (8.94 x 3.26) cham mat ngoai r 55; lo vo = cong + 0.3 moi phia (9.54 x 3.86), vat 0.4.
th += f"\n  | cut(cyl(54.2, 5.6, segs=96) | align_z0(9.7) | intersect({box2((-56, -9.6, 9), (-49, 9.6, 11.9))} | add({box2((-56, -5.6, 9), (-49, 5.2, 16))})))"   # tren tam bo chi khoet be rong cong (thanh canh cong tac khong mong)
th += f" | cut({_bd(1.93, 10.14, -57, -53, ZU)} | move(0, -0.3, 0)) | cut({_bd(2.33, 10.94, -57, -54.6, ZU)} | move(0, -0.3, 0))"
th += f" | cut({_vau(A_CT, 53.9, 57, 11.7, 21.9, 21.8)})"   # MAT PHANG 21.8 x 10.8 cho vien cong tac 21 x 9.6 (thanh cong R55 -> 2 dau vien ho 1.1, ngam khong an); thanh con 1.4 o giua
th += f" | cut({_vau(A_CT, 50, 57, 13.05, 20.55, 19.7)})"   # lo khoet NSX 19.1 x 6.9 (icdayroi) + 0.3/phia = 19.7 x 7.5, tam z 16.8                                                # lo cong tac bap benh 19 x 13 (nguoi dung 2026-12-23)
for _sy in (1, -1):   # ray giu mach sac (do canh bo tai z 10, khe 0.3), sat thanh, x <= -44 (tranh lo day)
    th += f" | add({box2((-52.6, _sy*8.5 if _sy > 0 else -10.8, 0), (-44, 10.8 if _sy > 0 else -8.5, 10))}) | add({box2((-52.6, 9.3 if _sy > 0 else -10.8, 0), (-44, 10.8 if _sy > 0 else -9.3, 12))})"
# KHOI DO + CHAN mach sac (nguoi dung 2026-12-23: gop 1 khoi, gon): de x -21..-15.2 do mep trong mach (z 10), go sau cao toi z 13.6
# (tren mat mach 2) chan mach khi cam sac; rong +-8.5 (tranh tai servo xoay y 8.7), mat chan x -15.9 (khe 0.3). Giua chi day 0.8 (lo giua day x >= -15); 2 dau |y| >= 5.6 day 3.
th += (f" | add(({box2((-21, -8.0, 0), (-15.02, 8.0, 10))} | add({box2((-15.9, -8.0, 0), (-15.02, 8.0, 13.6))})"
       f" | add({box2((-15.9, 5.6, 0), (-13.0, 8.0, 13.6))}) | add({box2((-15.9, -8.0, 0), (-13.0, -5.6, 13.6))})))"
       f" | cut({box2((-21.5, -9.3, 10), (-15.9, 9.3, 14))})")   # o dat mach (khe 0.3); nua rong 8.0 (truoc 8.5: cach tai servo xoay 0.2, nguoi dung 2026-12-28 nhac offset)
for _a in LUG:   # 3 GO DO san_mach (mat tren z 23.5), lech 60 do khoi vay nap. MAT DUOI XIEN >= 45 do tu vach ra (nguoi dung 2026-12-28: khoi support, cung hon)
    _zt, _zv, _zl = (20.4, 15.4, 19.5) if _a+60 == 180 else (19.5, 13.5, 18.6)   # go 180 nam tren cong USB-C (dinh 14.83) -> chan xien ngan hon
    th += f"\n  | add({plate_xz([(47.5, 23.5), (47.5, _zt), (52.5, _zv), (53.2, _zv), (53.2, 23.5)], -4, 4)} | cut(cyl(0.8, 6, segs=16) | align_z0({_zl}) | move(50.0, 0, 0)) | rot(0, 0, {_a+60}))"
L.append(f"than = {th} {CP2}")
for k_, (yy, zz, rr) in enumerate(((9, 33, 4.5), (-9, 33, 4.5), (19, 31, 2.8), (-19, 31, 2.8))):
    xx = math.sqrt(max(RB**2 - yy**2 - ((zz-36)/0.42)**2, 0)) if zz > 36 else math.sqrt(RB**2 - yy**2)
    L.append(f"mat_{k_+1} = sphere({rr}, segs=32) | move({f(xx-rr*0.4)}, {yy}, {zz}) | mat(\"mat\", color=(0.75, 0.1, 0.1), roughness=0.2)")
# ---- MACH + PIN (kich thuoc GIA DINH, chua do) ----  Day than da kin 4 servo xoay -> mach + pin len vom, 2 tang:
# Tang 1 (san_mach z 25.9): ESP32 WROOM D1 mini 39 x 30 (USB-C nho ra -> ~41; nguoi dung do 2026-12-22), khong lo vit -> KHUNG GIU khe 0.5 cao 3, ho dau USB-C (y+), PCA9685 62x25 (y-), cao ke chan cam 13.
# Tang 2 (san_pin z 41.5, dung tren 4 cot): hop pin co san 2 x 18650 (giua); MPU6050 (y+), buck 5V 5A mini (y-).
CB = '| mat("mach", color=(0.1, 0.4, 0.2), roughness=0.6)'
# XEP LAI (nguoi dung 2026-12-28: "tan dung cho trong"): dau cam servo tren PCA9685 cao ~17 tren mat bo (truoc tinh 12 = chua cam day) -> dat hang chan cam ra NGOAI hop pin,
#   khe lon o san_pin cho dau cam + day nho len; XL4015 dat vao khoang rong giua 4 servo (treo duoi san_mach bang keo + 2 day rut). Than, nap vom KHONG doi.
ZP = 44.9            # mat duoi san_pin (truoc 41.5: nap vom con du)
PX, PY, PYC = 62.5, 25.4, -18.5   # PCA9685 kieu Adafruit, lo 55.9 x 19.05 (GIA DINH, chua do); hang chan cam o mep y-
PZ = 29.9            # mat duoi bo PCA9685: 4 tru cao 4 -> vit M2x6 khong cham lung servo xoay
COT = [(44, 0), (-44, 0), (0, 40), (0, -40)]
_cot = " | ".join(f"add(cyl(3, {f(ZP-25.89)}, segs=32) | align_z0(25.89) | move({x}, {y}, 0) | cut(cyl(1.05, 20, segs=16) | align_z0(33) | move({x}, {y}, 0)))" for x, y in COT)
_D1 = (-19.5, 3.0, 19.5, 33.0)   # x0, y0, x1, y1 cua board D1 mini (USB-C o dau x+)
_khung = (f"add({box2((_D1[0]-2.5, _D1[1]-2.5, 25.89), (_D1[2]+2.5, _D1[3]+2.5, 29.0))} | bevel(vertical, 1.5)"
          f" | cut({box2((_D1[0]-0.5, _D1[1]-0.5, 25), (_D1[2]+0.5, _D1[3]+0.5, 30))})"
          f" | cut({box2((_D1[2]-2, _D1[1]+7, 25), (_D1[2]+4, _D1[3]-7, 30))}))")   # mo dau USB-C + nut RST
_khia = " | ".join(f"cut({_vau(_a - 27 + _k*6.5, 50.0, 53, 23, 26.5, 6)})" for _a in LUG for _k in range(7))   # khia cho chan vay nap xoay qua
# LO DAY san_mach (nguoi dung 2026-12-23: chi giu lo khong bi che): tranh PCA9685 (x +-31, y -27..-2), ESP32 (x -19.5..21.3, y 3..33), cot, go do 60/180/300
_LOM = [(round(42*math.cos(math.radians(t)), 2), round(42*math.sin(math.radians(t)), 2)) for t in (17, -17, 197, 36, 144, -68, 248)]   # R42: tranh khia khoa nap R50..53
_lom = " | ".join(f"cut(box(12, 6, 10) | bevel(vertical, 2.9) | rot(0, 0, {f(math.degrees(math.atan2(y, x)) + 90)}) | move({x}, {y}, 24))" for x, y in _LOM)
_vsm = " | ".join(f"cut(cyl(1.3, 5, segs=20) | align_z0(23) | move(50.0, 0, 0) | rot(0, 0, {a+60}))" for a in LUG)   # SAN MACH bat 3 vit M2x6 xuong 3 go do (nguoi dung 2026-12-23: san chua co dinh)
# LOM DUOI san_mach cho lung 4 servo xoay (than servo cao toi z 24.2, san z 23.5): sau 1.4, con 1.0
_lomsv = " | ".join(f"cut({place(box2((-SO-0.9, -SW/2-0.9, -24.9), (SL-SO+0.9, SW/2+0.9, -23.0)), '-z', (RC, 0, 0), 180)} | rot(0, 0, {p_}))" for p_ in (45, 135, 225, 315))
_trupca = " | ".join(f"add(cyl(2.6, {f(PZ-25.89)}, segs=32) | align_z0(25.89) | move({f(sx*27.95)}, {f(PYC+sy*9.525)}, 0)) | cut(cyl(0.8, 8, segs=16) | align_z0(25.5) | move({f(sx*27.95)}, {f(PYC+sy*9.525)}, 0))" for sx in (1, -1) for sy in (1, -1))
# 4 TRU DO BMS phia tren ESP32 (nguoi dung 2026-12-28: khong de mach tren lung pin): mat do z 36.5, go chan 3 mm quanh 4 goc (khe 0.5), nho vao 45 do; giua 2 tru ho 17 cho dau USB
BMS = (-25, 5.5, 25, 28.5); ZB_ = 36.5
_tb = " | ".join(f"add({plate_xz([(sx*a, z) for a, z in ((23, 25.89), (27.8, 25.89), (27.8, ZB_+3), (20.2, ZB_+3), (20.2, ZB_-0.6), (23, ZB_-3.4))][::sx], y0, y0+5.8)})" for sx in (1, -1) for y0 in (BMS[1]-2.8, BMS[3]-3.0))
_tb += f" | cut({box2((BMS[0]-0.5, BMS[1]-0.5, ZB_), (BMS[2]+0.5, BMS[3]+0.5, ZB_+9))})"
_rut = " | ".join(f"cut(box(2.4, 5.4, 10) | move({sx*13.2}, {y}, 24))" for sx in (1, -1) for y in (-2.9, -20))   # khe day rut 4.8 giu XL4015
L.append(f"san_mach = cyl({RB-T-0.4}, 2.4, segs=96) | align_z0(23.5) | {_khia} | {_vsm} | cut(box(7, 12, 10) | move(-32.5, 7, 24) | bevel(vertical, 2)) | {_lom} | {_lomsv} | {_cot} | {_khung} | {_trupca} | {_rut} | {_tb} {CP}")
_lo = " | ".join(f"cut(cyl(1.55, 10, segs=16) | align_z0({f(ZP-1.5)}) | move({x}, {y}, 0))" for x, y in COT)
# HOP PIN CO SAN 2 x 18650 nam canh nhau: 73.2 x 40.5 x 20 (nguoi dung do 2026-12-23). Khung giu khe 0.5 + 2 khe quai dan (day dan 10 mm).
HPX, HPY, HPZ = 73.2, 40.5, 20.0   # nguoi dung DO 2026-12-23 (truoc GIA DINH 77 x 41 x 21)
HY = 2.5   # hop pin dich +y 2.5 de chua cho XL4015 phia y-
def _hp(m, z0, z1): return box2((-HPX/2-m, HY-HPY/2-m, z0), (HPX/2+m, HY+HPY/2+m, z1))
# NGUON (repo firmware docs/mach.md; kich thuoc GIA DINH co pho bien, nguoi dung 2026-12-22 chon):
#   XL4015 5A (ha ap A, servo) 54 x 23 x 14 : tren san_pin phia y-, ke 2 thanh cao 3 o 2 dau (tranh dau vit cot (0,-40)).
#   BMS HX-2S-JH20 (cac noi ban ghi 46.7 x 23 x 3.2 .. 50 x 22 x 3.5 -> dung 50 x 23 x 3.5) + MP1584 (ha ap B) 22 x 17 x 4 : dan bang keo 2 mat len NAP hop pin.
#   Mach sac 2S Type-C 37 x 18 (icdayroi, cao GIA DINH 1.6 + cong 3.2): trong THAN phia sau, cong USB-C qua lo thanh o 180 do.
#   CONG TAC bap benh (ban ve NSX icdayroi nguoi dung gui 2026-12-23): mat 21 x 9.6, than 18.8 x 6.7 sau 14.5, chan cam toi 24.5; lo khoet 19.1 x 6.9 (+0.3/phia): thanh than o 157 do canh cong sac, tam z 16.8 (mat 11.65..21.95 cach ranh luon day z 9.2 la 2.45 — nguoi dung 2026-12-23) (nguoi dung 2026-12-23 quay lai bap benh).
# LO DAY san_pin (nguoi dung 2026-12-23: them nhieu lo cho day di xuong): 8 lo bau duc 12 x 6 (dau cam 7.6 x 2.5 lot), tiep tuyen,
#   tranh cot (+-44,0)/(0,+-40), khung hop pin, XL4015 (x +-27, y -44..-21), MPU6050 (x +-10.5, y 26.5..42.5).
_LOP = [(46, 14), (46, -14), (-46, 14), (-46, -14), (34, 33), (-34, 33)]   # 2 lo (+-33,-30) nhap vao khe dau cam
_lop = " | ".join(f"cut(box(12, 6, 10) | bevel(vertical, 2.9) | rot(0, 0, {f(math.degrees(math.atan2(y, x)) + 90)}) | move({x}, {y}, {f(ZP+0.5)}))" for x, y in _LOP)
ZT = ZP + 2.4        # mat tren san_pin
_khecam = f"cut({box2((-30, -35.5, ZP-2), (30, -20.6, ZT+0.01))} | bevel(vertical, 3))"   # dau cam servo + day chui len; cam/rut tu tren khi mo nap
L.append(f"san_pin = cyl({RB-T-0.4}, 2.4, segs=96) | align_z0({f(ZP)}) | {_lo}"
         f" | add({_hp(2.5, ZT-0.01, ZT+4.1)} | cut({_hp(0.5, ZT-1, ZT+5)}))"
         f" | cut({box2((-20, HY-HPY/2-4, ZP-2), (-17, HY+HPY/2+4, ZT+7))}) | cut({box2((17, HY-HPY/2-4, ZP-2), (20, HY+HPY/2+4, ZT+7))}) | {_khecam} | {_lop} {CP}")
L.append(f"hop_pin = {_hp(0, ZT, ZT+HPZ)} | mat(\"pin\", color=(0.12, 0.12, 0.12), roughness=0.7)")
L.append(f"mpu6050 = {box2((-25, 26.5, ZT), (-4, 42.5, ZT+3.1))} {CB}")
L.append(f"mp1584 = {box2((4, 26.5, ZT), (26, 43.5, ZT+4))} {CB}")
L.append(f"bms_2s = {box2((BMS[0], BMS[1], ZB_), (BMS[2], BMS[3], ZB_+3.5))} {CB}")
L.append(f"xl4015 = {box2((-11.5, -27, 8.7), (11.5, 27, 22.7))} {CB}")   # keo xop 0.8 duoi san_mach; tai servo cao 6.8
L.append(f"mach_sac = {box2((-53.2, -9, 10), (-16.2, 9, 11.6))} | add({_bd(1.63, 8.94, -55.0, -47.7, ZU)}) {CB}")
L.append("vit_m2_san = " + " | ".join(f"{'add(' if i else ''}cyl(1.0, 6, segs=16) | align_z0(19.9) | add(cyl(1.9, 1.4, segs=20) | align_z0(25.9)) | move(50.0, 0, 0) | rot(0, 0, {a+60}){')' if i else ''}" for i, a in enumerate(LUG)) + ' | mat("vit", color=(0.35, 0.35, 0.38), roughness=0.3)')
L.append(f"cong_tac = ({_vau(A_CT, 39.4, 53.9, 13.45, 20.15, 18.8)}) | add({_vau(A_CT, 53.9, 55.9, 12.0, 21.6, 21.0)}) | add({_vau(A_CT, 29.4, 39.4, 14.8, 18.8, 13.8)}) | mat(\"ct\", color=(0.1, 0.1, 0.1), roughness=0.6)")
L.append(f"esp32_d1_mini = {box2((_D1[0], _D1[1], 25.9), (_D1[2], _D1[3], 27.5))} | add({box2((-9, _D1[1]+6, 27.5), (9, _D1[3]-1, 30.7))}) | add({box2((_D1[2]-6, 14.5, 26.3), (_D1[2]+1.8, 21.5, 29.5))}) | mat(\"mach2\", color=(0.1, 0.2, 0.6), roughness=0.6)")
_pb = PZ + 1.6; _py0 = PYC - PY/2
L.append(f"pca9685 = {box2((-PX/2, _py0, PZ), (PX/2, _py0+PY, _pb))} | add({box2((-25, _py0+3, PZ-2), (25, _py0+PY-3, PZ+0.01))}) | add({box2((-6, -16.5, _pb-0.01), (6, -6.5, _pb+11))}) {CB}")   # bo + moi han duoi + cau dau nguon/tu cao 11
L.append(f"dau_cam_servo = {box2((-27, _py0+1.3, _pb), (27, _py0+9.7, _pb+16.5))} | add({box2((-27, _py0+2, _pb+16.49), (27, _py0+9, _pb+21.5))}) | mat(\"cam\", color=(0.15, 0.15, 0.16), roughness=0.7)")   # dau cam 14 + de 2.5 + day uon 5
_mat = " | ".join(f"cut(sphere({rr+0.3}, segs=32) | move({f(math.sqrt(RB**2-yy**2)-rr*0.4)}, {yy}, {zz}))" for yy, zz, rr in ((9, 33, 4.5), (-9, 33, 4.5), (19, 31, 2.8), (-19, 31, 2.8)))
_NO = f"cyl({RB}, 34.8, segs=96) | align_z0(23.2) | add(sphere({RB}, segs=96) | scale(1, 1, 0.42) | move(0, 0, 58))"
_NI = f"cyl({RB-T}, 35.7, segs=96) | align_z0(22.6) | add(sphere({RB-T}, segs=88) | rot(0,0,5.3) | scale(1, 1, {(0.42*RB-T)/(RB-T):.4f}) | move(0, 0, 58))"
_vay = " | ".join(f"add((cyl(52.2, 4.2, segs=96) | align_z0(19.5) | add(cyl(52.7, 1.5, segs=96) | align_z0(23.5)) | cut(cyl(50.4, 9, segs=96) | align_z0(19))"
                 f" | intersect({_vau(_a, 50, 53, 19, 25.1, 21)})) | add({_vau(_a, 52.0, 53.6, 19.5, 21.1, 6)}))" for _a in LUG)   # 3 doan vay +/-12 do, moi doan 1 vau
L.append(f"nap_vom = {_NO} | intersect(box(300, 300, 100) | move(0, 0, 73.5)) | cut({_NI}) | {_mat} | {_vay} {CP}")
head = """# ROBOT NHEN 4 CHAN — SINH TU gen_nhen.py (nhap 1, 2026-12-22). 12 servo SG90 (GIA DINH), ESP32 D1 mini + PCA9685 + MPU6050, 2 x 18650, BMS 2S, XL4015 + MP1584, mach sac Type-C, cong tac.
# Moi chan: servo XOAY (truc z, trong than) -> ga hong -> servo DUI (truc tiep tuyen) -> dui nang 45 do -> servo GOI -> cang chan thang xuong.
"""
open(([a for a in sys.argv[1:] if "=" not in a] or ["robot_nhen.forma"])[0], "w").write(head + "\n".join(L) + "\n")
