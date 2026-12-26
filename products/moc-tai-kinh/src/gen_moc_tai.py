# MOC TAI KINH (kep BAM NGANG vao co hep duoi cang) — sinh src/<bien-the>/moc_tai_{phai,trai}.forma + work/<bien-the>/lap_kinh.forma
# TRAI/PHAI: x sau, y len, z ra ngoai (he thuan) = tai TRAI; tai phai la guong.
# TRUC: goc = canh duoi cang ngay dinh cho cong (dinh tai); x ra sau, y len, z ra xa dau (z 0 = mat ap dau = mat ap ban in).
# CHI TIEU: (1) bam vao/thao ra bang tay, khong oc keo; (2) khong tuot qua dau loe: long kep hep hon dau loe;
#   (3) khong co gi giua dinh tai va dau: kep nam sau dinh tai >= 12; (4) in nam khong support (gom nghieng 45 do); (5) luoi eps <= 2%.
import math, os
# ---- DANG CANG: do tren anh nguoi dung 2026-12-26 (px). TI LE: dau loe 101.1 px = 7.7 mm (nguoi dung DO 2026-12-26; khop tem Intel 18 mm: 7.6) ----
PX = 101.12/7.7
K_DAY = 3.0          # be day cang (nguoi dung do 2026-12-26: hep nhat 3)
ANH = [(400,862,950,43,49),(450,887,965,39.5,42),(500,912,980,37.5,36),(550,932,997,35.5,33),(600,952,1015,34.5,30),(650,972,1032,35,27),(700,990,1048,35,24),
       (750,1003,1058,32,25),(800,1013,1066,30,24.5),(870,1020,1072,28,26),(950,1020,1072,31,26),(1050,1003,1060,33,28.5),(1130,988,1045,35,27),(1200,972,1030,35.5,26),(1280,953,1012,36,25),(1350,935,995,35,25.5)]
DAU = [(840,345),(836.7,330),(845,295),(860,260),(872,246),(887,241),(905,243),(918,251),(929,273),(936,305),(941,340)]   # vien dau loe
_d = (0.2467, -0.9691); _u = (0.9691, 0.2467); _o = (1019.5, 880.0)
def mm(p): a, b = (p[0]-_o[0])/PX, (p[1]-_o[1])/PX; return a*_d[0]+b*_d[1], a*_u[0]+b*_u[1]
_c = [((l+r)/2, y) for y, l, r, _, _ in ANH]; LO, UP = [], []
for k, (x, y) in enumerate(_c):
    a, b = _c[max(k-1, 0)], _c[min(k+1, len(_c)-1)]; t = (b[0]-a[0], b[1]-a[1]); m = math.hypot(*t); n = (abs(t[1]/m), -t[0]/m if t[1] > 0 else t[0]/m)
    LO.append(mm((x-n[0]*ANH[k][3], y-n[1]*ANH[k][3]))); UP.append(mm((x+n[0]*ANH[k][4], y+n[1]*ANH[k][4])))
LO.reverse(); UP.reverse()                                    # tu truoc ra sau
CANG = LO + [mm(p) for p in DAU] + UP[::-1]
# duong tam + nua be cao theo s (mm, s=0 tai dinh cong), lam tron
_P = [((a[0]+b[0])/2, (a[1]+b[1])/2, math.dist(a, b)/2) for a, b in zip(LO, UP)]
for _ in range(2): _P = [_P[0]] + [tuple((_P[i-1][j]+2*_P[i][j]+_P[i+1][j])/4 for j in range(3)) for i in range(1, len(_P)-1)] + [_P[-1]]
_S = [0.0]
for a, b in zip(_P, _P[1:]): _S.append(_S[-1] + math.dist(a[:2], b[:2]))
_i0 = min(range(len(_P)), key=lambda i: abs(_P[i][0])); _s0 = _S[_i0] - _P[_i0][0]; _S = [s-_s0 for s in _S]
def P(s):   # Hermite
    k = max(0, min(len(_S)-2, next((i for i in range(len(_S)-1) if s <= _S[i+1]), len(_S)-2))); h = _S[k+1]-_S[k]; u = (s-_S[k])/h; r = []
    for j in range(3):
        g = lambda i: (_P[min(i+1, len(_P)-1)][j]-_P[max(i-1, 0)][j])/(_S[min(i+1, len(_P)-1)]-_S[max(i-1, 0)])
        r.append(_P[k][j]*(2*u**3-3*u*u+1) + h*g(k)*(u**3-2*u*u+u) + _P[k+1][j]*(3*u*u-2*u**3) + h*g(k+1)*(u**3-u*u))
    return r
