# HOP VI SAI KEP (thu, quay tay) — sinh vi_sai_kep.forma. Chay: python3 gen_vi_sai.py
# He toa do CUC BO hop so: truc chinh = truc z (a), mat phang (u=x, v=y). Cac banh rang in DUNG (truc z) dung nhu vi tri lap.
# NGUYEN LY (moi ben 1 bo hanh tinh): mat troi (sun) <- motor CHAY (chung truc luc giac 2 ben, cung chieu),
#   vanh (ring, rang trong 36 + rang ngoai 44) <- motor LAI, 2 vanh quay NGUOC nhau, can (carrier) -> banh sao.
#   w_can = (12*w_sun + 36*w_vanh)/48. Vanh dung yen -> 2 ben = w_sun/4 (chay thang, 2 xich dinh co khi).
#   Lai: S1 an vanh trai (dao chieu), S1 -> A2/B2 (16T, dao chieu) -> S2 an vanh phai (dao chieu) => vanh trai = -vanh phai.
import math
M = 1.25; BL = 0.2           # module, khe an khop (cong vao khoang cach tam)
ZS, ZP, ZR, ZE = 12, 12, 36, 44
RO = (ZS+ZP)*M/2             # ban kinh quy dao hanh tinh 15
RE = ZE*M/2                  # 27.5 (rang ngoai vanh)
ZA = 12; RA = ZA*M/2         # banh A/B an vanh
D_S = RE + RA + BL           # S1, S2 cach truc 35.2
Z2 = 16; R2 = Z2*M/2         # A2/B2
th2 = 2*math.degrees(math.asin((2*R2+BL)/2/D_S))
S1 = (D_S, 0.0); S2 = (D_S*math.cos(math.radians(th2)), D_S*math.sin(math.radians(th2)))
ZIN, ZPD = 44, 28            # banh vao (tren truc luc giac) / banh day (motor chay; ban thu: num quay)
D_PD = (ZIN+ZPD)*M/2 + BL; ang_pd = 120
PD = (D_PD*math.cos(math.radians(ang_pd)), D_PD*math.sin(math.radians(ang_pd)))
ZPL = 12                     # banh lai (motor lai; ban thu: num quay) an A2
d_pl = (Z2+ZPL)*M/2 + BL
# huong A2 -> B2
dirAB = math.degrees(math.atan2(S2[1]-S1[1], S2[0]-S1[0]))
phA2 = dirAB                                  # rang A2 huong ve B2
phB2 = (dirAB+180) - 180/Z2                   # khe B2 huong ve A2
ang_pl = phA2 + 360/Z2*8                      # dat banh lai dung huong 1 rang A2
PL = (S1[0]+d_pl*math.cos(math.radians(ang_pl)), S1[1]+d_pl*math.sin(math.radians(ang_pl)))
phPL = (ang_pl+180) - 180/ZPL
# vanh: rang ngoai trai rang o 0 (huong S1); vanh phai rang ngoai o huong S2
phEL = 0.0
k = round(th2/(360/ZE)); phER = th2 - k*360/ZE
phA = 180 - 180/ZA                            # khe A huong ve truc (180)
phB = (th2+180) - 180/ZA
phIN = ang_pd - round(ang_pd/(360/ZIN))*360/ZIN
phPD = (ang_pd+180) - 180/ZPD
A_HW = 30.0                                   # mat ngoai vach (a = +-30), vach day 3

def g(z, h, a0, u=0, v=0, ph=0, cut_hex=False, bore=None):
    s = f"gear({z}, m={M}, h={h}) | align_z0({a0}) | rot(0,0,{ph:.3f}) | move({u:.3f},{v:.3f},0)"
    return s

def side(sg):  # sg=+1 ben trai (a>0), -1 ben phai
    a = lambda x: x if sg > 0 else -x
    lo = lambda a0, h: a0 if sg > 0 else -a0-h   # tra ve dau duoi cho khoi cao h dat tu a0 ra ngoai
    n = "t" if sg > 0 else "p"
    L = []
    phE = phEL if sg > 0 else phER
    L.append(f"""vanh_{n} = gear({ZE}, m={M}, h=8) | align_z0({lo(6,8)}) | rot(0,0,{phE:.3f})
  | cut(gear({ZR}, m={M}, h=12) | align_z0({lo(4,12)}) | rot(0,0,5) | scale(1.008, 1.008, 1))
  | mat("vanh", color=(0.85, 0.55, 0.2), roughness=0.5)""")
    L.append(f"""troi_{n} = gear({ZS}, m={M}, h=7) | align_z0({lo(6.5,7)})
  | cut(cyl(4.79, 20, segs=6) | rot(0,0,30) | align_z0({lo(5,10)}))
  | mat("troi", color=(0.8, 0.2, 0.2), roughness=0.5)""")
    for i in range(3):
        t = 120*i; u, v = RO*math.cos(math.radians(t)), RO*math.sin(math.radians(t))
        L.append(f"""hanh_{n}{i+1} = gear({ZP}, m={M}, h=7) | align_z0({lo(6.5,7)}) | rot(0,0,15) | move({u:.3f},{v:.3f},0)
  | cut(cyl(1.65, 20, segs=32) | align_z0({lo(5,10)}) | move({u:.3f},{v:.3f},0))
  | mat("hanh", color=(0.95, 0.85, 0.3), roughness=0.5)""")
    pins = "".join(f"\n  | cut(cyl(1.45, 30, segs=24) | align_z0({lo(3,16)}) | move({RO*math.cos(math.radians(120*i)):.3f},{RO*math.sin(math.radians(120*i)):.3f},0))" for i in range(3))
    L.append(f"""can_{n} = cyl(19, 3, segs=96) | align_z0({lo(14.5,3)})
  | add(cyl(6, 15.5, segs=64) | align_z0({lo(17.5,15.5)}))
  | add(box(3, 14, 3) | move(0, 12, 0) | align_z0({lo(30,3)}) | bevel(vertical, 1, segs=2)){pins}
  | cut(cyl(1.7, 12, segs=24) | align_z0({lo(26,10)}))
  | mat("can", color=(0.25, 0.55, 0.85), roughness=0.5)
can_trong_{n} = cyl(19, 2, segs=96) | align_z0({lo(4,2)})
  | cut(cyl(5.3, 10, segs=48) | align_z0({lo(2,8)})){pins}
  | mat("can", color=(0.25, 0.55, 0.85), roughness=0.5)""")
    return "\n".join(L)

