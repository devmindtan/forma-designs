# HOP VI SAI KEP (thu, quay tay) — sinh vi_sai_kep.forma. Chay: python3 gen_vi_sai.py
# He toa do CUC BO hop so: truc chinh = truc z (a), mat phang (u=x, v=y). Cac banh rang in DUNG (truc z) dung nhu vi tri lap.
# NGUYEN LY (moi ben 1 bo hanh tinh): mat troi (sun) <- motor CHAY (chung truc luc giac 2 ben, cung chieu),
#   vanh (ring, rang trong 36 + rang ngoai 44) <- motor LAI, 2 vanh quay NGUOC nhau, can (carrier) -> banh sao.
#   w_can = (12*w_sun + 36*w_vanh)/48. Vanh dung yen -> 2 ben = w_sun/4 (chay thang, 2 xich dinh co khi).
#   Lai: S1 an vanh trai (dao chieu), S1 -> A2/B2 (16T, dao chieu) -> S2 an vanh phai (dao chieu) => vanh trai = -vanh phai.
import math
import os as _os
MOTOR = _os.environ.get("MOTOR", "0") == "1"   # 0 = ban QUAY TAY (nguoi dung 2026-12-16: quay thu bang tay truoc), 1 = gan motor
M = 1.25
BL = float(_os.environ.get("BL", 0.4))   # khe an khop cong vao khoang cach tam (FDM: backlash ~0.3; dung sai in +-0.15)
TP = float(_os.environ.get("TP", 0.97))  # banh hanh tinh thu nho 3% (~0.23 vong chia): tron hon (nguoi dung 2026-12-20)
TS = float(_os.environ.get("TS", 0.96))  # banh troi: thu nho 4% (~0.3 tai vong chia) vi quy dao hanh tinh co dinh R15 -> tao khe troi-hanh (nguoi dung 2026-12-18: in ra rat chat)
RS = float(_os.environ.get("RS", 1.032)) # vanh rang trong: phong gear(36) 2.2% (~0.5 tai vong chia)
# DUNG SAI FDM (nguoi dung 2026-12-16: nhua in co sai so, tranh lam sat): lo in ra nho ~0.1-0.2, mat ngoai to ~0.1.
#   Hoc vong bi: duong kinh +0.15 (ep tay, long -> 1 giot 502). Truc trong vong bi 6701: O11.9.
#   Lo chot thep O3 ep: O3.0 (in ra ~2.85). Lo truc quay: O3.5. Truc luc giac 7.9 / lo 8.4. Khe doc truc >= 0.4.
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
ZPL = 12                     # banh lai tren truc motor lai N20 (D O3 / 2.5) an A2
LQ = 18.0                    # TAY QUAY (ban quay tay): canh tay 18, tay cam O10 dai 18 xoay tren vit M3 x 20 (lo moi O2.5 o canh tay);
#   quet tron R 23 quanh truc: cach banh sao (R 19.7) >= 1.3
ZPO, ZPM = 26, 24            # banh ngoai vach tren truc day / banh tren truc motor chay JGA25 (D O4 / 3.5)
D_M = (ZPO+ZPM)*M/2 + BL     # 31.45: than motor (r12.5) tranh banh 28T trong hop
ang_m = 230
d_pl = (Z2+ZPL)*M/2 + BL
# huong A2 -> B2
dirAB = math.degrees(math.atan2(S2[1]-S1[1], S2[0]-S1[0]))
phA2 = dirAB                                  # rang A2 huong ve B2
phB2 = (dirAB+180) - 180/Z2                   # khe B2 huong ve A2
ang_pl = phA2 + 360/Z2*(8 if MOTOR else 10)   # quay tay: banh lai len cao (tay quay R23 khong cham mat ban)                      # dat banh lai dung huong 1 rang A2
PL = (S1[0]+d_pl*math.cos(math.radians(ang_pl)), S1[1]+d_pl*math.sin(math.radians(ang_pl)))
phPL = (ang_pl+180) - 180/ZPL
# vanh: rang ngoai trai rang o 0 (huong S1); vanh phai rang ngoai o huong S2
phEL = 0.0
k = round(th2/(360/ZE)); phER = th2 - k*360/ZE
phA = 180 - 180/ZA                            # khe A huong ve truc (180)
phB = (th2+180) - 180/ZA
phIN = ang_pd - round(ang_pd/(360/ZIN))*360/ZIN
phPD = (ang_pd+180) - 180/ZPD
MC = (PD[0]+D_M*math.cos(math.radians(ang_m)), PD[1]+D_M*math.sin(math.radians(ang_m)))
phPO = ang_m
phPM = (ang_m+180) - 180/ZPM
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
  | cut(gear({ZR}, m={M}, h=12) | align_z0({lo(4,12)}) | rot(0,0,5) | scale({RS}, {RS}, 1))
  | mat("vanh", color=(0.85, 0.55, 0.2), roughness=0.5)""")
    L.append(f"""troi_{n} = gear({ZS}, m={M}, h=7) | scale({TS}, {TS}, 1) | align_z0({lo(6.5,7)})
  | cut(cyl(4.85, 20, segs=6) | rot(0,0,30) | align_z0({lo(5,10)}))
  | mat("troi", color=(0.8, 0.2, 0.2), roughness=0.5)""")
    for i in range(3):
        t = 120*i; u, v = RO*math.cos(math.radians(t)), RO*math.sin(math.radians(t))
        L.append(f"""hanh_{n}{i+1} = gear({ZP}, m={M}, h=7) | scale({TP}, {TP}, 1) | align_z0({lo(6.5,7)}) | rot(0,0,15) | move({u:.3f},{v:.3f},0)
  | cut(cyl(1.75, 20, segs=32) | align_z0({lo(5,10)}) | move({u:.3f},{v:.3f},0))
  | mat("hanh", color=(0.95, 0.85, 0.3), roughness=0.5)""")
    pins = "".join(f"\n  | cut(cyl(1.65, 30, segs=24) | align_z0({lo(3,16)}) | move({RO*math.cos(math.radians(120*i)):.3f},{RO*math.sin(math.radians(120*i)):.3f},0))" for i in range(3))
    L.append(f"""can_{n} = cyl(19, 3, segs=96) | align_z0({lo(14.5,3)})
  | add(cyl(5.5, 4.15, segs=64) | align_z0({lo(17.45,4.15)}))
  | add(cyl(3.975, 9.05, segs=64) | align_z0({lo(21.5,9.05)}))
  | add(cyl(3.95, 14.5, segs=64) | intersect(box(7, 20, 100)) | align_z0({lo(30.5,14.5)}) | bevel({'top_rim' if sg>0 else 'bottom_rim'}, 0.4)){pins}
  | cut(cyl(1.35, 7, segs=24) | align_z0({lo(38.5,7)}))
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
# LO THEP O3 (2026-12-20): lo giu O3.3, lo quay O3.5. KHE: banh hanh tinh thu nho {TP}, banh troi thu nho {TS} (khe troi-hanh ~0.3); tam cach +{BL} moi cap an khop ngoai; vanh trong cat bang gear({ZR}) phong 0.8% (~0.18 ban kinh).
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
  | cut(cyl(4.85, 20, segs=6) | rot(0,0,30) | align_z0(-10))
  | mat("vao", color=(0.8, 0.2, 0.2), roughness=0.5)""")
# S1: A (6..14) + bich 5..6, 14..15 + ong 15..19 + A2 19..26
S.append(f"""s1 = gear({ZA}, m={M}, h=8.8) | align_z0(5.6) | rot(0,0,{phA:.3f}) | move({S1[0]:.3f},{S1[1]:.3f},0)
  | add(cyl(10, 1, segs=64) | align_z0(4.6) | move({S1[0]:.3f},{S1[1]:.3f},0))
  | add(cyl(9, 3.55, segs=64) | align_z0(14.4) | move({S1[0]:.3f},{S1[1]:.3f},0))
  | add(gear({Z2}, m={M}, h=6.5) | align_z0(17.9) | rot(0,0,{phA2:.3f}) | move({S1[0]:.3f},{S1[1]:.3f},0))
  | cut(cyl(1.65, 40, segs=32) | align_z0(0) | move({S1[0]:.3f},{S1[1]:.3f},0))
  | mat("s", color=(0.55, 0.57, 0.6), roughness=0.5)
