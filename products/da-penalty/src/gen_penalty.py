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
def dove(y, g=0.0):
    return [(129.0, y-4-g), (138.0+g, y-6-g), (138.0+g, y+6+g), (129.0, y+4+g)]

# thu mon: tru treo (truc servo y0 z50) + than + 2 tay, mat phang yz, day 3 (x 137..140)
km = hull(circ(0, 50, 6) + [(-4, 30), (4, 30)])
kb = rrect(-13, 1.5, 13, 32, 4)
ka = rrect(-20, 22, 20, 28, 3)

src = f'''# DA PENALTY — tro choi da phat de ban (nhap dau, nhanh da-penalty/thiet-ke)
# Don vi mm. Truc: x tu cho nguoi da (x<0) toi khung thanh (x 130), y ngang, z len. Mat san z 0.
#
# LINH KIEN MUA (GIA DINH theo so lieu pho bien — chua do that, can nguoi dung xac nhan):
#   - Bi ve O16.
#   - Servo SG90: than 22.5 x 12.2 x 22.7, tai 32.2 x 2.5 (tu day 15.9..18.4), lo tai cach 27.8, truc cach dau than 6,
#     dinh truc + cang (horn) cach day ~33. Horn chu thap 20 x 6 x 1.6 + vit tam.
#   - Joystick KY-023: PCB 26 x 34 x 1.6, vom O19 cao ~16 tren PCB (lay tam PCB).
#   - Arduino Nano: 18 x 45, chan header xuong (~9), cong mini USB o dau ngan.
#   - Lo xo nen can sut: trong >= 5.4, ngoai <= 9, dai tu do ~25, day 0.6.
#   - Vit: M3 x 8 (xoay mam, nap che, mai, nap hop), M2 x 6 (servo kem theo).
#
# CHI TIEU NGHIEM THU:
#   C1 Bong lot giua cac thanh mang sut (khe 1/phia), can sut cham sau bong luc nghi.
#   C2 Mam sut xoay 3 nac -{AIM:.0f} / 0 / +{AIM:.0f} do; bong toi khung thanh lech y ~ -30 / 0 / +30 (dung giua 3 vung, mieng thanh 90).
#   C3 Nap che: tu phia khung thanh khong thay mang (chi thay khe mieng truoc); mam xoay het nac khong cham nap.
#   C4 Thu mon xoay +-38 do: khong cham cot, mai, san; chan cach san 1.5 (bong 16 khong lot duoi).
#   C5 Moi cap chi tiet giao = 0 (tru vit vao lo ren).
#   C6 In duoc: kin 1 khoi; thanh >= 1.2 cho cho chiu luc; khong overhang > 45 theo huong in ghi duoi.
#
# HUONG IN: san, de_thanh, mai_thanh, nap_hop, mam_sut: mat day xuong. nap_che: dung (noc bac cau 44).
#   thu_mon: nam, mat truoc xuong. can_sut: dung, num xuong. dau_sut: mat phang xuong.

# ---------- SAN (san): tam 185 x 120 x 4, thanh chan bong hai ben, 2 duoi en noi de khung thanh ----------
san = box(185, 120, 4) | move(37.5, 0, -2) | bevel(vertical, 4)
  | add(box(185, 3, 12) | move(37.5, 58.5, 6) | bevel(top_rim, 1))
  | add(box(185, 3, 12) | move(37.5, -58.5, 6) | bevel(top_rim, 1))
  | add(extrude2d({P(dove(30))}, -4, 0)) | add(extrude2d({P(dove(-30))}, -4, 0))
  | cut(cyl(1.35, 10, segs=24) | move({PIV[0]}, 0, 0))
{notch}  | cut(cyl(1.35, 10, segs=24) | move(-38, 27, 0)) | cut(cyl(1.35, 10, segs=24) | move(-38, -27, 0))
  | cut(cyl(1.35, 10, segs=24) | move(6, 27, 0)) | cut(cyl(1.35, 10, segs=24) | move(6, -27, 0))
  | mat("pla", color=(0.78, 0.79, 0.81), roughness=0.5)

# ---------- MAM SUT (mam_sut): xoay quanh vit M3 tai ({PIV[0]}, 0); san mam z 0.2..2.2 ----------
#   Mang bong rong 18 (bong 16 -> khe 1/phia). Vach sau x -50..-47 + vach dan huong x -34..-32 co lo O5.8 cho can O5.
#   Vau nac cau r1.2 nho 0.6 duoi mam tai ban kinh {RD:.0f} sau truc -> lot vao 3 hoc nac tren san.
#   Uon mam khi vuot nac: eps = 1.5*2*0.6/27^2 = 0.25% (PLA cho phep 2%).
mam_sut = extrude2d({P(hull(rrect(-50, -11, 6, 11, 2) + circ(PIV[0], 0, 12)))}, 0.2, 2.2) | bevel(top_rim, 0.5)
  | add(box(54, 2, 7.8) | move(-23, 10, 6.1)) | add(box(54, 2, 7.8) | move(-23, -10, 6.1))
  | add(box(3, 22, 13.8) | move(-48.5, 0, 9.1)) | add(box(2, 22, 13.8) | move(-33, 0, 9.1))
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

# ---------- DE KHUNG THANH (de_thanh): x 130..195; cot O-mieng 90 (y +-45), sau 18, hop dien x 148..195 ----------
de_thanh = box(65, 120, 4) | move(162.5, 0, -2) | bevel(vertical, 4)
  | cut(extrude2d({P(dove(30, 0.15))}, -5, 1)) | cut(extrude2d({P(dove(-30, 0.15))}, -5, 1))
  | add(box(6, 6, 34) | move(133, 48, 17)) | add(box(6, 6, 34) | move(133, -48, 17))
  | add(box(12, 2, 34) | move(142, 50, 17)) | add(box(12, 2, 34) | move(142, -50, 17))
  | add(box(47, 120, 34) | move(171.5, 0, 17) | bevel(vertical, 4) | cut(box(43, 116, 40) | move(171.5, 0, 20)))
  | add(box(4, 4, 34) | move(152, 56, 17)) | add(box(4, 4, 34) | move(152, -56, 17))
  | add(box(4, 4, 34) | move(191, 56, 17)) | add(box(4, 4, 34) | move(191, -56, 17))
  | add(box(4, 4, 34) | move(180, 56, 17)) | add(box(4, 4, 34) | move(180, -56, 17))
  | cut(cyl(1.35, 12, segs=24) | move(133, 48, 30)) | cut(cyl(1.35, 12, segs=24) | move(133, -48, 30))
  | cut(cyl(1.35, 12, segs=24) | move(152, 56, 30)) | cut(cyl(1.35, 12, segs=24) | move(152, -56, 30))
  | cut(cyl(1.35, 12, segs=24) | move(191, 56, 30)) | cut(cyl(1.35, 12, segs=24) | move(191, -56, 30))
  | cut(cyl(1.35, 12, segs=24) | move(180, 56, 30)) | cut(cyl(1.35, 12, segs=24) | move(180, -56, 30))
  | add(box(1.5, 45, 9) | move(154.75, -32.5, 4.5)) | add(box(1.5, 45, 9) | move(171.25, -32.5, 4.5))
  | add(box(18.4, 2, 12) | move(163, -9, 6))
  | cut(box(12, 8, 8) | move(163, -59, 12.6))
  | add(box(3, 3, 21.9) | move(166.5, -2.5, 10.95)) | add(box(3, 3, 21.9) | move(189.5, -2.5, 10.95))
  | add(box(3, 3, 21.9) | move(166.5, 22.5, 10.95)) | add(box(3, 3, 21.9) | move(189.5, 22.5, 10.95))
  | mat("pla", color=(0.78, 0.79, 0.81), roughness=0.5)

# ---------- MAI THANH (mai_thanh): z 34..36, x 130..160; khe cho thu mon x 136.5..140.5; gia servo x 156.1..159.1 ----------
mai_thanh = extrude2d([(130,-51),(148,-51),(148,-60),(160,-60),(160,60),(148,60),(148,51),(130,51)], 34, 36) | bevel(top_rim, 0.6)
  | cut(box(4, 64, 4) | move(138.5, 0, 35))
  | add(box(3, 40, 24) | move(157.6, 5, 48))
  | add(box(3, 8, 12) | move(157.6, -12, 42) | cut(box(4, 4, 20) | move(157.6, -12, 60)))
  | cut(box(4, 23.1, 12.8) | move(157.6, 5.25, 50))
  | cut(cyl(0.9, 6, segs=16) | rot(0, 90, 0) | move(157.6, -8.65, 50)) | cut(cyl(0.9, 6, segs=16) | rot(0, 90, 0) | move(157.6, 19.15, 50))
  | cut(cyl(4, 6, segs=32) | move(153, 30, 35))
  | cut(cyl(1.7, 6, segs=24) | move(133, 48, 35)) | cut(cyl(1.7, 6, segs=24) | move(133, -48, 35))
  | cut(cyl(1.7, 6, segs=24) | move(152, 56, 35)) | cut(cyl(1.7, 6, segs=24) | move(152, -56, 35))
  | mat("pla2", color=(0.55, 0.57, 0.6), roughness=0.5)

# ---------- NAP HOP (nap_hop): z 34..36, x 160..195; lo vom joystick O20.6 tai (178, 10); 4 chan ep PCB ----------
nap_hop = box(35, 120, 2) | move(177.5, 0, 35) | bevel(vertical, 4) | bevel(top_rim, 0.6)
  | cut(box(4, 120, 3) | move(160, 0, 35) | cut(box(5, 112, 4) | move(160, 0, 35)))
  | cut(cyl(10.3, 6, segs=64) | move(178, 10, 35))
  | add(box(3, 3, 10.5) | move(166.5, -2.5, 28.75)) | add(box(3, 3, 10.5) | move(189.5, -2.5, 28.75))
  | add(box(3, 3, 10.5) | move(166.5, 22.5, 28.75)) | add(box(3, 3, 10.5) | move(189.5, 22.5, 28.75))
  | cut(cyl(1.7, 6, segs=24) | move(191, 56, 35)) | cut(cyl(1.7, 6, segs=24) | move(191, -56, 35))
  | cut(cyl(1.7, 6, segs=24) | move(180, 56, 35)) | cut(cyl(1.7, 6, segs=24) | move(180, -56, 35))
  | mat("pla", color=(0.78, 0.79, 0.81), roughness=0.5)

# ---------- THU MON (thu_mon): tam day 3 (x 137..140) treo tren truc servo (y 0, z 50); hoc horn chu thap mat sau ----------
thu_mon = extrude2d({P(km)}, 0, 3) | add(extrude2d({P(kb)}, 0, 3)) | add(extrude2d({P(ka)}, 0, 3))
  | bevel(top_rim, 0.6)
  | cut(box(20.5, 6.4, 1.7) | move(0, 50, 2.16)) | cut(box(6.4, 20.5, 1.7) | move(0, 50, 2.16))
  | cut(cyl(1.1, 10, segs=16) | move(0, 50, 0))
  | rot(90, 0, 0) | rot(0, 0, 90) | move(137, 0, 0)
  | mat("tm", color=(0.95, 0.55, 0.15), roughness=0.5)

# ---------- MUA SAN (hien thi) ----------
servo = box(22.7, 22.5, 12.2) | move(160.65, 5.25, 50) | add(box(2.5, 32.2, 12) | move(154.85, 5.25, 50))
  | add(cyl(2.5, 10, segs=24) | rot(0, 90, 0) | move(144.3, 0, 50))
  | add(box(1.6, 20, 6) | move(139.2, 0, 50)) | add(box(1.6, 6, 20) | move(139.2, 0, 50))
  | mat("servo", color=(0.2, 0.3, 0.8))
nano = box(18, 45, 1.6) | move(163, -32.5, 9.8) | add(box(7.5, 4, 4) | move(163, -55.5, 12.6)) | mat("pcb", color=(0.1, 0.3, 0.6))
joystick = box(26, 34, 1.6) | move(178, 10, 22.7) | add(box(20, 20, 9) | move(178, 10, 28)) | add(sphere(9.5) | move(178, 10, 30) | cut(box(30, 30, 30) | move(178, 10, 15)))
  | add(cyl(2, 12, segs=16) | move(178, 10, 42)) | mat("js", color=(0.12, 0.12, 0.14))
'''
open(os.path.join(H, "da_penalty.forma"), "w").write(src)
print("ok")
