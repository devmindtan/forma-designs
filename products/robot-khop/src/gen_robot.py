# Sinh robot_khop.forma — robot mo hinh dang nguoi ~126 mm, KHOP BI bam toan nhua (nguoi dung 2026-12-22).
import sys
RB, RS, ST = 3.5, 3.6, 2.0     # bi R3.5 (O7); hoc R3.6 (khe 0.1: chat, giu dang); co bi R2 (O4)
DL = 1.9                       # tam bi nam sau mat hoc 1.9 -> mieng hoc R = sqrt(3.6^2-1.9^2) = 3.06 < 3.5: bam qua (0.44/ben), 2 khe xe 0.8 cho mieng hoc mo ra
G = 3.0                        # khe giua 2 chi tiet: tam bi cach mat chot G + DL = 4.9
PEG, PH = 4.0, 4.25            # chot vuong 4 x 4 sau 5, lo 4.25 (0.125/ben: ep + nho keo 502)
SLOT = 4.6                     # ranh cho co bi O4 lat 90 do (khuyu, goi, hong, vai)
AX = {'+x': (1,0,0), '-x': (-1,0,0), '+y': (0,1,0), '-y': (0,-1,0), '+z': (0,0,1), '-z': (0,0,-1)}
ROT = {'+z': 'rot(0, 0, 0)', '-z': 'rot(180, 0, 0)', '+x': 'rot(0, 90, 0)', '-x': 'rot(0, -90, 0)'}
def f(v): return f"{v:.3f}"
def boxw(lo, hi):   # hop theo 2 goc (truc thang)
    c = [(a+b)/2 for a, b in zip(lo, hi)]; s = [abs(b-a) for a, b in zip(lo, hi)]
    return f"box({f(s[0])}, {f(s[1])}, {f(s[2])}) | move({f(c[0])}, {f(c[1])}, {f(c[2])})"
def span(c, d, a, b):  # doan [c+d*a, c+d*b] theo truc d, cac truc khac = 0
    return [c[i] + d[i]*a for i in range(3)], [c[i] + d[i]*b for i in range(3)]
def hoc(c, dk, slot=None):
    """Cat hoc bi tam c, mieng huong dk; slot: ranh cho co bi lat ve huong slot."""
    d = AX[dk]; perp = [i for i in range(3) if d[i] == 0]
    out = [f"sphere({RS}, segs=44) | rot(11, 7, 3.7) | move({f(c[0])}, {f(c[1])}, {f(c[2])})"]
    for k in range(2):      # 2 khe xe chu thap, sau 5 tu mat hoc
        a1, a2 = perp[k], perp[1-k]
        lo, hi = span(c, d, DL - 5.0, DL + 1.017)
        lo, hi = list(lo), list(hi)
        lo[a1], hi[a1] = c[a1] - 4.63, c[a1] + 4.63
        lo[a2], hi[a2] = c[a2] - 0.39, c[a2] + 0.41
        out.append(boxw(lo, hi))
    if slot:
        s = AX[slot]; w = [i for i in range(3) if d[i] == 0 and s[i] == 0][0]
        lo, hi = [0]*3, [0]*3
        for i in range(3):
            if d[i]: lo[i], hi[i] = sorted((c[i] - d[i]*2.3, c[i] + d[i]*(DL + 1.3)))
            elif s[i]: lo[i], hi[i] = sorted((c[i], c[i] + s[i]*7.013))
            else: lo[i], hi[i] = c[i] - SLOT/2 + 0.007, c[i] + SLOT/2 + 0.007
        out.append(boxw(lo, hi))
    return "".join(f"\n  | cut({o})" for o in out)
RBO = 4.8   # dau khoi o khop gap bo tron quanh tam bi R4.8 (< G+DL = 4.9): quay quanh bi khong quet vao chi tiet ben kia
def bo(c, dk, slot):
    """Giu: nua khong gian phia sau tam (nguoc mieng hoc) + tru R4.8 truc vuong goc mat phang gap, qua tam bi."""
    d = AX[dk]; s = AX[slot]; w = [i for i in range(3) if d[i] == 0 and s[i] == 0][0]
    lo, hi = [c[i]-80 for i in range(3)], [c[i]+80 for i in range(3)]
    for i in range(3):
        if d[i] > 0: hi[i] = c[i]
        if d[i] < 0: lo[i] = c[i]
    r = {0: 'rot(0, 90, 0)', 1: 'rot(90, 0, 0)', 2: 'rot(0, 0, 0)'}[w]
    return f"\n  | intersect({boxw(lo, hi)} | add(cyl({RBO}, 40, segs=64) | {r} | move({f(c[0])}, {f(c[1])}, {f(c[2])})))"