def T(s): a, b = P(s-.2), P(s+.2); m = math.dist(a[:2], b[:2]); return (b[0]-a[0])/m, (b[1]-a[1])/m
def D(s, off):   # diem cach tam off (duong = phia tren), off tinh them nua be cao
    x, y, h = P(s); t = T(s); v = (h+abs(off))*(1 if off_sign(off) else -1); return x - t[1]*v, y + t[0]*v
def off_sign(o): return o >= 0 and not (o == 0 and str(o)[0] == '-')
# ---- KEP ----
G = 0.3; S0, S1 = 13.0, 35.0           # doan kep theo s
WL, WU = 1.8, 1.6; SAN = 1.3; GOM = 0.6; GU = 0.5
ZG = SAN + K_DAY + G; Z = round(ZG + 2*GOM, 2)
A0, A1, KH = 16.5, 31.0, 0.8           # luoi: goc, ngon, khe dau
y_u = GOM + GOM + GU - 2*G; LL = A1 - A0; eps = 1.5*WU*y_u/LL**2; Pn = Z*WU**2*2000*eps/(6*LL)
A, B, CX, CY = 12.0, 20.0, -1.9, -20.05   # elip chan vanh tai (GIA DINH), dinh cham canh duoi cang
f = lambda v: f"{v:.3f}"
def ex(p, z0, z1):
    q = []
    for a in p:
        if not q or math.dist(a, q[-1]) > 0.02: q.append(a)
    return f"extrude2d([{','.join(f'({f(a)},{f(b)})' for a, b in q)}], {f(z0)}, {f(z1)})"
def lin(a, b, n): return [a + (b-a)*i/n for i in range(n+1)]
def dai(s0, s1, o0, o1, z0, z1, n=30):   # dai doc cang: tu do lech o0(s) den o1(s) (lech co dau, tinh tu CANH cang; o = (phia, tri))
    def pt(s, o): x, y, h = P(s); t = T(s); v = o[0]*(h + (o[1](s) if callable(o[1]) else o[1])); return x - t[1]*v, y + t[0]*v
    S = lin(s0, s1, n); return ex([pt(s, o0) for s in S] + [pt(s, o1) for s in reversed(S)], z0, z1)
def smin(a, b, k): h = max(k-abs(a-b), 0)/k; return min(a, b) - h*h*k/4
def vien(t1, w0, w1, rb):
    """Mot duong vien lien: vo kep + moc + dau cau, noi bang hop tron (smooth union) -> khong go."""
    band = [(P(s), s) for s in lin(S0-4, S1+4, 90)]; e0, e1 = P(S0), P(S1); t0_, t1_ = T(S0), T(S1); hk = []
    for i in range(41):
        q = i/40; t = math.radians(38 + (t1-38)*q); nx, ny = math.cos(t)/A, math.sin(t)/B; m = math.hypot(nx, ny); r = (w0+(w1-w0)*q)/2
        hk.append((CX+A*math.cos(t)+r*nx/m, CY+B*math.sin(t)+r*ny/m, r))
    end = (CX+A*math.cos(t)+rb*nx/m, CY+B*math.sin(t)+rb*ny/m, rb)
    def F(x, y):
        d = 1e9
        for ((a, b, h), s) in band:
            tt = T_[s]; side = -(x-a)*tt[1] + (y-b)*tt[0]; v = math.hypot(x-a, y-b) - h - G - (WU if side > 0 else WL)
            if v < d: d = v
        c0 = (e0[0]-x)*t0_[0] + (e0[1]-y)*t0_[1]; c1 = (x-e1[0])*t1_[0] + (y-e1[1])*t1_[1]
        for c in (c0, c1): d = -smin(-d, -c, 1.6)
        h = min(math.hypot(x-a, y-b)-r for a, b, r in hk); h = smin(h, math.hypot(x-end[0], y-end[1])-rb, 2.0)
        return smin(d, h, 5.0)
    T_ = {s: T(s) for _, s in band}
    x0, y0, st = -6, -48, 0.4; nx_, ny_ = 135, 145; V = [[F(x0+i*st, y0+j*st) for i in range(nx_)] for j in range(ny_)]; seg = {}
    def cut(i, j, k, l): a, b = V[j][i], V[l][k]; u = a/(a-b); return (round(x0+(i+(k-i)*u)*st, 5), round(y0+(j+(l-j)*u)*st, 5))
    for j in range(ny_-1):
        for i in range(nx_-1):
            C = [(i, j), (i+1, j), (i+1, j+1), (i, j+1)]; pin, pout = None, None
            for q in range(4):
                a, b = C[q], C[(q+1) % 4]; va, vb = V[a[1]][a[0]] < 0, V[b[1]][b[0]] < 0
                if va != vb:
                    p = cut(*min(a, b), *max(a, b))
                    if va: pout = p
                    else: pin = p
            if pin: seg[pout] = pin
    p = max(seg, key=lambda q: q[0]); R = [p]; q = seg[p]
    while q != p: R.append(q); q = seg[q]
    assert len(R) == len(seg), "vien bi tach roi"
    for _ in range(3): R = [((R[i-1][0]+2*R[i][0]+R[(i+1) % len(R)][0])/4, (R[i-1][1]+2*R[i][1]+R[(i+1) % len(R)][1])/4) for i in range(len(R))]
    Q = [R[0]]
    for q in R[1:]:
        if math.dist(q, Q[-1]) >= 0.6: Q.append(q)
    if math.dist(Q[-1], Q[0]) < 0.4: Q.pop()
    ar = sum(a[0]*b[1]-b[0]*a[1] for a, b in zip(Q, Q[1:]+Q[:1])); return (Q if ar > 0 else Q[::-1]), end[1]-rb
