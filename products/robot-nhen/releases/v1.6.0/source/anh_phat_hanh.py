# BO ANH PHAT HANH robot-nhen (nguoi dung 2026-12-23: anh ban chot phai day du).
#   python3 anh_phat_hanh.py <thu_muc_source> <thu_muc_forma_in> <thu_muc_images>
#   - thu_muc_source: chua gen_nhen.py, tach_roi.py (src/ hoac releases/vX/source/)
#   - thu_muc_forma_in: file .forma tung chi tiet da xoay huong in (xuat_in.py)
# Anh nao khong dung duoc voi nguon cu (vd chi tiet chua co) thi bo qua, in ra ten.
import os, re, sys, runpy, subprocess, tempfile
src, fin, out = (os.path.abspath(a) for a in sys.argv[1:4])
os.makedirs(out, exist_ok=True)
tmp = tempfile.mkdtemp(prefix="anh_nhen_")
scene = os.path.join(tmp, "lap_rap.forma")
sys.argv = ["gen_nhen.py", scene]
G = runpy.run_path(os.path.join(src, "gen_nhen.py"))

defs, cur = {}, None
for l in open(scene).read().split("\n"):
    m = re.match(r"^([a-z_0-9]+) = (.*)$", l)
    if m: cur = m.group(1); defs[cur] = m.group(2)
    elif l.startswith("  |") and cur: defs[cur] += " " + l.strip()
    else: cur = None
def sp(e):
    i = e.rfind(" | mat("); return e[:i], e[i:]
def ghi(ten, dong):
    p = os.path.join(tmp, ten + ".forma"); open(p, "w").write("\n".join(dong) + "\n"); return p
def co(*ks): return [k for k in ks if k in defs]

canh = {}
canh["01_lap_rap_iso"] = (scene, "iso", 1400)
canh["02_lap_rap_4_goc"] = (scene, "quad", 1400)
# 03 tach roi (luoi danh so)
tr = os.path.join(tmp, "tach_roi.forma")
subprocess.run([sys.executable, os.path.join(src, "tach_roi.py"), fin, tr], check=True, stdout=subprocess.DEVNULL)
canh["03_tach_roi"] = (tr, "top", 1500)
# 04 tu the nghi
nghi = os.path.join(tmp, "nghi.forma")
sys.argv = ["gen_nhen.py", nghi, "af=-10", "at=-70"]; runpy.run_path(os.path.join(src, "gen_nhen.py"))
canh["04_tu_the_nghi"] = (nghi, "iso", 1200)
# 05 nhin phia sau (cong sac + cong tac neu co)
canh["05_phia_sau"] = (ghi("sau", [f"{k} = ({sp(e)[0]}) | rot(0, 0, 160){sp(e)[1]}" for k, e in defs.items()]), "iso", 1400)
# 06 ben trong (bo nap vom): mach, pin, nguon
trong = [f"{k} = {defs[k]}" for k in defs if not re.match(r"^(nap_vom|mat_\d)$", k) and not re.match(r"^(ga_hong|dui|ma_dui|ma_dui_sau|cang_chan|ma_cang|servo_dui|servo_goi|dem_chan|coi_dui|coi_goi|coi_xoay|vit_m3_dui|vit_m3_goi|kep_day_dui|kep_day_ga)_", k)]
canh["06_ben_trong"] = (ghi("trong", trong), "quad", 1400)
# 07 khoa nap: than + nap lat ngua
if "nap_vom" in defs:
    b, m = sp(defs["nap_vom"])
    canh["07_nap_vom_lat"] = (ghi("nap", [f"than = {defs['than']}", f"nap_vom = ({b}) | rot(180, 0, 0) | move(130, 0, 82){m}"]), "iso", 1400)
# 08 cat qua cong sac
if "mach_sac" in defs:
    canh["08_do_mach_sac"] = (ghi("sac", [f"{k} = ({sp(defs[k])[0]}) | intersect(box(48, 50, 30) | move(-32, 8, 8)){sp(defs[k])[1]}" for k in co("than", "mach_sac", "cong_tac")]), "iso", 1100)
