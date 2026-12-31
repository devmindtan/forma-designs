# THAP HOP XOAY — sinh cac chi tiet + canh lap rap. Dung: python3 gen_thap.py <ra.forma> [th1 th2] [ro]  |  import de lay dict P()
# CO CAU: hop i quay quanh CHOT P (co dinh o san duoi); san tren quay quanh truc giua, chot Q cua no chay trong RANH thang tren vanh hop -> day hop xoe ra.
#   Bon hop cung quay mot goc nen hai hop ke nhau chi TINH TIEN so voi nhau -> khong cha nhau neu tan(phi/2) <= (py-px)/(py+px).
#   Het hanh trinh: chot Q gan vuong goc voi ranh -> hop tu khoa o vi tri mo; dau ranh la chan dung (ca dong lan mo).
# CHI TIEU: (1) 0 va cham suot hanh trinh; (2) moi khe lap >= 0.3/phia; (3) khong chi tiet nao can support; (4) kin, 1 khoi; (5) thanh >= 1.6;
#   (6) mo >= 40 do (thuc te 44.8 / 40.5); (7) nhac ca thap khong roi ra (truc giua + 1 vit M3); (8) 4 hop moi tang GIONG HET nhau.
# TRUC: z len, z=0 mat ban. Don vi mm. In PETG.
import math, sys
G = 0.35                      # nua khe giua hai hop ke
TH1, TH2 = 36.0, 29.0         # goc xoay san khi mo het: tang 1 / tang 2 (tang 2 ngan hon de dau ranh khong an vao vach om cot)
ZB1, ZT1 = 4.0, 67.0          # san tang 1 / day san_2
ZB2, ZT2 = 71.0, 126.0
KHE = 0.8                     # vanh hop -> san tren
ZD = 130.0                    # mat san_3
P1, P2, Q2 = (6.5, 72.0), (6.5, 55.0), (6.5, 41.0)
RP, RQ, KP, KQ = 3.5, 3.0, 0.4, 0.45       # chot quay / chot day / khe
RC, RT, KT = 18.0, 8.0, 0.4                # cot, truc, khe truc
W0, S1, H1 = 84.0, 4.65, (ZT1-KHE-ZB1)/5   # tang 1: 5 bac; tang 2: 4 bac  (9 bac nhu thap 9 tang)
W2, S2, H2 = 61.5, 3.7, (ZT2-KHE-ZB2)/4
f = lambda v: f"{v:.3f}".rstrip('0').rstrip('.') if abs(v) > 5e-4 else '0'
pts = lambda p: '[' + ','.join(f"({f(x)},{f(y)})" for x, y in p) + ']'
ex = lambda p, a, b: f"extrude2d({pts(p)}, {f(a)}, {f(b)})"
def cyl(r, z0, z1, x=0, y=0, n=64): return f"(cyl({f(r)}, {f(z1-z0)}, segs={n}) | move({f(x)},{f(y)},{f((z0+z1)/2)}))"
def non(r0, r1, z0, z1, x=0, y=0, n=64): return f"(cone({f(r0)}, {f(r1)}, {f(z1-z0)}, segs={n}) | move({f(x)},{f(y)},{f((z0+z1)/2)}))"
def bx(x0, x1, y0, y1, z0, z1): return ex([(x0,y0),(x1,y0),(x1,y1),(x0,y1)], z0, z1)
quay = lambda p, a: (p[0]*math.cos(a)-p[1]*math.sin(a), p[0]*math.sin(a)+p[1]*math.cos(a))
# ---- DANG NGOAI: moi khoi = GIAO cua hai khoi dun thang (mat cat (x,z) dun theo y  x  mat cat (y,z) dun theo x) -> canh sac, mat phang.
# (KHONG dung loft cho dang co goc lom: Forma chia lai diem theo chieu dai vien -> nhoe canh.)
BAC = lambda H: [(0,0),(1.6,0),(1.6,1.1),(H-4.2,2.1),(H-2.5,.4),(H-.5,.4),(H,.9)]     # (z, lui) cua mot bac: chan, tuong nghieng, gom 45 do, mep vat
XC, XL, NC = 11.0, 15.0, ((9.0, 0.0), (4.0, 4.0), (0.0, 9.0))      # bac thang | lan can | khac goc (lui x, lui y)
def thang(z): return 87.2 - 35.0*(z-ZB1)/122.0                     # duong doc cau thang, lien mach ca thap
def dy_(p, y0, y1): return f"(extrude2d({pts(p)}, {f(-y1)}, {f(-y0)}) | rot(90,0,0))"          # mat cat (x,z), dun theo y
def dx_(p, x0, x1): return f"(extrude2d({pts(p)}, {f(x0)}, {f(x1)}) | rot(90,0,0) | rot(0,0,90))"   # mat cat (y,z), dun theo x
def ban(R, lui, x0): return [(x0, R[0][0])] + [(w-lui, z) for z, w in R] + [(x0, R[-1][0])]          # R = [(z, nua rong)]: nua phai
def doi(R, lui): return [(-(w-lui), z) for z, w in reversed(R)] + [(w-lui, z) for z, w in R]           # doi xung hai ben
def goc4(R, x0, nc=NC): return ' | add('.join(f"({dy_(ban(R, a, x0), x0-1, 200)} | intersect({dx_(ban(R, b, x0), x0-1, 200)}))" for a, b in nc) + ')'*(len(nc)-1)
def khoi(R, nc=NC): return ' | add('.join(f"({dy_(doi(R, a), -200, 200)} | intersect({dx_(doi(R, b), -200, 200)}))" for a, b in nc) + ')'*(len(nc)-1)
def san(z0, z1, w):            # san: vat 0.6 hai mep, co them bac thang ra 4 phia
    v = lambda h: [(z0, h-.6), (z0+.6, h), (z1-.6, h), (z1, h-.6)]; y = thang(z1)
    r = khoi(v(w))
    for h, x in ((y, XC+.3), (y+1.2, XL)):
        t = f"({dy_(doi(v(x), 0), -200, 200)} | intersect({dx_(doi(v(h), 0), -200, 200)}))"; r += f" | add({t}) | add({t} | rot(0,0,90))"
        if h > y: r += f" | cut({dy_(doi([(z0-1, XC), (z1+1, XC)], 0), y, 200)} | radial(4, r=0, axis=z))"
    return r
