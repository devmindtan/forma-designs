# Mo phong robot-nhen: dung day (nghi -> dung) + di kieu trot (cap cheo). Xuat khung hinh PNG + GIF vao work/mo_phong/.
# Chay: limited python3 mo_phong.py  (moi khung: sinh .forma -> do z thap nhat -> ha xuong san -> render)
import json, math, os, subprocess, sys
from PIL import Image
D = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(D, "..", "work", "mo_phong"); os.makedirs(OUT, exist_ok=True)
NGHI, DUNG = (0, -6, -70), (0, -50, 50)
def lerp(a, b, t): return tuple(x + (y - x)*t for x, y in zip(a, b))
khung = []
for k in range(10):                                   # dung day 10 khung
    t = 0.5 - 0.5*math.cos(math.pi*k/9); khung.append(("Dung day", [lerp(NGHI, DUNG, t)]*4))
N = 16
for k in range(N*2):                                  # di trot 2 chu ky
    pose = []
    for i in range(4):
        p = (k/N + (0 if i in (0, 2) else 0.5)) % 1.0   # cap cheo: chan 1+3, chan 2+4
        if p < 0.5: yaw, lift = 15 - 60*p, 0.0
        else:
            q = (p - 0.5)/0.5; yaw, lift = -15 + 30*q, 22*math.sin(math.pi*q)
        pose.append((yaw, -50 - lift, 50 + 0.6*lift))
    khung.append(("Di (trot)", pose))
SAN = 'san = box(420, 420, 2) | move(0, 0, -1) | mat("san", color=(0.85, 0.86, 0.82), roughness=0.9)'
imgs = []
for n, (ten, pose) in enumerate(khung):
    f = os.path.join(OUT, "k.forma")
    subprocess.run(["python3", os.path.join(D, "gen_nhen.py"), f, "pose=" + json.dumps([list(map(float, p)) for p in pose])], check=True)
    j = json.loads(subprocess.run(["npx", "-y", "forma-3d", "eval", f, "--scene", "--json", "--no-strict"], capture_output=True, text=True).stdout)
    zmin = min(v["bbox_min"][2] for v in j["parts"].values())
    lines = [l if (l.startswith("#") or " | mat(" not in l) else l.replace(" | mat(", f" | move(0, 0, {-zmin:.3f}) | mat(", 1) for l in open(f).read().split("\n")]
    open(f, "w").write("\n".join(lines) + "\n" + SAN + "\n")
    png = os.path.join(OUT, f"k{n:03d}.png")
    subprocess.run(["npx", "-y", "forma-3d", "render", f, "--scene", "--view", "iso", "--size", "600", "--out", png], check=True, capture_output=True)
    imgs.append(Image.open(png).convert("P", palette=Image.ADAPTIVE)); print(n, ten, round(zmin, 1), flush=True)
imgs[0].save(os.path.join(OUT, "mo_phong.gif"), save_all=True, append_images=imgs[1:] + imgs[10:]*2, duration=110, loop=0)
os.remove(os.path.join(OUT, "k.forma"))