s2 = gear({ZA}, m={M}, h=8.8) | align_z0(-14.4) | rot(0,0,{phB:.3f}) | move({S2[0]:.3f},{S2[1]:.3f},0)
  | add(cyl(10, 1, segs=64) | align_z0(-15.4) | move({S2[0]:.3f},{S2[1]:.3f},0))
  | add(cone(8.75, 10, 1.25, segs=64) | align_z0(-5.6) | move({S2[0]:.3f},{S2[1]:.3f},0))
  | add(cyl(4, 16.5, segs=48) | align_z0(-4.4) | move({S2[0]:.3f},{S2[1]:.3f},0))
  | add(cone(4, 9, 5.95, segs=64) | align_z0(12) | move({S2[0]:.3f},{S2[1]:.3f},0))
  | add(gear({Z2}, m={M}, h=6.5) | align_z0(17.9) | rot(0,0,{phB2:.3f}) | move({S2[0]:.3f},{S2[1]:.3f},0))
  | cut(cyl(1.65, 60, segs=32) | align_z0(-20) | move({S2[0]:.3f},{S2[1]:.3f},0))
  | mat("s", color=(0.55, 0.57, 0.6), roughness=0.5)
truc_day = gear({ZPD}, m={M}, h=7) | align_z0(-3.5) | rot(0,0,{phPD:.3f}) | move({PD[0]:.3f},{PD[1]:.3f},0)
  | add(cyl(4, 21.15, segs=48) | align_z0(3.45) | move({PD[0]:.3f},{PD[1]:.3f},0))
  | add(cyl(2.45, 5.96, segs=48) | align_z0(24.55) | move({PD[0]:.3f},{PD[1]:.3f},0))
  | add({(f"gear({ZPO}, m={M}, h=7) | align_z0(31) | rot(0,0,{phPO:.3f})" if MOTOR else "cyl(2.54, 6.5, segs=6) | align_z0(30.5) | bevel(top_rim, 0.3)")} | move({PD[0]:.3f},{PD[1]:.3f},0))
  | cut(cyl(1.65, 60, segs=32) | align_z0(-10) | move({PD[0]:.3f},{PD[1]:.3f},0))
  | mat("truc_day", color=(0.85, 0.15, 0.15), roughness=0.5)
{"" if MOTOR else f'''tay_quay_day = cyl(7, 6, segs=48) | align_z0(31) | add(box(10, {LQ}, 6) | move(0, {LQ/2}, 34) | bevel(vertical, 2, segs=2)) | add(cyl(5, 6, segs=48) | align_z0(31) | move(0, {LQ}, 0))
  | cut(cyl(1.25, 7, segs=24) | align_z0(31.5) | move(0, {LQ}, 0)) | cut(cyl(2.7, 10, segs=6) | align_z0(30)) | move({PD[0]:.3f},{PD[1]:.3f},0)
  | mat("num_day", color=(0.85, 0.15, 0.15), roughness=0.5)'''}