# 09 mot chan tach khop (ma truoc dich ra theo truc)
P = G["leg_parts"](0.0, 0.0)
L = []
for k, c, d in (("ga_hong", "(0.78,0.79,0.81)", (0, 0, 0)), ("servo_dui", "(0.15,0.25,0.75)", (0, 0, 0)), ("dui", "(0.78,0.79,0.81)", (0, 0, 0)),
                ("ma_dui", "(0.55,0.57,0.6)", (0, 30, 0)), ("ma_dui_sau", "(0.55,0.57,0.6)", (0, -25, 0)), ("servo_goi", "(0.15,0.25,0.75)", (0, 0, 0)), ("cang_chan", "(0.78,0.79,0.81)", (0, 0, 0)),
                ("ma_cang", "(0.55,0.57,0.6)", (0, -30, 0))):
    if k in P: L.append(f"{k} = ({P[k][0]}) | move{d} | mat(\"{k}\", color={c}, roughness=0.5)")
canh["09_chan_tach_khop"] = (ghi("chan", L), "iso", 1300)
# 11 can canh cang chan (ca cang + ma + mui)
m_ = {"cang_chan": "(0.78,0.79,0.81)", "ma_cang": "(0.55,0.57,0.6)", "dem_chan": "(0.1,0.1,0.11)", "servo_goi": "(0.15,0.25,0.75)", "coi_goi": "(0.9,0.9,0.92)", "vit_m3_goi": "(0.75,0.6,0.2)"}
canh["11_cang_chan"] = (ghi("cang", [f"{k} = {P[k][0]} | mat(\"{k}\", color={c}, roughness=0.5)" for k, c in m_.items() if k in P]), "quad", 1400)
# 12 mieng hoc servo ga hong + dui: thanh ngang bat vit tai ngoai
X_, Z_, LF_ = G["XF"], G["ZF"], G["LF"]
canh["12_thanh_bat_vit_tai"] = (ghi("tai", [f"ga_hong = ({P['ga_hong'][0]}) | move({-X_}, 0, {-Z_}) | rot(90, 0, 0) | mat(\"a\", color=(0.78,0.79,0.81), roughness=0.5)",
    f"dui = ({P['dui'][0]}) | move({-X_-LF_}, 0, {-Z_}) | rot(-90, 0, 0) | move(60, 0, 0) | mat(\"b\", color=(0.55,0.57,0.6), roughness=0.5)"]), "quad", 1400)
# 13 mat cat ngang qua truc goi (vit M3, cang servo, hoc servo)
m2_ = dict(m_, dui="(0.6,0.7,0.6)"); m2_.pop("dem_chan")
canh["13_cat_khop_goi"] = (ghi("cat", [f"{k} = ({P[k][0]}) | move({-X_-LF_}, 0, {-Z_}) | intersect(box(70, 90, 40) | move(5, 0, -20.07)) | mat(\"{k}\", color={c}, roughness=0.5)" for k, c in m2_.items() if k in P]), "top", 1300)
# 10 huong in cac chi tiet (moi file in, xep hang)
fs = sorted(f for f in os.listdir(fin) if f.endswith(".forma"))
H = []
for i, f in enumerate(fs):
    l = open(os.path.join(fin, f)).read().strip(); n, e = l.split(" = ", 1)
    H.append(f"{n} = ({e}) | move({(i % 5) * 130}, {-(i // 5) * 130}, 0) | mat(\"pla\", color=(0.78, 0.79, 0.81), roughness=0.5)")
canh["10_huong_in"] = (ghi("huong_in", H), "iso", 1500)

def _ve(muc):
    ten, (f, v, sz) = muc
    r = subprocess.run(["limited", "timeout", "900", "npx", "-y", "forma-3d", "render", "--no-strict", "--scene", f, "--view", v, "--size", str(sz),
                        "--out", os.path.join(out, ten + ".png")], capture_output=True, text=True)
    print(ten, "OK" if r.returncode == 0 and os.path.exists(os.path.join(out, ten + ".png")) else "LOI " + (r.stderr or r.stdout)[-200:])
from concurrent.futures import ThreadPoolExecutor
with ThreadPoolExecutor(4) as ex: list(ex.map(_ve, canh.items()))   # 4 anh cung luc (<= 7 luong)
subprocess.run(["rm", "-rf", tmp])