LONG = {}
def hop(z0, W, S, H, nb, P, Q0, n):
    z1 = z0+nb*H; R = [(z0+i*H+t, W-i*S-l) for i in range(nb) for t, l in BAC(H)]
    r = goc4(R, G)
    # o tuong lom 0.9 song song mat nghieng
    for i in range(nb):
        w = W-i*S; zi = z0+i*H; t0, l0, t1, l1 = 1.6, 1.1, H-4.2, 2.1; dg = (l1-l0)/(t1-t0); u0, u1 = t0+.9, t1-.55
        oc = [(w-l0-dg*(u0-t0)-.9, zi+u0), (w+1, zi+u0), (w+1, zi+u1+.9), (w-l0-dg*(u1+.9-t0)+.0, zi+u1+.9), (w-l0-dg*(u1-t0)-.9, zi+u1)]
        a, b = XL+2.2, w-NC[0][0]-l1-2.0; o = (b-a-2.2*(n-1))/n
        for k in range(n): x = a+k*(o+2.2); r += f" | cut({dx_(oc, x, x+o)}) | cut({dy_(oc, x, x+o)})"
        a, b = w-NC[0][0]-l0+1.0, w-NC[1][0]-l1-1.4                        # o nho o khac goc
        oc = [(y-NC[1][1], z) for y, z in oc]; r += f" | cut({dx_(oc, a, b)}) | cut({dy_(oc, a, b)})"
    nr = 4*nb; hr = (z1-z0)/nr; bt = [(G, z0)]                                # bac thang + lan can
    for j in range(nr): y = thang(z0+j*hr)-.6; bt += [(y, z0+j*hr), (y, z0+(j+1)*hr)]
    lc = [(G, z0), (thang(z0)+1.2, z0), (thang(z1)+1.2, z1), (G, z1)]
    r += ''.join(f" | add({q(p, x, y)})" for q in (dx_, dy_) for p, x, y in ((bt+[(G, z1)], G, XC+.5), (lc, XC, XL)))
    r += f" | cut({cyl(RC+1.6, z0-1, z1+1, n=96)})"
    # long hop: thanh ngoai >= 1.9 (do vuong goc truc), vach giua 2.0, day 3.0, mep day vat mang
    k = -S/H; c0 = min(w-(.9 if 1.7 < (z-z0) % H < H-4 else 0)-k*z for z, w in R)
    c0 = min(c0, min(W-i*S-2.1-.9-k*(z0+i*H+H-4.2) for i in range(nb)), min(W-i*S-1.1-.9-k*(z0+i*H+1.6) for i in range(nb)))
    y = lambda z: c0+k*z-1.9; ZF = z0+3.0; a0 = G+2.0; L = [(ZF, 3.6), (ZF+.5, 2.2), (ZF+1.6, .9), (ZF+3.6, 0), (z1+1, 0)]
    pr = [(a0+t, z) for z, t in reversed(L)] + [(y(z)-t, z) for z, t in L]
    vg = [(0, ZF), ((2*y(ZF)-12-3)/math.sqrt(2), ZF), ((2*y(ZF+3.6)-12)/math.sqrt(2), ZF+3.6), ((2*y(z1+1)-12)/math.sqrt(2), z1+1), (0, z1+1)]
    cav = (f"{dy_(pr, 0, 200)} | intersect({dx_(pr, 0, 200)}) | intersect({dx_(vg, -200, 200)} | rot(0,0,-45))"
           f" | cut({cyl(RC+3.6, z0, z1+2, n=96)}) | cut({non(RC+7.2, RC+3.6, ZF-.01, ZF+3.6, n=96)})")
    # goi chot P + ranh chot Q (gia nghieng 45 do, day ranh kin)
    r0, r1 = math.dist(P, Q0), math.hypot(*[a-b for a, b in zip(quay(Q0, -math.radians(TH1 if nb == 5 else TH2)), P)])
    ya, yb_ = P[1]-r0, P[1]-r1; xe = P[0]+RQ+KQ; xk = xe+2.6; zr = z1-5.2
    gia = dy_([(G+.8, zr-1.4-(xk-G-.8)), (xk, zr-1.4), (xk, z1+2), (G+.8, z1+2)], yb_-RQ-KQ-2.6, P[1]+20)
    goi = cyl(RP+KP+2.4, z0+1, z0+10.5, *P) + f" | add({non(RP+KP+2.4, 1.2, z0+10.5, z0+15.6, *P)})"
    n2 = 16; ov = [(P[0]+(RQ+KQ)*math.cos(u), ya+(RQ+KQ)*math.sin(u)) for u in [math.pi*i/n2 for i in range(n2+1)]] + \
                  [(P[0]+(RQ+KQ)*math.cos(u), yb_+(RQ+KQ)*math.sin(u)) for u in [math.pi+math.pi*i/n2 for i in range(n2+1)]]
    LONG[nb] = f"{cav} | cut({goi}) | cut({gia}) | intersect({bx(0, 200, 0, 200, z0, z1)})"
    m = M1 if nb == 5 else M2_
    return (f"{r} | cut({cav} | cut({goi}) | cut({gia})) | cut({ex(ov, zr, z1+1)})"
            f" | cut({cyl(RP+KP, z0-1, z0+7.8, *P)}) | cut({non(RP+KP+.6, RP+KP, z0-.01, z0+.6, *P)}) | cut({cyl(3.3, z0-1, z0+2.2, *m, n=48)})")
