# Sinh ma Forma cho o tu ngan keo module. Chay: python3 gen_hop_ngan_keo.py  -> ghi hop_ngan_keo.forma
# O CO BAN: rong 60 (x) x cao 30 (z) x sau 90 (y). Bien the nx x nz o (vd 1x1 dung oc, 1x2 cao 60 dung mach).
# GHEP: duoi en truot tu MAT TRUOC theo truc y. Luoi (tongue) tren MAT TREN + MAT PHAI, ranh (groove) o MAT DUOI + MAT TRAI.
#   Moi o don vi 1 luoi/ranh dat giua o -> hop 1x2 khop voi 2 hop 1x1 ben canh, khong gioi han ca chieu ngang lan chieu cao.
U_W, U_H, D = 60.0, 30.0, 90.0
WT, WB = 1.6, 4.0          # thanh mong (co luoi) / thanh day (co ranh)
DT_B, DT_T, DT_H, CL = 8.0, 11.0, 2.5, 0.3   # duoi en: chan 8, mieng 11, cao 2.5, khe 0.3/phia (truot 90 mm, khong cung tay)
EF = 0.8                   # luoi ngan 0.8 o mat sau + loe ranh 1 mm o mat sau: chong phinh lop dau (vo in dung tren mat sau)
G = 0.4                    # khe ngan keo / vo moi phia

def dt(w0, w1, h):  # bien dang duoi en trong mat (u, v): u ngang, v cao
    return f"[({-w0/2},0),({w0/2},0),({w1/2},{h}),({-w1/2},{h})]"

def unit(name, nx, nz, color_vo, color_nk):
    W, H = U_W*nx, U_H*nz
    L = [f"# --- {name}: {nx} x {nz} o ({W:.0f} x {H:.0f} x {D:.0f}) ---",
         f"vo_{name} = box({W}, {D}, {H}) | move({W/2}, 0, {H/2})",
         f"  | cut(box({W-WT-WB}, {D-WT+0.01}, {H-WT-WB}) | move({WB+(W-WT-WB)/2}, {-WT/2-0.005}, {WB+(H-WT-WB)/2}))"]
    for i in range(nx):     # luoi tren / ranh duoi, chay theo y
        cx = U_W*(i+0.5)
        L.append(f"  | add(extrude2d({dt(DT_B,DT_T,DT_H)}, {-D/2+EF}, {D/2}) | rot(90, 0, 0) | rot(0, 0, 0) | move({cx}, 0, {H-0.01}))")
        L.append(f"  | cut(extrude2d({dt(DT_B+2*CL,DT_T+2*CL,DT_H+CL)}, {-D/2-1}, {D/2+1}) | rot(90, 0, 0) | move({cx}, 0, -0.01))")
        L.append(f"  | cut(extrude2d({dt(DT_B+2*CL+0.5,DT_T+2*CL+0.5,DT_H+CL+0.25)}, {-D/2-1}, {-D/2+1}) | rot(90, 0, 0) | move({cx}, 0, -0.01))")
    for k in range(nz):     # luoi phai / ranh trai
        cz = U_H*(k+0.5)
        L.append(f"  | add(extrude2d({dt(DT_B,DT_T,DT_H)}, {-D/2+EF}, {D/2}) | rot(90, 0, 0) | rot(0, 90, 0) | move({W-0.01}, 0, {cz}))")
        L.append(f"  | cut(extrude2d({dt(DT_B+2*CL,DT_T+2*CL,DT_H+CL)}, {-D/2-1}, {D/2+1}) | rot(90, 0, 0) | rot(0, 90, 0) | move(-0.01, 0, {cz}))")
        L.append(f"  | cut(extrude2d({dt(DT_B+2*CL+0.5,DT_T+2*CL+0.5,DT_H+CL+0.25)}, {-D/2-1}, {-D/2+1}) | rot(90, 0, 0) | rot(0, 90, 0) | move(-0.01, 0, {cz}))")
    L.append(f'  | mat("vo_{name}", color={color_vo}, roughness=0.5)')
    # ngan keo
    x0, x1 = WB+G, W-WT-G; z0, z1 = WB, H-WT-G; y1 = D/2-WT-G
    w, h = x1-x0, z1-z0; dl = y1-(-D/2)
    L += [f"nk_{name} = box({w}, {dl}, {h}) | move({(x0+x1)/2}, {(-D/2+y1)/2}, {(z0+z1)/2}) | bevel(vertical, 1, segs=2)",
          f"  | cut(box({w-2.4}, {dl-2.4}, {h}) | move({(x0+x1)/2}, {(-D/2+y1)/2}, {(z0+z1)/2+1.2}) | bevel(vertical, 0.5, segs=2))",
          f"  | add(box({W-1.0}, 2.0, {H-1.0}) | move({W/2}, {-D/2-1.0}, {H/2}) | bevel(vertical, 1.5, segs=3))",
          f"  | cut(cyl(9, 6, segs=48) | rot(90, 0, 0) | move({W/2}, {-D/2-1.0}, {H-1.0}))",
          f"  | cut(box(26, 0.6, 7) | move({W/2}, {-D/2-2.0}, {H*0.38:.1f}))",
          f'  | mat("nk_{name}", color={color_nk}, roughness=0.5)']
    return "\n".join(L)

HDR = """# TU NGAN KEO MODULE (nhap 2 - 2026-12-14, nguoi dung: "moi o deu phai co ngan keo... in nhieu hop nho roi rap lai,
#   mo rong len tren va sang ngang"). Sinh tu gen_hop_ngan_keo.py — SUA FILE .py, KHONG sua tay file nay.
# O don vi 60 x 30 x 90 (rong x cao x sau). Bien the: o1x1 (oc, vit, linh kien nho), o1x2 (60 x 60: mach, module).
# GHEP: truot duoi en tu mat truoc; luoi o mat TREN + PHAI, ranh o mat DUOI + TRAI (khe 0.3/phia, mieng 11 chan 8 cao 2.5;
#   luoi ngan 0.8 + ranh loe 1 mm o mat sau chong phinh lop dau).
#   1 luoi/ranh moi o don vi -> moi bien the khop voi nhau theo luoi 60 x 30. Ngan keo khe 0.4/phia.
# HUONG IN: vo dung tren MAT SAU (mat truoc ngua len) -> duoi en thang dung, khong support; ngan keo dung tren MAT TRUOC.
# MAT TRUOC ngan keo: lo moc tay O18 o mep tren, khe nhan 26 x 0.6.
# CHI TIEU: ngan keo khong cham vo; o ghep canh nhau (ngang + dung) khong giao; luoi vua ranh (khe 0.3, truot nhe tay); in duoc, 1 khoi;
#   moi chi tiet <= 220 x 220 x 250.
"""
src = HDR + unit("1x1", 1, 1, "(0.78, 0.79, 0.81)", "(0.9, 0.55, 0.2)") + "\n" + unit("1x2", 1, 2, "(0.55, 0.57, 0.6)", "(0.2, 0.55, 0.85)") + "\n"
open("hop_ngan_keo.forma", "w").write(src)
