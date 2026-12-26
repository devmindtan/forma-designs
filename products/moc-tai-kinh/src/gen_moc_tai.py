# MOC TAI KINH — sinh bien dang. Chay: python3 gen_moc_tai.py  -> src/<bien-the>/moc_tai.forma + work/<bien-the>/lap_*.forma
# TRUC: x = ra sau dau, y = len, z = be day (z 0 = mat ap ban in). Ong lua vao DUOI cang kinh, moc om chan vanh tai.
# CHI TIEU: (1) lua vao/rut ra bang tay, khong oc, khong keo; (2) khong vat gi nam giua tai va dau: ong nam SAU dinh tai;
#   (3) canh cham da deu bo/vat 0.8, mieng ong khong co mep sac; (4) in nam, khong support; (5) luoi giu uon eps <= 2%.
import math, os
# ---- GIA DINH, cho anh + so do that cua nguoi dung ----
CAO, DAY_ = 6.0, 3.0      # duoi cang kinh: cao x day
G = 0.3                   # khe lap moi phia
A, B = 12.0, 20.0         # elip chan vanh tai: nua ngang, nua doc
# ---- ong ----
L, W, WT, WZ = 22.0, 1.6, 1.8, 1.3        # dai, thanh duoi, luoi/thanh tren, 2 ma ben
H, TZ = CAO + 2*G, DAY_ + 2*G; Z = TZ + 2*WZ
X0, X1, KH = 3.5, 17.0, 0.8               # luoi: goc, ngon, khe dau
GU = 1.3                                  # gu giu; uon khi lap y = CAO - (H - GU)
y_uon = CAO - (H - GU); eps = 1.5*WT*y_uon/(X1-X0)**2
Pn = Z*WT**2*2000*eps/(6*(X1-X0))         # E PETG ~2000 MPa
f = lambda v: f"{v:.3f}"
def ex(p, z0=0, z1=Z): return f"extrude2d([{','.join(f'({f(a)},{f(b)})' for a, b in p)}], {f(z0)}, {f(z1)})"
def box(x0, x1, y0, y1, z0, z1): return f"box({f(x1-x0)}, {f(y1-y0)}, {f(z1-z0)}) | move({f((x0+x1)/2)}, {f((y0+y1)/2)}, {f((z0+z1)/2)})"
BO = "bevel(top_rim, 0.8, segs=4) | bevel(bottom_rim, 0.8)"   # tren bo tron, duoi vat 45 do (mat ap ban in)
def vien(t0, t1, w0, w1, rb):
    """MOT duong vien lien: ong + moc + dau cau (khong ghep khoi -> khong go). Canh trong bam elip chan tai; dau cau chi phinh RA NGOAI."""
    cx, cy = -A/2, -B; n = 40; I, O = [], []
    for k in range(n+1):
        s = k/n; t = math.radians(t0 + (t1-t0)*s)
        x, y = cx + A*math.cos(t), cy + B*math.sin(t); nx, ny = math.cos(t)/A, math.sin(t)/B; m = math.hypot(nx, ny); nx, ny = nx/m, ny/m
        w = w1 + (w0-w1)*(1-s); I.append((x, y)); O.append((x + w*nx, y + w*ny))
    c = (x + rb*nx, y + rb*ny); a = math.atan2(-ny, -nx)          # tam dau cau, tiep xuc canh trong
    cau = [(c[0] + rb*math.cos(a + math.radians(q)), c[1] + rb*math.sin(a + math.radians(q))) for q in range(8, 226, 8)]
    O = [p for p in O[::-1] if math.dist(p, c) > rb + 0.8 and p[1] < -W - 4.5]
    (x0, y0), (x1, y1) = O[-2], O[-1]; xc = x1 + (x1-x0)*(-W-y1)/(y1-y0); xr = xc + 5.0   # bo lom noi vao day ong
    bo = [((1-u)**2*x1 + 2*u*(1-u)*xc + u*u*xr, (1-u)**2*y1 + (2*u*(1-u) + u*u)*-W) for u in (q/10 for q in range(1, 11))]
    r = 2.0; g_ = lambda x, y, a0: [(x + r*math.cos(math.radians(a0+15*q)), y + r*math.sin(math.radians(a0+15*q))) for q in range(7)]
    P = g_(L-r, -W+r, 270) + g_(L-r, H+WT-r, 0) + g_(r, H+WT-r, 90) + I + cau + O + bo
    Q = []
    for q in P:
        if not Q or math.dist(q, Q[-1]) > 0.35: Q.append(q)
    return f"({ex(Q)} | {BO})", (c[0], c[1]-rb)
def cat():
    zi0, zi1 = WZ, WZ + TZ
    # long ong; cua so quanh luoi (2 ma ben chi cao toi 4.7); khe dau luoi; loe mieng truoc
    return (f"cut({box(-1, L+1, 0, H, zi0, zi1)}) | cut({box(X0, X1+KH, H-1.9, H, -1, Z+1)}) | cut({box(X1, X1+KH, H-1, H+WT+1, -1, Z+1)})"
            )   # mieng khong loe: thanh mieng con 0.5 phang, khong thanh mep sac ap da
gu = ex([(X1-6.5, H+0.02), (X1-2.2, H-GU), (X1-0.8, H-GU), (X1, H-GU+0.8), (X1, H+0.02)])   # gu doc thoai o phia lap vao
CP = '| mat("pla", color=(0.78, 0.79, 0.81), roughness=0.5)'
BT = {"moc-dai": (60, -38, 5.2, 3.2, 3.0, "om vong sau vanh tai"), "moc-ngan": (60, 0, 5.0, 3.4, 3.0, "chi chan sau dinh tai")}
if __name__ == "__main__":
    g = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
    for k, (t0, t1, w0, w1, rb, mo) in BT.items():
        e, d = vien(t0, t1, w0, w1, rb)
        ct = f"moc_tai = {e} | {cat()} | add({gu}) {CP}"
        hd = (f'units("mm")\n# MOC TAI KINH / {k}: {mo}. SINH TU src/gen_moc_tai.py.\n# GIA DINH duoi cang kinh {CAO} x {DAY_} mm (chua do), khe {G}/phia -> long ong {H:.1f} x {TZ:.1f}.\n'
              f'# Luoi giu dai {X1-X0} day {WT}, uon {y_uon:.2f} mm: eps = {eps*100:.2f}% (<= 2%), ep ~{Pn:.1f} N.\n# IN: nam nhu file, khong support; 1 file x 2 (doi xung, dung ca trai va phai). Tut duoi cang {-d[1]:.0f} mm.\n')
        open(f"{g}/src/{k}/moc_tai.forma", "w").write(hd + ct + "\n")
        tai = "[" + ",".join(f"({f(-A/2 + (A-.3)*math.cos(math.radians(q*6)))},{f(-B + (B-.3)*math.sin(math.radians(q*6)))})" for q in range(60)) + "]"
        open(f"{g}/work/{k}/lap_kinh.forma", "w").write(hd + ct + "\n"
            + f'cang_kinh = {box(-55, 30, 0, CAO, WZ+G, WZ+G+DAY_)} | bevel(all, 0.8) | mat("kinh", color=(0.12,0.12,0.14), roughness=0.4)\n'
            + f'chan_tai_minh_hoa = extrude2d({tai}, 0.3, {f(Z-0.3)}) | mat("da", color=(0.93,0.72,0.6), roughness=0.8)\n')
        print(k, f"eps {eps*100:.2f}% ep {Pn:.1f}N dau moc x {d[0]:.1f} thap {d[1]:.1f} Z {Z:.1f}")