banh_lai = gear({ZPL}, m={M}, h=6.5) | align_z0(17.9) | rot(0,0,{phPL:.3f}) | move({PL[0]:.3f},{PL[1]:.3f},0)
  | cut({"cyl(1.6, 20, segs=32) | intersect(box(2.8, 10, 40))" if MOTOR else "cyl(1.5, 20, segs=32)"} | align_z0(15) | move({PL[0]:.3f},{PL[1]:.3f},0))
  | mat("banh_lai", color=(0.2, 0.7, 0.3), roughness=0.5)
{"" if MOTOR else f'''tay_quay_lai = cyl(6, 6, segs=48) | align_z0(31) | add(box({LQ}, 10, 6) | move({LQ/2}, 0, 34) | bevel(vertical, 2, segs=2)) | add(cyl(5, 6, segs=48) | align_z0(31) | move({LQ}, 0, 0)) | cut(cyl(1.25, 7, segs=24) | align_z0(31.5) | move({LQ}, 0, 0)) | move({PL[0]:.3f},{PL[1]:.3f},0)
  | cut(cyl(1.65, 20, segs=32) | align_z0(30) | move({PL[0]:.3f},{PL[1]:.3f},0))
  | mat("num_lai", color=(0.2, 0.7, 0.3), roughness=0.5)
cam_lai = cyl(5, 18, segs=32) | align_z0(37.3) | bevel(top_rim, 1.5, segs=2) | cut(cyl(1.75, 30, segs=24) | align_z0(30)) | cut(cyl(3.1, 3.5, segs=32) | align_z0(51.85)) | move({PL[0]+LQ:.3f},{PL[1]:.3f},0)
  | mat("cam", color=(0.15, 0.15, 0.15), roughness=0.6)
cam_day = cyl(5, 18, segs=32) | align_z0(37.3) | bevel(top_rim, 1.5, segs=2) | cut(cyl(1.75, 30, segs=24) | align_z0(30)) | cut(cyl(3.1, 3.5, segs=32) | align_z0(51.85)) | move({PD[0]:.3f},{PD[1]+LQ:.3f},0)
  | mat("cam", color=(0.15, 0.15, 0.15), roughness=0.6)
thep_lai = cyl(1.5, 66, segs=24) | align_z0(-29) | move({PL[0]:.3f},{PL[1]:.3f},0)
  | mat("thep", color=(0.6, 0.6, 0.65), roughness=0.3)
vb_lai_t = pipe(5, 1.5, 4) | align_z0(25) | move({PL[0]:.3f},{PL[1]:.3f},0)
  | mat("vong_bi", color=(0.75, 0.78, 0.82), roughness=0.2)
vb_lai_p = pipe(5, 1.5, 4) | align_z0(-29) | move({PL[0]:.3f},{PL[1]:.3f},0)
  | mat("vong_bi", color=(0.75, 0.78, 0.82), roughness=0.2)'''}
