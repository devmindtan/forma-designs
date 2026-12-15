#!/usr/bin/env python3
"""Sinh src/mic_cai_ao.forma (dang mic cam tay mini, pin LiPo 502030). Chay: python3 gen_mic.py"""
import math, os
H = os.path.dirname(os.path.abspath(__file__))
def P(pts): return "[" + ",".join("(%.2f,%.2f)" % p for p in pts) + "]"
def rrect(x0, y0, x1, y1, r, n=16):
    pts = []
    for cx, cy, a0 in [(x1-r, y0+r, -90), (x1-r, y1-r, 0), (x0+r, y1-r, 90), (x0+r, y0+r, 180)]:
        for i in range(n+1):
            a = math.radians(a0 + 90*i/n); pts.append((cx+r*math.cos(a), cy+r*math.sin(a)))
    return pts

W, D, R = 36.0, 36.0, 17.9      # mat cat than (x, y), bo goc
T = 1.6                         # thanh
ZT = 64.0                       # dinh than
RH = 19.0                       # ban kinh dau mic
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
    n = max(6, int(40*math.cos(math.radians(lat))))
    for i in range(n):
        a = 360*i/n + (180/n if k % 2 else 0)
        # diem tren vom: tam (0,0,ZH1), ban kinh RH, vi do lat
        holes += f"  | cut(cyl(0.7, 6, segs=10) | rot(0, 90, 0) | move({RH}, 0, 0) | rot(0, {-lat}, 0) | move(0, 0, {ZH1}) | rot(0, 0, {a:.1f}))\n"
pass  # holes += f"  | cut(cyl(1.2, 4, segs=16) | move(0, 0, {ZH1 + RH - 0.8:.2f}) | rot(0, 0, 7))\n"

