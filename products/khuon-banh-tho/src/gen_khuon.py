# Sinh khuon_banh_tho.forma. Hinh co ban B(d): dau tron R17+d, tai elip rx 6+d / ry 11+d nghieng 10 do, tam (+-6.6, 17).
# B(0) = mat ngoai than (45 x 34). Mat trong = B(-T). Offset bang phong ban kinh tung hinh (deu o tron, gan deu o elip).
import sys, math
T = 1.6            # thanh than (nguoi dung 2026-12-21: day hon cho chac)
MEP = 0.5          # mep luoi tren cung (>= 0.4 dau phun: in duoc 1 duong, nguoi dung: "dung nho hon dau phun")
H_THAN, LUOI, N = 11.0, 5.0, 25   # 25 bac x 0.2 = 1 lop in -> mat vat tron, khong thay bac
def B(d, h, z0):
    # lap khe ngoai giua 2 tai: day khe = ban nguyet R-(T+d) dong tam dau thanh -> thanh deu T+d, khe tron, khong ho (nguoi dung 2026-12-21)
    f = (f" | add(box({2*R:.3f}, {YC-13:.3f}, {h:.3f}) | move(0, {(YC+13)/2:.3f}, 0) | cut(cyl({R-(T+d):.3f}, {h+2:.3f}, segs=64) | move(0, {YC:.3f}, 0)))" if "R" in globals() and d > -T else "")
    e = lambda sx, a: f"cyl({6+d:.3f}, {h:.3f}, segs=64) | scale(1, {(11+d)/(6+d):.4f}, 1) | rot(0, 0, {a}) | move({sx}, 17, 0)"
    return f"(cyl({17+d:.3f}, {h:.3f}, segs=96) | add({e(-6.6,10)}) | add({e(6.6,-10)}){f} | align_z0({z0:.3f}))"
# do rong thanh giua 2 tai (mat trong) tai do cao y: tim mep trong elip trai gan x=0
def xr(y, a=6-T, b=11-T, cx=-6.6, ang=10):
    best = -99
    for i in range(7200):
        t = 2*math.pi*i/7200; x0, y0 = a*math.cos(t), b*math.sin(t)
        c, s = math.cos(math.radians(ang)), math.sin(math.radians(ang))
        X, Y = cx + x0*c - y0*s, 17 + x0*s + y0*c
        if abs(Y-y) < 0.03: best = max(best, X)
    return best
Y0 = (17 - T)  # mat trong dau cat thanh giua 2 tai tai y ~ R trong
# chon R bo = nua do rong thanh tai y = Y0 + R (lap 3 lan)
R = -xr(Y0)
for _ in range(4): R = -xr(Y0 + R)
YC = Y0 + R
L = [f"""# KHUON CAT BANH HINH DAU THO — SINH TU gen_khuon.py (nguoi dung 2026-12-21: dai 45, ngang 34).
# Hinh: dau tron + 2 tai dai nghieng 10 do (tho chung). Than cat NGOAI 45 x 34, cao 16.
# THANH: than {T} (z 0..{H_THAN:g}); luoi z {H_THAN:g}..16 vat mat ngoai tu {T} -> {MEP} ({N} bac x {LUOI/N:g} = lop in) (mep tren {MEP} >= dau phun 0.4), mat trong thang.
# DAU THANH GIUA 2 TAI: bo tron ban nguyet R{R:.2f} (= nua be rong thanh, tam y {YC:.2f}), khong loi vao long dau.
# Vanh cam z 0..1.6, loi 3 mm. IN: vanh xuong ban, luoi len, khong support.
# CHI TIEU: than ngoai 45 x 34 +-0.3; thanh {T}; mep >= 0.4; 1 khoi kin; dau thanh giua 2 tai tron, khong goc canh.
"""]
L.append(f"_trong = {B(-T, 40, -5)}\n  | add(box({2*R+0.6:.3f}, {R+1.5:.3f}, 40) | move(0, {Y0 + (R-1.5)/2:.3f}, 15) | cut(cyl({R:.3f}, 50, segs=64) | move(0, {YC:.3f}, 15)))")
parts = [B(0, H_THAN, 0)]
for i in range(N):
    d = -(T - MEP)*(i+1)/N
    parts.append(B(d, LUOI/N + 0.01, H_THAN + i*LUOI/N - 0.005))
vanh = "(cyl(20, 1.6, segs=96) | add(cyl(9, 1.6, segs=64) | scale(1, 1.4, 1) | rot(0, 0, 10) | move(-6.6, 17, 0)) | add(cyl(9, 1.6, segs=64) | scale(1, 1.4, 1) | rot(0, 0, -10) | move(6.6, 17, 0)) | align_z0(0) | bevel(top_rim, 0.6))"
s = "khuon = " + parts[0] + "".join(f"\n  | add({p})" for p in parts[1:]) + f"\n  | add({vanh})\n  | cut(_trong)" + '\n  | mat("pla", color=(0.78, 0.79, 0.81), roughness=0.5)'
L.append(s)
open(sys.argv[1] if len(sys.argv) > 1 else "khuon_banh_tho.forma", "w").write("\n".join(L) + "\n")
print("R bo", round(R, 3), "tam y", round(YC, 3))