banh_motor = gear({ZPM}, m={M}, h=7) | align_z0(31) | rot(0,0,{phPM:.3f}) | move({MC[0]:.3f},{MC[1]:.3f},0)
  | cut(cyl(2.15, 20, segs=32) | intersect(box(3.8, 10, 40)) | align_z0(25) | move({MC[0]:.3f},{MC[1]:.3f},0))
  | mat("banh_motor", color=(0.85, 0.15, 0.15), roughness=0.5)
gia_n20 = box(18, 14, 9) | move({PL[0]:.3f}, {-31+7+0.02:.3f}, 11.5)
  | cut(box(12.4, 10.4, 20) | move({PL[0]:.3f},{PL[1]:.3f},11.5))
  | mat("pla2", color=(0.55, 0.57, 0.6), roughness=0.5)
# --- linh kien mua (khoi gia, kich thuoc GIA DINH) ---
# VONG BI (pho thong, mua le ~3-4k): 608ZZ 8x22x7 (2, can trong vach), 623ZZ 3x10x4 (5: S1, S2 hai vach; truc day vach phai),
#   695ZZ 5x13x4 (1: truc day vach trai). Hanh tinh: KHONG vong bi (quay cham quanh chot thep O3 + mo).
# TRUC THEP O3 (khoi gia): S1, S2 dai 58; truc day 67; truc lai 66 (ban quay tay); chot hanh tinh 13.5 x 6
thep_s1 = cyl(1.5, 58, segs=24) | align_z0(-29) | move({S1[0]:.3f},{S1[1]:.3f},0)
  | mat("thep", color=(0.6, 0.6, 0.65), roughness=0.3)
thep_s2 = cyl(1.5, 58, segs=24) | align_z0(-29) | move({S2[0]:.3f},{S2[1]:.3f},0)
  | mat("thep", color=(0.6, 0.6, 0.65), roughness=0.3)
