#!/usr/bin/env python3
"""Sinh src/da_penalty.forma. Chay: python3 gen_penalty.py"""
import math, os
H = os.path.dirname(os.path.abspath(__file__))

def P(pts): return "[" + ",".join("(%.2f,%.2f)" % p for p in pts) + "]"
def rrect(x0, y0, x1, y1, r, n=6):
    pts = []
    for cx, cy, a0 in [(x1-r, y0+r, -90), (x1-r, y1-r, 0), (x0+r, y1-r, 90), (x0+r, y0+r, 180)]:
        for i in range(n+1):
            a = math.radians(a0 + 90*i/n); pts.append((cx+r*math.cos(a), cy+r*math.sin(a)))
    return pts
def circ(cx, cy, r, n=32): return [(cx+r*math.cos(2*math.pi*i/n), cy+r*math.sin(2*math.pi*i/n)) for i in range(n)]
def hull(pts):
    pts = sorted(set((round(x,3), round(y,3)) for x, y in pts))
    def cr(o, a, b): return (a[0]-o[0])*(b[1]-o[1]) - (a[1]-o[1])*(b[0]-o[0])
    lo, up = [], []
    for p in pts:
        while len(lo) >= 2 and cr(lo[-2], lo[-1], p) <= 0: lo.pop()
        lo.append(p)
    for p in reversed(pts):
        while len(up) >= 2 and cr(up[-2], up[-1], p) <= 0: up.pop()
        up.append(p)
    return lo[:-1] + up[:-1]

PIV = (-20.0, 0.0)          # truc xoay mam sut
AIM = 13.0                  # goc ngam trai/phai (do)
RD = 27.0                   # ban kinh vau chot nac (detent)
ZB = 10.2                   # tam bong / truc can sut
def rotp(x, y, a):
    a = math.radians(a); dx, dy = x-PIV[0], y-PIV[1]
    return (PIV[0]+dx*math.cos(a)-dy*math.sin(a), PIV[1]+dx*math.sin(a)+dy*math.cos(a))

notch = ""
for a in (-AIM, 0, AIM):
    x, y = rotp(PIV[0]-RD, 0, a)
    notch += f"  | cut(sphere(1.5) | move({x:.2f}, {y:.2f}, 0.3))\n"

# duoi en (dovetail) noi san - de khung thanh
T = 2.4                     # day san / day de
def dove(y, g=0.0, x0=130.0):
    return [(x0-1, y-4-g), (x0+8+g, y-6-g), (x0+8+g, y+6+g), (x0-1, y+4+g)]

# thu mon: truc xoay o CHAN (servo nam duoi), y 0 z 2.1. Nghieng +-70 do de bay nguoi.
#   Ban rong h(d) theo khoang cach d tu truc: mep duoi cach san >= 0.5 khi nghieng 70 -> h <= (1.6 + 0.34 d)/0.94.
ZP = 3.7
def kprof():
    L = []
    for d, h in [(0, 3.6), (6, 3.6), (12, 6.0), (18, 8.0), (23, 10.0), (28, 10.0), (30, 8.0)]:
        L.append((h, ZP + d)); L.insert(0, (-h, ZP + d))
    return L