M1, M2_ = (58.0, 54.0), (41.0, 37.0)          # nam cham 6x2 (tuy chon)
def bon(fn, *p): return [fn(*quay(p, -k*math.pi/2)) for k in range(4)]
cut = lambda L: ''.join(f" | cut({a})" for a in L); add = lambda L: ''.join(f" | add({a})" for a in L)
LG = lambda r, a: [(r*math.cos(math.pi/3*i+a)/math.cos(math.pi/6), r*math.sin(math.pi/3*i+a)/math.cos(math.pi/6)) for i in range(6)]
def P_():
    d = {}
    chot = lambda r, z0, z1: lambda x, y: f"({cyl(r, z0, z1-.8, x, y)} | add({non(r, r-.8, z1-.8, z1, x, y)}))"
    nc = lambda z: lambda x, y: cyl(3.3, z-2.2, z+1, x, y, 48)
    d['de'] = (san(0, ZB1, 85.2) + f" | add({cyl(RC, 2, ZT1, n=96)})" + add(bon(chot(RP, 2, ZB1+7), *P1)) + cut(bon(nc(ZB1), *M1))
               + f" | cut({cyl(RT+KT, -1, ZT1+1)}) | cut({cyl(13.5, -1, 6.9)}) | cut({non(13.5, RT+KT, 6.89, 6.89+13.5-RT-KT)})")
    d['hop_1'] = hop(ZB1, W0, S1, H1, 5, P1, P2, 3)
    con = lambda x, y: f"({cyl(3.3, ZT1-1, ZB2+1, x, y)} | add({non(3.3, 5.8, ZB2-2.7, ZB2-.2, x, y)}) | add({cyl(5.8, ZB2-.2, ZB2+1, x, y)}))"
    d['san_2'] = san(ZT1, ZB2, 65.2) + f" | add({cyl(RC, ZB2-1, ZT2, n=96)})" + cut(bon(con, *P2)) + cut(bon(nc(ZB2), *M2_)) + f" | cut({cyl(RT+KT, ZT1-1, ZT2+1)})"
    zq = ZT1-5.0
    d['chot'] = (f"{non(RQ-.6, RQ, zq, zq+.6, *P2)} | add({cyl(RQ, zq+.6, ZB2-2.4, *P2)}) | add({non(RQ, 5.0, ZB2-2.7, ZB2-.7, *P2)}) | add({cyl(5.0, ZB2-.7, ZB2-.3, *P2)})"
                 f" | add({cyl(RP, ZB2-.3, ZB2+6.2, *P2)}) | add({non(RP, RP-.8, ZB2+6.2, ZB2+7, *P2)})")
    d['hop_2'] = hop(ZB2, W2, S2, H2, 4, P2, Q2, 2)
    q3 = lambda x, y: f"({non(RQ-.6, RQ, ZT2-5, ZT2-4.4, x, y)} | add({cyl(RQ, ZT2-4.4, ZT2+1, x, y)}))"
    lg = ex(LG(8+.35, 0), ZT2-1, ZD+4)
    d['san_3'] = san(ZT2, ZD, 50.0) + add(bon(q3, *Q2)) + f" | cut({lg})"
    # DEN (hop tang tren) : tuong co cua + o tuong, gan bang luc giac cua truc
    zt = ZD+34.0
    T = [(0,46),(2.4,46),(2.4,44),(22.9,43),(24.4,43),(26.4,45),(28.6,45),(28.6,43.6),(30,43.6),(31.6,45.2),(34,45.2)]
    V = lambda P: [(w, z) for z, w in P]; kd = ((3.5, 0.0), (0.0, 3.5))
    lo = lambda R, c: f"({dy_(doi(R, 0), -200, 200)} | intersect({dx_(doi(R, 0), -200, 200)}) | intersect({dx_(doi([(z, (2*w-c)/math.sqrt(2)) for z, w in R], 0), -200, 200)} | rot(0,0,45)) | intersect({dy_(doi([(z, (2*w-c)/math.sqrt(2)) for z, w in R], 0), -200, 200)} | rot(0,0,45)))"
    lo2 = lambda R, D: f"({dy_(doi(R, 0), -200, 200)} | intersect({dx_(doi(R, 0), -200, 200)}) | intersect({dx_(doi(D, 0), -200, 200)} | rot(0,0,45)) | intersect({dy_(doi(D, 0), -200, 200)} | rot(0,0,45)))"
    r90 = lambda es: [f"({e} | rot(0,0,{k*90}))" for e in es for k in range(4)]
    oc = [(41.9, 4.6), (47, 4.6), (47, 21.4), (43.1-.05, 21.4), (42.2, 20.5)]; oc = [(y, ZD+z) for y, z in oc]
    ot = [dx_(oc, u, v) for u, v in ((-37.5, -29.5), (-26.5, -11.5), (11.5, 26.5), (29.5, 37.5))]
    khung = [dy_([(-9.2, ZD+2), (9.2, ZD+2), (8.2, ZD+21.6), (-8.2, ZD+21.6)], 41, 44.8)]
    cua = [dy_([(-6.8, ZD+2.4), (6.8, ZD+2.4), (6, ZD+19.4), (-6, ZD+19.4)], 42.0, 50)]
    d['den'] = (khoi([(ZD+t, w) for t, w in T], kd) + f" | add({lo([(zt-1, 41.0), (zt+2.4, 41.0), (zt+3, 40.4)], 9)})" + cut(r90(ot)) + add(r90(khung)) + cut(r90(cua))
                + f" | cut({lo([(ZD+2.6, 35.6), (ZD+3.2, 37.4), (ZD+4.3, 38.7), (ZD+6.6, 39.4), (zt+4, 39.4)], 9)}) | cut({lg})")
    # MAI: 3 tang gac thut dan + mao (roof comb)
    zm = zt
    T3 = [(0,45.2),(1.8,45.2),(1.8,43.4),(9,42.6),(11,44.6),(12.6,44.6),(12.6,37),(14.4,37),(14.4,35.6),(19,35),(20.8,36.8),(22.2,36.8),(22.2,28),(24,28),(24,26.6),(28,26),(29.6,27.6),(31,27.6),(31,21),(33,21)]
    mao = [(-19,31.5),(19,31.5),(19,41),(15.5,41),(15.5,47.5),(11.5,47.5),(11.5,53),(7,53),(7,58),(-7,58),(-7,53),(-11.5,53),(-11.5,47.5),(-15.5,47.5),(-15.5,41),(-19,41)]
    mao2 = [(-20,31.5),(20,31.5),(20,34.5),(-20,34.5)]
    dung_ = lambda p, a, b: dy_([(x, zm+z) for x, z in p], a, b)
    hoa = []
    # hoa van "bac thang + moc" o bang duoi, 4 mat
    mo = [(-3.6,3),(3.6,3),(3.6,4.4),(1.8,4.4),(1.8,6),(0,6),(0,7.6),(-3.6,7.6)]
    for k in range(4):
        for i in range(6): hoa.append(f"({dung_([(x*(1 if i<3 else -1)+(-27.5+11*i), z) for x, z in (mo if i<3 else mo[::-1])], 42.0, 47)} | rot(0,0,{k*90}))")
        for i in range(5): hoa.append(f"({dung_([(-3+9.6*(i-2),15.6),(3+9.6*(i-2),15.6),(3+9.6*(i-2),18.4),(-3+9.6*(i-2),18.4)], 34.3, 40)} | rot(0,0,{k*90}))")
        for i in range(3): hoa.append(f"({dung_([(-3.4+10*(i-1),25),(3.4+10*(i-1),25),(3.4+10*(i-1),27.4),(-3.4+10*(i-1),27.4)], 25.3, 30)} | rot(0,0,{k*90}))")
    # mao: dia mat troi + 2 o chu T (cua "Ik")
    ik = lambda c, z: [(c-2.8,z+4.6),(c-2.8,z+2.6),(c-1.1,z+2.6),(c-1.1,z),(c+1.1,z),(c+1.1,z+2.6),(c+2.8,z+2.6),(c+2.8,z+4.6)]
    vong = lambda r, z, a, b, n=48: dung_([(r*math.cos(2*math.pi*i/n), z+r*math.sin(2*math.pi*i/n)) for i in range(n)], a, b)
    for k in (0, 180):
        r = f" | rot(0,0,{k})"
        hoa += [f"({vong(6.2, 45.5, 5.6, 12)} | cut({vong(4.6, 45.5, 5, 13)}){r})", f"({vong(2.6, 45.5, 5.6, 12)}{r})"] + [f"({dung_(ik(c, 35.2), 5.6, 12)}{r})" for c in (-13.5, 13.5)]
    d['mai'] = (khoi([(zm+t, w) for t, w in T3], kd) + f" | add({dung_(mao, -7, 7)}) | add({dung_(mao2, -9, 9)})"
                + f" | cut({lo2([(zm-1, 41.5), (zm+3.4, 41.5), (zm+30.6, 14.3)], [(zm-1, 52.3), (zm+3.4, 52.3), (zm+30.6, 25.1)])})" + cut(hoa))
    # TRUC + dia giu day
    zh = ZD+2.6; dd = lambda r, a: [p for p in [(r*math.cos(2*math.pi*i/64), max(-a, min(a, r*math.sin(2*math.pi*i/64)))) for i in range(64)]]
    d['truc'] = (f"{cyl(15, zh, zh+2.2)} | add({non(15, 14, zh+2.2, zh+3.2)}) | add({ex(LG(8, 0), ZT2, zh+.5)}) | add({cyl(RT, 6.4, ZT2+.5)}) | add({ex(dd(RT, 5.5), 4.4, 7)})"
                 f" | cut({cyl(1.3, 0, 19, n=24)})")
    d['dia_giu'] = (f"{non(12.2, 13, .6, 1.4)} | add({cyl(13, 1.4, 5.0)}) | add({non(13, 11.6, 5.0, 6.4)}) | cut({ex(dd(RT+.35, 5.85), 4.2, 8)}) | cut({cyl(1.75, 0, 8, n=32)}) | cut({cyl(3.4, 0, 2.6, n=32)})")
    return d