S = [f"""# HOP VI SAI KEP — ban THU quay tay (nhap 1, 2026-12-16; nguoi dung: "thu cai vi sai kep xem"). SINH TU gen_vi_sai.py.
# CHUC NANG THU: quay num DAY (do) -> 2 kim chi (tren dau can) quay CUNG chieu, CUNG toc (chay thang).
#   Giu num DAY, quay num LAI (xanh la) -> 2 kim quay NGUOC nhau (xoay tai cho). Quay ca 2 -> 1 ben nhanh, 1 ben cham (re).
# BANH RANG: module {M}, rang thang, day 7-8. Hanh tinh: troi {ZS} / hanh {ZP} x 3 / vanh trong {ZR} (quy dao R {RO}); vanh ngoai {ZE}.
#   Ty so: troi -> can 1/4 (vanh dung). Vanh -> can 3/4. Banh day {ZPD}T -> banh vao {ZIN}T: x{ZPD/ZIN:.2f}. Tong motor chay -> banh sao = {ZPD/ZIN/4:.3f}.
#   A/B {ZA}T an vanh ngoai: lai = vanh {ZA/ZE:.3f} x 3/4 = {ZA/ZE*0.75:.3f} vong can / vong S1.
# KHE: tam cach +{BL} moi cap an khop ngoai; vanh trong cat bang gear({ZR}) phong 0.8% (~0.18 ban kinh).
# TRUC: thep O3 (S1, S2, banh day, banh lai) xuyen 2 vach: lo 2.9 (ep) vach trai / 3.2 vach phai; banh lo 3.3 (quay).
#   Chot hanh tinh: thep O3 dai 13.5 ep vao 2 dia can (lo 2.9); hanh tinh lo 3.3. Truc luc giac in 8 (troi/banh vao lo luc giac 8.3 — hex bore).
# LAP: vo_phai (de + vach phai) -> can phai, vanh phai... -> dong vach trai, 2 vit M3 x 12 vao dau de.
# IN: moi banh rang nam phang (truc z), khong support. PLA/PETG, lop 0.12-0.16 cho rang module 1.25. Boi mo/silicone.
# CHI TIEU: moi cap chi tiet giao = 0 (trang thai lap); khoang cach tam = tinh toan; moi chi tiet kin, 1 khoi.
""" ]
S.append(side(1)); S.append(side(-1))
S.append(f"""truc_luc_giac = cyl(4.56, 28, segs=6) | rot(0,0,30) | align_z0(-14) | bevel(top_rim, 0.4) | bevel(bottom_rim, 0.4)
  | mat("truc", color=(0.3, 0.3, 0.3), roughness=0.4)
banh_vao = gear({ZIN}, m={M}, h=7) | align_z0(-3.5) | rot(0,0,{phIN:.3f})
  | cut(cyl(4.79, 20, segs=6) | rot(0,0,30) | align_z0(-10))
  | mat("vao", color=(0.8, 0.2, 0.2), roughness=0.5)""")