def long_kep():
    """Long kep = MOT khoi loft (gom 45 do hai mep tren + gu ep o ngon luoi), roi xe luoi. (Cong tru nhieu lop mong -> luoi hong.)"""
    S = sorted(lin(S0-3, S1+3, 56) + [A1+.04, A1+.76]); sec = []
    for z, gm, gu in ((SAN, 0, 0), (SAN+GU, 0, GU), (ZG, 0, GU), (ZG+GOM, GOM, GU), (ZG+2*GOM, 0, GU), (Z+1, 0, GU)):
        lo, up = [], []
        for s in S:
            x, y, h = P(s); t = T(s); w = max(0, min(1, (s-(A1-6))/2.5)) * max(0, min(1, (A1+0.75-s)/0.7)); a, b = h+G-gm, h+G-(gm+gu)*w
            lo.append((x+t[1]*a, y-t[0]*a)); up.append((x-t[1]*b, y+t[0]*b))
        sec.append(f"({f(z)}, [{','.join(f'({f(a)},{f(b)})' for a, b in lo + up[::-1])}])")
    return (f"cut(loft([{', '.join(sec)}]))"
            f" | cut({dai(A0, A1+KH-.05, (1, G-1.23), (1, G+0.17), -1.37, SAN+0.07, 7)})"     # khe day duoi luoi (vat chan luoi 0.17: lop dau phinh khong dinh san)
            f" | cut({dai(A1, A1+KH, (1, G-1.31), (1, G+6), -1, Z+1, 7)})")                 # khe dau luoi
CP = '| mat("pla", color=(0.78, 0.79, 0.81), roughness=0.5)'
BT = {"moc-dai": (-40, 4.6, 3.4, 3.0, "om vong sau vanh tai"), "moc-ngan": (-8, 4.6, 3.6, 3.0, "chi chan sau vanh tai")}
if __name__ == "__main__":
    g = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
    print("be cao cang:", {s: round(2*P(s)[2], 2) for s in (0, S0, 20, A1, S1)}, "dau loe", round(math.dist(mm((840,345)), mm((941,340))), 1), "s dau", round(mm((887,241))[0], 1))
    for k, (t1, w0, w1, rb, mo) in BT.items():
        v, thap = vien(t1, w0, w1, rb); e = f"({ex(v, 0, Z)} | bevel(top_rim, 0.7, segs=3) | bevel(bottom_rim, 0.7)) | {long_kep()}"
        hd = (f'units("mm")\n# MOC TAI KINH / {k}: {mo}. SINH TU src/gen_moc_tai.py.\n# Dang cang do tren anh, ti le theo dau loe 7.7 (do); be day {K_DAY} (do). Khe {G}/phia.\n'
              f'# Luoi dai {LL} day {WU}, uon {y_u:.2f} mm khi bam: eps {eps*100:.2f}% (<= 2%), ~{Pn:.1f} N. IN: nam nhu file, khong support.\n')
        for b, m in (("trai", ""), ("phai", " | scale(1, -1, 1)")): open(f"{g}/src/{k}/moc_tai_{b}.forma", "w").write(hd + f"moc_tai_{b} = {e}{m} {CP}\n")
        tai = [(CX+(A-.3)*math.cos(math.radians(q*6)), CY+(B-.3)*math.sin(math.radians(q*6))) for q in range(60)]
        open(f"{g}/work/{k}/lap_kinh.forma", "w").write(hd + f"moc_tai = {e} {CP}\n"
            + f'cang_kinh = {ex(CANG, SAN+.1, SAN+.1+K_DAY)} | mat("kinh", color=(0.15,0.17,0.17), roughness=0.4)\n'
            + f'chan_tai_minh_hoa = {ex(tai, 0.3, Z-0.3)} | mat("da", color=(0.93,0.72,0.6), roughness=0.8)\n')
        print(k, f"eps {eps*100:.2f}% ep {Pn:.1f} N, thap nhat {thap:.1f}, Z {Z}")