src = f'''# MIC CAI AO KHONG DAY — DANG MIC TRON (than tru O36 + dau O38, nguoi dung 2026-12-15 'lien khoi gi ki vay') (nhap 2026-12-15, nguoi dung: "trong giong cai mic", "gon lai", giu pin LiPo)
# Than det dung {W:.0f} x {D:.0f} (R{R:.0f}) cao {ZT:.0f} + DAU MIC tron O{2*RH:.0f} (tru 8 + vom) luoi lo O1.4 -> cao tong ~{ZH1+RH:.0f}.
# Ben trong (GIA DINH, chua do): lop TRUOC: ESP32 D1 Mini 31 x 39 dung (z 3..42, linh kien huong truoc);
#   lop SAU: sac TP4056 USB-C 17 x 26 (z 3..29, USB-C chia xuong DAY) + LiPo 602030 30 x 20 x 6 (nguoi dung chot 2026-12-15).
#   INMP441 14 x 13 tren nap, mat thu am huong len dau mic. Nut 6 x 6 mat truoc z 51 (tren ESP32, truoc LiPo).
# Mach giu nguyen (README). CHI TIET: than (in dung), nap (in phang), dau_mic (in up mieng xuong), chup, kep (in nam).
# GIU LINH KIEN: ESP32 truot trong 2 ray thanh ben; sac cam ranh day; pin nam tren ke z29.2-30.5 giua 2 gan, nap ep dinh;
#   nut ta lung vao thanh ngang z49-53; INMP441 cai duoi 2 vau tren nap. Khe ranh 0.25/ben.
# THAN 2 NUA (nguoi dung: 'mo ra lam 2'): than_truoc / than_sau cat o y = 0; ghep 2 vit M2 o z56 + vong_day o day;
#   go nap co go ngang z62-63 nam trong ranh than -> nap bi kep. DAU MIC: 4 ngon lay tren nap an vao ranh trong dau mic (an vao la khoa).
# CHI TIEU: giao = 0 moi cap (tru chot kep vao lo); in duoc 1 khoi kin; USB-C ho day; linh kien vua long; dau mic giua nap.
# KEP: ham dai 34, day 1.6, mo 3 cho vai: eps = 1.5*1.6*3/34^2 = 0.62 %.

_than = extrude2d({P(out)}, 0, {ZT}) | bevel(bottom_rim, 2, segs=6)
  | cut(extrude2d({P(inn)}, 1.6, {ZT + 1}))
  | cut(box(10, 4.4, 5) | move(0, -4.8, 0))
  | cut(cyl(3.3, 5, segs=24) | rot(90, 0, 0) | move(0, 17.2, 51))
  | cut(cyl(1.55, 4, segs=16) | rot(90, 0, 0) | move(0, -17.5, 18)) | cut(cyl(1.55, 4, segs=16) | rot(90, 0, 0) | move(0, -17.5, 42))
  # GIU LINH KIEN: ray ESP32 2 ben thanh (ranh 2.1 cho mach 1.6, truot tu tren xuong)
  | add(box(1.8, 1.2, 42) | move(16.0, 1.15, 22.6)) | add(box(1.8, 1.2, 42) | move(16.0, 4.45, 22.6))
  | add(box(1.8, 1.2, 42) | move(-16.0, 1.15, 22.6)) | add(box(1.8, 1.2, 42) | move(-16.0, 4.45, 22.6))
  # ranh day cho mach sac (ranh 2.1)
  | add(box(3, 1.2, 2.4) | move(6.5, -4.45, 2.6)) | add(box(3, 1.2, 2.4) | move(6.5, -1.15, 2.6))
  | add(box(3, 1.2, 2.4) | move(-6.5, -4.45, 2.6)) | add(box(3, 1.2, 2.4) | move(-6.5, -1.15, 2.6))
  # ke do pin (chan dinh mach sac) + 2 gan chan ngang pin; nap ep dinh pin
  | add(box(21, 6.4, 1.3) | move(0, -5.2, 29.85))
  | add(box(1.2, 9.5, 31.3) | move(10.9, -7.8, 44.85)) | add(box(1.2, 9.5, 31.3) | move(-10.9, -7.8, 44.85))
  # thanh ngang do lung nut bam
  | add(box(30, 2.6, 4) | move(0, 7.95, 51))
  # 2 VIT M2x20 ghep 2 nua (vit tu lung): tru O5, lo moi O1.7 nua truoc, lo thong O2.3 + hoc dau O4.2 nua sau
  | add(cyl(2.5, 17, segs=24) | rot(90, 0, 0) | move(13, 0, 56)) | add(cyl(2.5, 17, segs=24) | rot(90, 0, 0) | move(-13, 0, 56))
  | cut(cyl(0.85, 23, segs=12) | rot(90, 0, 0) | move(13, 0, 56)) | cut(cyl(0.85, 23, segs=12) | rot(90, 0, 0) | move(-13, 0, 56))
  | cut(cyl(1.15, 12, segs=12) | rot(90, 0, 0) | move(13, -6, 56)) | cut(cyl(1.15, 12, segs=12) | rot(90, 0, 0) | move(-13, -6, 56))
  | cut(cyl(2.1, 5, segs=20) | rot(90, 0, 0) | move(13, -11, 56)) | cut(cyl(2.1, 5, segs=20) | rot(90, 0, 0) | move(-13, -11, 56))
  # ranh ngoai o day than cho lay vong_day (z 4.6-5.4, sau 0.35)
  | cut(pipe(18.5, 17.7, 0.8, segs=128) | align_z0(4.6))
  # ranh trong mieng than giu go nap (nap bi kep giua 2 nua)
  | cut(extrude2d({P(rrect(-17, -17, 17, 17, 16.9))}, 62, 63))
  | mat("pla", color=(0.2, 0.2, 0.22), roughness=0.5)
than_truoc = _than | intersect(box(60, 30, 200) | move(0, 15, 50))
than_sau = _than | intersect(box(60, 30, 200) | move(0, -15, 50))
# vong day: om 2 nua o day (ep nhe 0.05, co the nho keo)
# vong_day: 6 ngon lay (ranh 1.2 tu z 2.5 len), vau trong 0.3 an vao ranh than -> khong tuot; go day om duoi than
#   eps = 1.5*1.15*0.3/5.5^2 = 1.7 %... giam vau con 0.25 -> 1.4 % (ngon in doc Z, <= 1.5 %)
vong_day = extrude2d({P(rrect(-19.2, -19.2, 19.2, 19.2, 19.1))}, -1.2, 8) | cut(extrude2d({P(rrect(-18.05, -18.05, 18.05, 18.05, 17.95))}, 0, 9))
  | cut(cyl(15, 5, segs=96) | align_z0(-2))
  | add(pipe(18.06, 17.8, 0.6, segs=128) | align_z0(4.7))
  | cut(box(1.2, 50, 6) | align_z0(2.5)) | cut(box(1.2, 50, 6) | align_z0(2.5) | rot(0, 0, 60)) | cut(box(1.2, 50, 6) | align_z0(2.5) | rot(0, 0, -60))
  | bevel(top_rim, 0.5) | mat("vien", color=(0.6, 0.6, 0.62), roughness=0.3, metallic=0.6)
# nap: tam {ZT}..{ZT+2} + go long vao than + coc O{2*RH-4} cao 2 cho dau mic up vao + 2 vau ke INMP441
nap = extrude2d({P(out)}, {ZT}, {ZT + 2}) | bevel(top_rim, 1.6, segs=6)
  | add(extrude2d({P(rrect(-W/2+T+0.2, -D/2+T+0.2, W/2-T-0.2, D/2-T-0.2, R-T-0.2))}, {ZT - 3}, {ZT}) | cut(extrude2d({P(rrect(-W/2+T+1.4, -D/2+T+1.4, W/2-T-1.4, D/2-T-1.4, R-T-1.4))}, {ZT - 4}, {ZT + 1})))
  | add(extrude2d({P(rrect(-16.9, -16.9, 16.9, 16.9, 16.8))}, 62.1, 62.9) | cut(extrude2d({P(rrect(-15.5, -15.5, 15.5, 15.5, 15.4))}, 61, 64)))
  # 4 ngon lay giu dau mic: vanh O34.4 day 1.0 cao 6, vau +0.15 (eps = 1.5*1*0.15/4.5^2 = 1.1 %, ngon in doc Z)
  | add(pipe(17.2, 16.2, 6, segs=96) | align_z0({ZT + 2}) | add(pipe(17.55, 17.0, 0.8, segs=96) | align_z0({ZT + 6.6}) | bevel(top_rim, 0.3))
      | cut(box(1.5, 40, 5) | align_z0({ZT + 3.5})) | cut(box(40, 1.5, 5) | align_z0({ZT + 3.5})))
  | cut(box(8, 4, 6) | move(0, -2, {ZT + 1}))
  # 2 vau mep giu INMP441 (khe 0.2 tren mat mach)
  | add(box(10, 1.4, 1.6) | move(0, 7.2, {ZT + 2.8}) | add(box(10, 0.9, 0.6) | move(0, 6.45, {ZT + 3.3})))
  | add(box(10, 1.4, 1.6) | move(0, -7.2, {ZT + 2.8}) | add(box(10, 0.9, 0.6) | move(0, -6.45, {ZT + 3.3})))
  | mat("pla", color=(0.2, 0.2, 0.22), roughness=0.5)
dau_mic = cyl({RH}, 7, segs=96) | align_z0({ZH0}) | add(sphere({RH}, segs=96) | move(0, 0, {ZH1}) | cut(box(40, 40, 20) | move(0, 0, {ZH1 - 10})))
  | cut(cyl({RH - 1.6}, 7.02, segs=96) | align_z0({ZH0 - 0.01})) | cut(sphere({RH - 1.6}, segs=96) | move(0, 0, {ZH1}))
  | cut(pipe({RH - 1.25}, {RH - 1.7}, 1.0, segs=96) | align_z0({ZT + 6.5}))
  | add(pipe({RH + 0.6}, {RH - 1}, 2.2, segs=96) | align_z0({ZH0}) | bevel(top_rim, 0.5) | bevel(bottom_rim, 0.5))
{holes}  | mat("luoi", color=(0.15, 0.15, 0.17), roughness=0.35, metallic=0.4)
chup = cyl(2.8, 3.2, segs=32) | align_z0(0) | bevel(top_rim, 0.6) | add(cyl(4.2, 0.55, segs=32) | align_z0(0))
  | rot(-90, 0, 0) | move(0, 15.15, 51)
  | mat("pla3", color=(0.9, 0.35, 0.2), roughness=0.5)
# kep ao (lung, y -9): tam ap than + uon chu U o tren + ham ngoai; 2 chot O2.8 cam lo than + keo
kep = box(14, 1.6, 40) | move(0, -18.8, 30)
  | add(box(14, 6, 1.6) | move(0, -21.0, 50.8)) | add(box(14, 1.6, 36) | move(0, -23.2, 33.6))
  | add(cyl(1.0, 14, segs=16) | rot(0, 90, 0) | move(0, -22.2, 17))
  | add(cyl(1.4, 1.6, segs=16) | rot(90, 0, 0) | move(0, -17.3, 18)) | add(cyl(1.4, 1.6, segs=16) | rot(90, 0, 0) | move(0, -17.3, 42))
  | mat("pla", color=(0.78, 0.79, 0.81), roughness=0.5)
# --- linh kien mua (GIA DINH) ---
esp32 = box(31, 1.6, 39) | move(0, 2.8, 22.5) | add(box(25, 3.2, 18) | move(0, 5.2, 30)) | mat("esp", color=(0.1, 0.1, 0.12))
sac = box(17, 1.6, 26) | move(0, -2.8, 16) | add(box(9, 3.2, 7.5) | move(0, -5.2, 6.3)) | mat("sac", color=(0.1, 0.3, 0.6))
pin = box(20, 6, 30) | move(0, -5.1, 45.6) | mat("pin", color=(0.75, 0.75, 0.8), metallic=0.5)
mic = box(14, 13, 1.0) | align_z0({ZT + 2}) | add(box(4, 3, 1) | align_z0({ZT + 3})) | mat("mic", color=(0.1, 0.1, 0.5))
nut = box(6, 5, 6) | move(0, 11.8, 51) | add(cyl(1.75, 0.8, segs=16) | align_z0(0) | rot(-90, 0, 0) | move(0, 14.3, 51)) | mat("nut", color=(0.15, 0.15, 0.15))
'''
open(os.path.join(H, "mic_cai_ao.forma"), "w").write(src)
print("ok")