# S1: A (6..14) + bich 5..6, 14..15 + ong 15..19 + A2 19..26
S.append(f"""s1 = gear({ZA}, m={M}, h=8) | align_z0(6) | rot(0,0,{phA:.3f}) | move({S1[0]:.3f},{S1[1]:.3f},0)
  | add(cyl(10, 1, segs=64) | align_z0(5) | move({S1[0]:.3f},{S1[1]:.3f},0))
  | add(cyl(10, 1, segs=64) | align_z0(14) | move({S1[0]:.3f},{S1[1]:.3f},0))
  | add(cyl(4, 4.1, segs=48) | align_z0(14.95) | move({S1[0]:.3f},{S1[1]:.3f},0))
  | add(gear({Z2}, m={M}, h=7) | align_z0(19) | rot(0,0,{phA2:.3f}) | move({S1[0]:.3f},{S1[1]:.3f},0))
  | cut(cyl(1.65, 40, segs=32) | align_z0(0) | move({S1[0]:.3f},{S1[1]:.3f},0))
  | mat("s", color=(0.55, 0.57, 0.6), roughness=0.5)
s2 = gear({ZA}, m={M}, h=8) | align_z0(-14) | rot(0,0,{phB:.3f}) | move({S2[0]:.3f},{S2[1]:.3f},0)
  | add(cyl(10, 1, segs=64) | align_z0(-15) | move({S2[0]:.3f},{S2[1]:.3f},0))
  | add(cyl(10, 1, segs=64) | align_z0(-6) | move({S2[0]:.3f},{S2[1]:.3f},0))
  | add(cyl(4, 24.1, segs=48) | align_z0(-5.05) | move({S2[0]:.3f},{S2[1]:.3f},0))
  | add(gear({Z2}, m={M}, h=7) | align_z0(19) | rot(0,0,{phB2:.3f}) | move({S2[0]:.3f},{S2[1]:.3f},0))
  | cut(cyl(1.65, 60, segs=32) | align_z0(-20) | move({S2[0]:.3f},{S2[1]:.3f},0))
  | mat("s", color=(0.55, 0.57, 0.6), roughness=0.5)
num_day = gear({ZPD}, m={M}, h=7) | align_z0(-3.5) | rot(0,0,{phPD:.3f}) | move({PD[0]:.3f},{PD[1]:.3f},0)
  | add(cyl(4, 27, segs=48) | align_z0(3.45) | move({PD[0]:.3f},{PD[1]:.3f},0))
  | add(cyl(10, 6, segs=12) | align_z0(30.4) | bevel(top_rim, 1) | move({PD[0]:.3f},{PD[1]:.3f},0))
  | cut(cyl(1.65, 60, segs=32) | align_z0(-10) | move({PD[0]:.3f},{PD[1]:.3f},0))
  | mat("num_day", color=(0.85, 0.15, 0.15), roughness=0.5)
num_lai = gear({ZPL}, m={M}, h=7) | align_z0(19) | rot(0,0,{phPL:.3f}) | move({PL[0]:.3f},{PL[1]:.3f},0)
  | add(cyl(4, 11.5, segs=48) | align_z0(25.95) | move({PL[0]:.3f},{PL[1]:.3f},0))
  | add(cyl(8, 6, segs=12) | align_z0(37.4) | bevel(top_rim, 1) | move({PL[0]:.3f},{PL[1]:.3f},0))
  | cut(cyl(1.65, 60, segs=32) | align_z0(10) | move({PL[0]:.3f},{PL[1]:.3f},0))
  | mat("num_lai", color=(0.2, 0.7, 0.3), roughness=0.5)""")
# vo: de (v -37..-31, a -30..27) + vach phai (a -30..-27) ; vach trai rieng (a 27..30)
U0, U1, V0, V1 = -45, 58, -37, 61
rods = [S1, S2, PD, PL]
def wall(a0, rod_r, name, with_base):
    s = f"{name} = box({U1-U0}, {V1-V0}, 3) | move({(U0+U1)/2}, {(V0+V1)/2}, {a0+1.5}) | bevel(vertical, 4, segs=3)"
    if with_base:
        s += f"\n  | add(box({U1-U0}, 6, 57) | move({(U0+U1)/2}, {V0+3}, {a0+28.5}))"
        s += f"\n  | cut(cyl(1.35, 12, segs=24) | rot(0,0,0) | align_z0({a0+46}) | move(-30, {V0+3}, 0)) | cut(cyl(1.35, 12, segs=24) | align_z0({a0+46}) | move(47, {V0+3}, 0))"
    else:
        s += f"\n  | cut(cyl(1.7, 10, segs=24) | align_z0({a0-1}) | move(-30, {V0+3}, 0)) | cut(cyl(1.7, 10, segs=24) | align_z0({a0-1}) | move(47, {V0+3}, 0))"
    s += f"\n  | cut(cyl(6.3, 10, segs=64) | align_z0({a0-1}))"
    for (u, v) in rods:
        s += f"\n  | cut(cyl({rod_r}, 10, segs=24) | align_z0({a0-1}) | move({u:.3f},{v:.3f},0))"
    if not with_base:
        s += f"\n  | cut(cyl(4.3, 10, segs=48) | align_z0({a0-1}) | move({PD[0]:.3f},{PD[1]:.3f},0))"
        s += f"\n  | cut(cyl(4.3, 10, segs=48) | align_z0({a0-1}) | move({PL[0]:.3f},{PL[1]:.3f},0))"
    s += '\n  | mat("pla", color=(0.78, 0.79, 0.81), roughness=0.5)'
    return s
S.append(wall(-30, 1.6, "vo_phai", True))
S.append(wall(27, 1.45, "vach_trai", False))
open("vi_sai_kep.forma", "w").write("\n".join(S) + "\n")
print("S1", S1, "S2", S2, "PD", PD, "PL", PL, "th2", th2)
