"""Sinh vong xich (36 mat/ben) quanh banh sao, 3 banh ti, banh dan -> dong lap rap cho work/xe.tail.
Chot nam tren bao loi cac vong tron (tam banh, ban kinh = khoang cach tam banh -> tam chot), dat chot theo day cung buoc 10.
Dung: python3 gen_xich.py --ti 38 66 98 --off 58.18 [--dan 128.35 | tu giai cho kin vong]"""
import math, argparse

P = 10.0           # buoc xich (ghi de bang --buoc)
N = 36             # so mat/ben
R_SAO = 16.18      # tam sao -> tam chot (buoc / (2 sin 18))
R_DAN = 16.18
R_TI = 12.5        # tam banh ti (z 19.5) -> tam chot (z 7)
SAO = (0.0, 31.0); DAN_Z = 35.0; TI_Z = 19.5  # ghi de bang --ti_z

def hull_path(ti, dan_x):
    C = [((x, TI_Z), R_TI) for x in ti] + [((dan_x, DAN_Z), R_DAN), (SAO, R_SAO)]
    C = [C[0], C[-3], C[-2], C[-1]]  # banh ti dau, cuoi (giua nam tren duong thang), dan, sao
    segs = []
    n = len(C); tang = []
    for i in range(n):
        (c1, r1), (c2, r2) = C[i], C[(i + 1) % n]
        dx, dz = c2[0] - c1[0], c2[1] - c1[1]; L = math.hypot(dx, dz); ux, uz = dx / L, dz / L
        px, pz = uz, -ux; a = (r1 - r2) / L; b = math.sqrt(1 - a * a)
        nx, nz = a * ux + b * px, a * uz + b * pz
        tang.append(((c1[0] + r1 * nx, c1[1] + r1 * nz), (c2[0] + r2 * nx, c2[1] + r2 * nz), math.atan2(nz, nx)))
    pts = []
    for i in range(n):
        t_in = tang[i - 1]; t_out = tang[i]; (c, r) = C[i]
        a0, a1 = t_in[2], t_out[2]
        while a1 < a0: a1 += 2 * math.pi
        k = max(2, int((a1 - a0) * r / 0.02))
        pts += [(c[0] + r * math.cos(a0 + (a1 - a0) * j / k), c[1] + r * math.sin(a0 + (a1 - a0) * j / k)) for j in range(k)]
        (p0, p1, _) = t_out; L = math.dist(p0, p1); k = max(2, int(L / 0.02))
        pts += [(p0[0] + (p1[0] - p0[0]) * j / k, p0[1] + (p1[1] - p0[1]) * j / k) for j in range(k)]
    return pts

def walk(pts, start, n):
    # bat dau tai diem gan 'start' nhat, di theo chieu duong, moi buoc day cung = P
    i0 = min(range(len(pts)), key=lambda i: math.dist(pts[i], start))
    out = [pts[i0]]; i = i0; m = len(pts)
    for _ in range(n - 1):
        cur = out[-1]; j = i
        while True:
            j = (j + 1) % m
            if math.dist(pts[j], cur) >= P: break
        a, b = pts[j - 1], pts[j]; lo, hi = 0.0, 1.0
        for _ in range(40):
            t = (lo + hi) / 2; q = (a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t)
            lo, hi = (t, hi) if math.dist(q, cur) < P else (lo, t)
        out.append(q); i = j
    return out

def gen(ti, dan_x):
    pts = hull_path(ti, dan_x)
    pins = walk(pts, (ti[-1], 7.0), N)
    return pins, math.dist(pins[-1], pins[0]) - P

def solve(ti, lo=124, hi=140):
    f = lambda x: gen(ti, x)[1]
    flo = f(lo)
    for _ in range(50):
        mid = (lo + hi) / 2; fm = f(mid)
        if (fm > 0) == (flo > 0): lo, flo = mid, fm
        else: hi = mid
    return (lo + hi) / 2

def tail(ti, dan_x, off, pins):
    L = []
    ang = [math.degrees(math.atan2(pins[(i + 1) % N][1] - p[1], pins[(i + 1) % N][0] - p[0])) for i, p in enumerate(pins)]
    for i, (p, a) in enumerate(zip(pins, ang)):
        L.append(f"pm{i} = mat_xich | move(0, -4.5, 2) | rot(0,0,{a:.3f}) | move({p[0]:.3f}, {p[1]:.3f}, 0) | rot(90,0,0) | move(0, {off}, 0)")
    q = [(-pins[N - 1 - i][0], pins[N - 1 - i][1]) for i in range(N)]
    for i, p in enumerate(q):
        nx = q[(i + 1) % N]; a = math.degrees(math.atan2(nx[1] - p[1], nx[0] - p[0]))
        L.append(f"tm{i} = mat_xich | move(0, -4.5, 2) | rot(0,0,{a:.3f}) | move({p[0]:.3f}, {p[1]:.3f}, 0) | rot(90,0,0) | rot(0,0,180) | move(0, -{off}, 0)")
    sp = [p for p in pins if abs(math.dist(p, SAO) - R_SAO) < 0.05]
    ph = math.degrees(math.atan2(sp[0][1] - SAO[1], sp[0][0] - SAO[0])) % 36
    L.append(f"pw0 = banh_sao | rot(0,0,{ph + 108:.3f}) | move(0, 31, 0) | rot(90,0,0) | move(0, {off}, 0)")
    for k, x in enumerate(ti, 1):
        L.append(f"pw{k} = banh_do | move({x}, {TI_Z}, 0) | rot(90,0,0) | move(0, {off}, 0)")
    L.append(f"pw4 = banh_dan | move({dan_x:.2f}, 35, 0) | rot(90,0,0) | move(0, {off}, 0)")
    L.append(f"tw0 = banh_sao | rot(0,0,{180 - (ph + 108):.3f}) | move(0, 31, 0) | rot(90,0,0) | rot(0,0,180) | move(0, -{off}, 0)")
    for k, x in enumerate(ti, 1):
        L.append(f"tw{k} = banh_do | move({-x}, {TI_Z}, 0) | rot(90,0,0) | rot(0,0,180) | move(0, -{off}, 0)")
    L.append(f"tw4 = banh_dan | move({-dan_x:.2f}, 35, 0) | rot(90,0,0) | rot(0,0,180) | move(0, -{off}, 0)")
    return "\n".join(L)

if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--ti", type=float, nargs=3, default=[32, 65, 98])
    ap.add_argument("--dan", type=float); ap.add_argument("--buoc", type=float, default=10.0); ap.add_argument("--ti_z", type=float, default=19.5); ap.add_argument("--off", default="55.18"); ap.add_argument("--check", action="store_true")
    a = ap.parse_args(); P = a.buoc; TI_Z = a.ti_z
    dan = a.dan if a.dan else solve(a.ti)
    pins, err = gen(a.ti, dan)
    if a.check:
        print(f"dan_x={dan:.3f} closure_err={err:.4f}"); [print(f"{i} {p[0]:.3f} {p[1]:.3f}") for i, p in enumerate(pins[:3])]
    else:
        print(tail(a.ti, dan, a.off, pins))
