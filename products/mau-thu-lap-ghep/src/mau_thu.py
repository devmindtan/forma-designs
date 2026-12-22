# MAU IN THU LAP GHEP — thiet ke ROI chi de thu, khong thuoc phien ban san pham nao (nguoi dung 2026-12-22).
# Nhom 2 lay hinh hoc khop tu products/robot-nhen/src/gen_nhen.py HIEN TAI (doc khi chay, khong sua file do).
#   python3 mau_thu.py <thu_muc_ra>   -> moi mau 1 file .forma, da xoay huong in (mat phang xuong, z >= 0)
# Nhom 1 — mau chung (khong phai chi tiet robot):
#   mau_hoc_servo : 4 vong om than SG90, khe moi phia 0.2 / 0.3 / 0.4 / 0.5 (so 2..5 = khe x10). Ban robot dung 0.4.
#   mau_then_hoa  : 5 moay-o lo then hoa 21 rang, module 0.219..0.239 (so 1..5). Ban robot dung 0.229 (so 3).
#   mau_lo_vit    : lo moi M2.5 O1.9/2.0/2.1/2.2 sau 10 (hang tren, robot dung 2.1) + lo thong M3 O3.2/3.4/3.6 (hang duoi, robot 3.6).
# Nhom 2 — cat THAT tu khop robot-nhen (cung hinh hoc, chi cat bot):
#   khop_hong  : doan ga hong om servo dui (hoc servo + lo vit tai + lo M3 quay).
#   khop_goi   : doan dui om servo goi + cau noi co lo moi M2.5.
#   ma_dui     : ma truoc dui nguyen chiec (then hoa + 2 lo vit) — lap voi khop_goi de thu vit M2.5 x 12.
#   khop_cang  : dau cang chan (2 ma + cau noi co lo moi) ; ma_cang nguyen chiec.
import os, sys, runpy
here = os.path.dirname(os.path.abspath(__file__))
nhen = os.path.join(here, '..', '..', 'robot-nhen', 'src')
out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, '..', 'work', 'in', 'forma')
os.makedirs(out, exist_ok=True)
sys.argv = ['gen_nhen.py', os.path.join(out, '_tam.forma')]
G = runpy.run_path(os.path.join(nhen, 'gen_nhen.py'))
os.remove(os.path.join(out, '_tam.forma'))
SL, SW, f, box2 = G['SL'], G['SW'], G['f'], G['box2']
MAT = 'mat("pla", color=(0.78, 0.79, 0.81), roughness=0.5)'

def so(t, x, y, z, s=5):
    return f'add(text3d("{t}", size={s}, depth=0.8) | move({f(x)}, {f(y)}, {f(z-0.1)}))'

M = {}
# --- mau_hoc_servo: vong cao 7, thanh 1.6, tren 1 thanh day 1.6
L = []; x = 0
for i, c in enumerate((0.2, 0.3, 0.4, 0.5)):
    w, d = SL + 2*c, SW + 2*c
    L.append(f"add(box({f(w+3.2)}, {f(d+3.2)}, 7) | move({f(x)}, 0, 3.5) | cut(box({f(w)}, {f(d)}, 20) | move({f(x)}, 0, 0)) | {so(i+2, x-2, -SW/2-1.6-6.4, 1.6)})")
    x += w + 3.2 + 3
M['mau_hoc_servo'] = f"box({f(x-3)}, 10, 1.6) | move({f((x-3)/2 - (SL+4)/2 - 0.8)}, {f(-SW/2-1.6-4)}, 0.8) | " + " | ".join(L)
# --- mau_then_hoa: moay-o O11 cao 6 (giong hub ban robot), lo then hoa xuyen
L = []
for i, m in enumerate((0.219, 0.224, 0.229, 0.234, 0.239)):
    x = i*14
    L.append(f"add(cyl(5.5, 6, segs=48) | align_z0(0) | move({x}, 0, 0) | cut(gear(teeth=21, module={m}, h=20) | move({x}, 0, 0)) | {so(i+1, x-1.8, -13.5, 1.6)})")
