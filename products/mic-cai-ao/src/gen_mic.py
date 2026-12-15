#!/usr/bin/env python3
"""Sinh src/mic_cai_ao.forma (dang mic cam tay mini, pin LiPo 502030). Chay: python3 gen_mic.py"""
import math, os
H = os.path.dirname(os.path.abspath(__file__))
def P(pts): return "[" + ",".join("(%.2f,%.2f)" % p for p in pts) + "]"
def rrect(x0, y0, x1, y1, r, n=8):
    pts = []
    for cx, cy, a0 in [(x1-r, y0+r, -90), (x1-r, y1-r, 0), (x0+r, y1-r, 90), (x0+r, y0+r, 180)]:
        for i in range(n+1):
            a = math.radians(a0 + 90*i/n); pts.append((cx+r*math.cos(a), cy+r*math.sin(a)))
    return pts

W, D, R = 37.0, 18.0, 8.0      # mat cat than (x, y), bo goc
T = 1.6                         # thanh
ZT = 64.0                       # dinh than
RH = 15.5                       # ban kinh dau mic
ZH0 = ZT + 2.0                  # day dau mic (tren nap)
ZH1 = ZH0 + 7.0                # het phan tru, bat dau vom
out = rrect(-W/2, -D/2, W/2, D/2, R)
inn = rrect(-W/2+T, -D/2+T, W/2-T, D/2-T, R-T)

# luoi dau mic: lo O1.4 huong tam
holes = ""
for z in []:
    n = 26
    for i in range(n):
        a = 360*i/n + (5 if int((z-ZH0)/2.4) % 2 else 0)
        holes += f"  | cut(cyl(0.7, 4, segs=12) | rot(0, 90, 0) | move({RH - 0.8:.2f}, 0, {z:.2f}) | rot(0, 0, {a + 0.37:.2f}))\n"
for k, lat in enumerate([6, 19, 32, 45, 58]):
    n = max(6, int(34*math.cos(math.radians(lat))))
    for i in range(n):
        a = 360*i/n + (180/n if k % 2 else 0)
        # diem tren vom: tam (0,0,ZH1), ban kinh RH, vi do lat
        holes += f"  | cut(cyl(0.7, 6, segs=10) | rot(0, 90, 0) | move({RH}, 0, 0) | rot(0, {-lat}, 0) | move(0, 0, {ZH1}) | rot(0, 0, {a:.1f}))\n"
pass  # holes += f"  | cut(cyl(1.2, 4, segs=16) | move(0, 0, {ZH1 + RH - 0.8:.2f}) | rot(0, 0, 7))\n"

