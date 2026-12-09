"""Quet hanh trinh xoay: chan chong so voi mat, va mat so voi ray. Chay: python3 -I src/kiem_tra_xoay.py (tu thu muc san pham)."""
import sys, math, subprocess, re
sys.argv=['x']; sys.path.insert(0,'src')
import gen_ke_ban as g
tiles={f"manh_{r}_{s}":g.tile(s,r) for s in ("trai","phai") for r in ("truoc","sau")}
def rel(a):
    (py,pz),(fy,fz)=g.prop_top(a),g.prop_foot(a)
    return math.degrees(math.atan2(fz-pz,fy-py))+90-a
rels=[rel(a) for a in g.ANGLES]
print("goc chan chong so voi mat o 3 nac:",[round(r,1) for r in rels])
def run(src):
    open('work/_kiem_tra.forma','w').write(src)
    o=subprocess.run(['npx','-y','forma-3d','lint','work/_kiem_tra.forma'],capture_output=True,text=True).stdout
    return sorted(set(re.findall(r'(\w+)<->(\w+)=INTERSECTING',o)))
# 1) chan chong xoay tuong doi voi mat: quet rong hon 3 nac 15 do moi phia
lo,hi=min(rels)-21,max(rels)+15
bad=[]
r=lo
while r<=hi+0.01:
    src='units("mm")\n'+"\n".join(f"{n} = {c}" for n,c in tiles.items())+"\n"
    for sup in g.SUPPORTS:
        src+=f"cc_{sup[0]} = {g.prop_local()} | rot({r:.2f},0,0) | move({g.ear_x(sup):.3f},{g.S_PROP},{g.T_PIN})\n"
    hit=[h for h in run(src) if h[0].startswith('cc') or h[1].startswith('cc')]
    if hit: bad.append((round(r,1),hit))
    r+=3
print("chan chong vs mat, quet %.0f..%.0f do:"%(lo,hi), "KHONG KET" if not bad else bad)
# 2) mat xoay quanh ban le truoc so voi ray (khong co chan chong): 0..30 do
bad=[]
for a in range(0,31,3):
    src='units("mm")\n'+"\n".join(f"{n} = {c} | {g.board_pose(a)}" for n,c in tiles.items())+"\n"
    src+="\n".join(f"ray_{s[0]} = {g.rail(s)}" for s in g.SUPPORTS)+"\n"
    src+="\n".join(f"go_{s} = {g.ledge(s)} | {g.board_pose(a)}" for s in ("trai","phai"))+"\n"
    hit=[h for h in run(src) if any(x.startswith('ray') for x in h)]
    if hit: bad.append((a,hit))
print("mat vs ray khi xoay 0..30 do:", "KHONG KET" if not bad else bad)