def vat(c, slot, dk):
    """Ben cam chot: cat 2 goc dau khoi trong tru R5.8 quanh tam bi (chua giua |s| < 2.6 cho lo chot) -> khoi ben kia quay qua."""
    sv = AX[slot]; d = AX[dk]; si = [i for i in range(3) if sv[i]][0]; w = [i for i in range(3) if d[i] == 0 and sv[i] == 0][0]
    r = {0: 'rot(0, 90, 0)', 1: 'rot(90, 0, 0)', 2: 'rot(0, 0, 0)'}[w]
    o = ""
    for sg in (1, -1):
        lo, hi = [c[i]-40 for i in range(3)], [c[i]+40 for i in range(3)]
        if sg > 0: lo[si] = c[si] + 2.6
        else: hi[si] = c[si] - 2.6
        o += f"\n  | cut(cyl(5.8, 40, segs=64) | {r} | move({f(c[0])}, {f(c[1])}, {f(c[2])}) | intersect({boxw(lo, hi)}))"
    return o
def lo_chot(face, dk):  # lo vuong cho chot, mieng o mat 'face', huong ra dk
    d = AX[dk]; lo, hi = span(face, d, -5.3, 0.5); lo, hi = list(lo), list(hi)
    for i in range(3):
        if d[i] == 0: lo[i], hi[i] = face[i] - PH/2, face[i] + PH/2
    return f"\n  | cut({boxw(lo, hi)})"
C = '| mat("pla", color=(0.78, 0.79, 0.81), roughness=0.5)'
C2 = '| mat("pla2", color=(0.55, 0.57, 0.6), roughness=0.5)'
CC = '| mat("chot", color=(0.85, 0.45, 0.2), roughness=0.5)'
def khoi(lo, hi, bv=1.0): return f"{boxw(lo, hi)} | bevel(all, {bv})"
L = []; pegs = []
def chot(name, face, dk):
    pegs.append(name)
    L.append(f"{name} = box({PEG}, {PEG}, 5) | move(0, 0, -2.5) | bevel(vertical, 0.4)\n  | add(cyl({ST}, {G+DL+0.5:.2f}, segs=32) | align_z0(-0.2))\n  | add(sphere({RB}, segs=48) | move(0, 0, {G+DL}))\n  | {ROT[dk]} | move({f(face[0])}, {f(face[1])}, {f(face[2])}) {CC}")
    d = AX[dk]; return [face[i] + d[i]*(G+DL) for i in range(3)]
# ---------------- toa do (z len, mat truoc -y) ----------------
# CHAN + BAN CHAN (in dung, ban chan xuong ban)
for sx, n in ((-1, 'p'), (1, 't')):
    x = 6.5*sx
    gk = [x, 0, 33 - DL]                 # tam bi goi
    L.append(f"""ong_chan_{n} = {khoi((x-5.5,-4.8,4.5),(x+5.5,4.8,33),1.0)}
  | add({khoi((x-6,-11,0),(x+6,6,5),1.2)}){hoc(gk,'+z','-y')}{bo(gk,'+z','-y')}
  {C2}""")
    # DUI: lo chot goi o day (z 36), hoc hong o dinh
    ch = [x, 0, 63 - G - DL - 0 + 0]     # placeholder
    gh = [x, 0, 60 - DL]
    L.append(f"""dui_{n} = {khoi((x-5.5,-4.8,36),(x+5.5,4.8,60),1.0)}{lo_chot([x,0,36],'-z')}{vat(gk,'-y','+z')}{hoc(gh,'+z','+y')}{bo(gh,'+z','+y')}
  {C}""")
    chot(f"chot_goi_{n}", [x, 0, 36], '-z')
# HONG (chau): z 63..73; chot hong xuong, chot eo len
L.append(f"""hong = {khoi((-11,-6,63),(11,6,73),1.5)}{lo_chot([-6.5,0,63],'-z')}{lo_chot([6.5,0,63],'-z')}{vat([-6.5,0,58.1],'+y','+z')}{vat([6.5,0,58.1],'+y','+z')}{lo_chot([0,0,73],'+z')}
  {C2}""")