thep_day = cyl(1.5, 67, segs=24) | align_z0(-29) | move({PD[0]:.3f},{PD[1]:.3f},0)
  | mat("thep", color=(0.6, 0.6, 0.65), roughness=0.3)
thep_ct0 = cyl(1.5, 13.5, segs=24) | align_z0(4) | move({RO*math.cos(math.radians(120*0)):.3f},{RO*math.sin(math.radians(120*0)):.3f},0)
  | mat("thep", color=(0.6, 0.6, 0.65), roughness=0.3)
thep_ct1 = cyl(1.5, 13.5, segs=24) | align_z0(4) | move({RO*math.cos(math.radians(120*1)):.3f},{RO*math.sin(math.radians(120*1)):.3f},0)
  | mat("thep", color=(0.6, 0.6, 0.65), roughness=0.3)
thep_ct2 = cyl(1.5, 13.5, segs=24) | align_z0(4) | move({RO*math.cos(math.radians(120*2)):.3f},{RO*math.sin(math.radians(120*2)):.3f},0)
  | mat("thep", color=(0.6, 0.6, 0.65), roughness=0.3)
thep_cp0 = cyl(1.5, 13.5, segs=24) | align_z0(-17.5) | move({RO*math.cos(math.radians(120*0)):.3f},{RO*math.sin(math.radians(120*0)):.3f},0)
  | mat("thep", color=(0.6, 0.6, 0.65), roughness=0.3)
thep_cp1 = cyl(1.5, 13.5, segs=24) | align_z0(-17.5) | move({RO*math.cos(math.radians(120*1)):.3f},{RO*math.sin(math.radians(120*1)):.3f},0)
  | mat("thep", color=(0.6, 0.6, 0.65), roughness=0.3)
thep_cp2 = cyl(1.5, 13.5, segs=24) | align_z0(-17.5) | move({RO*math.cos(math.radians(120*2)):.3f},{RO*math.sin(math.radians(120*2)):.3f},0)
  | mat("thep", color=(0.6, 0.6, 0.65), roughness=0.3)
vb_can_t = pipe(11, 4, 7) | align_z0(22)
  | mat("vong_bi", color=(0.75, 0.78, 0.82), roughness=0.2)
vb_can_p = pipe(11, 4, 7) | align_z0(-29)
  | mat("vong_bi", color=(0.75, 0.78, 0.82), roughness=0.2)
vb_s1_t = pipe(5, 1.5, 4) | align_z0(25) | move({S1[0]:.3f},{S1[1]:.3f},0)
  | mat("vong_bi", color=(0.75, 0.78, 0.82), roughness=0.2)
vb_s1_p = pipe(5, 1.5, 4) | align_z0(-29) | move({S1[0]:.3f},{S1[1]:.3f},0)
  | mat("vong_bi", color=(0.75, 0.78, 0.82), roughness=0.2)
vb_s2_t = pipe(5, 1.5, 4) | align_z0(25) | move({S2[0]:.3f},{S2[1]:.3f},0)
  | mat("vong_bi", color=(0.75, 0.78, 0.82), roughness=0.2)
vb_s2_p = pipe(5, 1.5, 4) | align_z0(-29) | move({S2[0]:.3f},{S2[1]:.3f},0)
  | mat("vong_bi", color=(0.75, 0.78, 0.82), roughness=0.2)
vb_day_t = pipe(6.5, 2.5, 4) | align_z0(25) | move({PD[0]:.3f},{PD[1]:.3f},0)
  | mat("vong_bi", color=(0.75, 0.78, 0.82), roughness=0.2)
vb_day_p = pipe(5, 1.5, 4) | align_z0(-29) | move({PD[0]:.3f},{PD[1]:.3f},0)
  | mat("vong_bi", color=(0.75, 0.78, 0.82), roughness=0.2)