def phi(P, Q0, th):
    a = quay(Q0, -math.radians(th)); return math.degrees(math.atan2(a[1]-P[1], a[0]-P[0])) + 90
def dat(d, t1=0.0, t2=0.0):
    """Tra ve dict chi tiet da dat vi tri; t1, t2 = goc xoay san 2 / san 3 (do, theo chieu kim dong ho)."""
    o = {'de': d['de']}; rz = lambda a: f" | rot(0,0,{a:.4f})"; qp = lambda P, a: f" | move({-P[0]},{-P[1]},0){rz(a)} | move({P[0]},{P[1]},0)"
    f1, f2 = phi(P1, P2, t1), phi(P2, Q2, t2)
    for k in range(4): o[f'hop_1_{k+1}'] = d['hop_1'] + qp(P1, f1) + rz(-90*k)
    o['san_2'] = d['san_2'] + rz(-t1)
    for k in range(4): o[f'chot_{k+1}'] = d['chot'] + rz(-90*k-t1)
    for k in range(4): o[f'hop_2_{k+1}'] = d['hop_2'] + qp(P2, f2) + rz(-90*k-t1)
    for n in ('san_3', 'den', 'mai', 'truc'): o[n] = d[n] + rz(-t1-t2)
    o['dia_giu'] = d['dia_giu'] + rz(-t1-t2); return o
SANG, DAM = 'mat("pla", color=(0.78, 0.79, 0.81), roughness=0.5)', 'mat("pla2", color=(0.55, 0.57, 0.6), roughness=0.5)'
MAU = lambda n: DAM if n.startswith(('san', 'de', 'chot', 'truc', 'dia')) and n != 'den' else SANG
def ghi(fn, o): open(fn, 'w').write('units("mm")\n# SINH TU src/gen_thap.py — khong sua tay\n' + ''.join(f"{n} = {e} | {MAU(n)}\n" for n, e in o.items()))
if __name__ == '__main__':
    a = sys.argv; ghi(a[1], dat(P_(), *map(float, a[2:4])))
