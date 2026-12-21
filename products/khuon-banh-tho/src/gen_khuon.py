# Sinh khuon_banh_tho.forma. Offset hinh dau tho bang cach phong ban kinh cac hinh co ban (+d).
import sys
H_THAN = 11.0      # than thanh day 1.0 (z 0..11)
LUOI = 5.0         # luoi vat nhon (z 11..16): mat ngoai thu tu +1.0 ve +0.35, mat trong thang
N = 10             # so bac (0.5 mm/bac ~ 2-3 lop in)
def hinh(d, h, z0):
    e = lambda sx, a: f"cyl({5+d:.3f}, {h:.3f}, segs=64) | scale(1, {(10+d)/(5+d):.4f}, 1) | rot(0, 0, {a}) | move({sx}, 17, 0)"
    return f"(cyl({16+d:.3f}, {h:.3f}, segs=96) | add({e(-6.6,10)}) | add({e(6.6,-10)}) | align_z0({z0:.3f}))"
L = ["""# KHUON CAT BANH HINH DAU THO — SINH TU gen_khuon.py (nguoi dung 2026-12-21: dai 45, ngang 34).
# Hinh: dau tron + 2 tai dai nghieng 10 do (tho chung). Than cat ngoai 45 x 34 (y x x), cao 16.
# THANH: than 1.0 (z 0..11); LUOI z 11..16 vat ngoai tu 1.0 -> 0.35 (goc vat ~7.5 do, 10 bac 0.5) -> mep ben, mat trong thang.
# KHE GIUA 2 TAI: dau doan thanh giua 2 tai bo tron R1.42 (tiep tuyen 2 tai) — nguoi dung: "ranh ngay lo tai muon hinh tron".
# Vanh cam z 0..1.6, loi 3 mm. IN: vanh xuong ban, luoi len tren, khong support. Mep 0.35 < 1 duong in: slicer can bat
#   "detect thin walls"/Arachne (mac dinh PrusaSlicer/Orca/Cura moi) de in duoc mep ben.
# CHI TIEU: than 45 x 34 +-0.3; 1 khoi kin; mep tren <= 0.4; dau thanh giua 2 tai tron.
"""]
L.append(f"_trong = {hinh(0, 40, -5)}")
L.append(f"_tai_trong = (cyl(5, 40, segs=64) | scale(1, 2, 1) | rot(0, 0, 10) | move(-6.6, 17, 0) | add(cyl(5, 40, segs=64) | scale(1, 2, 1) | rot(0, 0, -10) | move(6.6, 17, 0)) | align_z0(-5))")
parts = [hinh(1.0, H_THAN, 0)]
for i in range(N):
    d = 1.0 - (1.0-0.35)*(i+1)/N
    parts.append(hinh(d, LUOI/N + 0.01, H_THAN + i*LUOI/N - 0.005))
vanh = "(cyl(20, 1.6, segs=96) | add(cyl(9, 1.6, segs=64) | scale(1, 1.4, 1) | rot(0, 0, 10) | move(-6.6, 17, 0)) | add(cyl(9, 1.6, segs=64) | scale(1, 1.4, 1) | rot(0, 0, -10) | move(6.6, 17, 0)) | align_z0(0) | bevel(top_rim, 0.6))"
s = "khuon = " + parts[0] + "".join(f"\n  | add({p})" for p in parts[1:]) + f"\n  | add({vanh})\n  | cut(_trong)"
# dau tron: tru R1.42 tai (0,16) tru 2 tai, cao toi 15.9 (khong vuot mep luoi)
s += "\n  | add(cyl(1.42, 15.9, segs=48) | align_z0(0) | move(0, 16, 0) | cut(_tai_trong))"
s += '\n  | mat("pla", color=(0.78, 0.79, 0.81), roughness=0.5)'
L.append(s)
open(sys.argv[1] if len(sys.argv) > 1 else "khuon_banh_tho.forma", "w").write("\n".join(L) + "\n")