motor_chay = cyl(12.5, 70, segs=64) | align_z0(-43) | move({MC[0]:.3f},{MC[1]:.3f},0)
  | add(cyl(3.5, 2, segs=32) | align_z0(27) | move({MC[0]:.3f},{MC[1]:.3f},0))
  | add(cyl(2, 12, segs=24) | intersect(box(3.5, 10, 100)) | align_z0(29) | move({MC[0]:.3f},{MC[1]:.3f},0))
  | mat("motor", color=(0.85, 0.7, 0.3), roughness=0.4)
motor_lai = box(12, 10, 9) | align_z0(7) | move({PL[0]:.3f},{PL[1]:.3f},0)
  | add(cyl(6, 25, segs=48) | intersect(box(12, 10, 100)) | align_z0(-18) | move({PL[0]:.3f},{PL[1]:.3f},0))
  | add(cyl(1.5, 10, segs=24) | intersect(box(2.5, 10, 100)) | align_z0(16) | move({PL[0]:.3f},{PL[1]:.3f},0))
  | mat("motor", color=(0.85, 0.7, 0.3), roughness=0.4)""")
# vo: de (v -37..-31, a -30..27) + vach phai (a -30..-27) ; vach trai rieng (a 27..30)
U0, U1, V0, V1 = -58, 64, -37, 61
rods = [S1, S2, PD]
def wall(a0, rod_r, name, with_base):
    s = f"{name} = box({U1-U0}, {V1-V0}, 3) | move({(U0+U1)/2}, {(V0+V1)/2}, {a0+1.5}) | bevel(vertical, 4, segs=3)"
    # 2 vach bat vao DE (de_hop, in rieng) bang 2 vit M3 x 12 moi vach (nguoi dung 2026-12-16: tach de cho de in)
    s += f"\n  | cut(cyl(1.75, 10, segs=24) | align_z0({a0-1}) | move(-30, {V0+3}, 0)) | cut(cyl(1.75, 10, segs=24) | align_z0({a0-1}) | move(50, {V0+3}, 0))"
    ai = a0+3 if a0 < 0 else a0          # mat trong vach
    sgn = 1 if a0 < 0 else -1               # huong vao trong hop
    bz = lambda h: ai if sgn > 0 else ai - h      # khoi day h tinh tu mat trong vao hop
    # 608ZZ o truc can: gờ O28 day 5 phia trong, hoc O22.15 sau 7, lo vai O8.6
    s += f"\n  | add(cyl(14, 5.01, segs=96) | align_z0({bz(5.01)}))"
    s += f"\n  | cut(cyl(4.3, 12, segs=64) | align_z0({a0-3}))"
    s += f"\n  | cut(cyl(11.075, 7.05, segs=96) | align_z0({ai-2.05 if sgn>0 else ai-5.01}))"
    # 623ZZ (S1, S2; truc day vach phai) / 695ZZ (truc day vach trai): go O14/O17 day 2, hoc sau 4, lo lip
    seats = [(S1, 5.075, 1.75), (S2, 5.075, 1.75), (PD, 5.075 if with_base else 6.575, 1.75 if with_base else 2.75)] + ([] if MOTOR else [(PL, 5.075, 1.75)])
    for (u, v), ro_b, ri_lip in seats:
        s += f"\n  | add(cyl({ro_b+2:.3f}, 2.01, segs=64) | align_z0({bz(2.01)}) | move({u:.3f},{v:.3f},0))"
        s += f"\n  | cut(cyl({ro_b}, 4.05, segs=64) | align_z0({ai-2.05 if sgn>0 else ai-2.01}) | move({u:.3f},{v:.3f},0))"
        s += f"\n  | cut(cyl({ri_lip}, 12, segs=32) | align_z0({a0-3}) | move({u:.3f},{v:.3f},0))"
    if not with_base and MOTOR:
        s += f"\n  | cut(cyl(4.2, 10, segs=48) | align_z0({a0-1}) | move({MC[0]:.3f},{MC[1]:.3f},0))"
        s += f"\n  | cut(cyl(1.75, 10, segs=24) | align_z0({a0-1}) | move({MC[0]-8.5:.3f},{MC[1]:.3f},0)) | cut(cyl(1.75, 10, segs=24) | align_z0({a0-1}) | move({MC[0]+8.5:.3f},{MC[1]:.3f},0))"
    if with_base and MOTOR:
        s += f"\n  | cut(cyl(12.7, 10, segs=64) | align_z0({a0-1}) | move({MC[0]:.3f},{MC[1]:.3f},0))"
    s += '\n  | mat("pla", color=(0.78, 0.79, 0.81), roughness=0.5)'
    return s
S.append(wall(-30, 1.65, "vach_phai", True))
S.append(f"""de_hop = box({U1-U0}, 6, 54) | move({(U0+U1)/2}, {V0+3}, 0) | bevel(vertical, 4, segs=3)
  | cut(cyl(1.25, 12.5, segs=24) | align_z0(15.5) | move(-30, {V0+3}, 0)) | cut(cyl(1.25, 12.5, segs=24) | align_z0(15.5) | move(50, {V0+3}, 0))
  | cut(cyl(1.25, 12.5, segs=24) | align_z0(-28) | move(-30, {V0+3}, 0)) | cut(cyl(1.25, 12.5, segs=24) | align_z0(-28) | move(50, {V0+3}, 0))
  | mat("pla", color=(0.55, 0.57, 0.6), roughness=0.5)""")
S.append(wall(27, 1.5, "vach_trai", False))
def strip(txt, names):
    out, skip = [], False
    for ln in txt.split("\n"):
        m = re.match(r"^([a-z][a-z0-9_]*) = ", ln)
        if m: skip = m.group(1) in names
        elif not ln.startswith("  "): skip = False
        if not skip: out.append(ln)
    return "\n".join(out)
import re
if not MOTOR:
    S = [strip(x, {"banh_motor", "gia_n20", "motor_chay", "motor_lai"}) for x in S]
open("vi_sai_kep.forma", "w").write("\n".join(S) + "\n")
# canh lap voi banh sao (tan dung xe-tang-trinh-sat v2.1.0) -> work/vi-sai-kep/lap_dong_co.forma
import re, os
sc = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../xe-tang-trinh-sat/releases/v2.1.0/source/banh_xich.forma")).read()
def take(name):
    out = []; on = False
    for ln in sc.split("\n"):
        if re.match(rf"^{name} = ", ln): on = True; out.append(ln); continue
        if on:
            if ln.startswith("  "): out.append(ln)
            else: break
    return "\n".join(out)
A = 30.5 + 0.5 + 33.68     # mat ngoai banh sao (moay-o cach dau truc can 0.5)
lap = ["\n".join(S), "# --- banh sao (trinh sat v2.1.0), cam truc 2 mat vat cua can, vit M3 x 8 ---",
       take("_hom"), take("banh_sao"), take("nap_sao"),
       f"banh_sao_t = banh_sao | rot(180,0,0) | move(0,0,{A})",
       f"banh_sao_p = banh_sao | move(0,0,{-A})",
       f"nap_sao_t = nap_sao | move(0,0,{A})",
       f"nap_sao_p = nap_sao | rot(180,0,0) | move(0,0,{-A})",
       'del("banh_sao")', 'del("nap_sao")']
os.makedirs("../../work/vi-sai-kep", exist_ok=True)
_txt = "\n".join(lap)
_names = [n for n in re.findall(r"^([a-z][a-z0-9_]*) = ", _txt, re.M) if n not in ("banh_sao", "nap_sao")]
# xoay ve tu the dat hop that: de nam duoi (v -> z), day de o z = 0
_txt += "\n# --- tu the dat tren ban: truc chinh nam ngang, day de z = 0 ---\n" + "\n".join(f"{n} = {n} | rot(90,0,0) | move(0,0,{-V0})" for n in _names)
open("../../work/vi-sai-kep/" + ("lap_dong_co.forma" if MOTOR else "lap_quay_tay.forma"), "w").write(_txt + "\n")
print("S1", S1, "S2", S2, "PD", PD, "PL", PL, "th2", th2)