chot("chot_hong_p", [-6.5, 0, 63], '-z'); chot("chot_hong_t", [6.5, 0, 63], '-z')
ce = chot("chot_eo", [0, 0, 73], '+z')
# THAN: z 76..106; hoc eo o day, chot co tren, chot vai 2 ben (z 100)
than = f"""than = {khoi((-14,-8,76),(14,8,106),2.0)}{hoc(ce,'-z')}{lo_chot([0,0,106],'+z')}{lo_chot([-14,0,100],'-x')}{lo_chot([14,0,100],'+x')}{vat([-18.9,0,100],'+z','-x')}{vat([18.9,0,100],'+z','+x')}
  | cut(box(16, 2, 12) | move(0, -8.6, 92) | bevel(vertical, 1))
  | add(box(12, 1.2, 8) | move(0, -7.6, 92) | bevel(vertical, 0.8))
  | cut(cyl(2.2, 3, segs=32) | rot(90, 0, 0) | move(0, -8.6, 85))"""
L.append(than + f"\n  {C}")
cn = chot("chot_co", [0, 0, 106], '+z')
# DAU: z 109..126; hoc co o day; kinh mat ngang, anten
L.append(f"""dau = {khoi((-10,-9,109),(10,9,126),2.5)}{hoc(cn,'-z')}
  | cut(box(15, 2, 4.5) | move(0, -9.2, 119) | bevel(vertical, 1.5))
  | add(cyl(1.2, 5, segs=24) | align_z0(125.5) | move(5, 0, 0)) | add(sphere(1.8, segs=32) | move(5, 0, 131))
  {C2}""")
# TAY: vai (chot tu than ra +-x), bap tay x 17..28 z 80..106, khuyu bi o day
for sx, n in ((-1, 'p'), (1, 't')):
    dk = '+x' if sx > 0 else '-x'
    cv = chot(f"chot_vai_{n}", [14*sx, 0, 100], dk)
    x0, x1 = sorted((17*sx, 28*sx)); xm = 22.5*sx
    inward = '-x' if sx > 0 else '+x'
    L.append(f"""bap_tay_{n} = {khoi((x0,-5.5,80),(x1,5.5,106),1.0)}{hoc(cv, inward, '+z')}{bo(cv, inward, '+z')}{lo_chot([xm,0,80],'-z')}{vat([xm,0,75.1],'+y','+z')}
  {C2}""")
    ck = chot(f"chot_khuyu_{n}", [xm, 0, 80], '-z')
    L.append(f"""cang_tay_{n} = {khoi((x0,-4.8,52),(x1,4.8,77),1.0)}{hoc(ck,'+z','+y')}{bo(ck,'+z','+y')}
  | add({khoi((xm-4.5,-6,43),(xm+4.5,6,52.5),1.5)})
  | cut(cyl(2.1, 14, segs=32) | rot(0, 90, 0) | move({f(xm)}, -1.5, 46.5))
  {C}""")
head = f"""# ROBOT MO HINH KHOP BI — SINH TU gen_robot.py (nguoi dung 2026-12-22: robot nguoi, khop bi bam, toan nhua, ~12 cm).
# CAO 131 (dinh anten), than ~126. 12 chi tiet than + 10 chot bi giong het nhau (mau cam).
# KHOP: chot bi rieng (vuong 4x4 sau 5 ep+keo vao lo 4.25 | co O4 | bi O7). Hoc bi R3.6 (khe 0.1 -> giu dang), tam sau mat 1.9 -> mieng O6.1
#   bam qua bi O7 (0.44/ben) nho 2 khe xe chu thap 0.8 x sau 5. Khe giua chi tiet 3. Ranh O4.6: goi gap ra sau, khuyu gap ra truoc,
#   hong da chan ra truoc, vai gio tay ngang ~90 do; quanh truc co bi: xoay 360 (vd vai xoay = vung tay truoc/sau).
# IN: moi chi tiet than in DUNG nhu tu the dung (mat co lo/hoc huong xuong ban hoac ngang), khong support; chot bi in dung (dau vuong xuong).
#   PLA, lop 0.12-0.16 cho bi tron. Khop qua chat: mai bi bang giay nham; qua long: 1 lop sap nen/son mong len bi.
# DUI / ONG CHAN / CANG TAY day 9.6 theo chieu gap (< 2 x 4.9): gap ~90 do khong cham. Thanh hoc theo chieu do 1.2.
# CHI TIEU: moi cap chi tiet giao = 0 (tru chot trong lo: ep 0.125 co chu dich; bi trong hoc: khe 0.1); moi chi tiet 1 khoi kin; thanh hoc >= 1.4.
"""
open(sys.argv[1] if len(sys.argv) > 1 else "robot_khop.forma", "w").write(head + "\n".join(L) + "\n")
print("chot:", len(pegs))
