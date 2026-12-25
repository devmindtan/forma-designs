# Sinh anh tach roi dang luoi (nhin tu tren), moi chi tiet in mot so — tu cac file in da xoay huong in. Chay: python3 tach_roi.py <thu_muc_forma_in> <ra.forma>
import sys, os, struct
def tam(stl):   # tam hop bao xy tu STL nhi phan cung ten
    b = open(stl, 'rb').read(); n = struct.unpack('<I', b[80:84])[0]; xs, ys = [], []
    for i in range(n):
        for j in range(3):
            x, y, _ = struct.unpack('<3f', b[84+i*50+12+j*12:84+i*50+24+j*12]); xs.append(x); ys.append(y)
    return (min(xs)+max(xs))/2, (min(ys)+max(ys))/2
d, out = sys.argv[1], sys.argv[2]
ORD = ["than", "nap_vom", "san_mach", "san_pin", "mat_to", "mat_nho", "ga_hong_trai", "ga_hong_phai", "dui_trai", "dui_phai", "ma_dui_trai", "ma_dui_phai", "cang_chan_trai", "cang_chan_phai", "ma_cang_trai", "ma_cang_phai", "dem_chan_trai", "dem_chan_phai", "kep_day", "ma_dui_sau"]
L, x, y, rowh = [], 0.0, 0.0, 0.0
W = {"than": 120, "nap_vom": 120, "san_mach": 115, "san_pin": 115}
for i, k in enumerate(ORD):
    e = open(os.path.join(d, f"robot_nhen_{k}.forma")).read().split(" = ", 1)[1].strip()
    w = W.get(k, 95); c = tam(os.path.join(d, '..', 'stl', f'robot_nhen_{k}.stl'))
    if x + w > 480: x, y = 0.0, y - rowh - 25; rowh = 0
    col = "(0.78, 0.79, 0.81)" if i % 2 == 0 else "(0.55, 0.57, 0.6)"
    L.append(f"p{i+1} = ({e}) | move({x + w/2 - c[0]:.1f}, {y - c[1]:.1f}, 0) | mat(\"m{i%2}\", color={col}, roughness=0.5)")
    L.append(f"so{i+1} = text3d(\"{i+1}\", size=12, depth=2) | move({x + 2:.1f}, {y + w/2 + 4:.1f}, 0) | mat(\"so\", color=(0.8,0.15,0.1), roughness=0.5)")
    x += w + 15; rowh = max(rowh, w)
open(out, "w").write("\n".join(L) + "\n")
print("\n".join(f"{i+1}. {k}" for i, k in enumerate(ORD)))