km = circ(0, ZP, 4.1, 40)
kb = rrect(-6, ZP + 20, 6, ZP + 28, 2)
kl = kprof()
src = f'''# DA PENALTY — tro choi da phat de ban (nhap dau, nhanh da-penalty/thiet-ke)
# Don vi mm. Truc: x tu cho nguoi da (x<0) toi khung thanh (x 130), y ngang, z len. Mat san z 0.
#
# LINH KIEN MUA (GIA DINH theo so lieu pho bien — chua do that, can nguoi dung xac nhan):
#   - Bi ve O16.
#   - Cang servo 1 nhanh: hub O7, dai 15 tu tam, ngon 4, day 1.6.
#   - Servo SG90: than 22.5 x 12.2 x 22.7, tai 32.2 x 2.5 (tu day 15.9..18.4), lo tai cach 27.8, truc cach dau than 6,
#     dinh truc + cang (horn) cach day ~33. Horn chu thap 20 x 6 x 1.6 + vit tam.
#   - Joystick KY-023: PCB 26 x 34 x 1.6, vom O19 cao ~16 tren PCB (lay tam PCB).
#   - Arduino Nano: 18 x 45, chan header xuong (nhua 2.5 + chan 6), cong mini USB o dau ngan.
#     Do tren 2 be o 2 DAU NGAN (vung khong co header), mat duoi PCB z 17 -> du cho cam dau Dupont cai duoi chan.
#     Dau xa: vach chan + 2 got z 18.8..20 (luon dau PCB vao duoi got roi ha dau USB xuong); dau USB: 2 vach ke.
#   - Lo xo nen can sut: trong >= 5.4, ngoai <= 9, dai tu do ~25, day 0.6.
#   - Vit: M3 x 8 (xoay mam, nap che, mai, nap hop), M2 x 6 (servo kem theo).
#
# CHI TIEU NGHIEM THU:
#   C1 Bong lot giua cac thanh mang sut (khe 1/phia), can sut cham sau bong luc nghi.
#   C2 Mam sut xoay 3 nac -{AIM:.0f} / 0 / +{AIM:.0f} do; bong toi khung thanh lech y ~ -30 / 0 / +30 (dung giua 3 vung, mieng thanh 90).
#   C3 Nap che: tu phia khung thanh khong thay mang (chi thay khe mieng truoc); mam xoay het nac khong cham nap.
#   C4 Thu mon xoay quanh truc o CHAN (servo duoi) +-70 do: khong cham cot, thanh ben, mai, san; nghieng 70 chan bong tai y 30.
#   C5 Moi cap chi tiet giao = 0 (tru vit vao lo ren).
#   C6 In duoc: kin 1 khoi; thanh >= 1.2 cho cho chiu luc; khong overhang > 45 theo huong in ghi duoi.
#
# HUONG IN: san, de_thanh, mai_thanh, nap_hop, mam_sut: mat day xuong. nap_che: dung (noc bac cau 44).
#   thu_mon: nam, mat truoc xuong. mai_thanh: phang. can_sut: dung, num xuong. dau_sut: mat phang xuong.

# ---------- SAN: 2 tam day {T} (in nhanh, vua ban 220): san_1 x -55..40 (cho da), san_2 x 40..130; noi duoi en ----------
san_1 = box(95, 120, {T}) | move(-7.5, 0, -{T/2}) | bevel(vertical, 4)
  | add(box(95, 1.6, 10) | move(-7.5, 59.2, 5) | bevel(top_rim, 0.6))
  | add(box(95, 1.6, 10) | move(-7.5, -59.2, 5) | bevel(top_rim, 0.6))
  | add(extrude2d({P(dove(30, 0, 40))}, -{T}, 0)) | add(extrude2d({P(dove(-30, 0, 40))}, -{T}, 0))
  | cut(cyl(1.35, 10, segs=24) | move({PIV[0]}, 0, 0))
{notch}  | cut(cyl(1.35, 10, segs=24) | move(-38, 27, 0)) | cut(cyl(1.35, 10, segs=24) | move(-38, -27, 0))
  | cut(cyl(1.35, 10, segs=24) | move(6, 27, 0)) | cut(cyl(1.35, 10, segs=24) | move(6, -27, 0))
  | mat("pla", color=(0.78, 0.79, 0.81), roughness=0.5)
san_2 = box(90, 120, {T}) | move(85, 0, -{T/2}) | bevel(vertical, 4)
  | add(box(90, 1.6, 10) | move(85, 59.2, 5) | bevel(top_rim, 0.6))
  | add(box(90, 1.6, 10) | move(85, -59.2, 5) | bevel(top_rim, 0.6))
  | cut(extrude2d({P(dove(30, 0.15, 40))}, -5, 1)) | cut(extrude2d({P(dove(-30, 0.15, 40))}, -5, 1))
  | add(extrude2d({P(dove(30))}, -{T}, 0)) | add(extrude2d({P(dove(-30))}, -{T}, 0))
  | mat("pla", color=(0.78, 0.79, 0.81), roughness=0.5)

# ---------- MAM SUT (mam_sut): xoay quanh vit M3 tai ({PIV[0]}, 0); san mam z 0.2..2.2 ----------
#   Mang bong rong 18 (bong 16 -> khe 1/phia). Vach sau x -50..-47 + vach dan huong x -34..-32 co lo O5.8 cho can O5.
#   Vau nac cau r1.2 nho 0.6 duoi mam tai ban kinh {RD:.0f} sau truc -> lot vao 3 hoc nac tren san.
#   Uon mam khi vuot nac: eps = 1.5*2*0.6/27^2 = 0.25% (PLA cho phep 2%).
mam_sut = extrude2d([(-50,-11),(6,-11),(6,11),(-50,11)], 0.2, 2.2) | bevel(bottom_rim, 0.4)
  | add(box(54, 2, 7.8) | move(-23, 10, 6.1)) | add(box(54, 2, 7.8) | move(-23, -10, 6.1))
  | add(box(3, 22, 13.8) | move(-48.5, 0, 9.1)) | add(box(2, 22, 13.8) | move(-33, 0, 9.1))
  | bevel(top_rim, 0.5)
  | cut(cyl(2.9, 30, segs=32) | rot(0, 90, 0) | move(-40, 0, {ZB}))
  | add(sphere(1.2) | move({PIV[0]-RD}, 0, 0.8))
  | cut(cyl(1.7, 10, segs=24) | move({PIV[0]}, 0, 0))
  | mat("pla2", color=(0.55, 0.57, 0.6), roughness=0.5)

# ---------- CAN SUT (can_sut): num + can O5 (x -64..-12); DAU SUT (dau_sut) dan vao dau can ----------
#   Nghi: num ap vach sau (x -50), dau sut x -12..-8 cham lung bong (tam x 0). Keo num lui 10 -> lo xo (x -32..-12) nen 20 -> 10.
can_sut = cyl(2.5, 42, segs=32) | align_z0(0) | rot(0, 90, 0) | move(-54, 0, {ZB})
  | add(cyl(6, 8, segs=48) | align_z0(0) | rot(0, 90, 0) | move(-58, 0, {ZB}) | bevel(top_rim, 1) | bevel(bottom_rim, 1))
  | mat("pla", color=(0.78, 0.79, 0.81), roughness=0.5)
dau_sut = cyl(5, 4, segs=48) | align_z0(0) | rot(0, 90, 0) | move(-12, 0, {ZB}) | bevel(top_rim, 0.6)
  | cut(cyl(2.6, 3.2, segs=32) | align_z0(0) | rot(0, 90, 0) | move(-12.01, 0, {ZB}))
  | mat("pla2", color=(0.55, 0.57, 0.6), roughness=0.5)
lo_xo = tube([{",".join("(%.2f,%.2f,%.2f)" % (-32+20*i/96, 3.6*math.cos(2*math.pi*i/12), ZB+3.6*math.sin(2*math.pi*i/12)) for i in range(97))}], 0.3)
  | mat("thep", color=(0.6, 0.6, 0.65))
bong = sphere(8) | move(0, 0, {ZB}) | mat("bi", color=(0.3, 0.6, 0.9), roughness=0.1)

# ---------- NAP CHE (nap_che): che mam sut, ho phia sau cho nguoi da; khe mieng truoc + lo nap bong O18 ----------
nap_che = box(60, 48, 24) | move(-16, 0, 12) | bevel(vertical, 3)
  | cut(box(58, 44, 22) | move(-17, 0, 11))
  | cut(box(10, 34, 20) | move(13, 0, 10))
  | cut(cyl(9.5, 10, segs=48) | move(0, 0, 22))
  | add(box(10, 6, 2.5) | move(-38, 27, 1.25) | bevel(vertical, 1)) | add(box(10, 6, 2.5) | move(-38, -27, 1.25) | bevel(vertical, 1))
  | add(box(10, 6, 2.5) | move(6, 27, 1.25) | bevel(vertical, 1)) | add(box(10, 6, 2.5) | move(6, -27, 1.25) | bevel(vertical, 1))
  | cut(cyl(1.7, 10, segs=24) | move(-38, 27, 0)) | cut(cyl(1.7, 10, segs=24) | move(-38, -27, 0))
  | cut(cyl(1.7, 10, segs=24) | move(6, 27, 0)) | cut(cyl(1.7, 10, segs=24) | move(6, -27, 0))
  | mat("pla", color=(0.78, 0.79, 0.81), roughness=0.5)

# ---------- DE KHUNG THANH (de_thanh): x 130..195; mieng thanh 90 x 40; hop dien x 148..195 ----------
#   Servo SG90 nam DUOI: than tua ban (day than z -2.4), truc doc x huong ve san tai (y 0, z {ZP}); khe san cho truc/cang/thu mon.
de_thanh = box(65, 120, {T}) | move(162.5, 0, -{T/2}) | bevel(vertical, 4)
  | cut(extrude2d({P(dove(30, 0.15))}, -5, 1)) | cut(extrude2d({P(dove(-30, 0.15))}, -5, 1))
  | add(box(6, 6, 40) | move(133, 48, 20)) | add(box(6, 6, 40) | move(133, -48, 20))
  | add(box(12, 2, 40) | move(142, 50, 20)) | add(box(12, 2, 40) | move(142, -50, 20))
  | add(box(47, 120, 40) | move(171.5, 0, 20) | bevel(vertical, 4) | cut(box(43, 116, 46) | move(171.5, 0, 23)))
  | add(box(4, 4, 40) | move(152, 56, 20)) | add(box(4, 4, 40) | move(152, -56, 20))
  | add(box(4, 4, 40) | move(191, 56, 20)) | add(box(4, 4, 40) | move(191, -56, 20))
  | add(box(4, 4, 40) | move(180, 56, 20)) | add(box(4, 4, 40) | move(180, -56, 20))
  | cut(cyl(1.35, 12, segs=24) | move(133, 48, 36)) | cut(cyl(1.35, 12, segs=24) | move(133, -48, 36))
  | cut(cyl(1.35, 12, segs=24) | move(152, 56, 36)) | cut(cyl(1.35, 12, segs=24) | move(152, -56, 36))
  | cut(cyl(1.35, 12, segs=24) | move(191, 56, 36)) | cut(cyl(1.35, 12, segs=24) | move(191, -56, 36))
  | cut(cyl(1.35, 12, segs=24) | move(180, 56, 36)) | cut(cyl(1.35, 12, segs=24) | move(180, -56, 36))
  | add(box(16, 3.3, 17) | move(163, -55.85, 8.5)) | add(box(2.5, 1.2, 21) | move(156.5, -58.0, 10.5)) | add(box(2.5, 1.2, 21) | move(169.5, -58.0, 10.5))
  | add(box(16, 2.6, 17) | move(163, -13.3, 8.5)) | add(box(16, 1.0, 21) | move(163, -11.5, 10.5))
  | add(box(3, 3.2, 1.2) | move(156.5, -12.4, 19.4)) | add(box(3, 3.2, 1.2) | move(169.5, -12.4, 19.4))
  | cut(box(12, 4, 8) | move(163, -60, 20.6))
  | add(box(3, 34, 14) | move(158.6, 5.5, 7))
  | cut(box(23.4, 23.1, 30) | move(161.85, 5.25, 0)) | cut(box(3, 33, 30) | move(155.85, 5.25, 0))
  | cut(cyl(0.9, 6, segs=16) | rot(0, 90, 0) | move(158.6, -8.65, {ZP})) | cut(cyl(0.9, 6, segs=16) | rot(0, 90, 0) | move(158.6, 19.15, {ZP}))
  | cut(box(14, 14, 20) | move(143.5, 0, 0))
  | cut(box(3, 15, 11) | move(149, 0, 4.5))
  | add(box(3, 3, 27.9) | move(160, 25.5, 13.95)) | add(box(3, 3, 27.9) | move(191, 25.5, 13.95))
  | add(box(3, 3, 27.9) | move(160, 48.5, 13.95)) | add(box(3, 3, 27.9) | move(191, 48.5, 13.95))
  | mat("pla", color=(0.78, 0.79, 0.81), roughness=0.5)

# ---------- MAI THANH (mai_thanh): xa ngang + mai z 40..42, x 130..156 ----------
mai_thanh = extrude2d([(130,-51),(148,-51),(148,-60),(156,-60),(156,60),(148,60),(148,51),(130,51)], 40, 42) | bevel(top_rim, 0.6)
  | cut(cyl(1.7, 6, segs=24) | move(133, 48, 41)) | cut(cyl(1.7, 6, segs=24) | move(133, -48, 41))
  | cut(cyl(1.7, 6, segs=24) | move(152, 56, 41)) | cut(cyl(1.7, 6, segs=24) | move(152, -56, 41))
  | mat("pla2", color=(0.55, 0.57, 0.6), roughness=0.5)

# ---------- NAP HOP (nap_hop): z 40..42, x 156..195; lo vom joystick O18 (vom O19 tam z 36 -> o z 40 vom chi con O17.2, khe 0.4; vat mieng tren) tai (175.5, 37); 4 chan ep PCB ----------
nap_hop = box(39, 120, 2) | move(175.5, 0, 41) | bevel(vertical, 4) | bevel(top_rim, 0.6)
  | cut(cyl(9.0, 6, segs=64) | move(175.5, 37, 41)) | cut(cone(9.0, 9.8, 0.81) | move(175.5, 37, 41.2))
  | add(box(3, 3, 10.5) | move(160, 25.5, 34.75)) | add(box(3, 3, 10.5) | move(191, 25.5, 34.75))
  | add(box(3, 3, 10.5) | move(160, 48.5, 34.75)) | add(box(3, 3, 10.5) | move(191, 48.5, 34.75))
  | cut(cyl(1.7, 6, segs=24) | move(191, 56, 41)) | cut(cyl(1.7, 6, segs=24) | move(191, -56, 41))
  | cut(cyl(1.7, 6, segs=24) | move(180, 56, 41)) | cut(cyl(1.7, 6, segs=24) | move(180, -56, 41))
  | mat("pla", color=(0.78, 0.79, 0.81), roughness=0.5)

# ---------- THU MON (thu_mon): tam day 3 (x 137..140), truc o chan (y 0, z {ZP}); hoc cang servo 1 nhanh (huong len) mat sau ----------
thu_mon = extrude2d({P(km)}, 0, 3) | add(extrude2d({P(kl)}, 0, 3)) | add(extrude2d({P(kb)}, 0, 3))
  | add(extrude2d({P(circ(0, ZP + 30.3, 5))}, 0, 3))
  | bevel(top_rim, 0.6)
  | cut(extrude2d({P(hull(circ(0, ZP, 3.6) + circ(0, ZP + 15, 2.1)))}, 1.3, 4))
  | cut(cyl(1.1, 10, segs=16) | move(0, {ZP}, 0))
  | rot(90, 0, 0) | rot(0, 0, 90) | move(137, 0, 0)
  | mat("tm", color=(0.95, 0.55, 0.15), roughness=0.5)

# ---------- MUA SAN (hien thi) ----------
servo = box(22.7, 22.5, 12.2) | move(161.65, 5.25, {ZP}) | add(box(2.5, 32.2, 12) | move(155.85, 5.25, {ZP}))
  | add(cyl(2.5, 10, segs=24) | rot(0, 90, 0) | move(145.3, 0, {ZP}))
  | add(extrude2d({P(hull(circ(0, ZP, 3.5) + circ(0, ZP + 15, 2)))}, 0, 1.6) | rot(90, 0, 0) | rot(0, 0, 90) | move(140, 0, 0))
  | mat("servo", color=(0.2, 0.3, 0.8))
nano = box(18, 45, 1.6) | move(163, -34.5, 17.8) | add(box(7.5, 4, 4) | move(163, -57.5, 20.6))
  | add(box(2.5, 38.1, 2.5) | move(155.37, -34.5, 15.75)) | add(box(2.5, 38.1, 2.5) | move(170.63, -34.5, 15.75))
  | add(box(0.64, 36, 6) | move(155.37, -34.5, 11.5)) | add(box(0.64, 36, 6) | move(170.63, -34.5, 11.5)) | mat("pcb", color=(0.1, 0.3, 0.6))
joystick = box(34, 26, 1.6) | move(175.5, 37, 28.7) | add(box(20, 20, 9) | move(175.5, 37, 34)) | add(sphere(9.5) | move(175.5, 37, 36) | cut(box(30, 30, 30) | move(175.5, 37, 21)))
  | add(cyl(2, 12, segs=16) | move(175.5, 37, 48)) | mat("js", color=(0.12, 0.12, 0.14))
'''
open(os.path.join(H, "da_penalty.forma"), "w").write(src)
print("ok")