M['mau_then_hoa'] = f"box(62, 12, 1.6) | move(28, -10, 0.8) | " + " | ".join(L)
# --- mau_lo_vit: khoi 44 x 16 x 10
e = "box(44, 18, 10) | move(22, 9, 5)"
for i, dd in enumerate((1.9, 2.0, 2.1, 2.2)):
    e += f" | cut(cyl({dd/2}, 10.2, segs=24) | align_z0(0.0) | move({6+i*10}, 13, 0)) "
for i, dd in enumerate((3.2, 3.4, 3.6)):
    e += f" | cut(cyl({dd/2}, 12, segs=24) | align_z0(-1) | move({8+i*14}, 5, 0)) "
M['mau_lo_vit'] = e

# --- cat that tu chan (tu the 0/0 de truc thang hang)
P = G['leg_parts'](0.0, 0.0)
XF, ZF, LF, YP, YC, YT, YF = (G[k] for k in ('XF', 'ZF', 'LF', 'YP', 'YC', 'YT', 'YF'))
def cat(name, lo, hi, rot):
    """intersect voi hop lo..hi, doi tam hop ve goc, xoay huong in, dat mat duoi z=0."""
    cx, cy, cz = [(a+b)/2 for a, b in zip(lo, hi)]
    return f"({P[name][0]}) | intersect({box2(lo, hi)}) | move({f(-cx)}, {f(-cy)}, {f(-cz)}) | {rot}"
M['khop_hong'] = cat('ga_hong', (XF-16, -60, ZF-22), (XF+30, 60, ZF+14), "rot(-90, 0, 0)")
M['khop_goi'] = cat('dui', (XF+22, YP-30, ZF-25), (XF+LF+25, YP+0.01, ZF+25), "rot(-90, 0, 0)")
M['ma_dui'] = f"({P['ma_dui'][0]}) | rot(-90, 0, 0)"
M['khop_cang'] = cat('cang_chan', (XF+LF-25, -30, ZF-45), (XF+LF+25, 25, ZF+25), "rot(90, 0, 0)")
M['ma_cang'] = f"({P['ma_cang'][0]}) | rot(90, 0, 0)"

for k, e in M.items():
    open(os.path.join(out, f"{k}.forma"), 'w').write(f"# mau thu robot-nhen — {k} (sinh tu mau_thu.py)\n{k} = ({e}) | align_z0(0) | {MAT}\n")
# Canh tong (viewer hien): src/mau_thu.forma — cac mau xep luoi 4 cot, khong xoay lai
L = ["# MAU THU LAP GHEP — canh tong sinh tu mau_thu.py (moi mau o huong in)."]
import struct
def bbox(k):   # hop bao tu STL da xuat (work/in/stl/<k>.stl); chua co -> 0..60
    st = os.path.join(here, '..', 'work', 'in', 'stl', k + '.stl')
    if not os.path.exists(st): return (0, 0), (60, 60)
    d = open(st, 'rb').read(); n = struct.unpack('<I', d[80:84])[0]
    xs, ys = [], []
    for i in range(n):
        v = struct.unpack('<12f', d[84+50*i:84+50*i+48])
        xs += v[3::3]; ys += v[4::3]
    return (min(xs), min(ys)), (max(xs), max(ys))
cx = cy = rh = 0
for k, e in M.items():
    (x0, y0), (x1, y1) = bbox(k)
    if cx + (x1 - x0) > 230: cx, cy, rh = 0, cy - rh - 15, 0
    L.append(f"{k} = ({e}) | align_z0(0) | move({f(cx - x0)}, {f(cy - y1)}, 0) | {MAT}")
    cx += x1 - x0 + 15; rh = max(rh, y1 - y0)
open(os.path.join(here, 'mau_thu.forma'), 'w').write("\n".join(L) + "\n")
print(" ".join(M))