src = f'''# MIC CAI AO KHONG DAY — DANG MIC MINI (nhap 2026-12-15, nguoi dung: "trong giong cai mic", "gon lai", giu pin LiPo)
# Than det dung {W:.0f} x {D:.0f} (R{R:.0f}) cao {ZT:.0f} + DAU MIC tron O{2*RH:.0f} (tru 8 + vom) luoi lo O1.4 -> cao tong ~{ZH1+RH:.0f}.
# Ben trong (GIA DINH, chua do): lop TRUOC: ESP32 D1 Mini 31 x 39 dung (z 3..42, linh kien huong truoc);
#   lop SAU: sac TP4056 USB-C 17 x 26 (z 3..29, USB-C chia xuong DAY) + LiPo 502030 30 x 20 x 5 (z 31..61).
#   INMP441 14 x 13 tren nap, mat thu am huong len dau mic. Nut 6 x 6 mat truoc z 51 (tren ESP32, truoc LiPo).
# Mach giu nguyen (README). CHI TIET: than (in dung), nap (in phang), dau_mic (in up mieng xuong), chup, kep (in nam).
# CHI TIEU: giao = 0 moi cap (tru chot kep vao lo); in duoc 1 khoi kin; USB-C ho day; linh kien vua long; dau mic giua nap.
# KEP: ham dai 34, day 1.6, mo 3 cho vai: eps = 1.5*1.6*3/34^2 = 0.62 %.

than = extrude2d({P(out)}, 0, {ZT}) | bevel(bottom_rim, 2, segs=6)
  | cut(extrude2d({P(inn)}, 1.6, {ZT + 1}))
  | cut(box(10, 4.4, 5) | move(0, -4.8, 0))
  | cut(cyl(3.3, 4, segs=24) | rot(90, 0, 0) | move(0, 8.5, 51))
  | cut(cyl(1.55, 4, segs=16) | rot(90, 0, 0) | move(0, -8.5, 18)) | cut(cyl(1.55, 4, segs=16) | rot(90, 0, 0) | move(0, -8.5, 42))
  | mat("pla", color=(0.2, 0.2, 0.22), roughness=0.5)
# nap: tam {ZT}..{ZT+2} + go long vao than + coc O{2*RH-4} cao 2 cho dau mic up vao + 2 vau ke INMP441
nap = extrude2d({P(out)}, {ZT}, {ZT + 2}) | bevel(top_rim, 1.6, segs=6)
  | add(extrude2d({P(rrect(-W/2+T+0.2, -D/2+T+0.2, W/2-T-0.2, D/2-T-0.2, R-T-0.2))}, {ZT - 3}, {ZT}) | cut(extrude2d({P(rrect(-W/2+T+1.4, -D/2+T+1.4, W/2-T-1.4, D/2-T-1.4, R-T-1.4))}, {ZT - 4}, {ZT + 1})))
  | add(pipe({RH - 1.8}, {RH - 3.2}, 3, segs=64) | align_z0({ZT + 2}) | intersect(box(30, 6, 10) | move(0, 0, {ZT + 3})))
  | cut(box(8, 4, 6) | move(0, -2, {ZT + 1}))
  | mat("pla", color=(0.2, 0.2, 0.22), roughness=0.5)
dau_mic = cyl({RH}, 7, segs=96) | align_z0({ZH0}) | add(sphere({RH}, segs=96) | move(0, 0, {ZH1}) | cut(box(40, 40, 20) | move(0, 0, {ZH1 - 10})))
  | cut(cyl({RH - 1.6}, 7.02, segs=96) | align_z0({ZH0 - 0.01})) | cut(sphere({RH - 1.6}, segs=96) | move(0, 0, {ZH1}))
  | add(pipe({RH + 0.6}, {RH - 1}, 2.2, segs=96) | align_z0({ZH0}) | bevel(top_rim, 0.5) | bevel(bottom_rim, 0.5))
{holes}  | mat("luoi", color=(0.15, 0.15, 0.17), roughness=0.35, metallic=0.4)
chup = cyl(2.8, 3.2, segs=32) | align_z0(0) | bevel(top_rim, 0.6) | add(cyl(4.2, 0.55, segs=32) | align_z0(0))
  | rot(-90, 0, 0) | move(0, 6.85, 51)
  | mat("pla3", color=(0.9, 0.35, 0.2), roughness=0.5)
# kep ao (lung, y -9): tam ap than + uon chu U o tren + ham ngoai; 2 chot O2.8 cam lo than + keo
kep = box(20, 1.6, 40) | move(0, -9.8, 30)
  | add(box(20, 6, 1.6) | move(0, -12.0, 50.8)) | add(box(20, 1.6, 36) | move(0, -14.2, 33.6))
  | add(cyl(1.0, 20, segs=16) | rot(0, 90, 0) | move(0, -13.2, 17))
  | add(cyl(1.4, 1.6, segs=16) | rot(90, 0, 0) | move(0, -8.3, 18)) | add(cyl(1.4, 1.6, segs=16) | rot(90, 0, 0) | move(0, -8.3, 42))
  | mat("pla", color=(0.78, 0.79, 0.81), roughness=0.5)
# --- linh kien mua (GIA DINH) ---
esp32 = box(31, 1.6, 39) | move(0, 2.8, 22.5) | add(box(25, 3.2, 18) | move(0, 5.2, 30)) | mat("esp", color=(0.1, 0.1, 0.12))
sac = box(17, 1.6, 26) | move(0, -2.8, 16) | add(box(9, 3.2, 7.5) | move(0, -5.2, 6.3)) | mat("sac", color=(0.1, 0.3, 0.6))
pin = box(20, 5, 30) | move(0, -4.6, 45.5) | mat("pin", color=(0.75, 0.75, 0.8), metallic=0.5)
mic = box(14, 13, 1.0) | align_z0({ZT + 2}) | add(box(4, 3, 1) | align_z0({ZT + 3})) | mat("mic", color=(0.1, 0.1, 0.5))
nut = box(6, 5, 6) | move(0, 3.5, 51) | add(cyl(1.75, 0.8, segs=16) | align_z0(0) | rot(-90, 0, 0) | move(0, 6.0, 51)) | mat("nut", color=(0.15, 0.15, 0.15))
'''
open(os.path.join(H, "mic_cai_ao.forma"), "w").write(src)
print("ok")
