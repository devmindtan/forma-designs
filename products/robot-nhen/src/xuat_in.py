# Xuat file in robot-nhen: moi chi tiet in mot file, da xoay huong in, dat len ban (align_z0). Chay: python3 xuat_in.py <thu_muc_forma>
import sys, os, runpy
out = sys.argv[1]; sys.argv = [sys.argv[0], os.path.join(os.path.dirname(os.path.abspath(__file__)), "robot_nhen.forma")]
g = runpy.run_path(os.path.join(os.path.dirname(__file__), "gen_nhen.py"), run_name="gen")  # sinh robot_nhen.forma mac dinh
P = g["leg_parts"]()
src = open(os.path.join(os.path.dirname(__file__), "robot_nhen.forma")).read().split("\n")
def dong(n):   # v1.0.1: gom ca cac dong noi tiep ("  | ...") — truoc chi lay dong dau -> than mat hoc servo, lo day, gia
    i = [k for k, l in enumerate(src) if l.startswith(n + " ")][0]; t = src[i]
    while i + 1 < len(src) and src[i + 1].startswith("  |"): i += 1; t += " " + src[i].strip()
    return t.split(" = ", 1)[1].rsplit(" | mat(", 1)[0]
D = {  # ten: (bieu thuc, xoay huong in)
    "than": (dong("than"), "rot(0, 0, 0)"),                       # day xuong, support duoi 4 co om
    "nap_vom": (dong("nap_vom"), "rot(0, 0, 0)"),                 # mieng xuong
    "san_mach": (dong("san_mach"), "rot(0, 0, 0)"),
    "san_pin": (dong("san_pin"), "rot(0, 0, 0)"),                  # khung giu hop pin co san
    "mat_to": (dong("mat_1"), "rot(0, 0, 0)"), "mat_nho": (dong("mat_3"), "rot(0, 0, 0)"),
    "ga_hong": (P["ga_hong"][0], "rot(0, 0, 0)"),                 # vanh len
    "dui": (P["dui"][0], "rot(90, 0, 0)"),                        # mat mieng hoc servo nam phang tren ban (2 ma da tach)
    "ma_dui": (P["ma_dui"][0], "rot(-90, 0, 0)"),                 # mat ngoai ma xuong, moay o then hoa dung len
    "ma_dui_sau": (P["ma_dui_sau"][0], "rot(90, 0, 0)"),         # mat ngoai xuong, khac huong len; doi xung -> 1 file x 4
    "cang_chan": (P["cang_chan"][0], "rot(-90, 0, 0)"),           # ma SAU nam tren ban
    "ma_cang": (P["ma_cang"][0], "rot(90, 0, 0)"),                # mat ngoai ma xuong, moay o dung len
    "dem_chan": (P["dem_chan_in"][0], "rot(0, 0, 0)"),           # mieng ong xuong, dau bi len (in PETG)
    "kep_day": (g["KEP"], "rot(0, 90, 0)"),                       # in x 4 (1/chan, dinh vom dui), truc x dung: khong support
}
for k in ("ga_hong", "dui", "ma_dui", "cang_chan", "ma_cang", "dem_chan"):     # chan phai = guong chan trai -> 2 ban, moi ban x2
    e, r = D.pop(k)
    D[k + "_trai"] = (e, r); D[k + "_phai"] = (e, f"{r} | scale(1, -1, 1)")   # guong SAU khi xoay huong in -> cung mat nam tren ban
for k, (e, r) in D.items():
    open(os.path.join(out, f"robot_nhen_{k}.forma"), "w").write(f"p__{k} = ({e}) | {r} | align_z0(0)\n")
print(" ".join(D))
