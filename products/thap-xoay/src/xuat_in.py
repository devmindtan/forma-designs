# Xuat file in (da xoay huong in, dat xuong z=0): python3 xuat_in.py <thu_muc_stl> <thu_muc_3mf> <thu_muc_forma> [--step thu_muc]
import sys, os, subprocess; from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import gen_thap as g
F = os.environ.get('FORMA', '/home/devmindtan/.npm/_npx/2907ee8025c1ac5f/node_modules/.bin/forma-3d')
LAT = {'san_3', 'truc'}      # in up mat tren xuong ban
SL = {'hop_1': 4, 'hop_2': 4, 'chot': 4}
def ten(n): return f"{n}_x{SL[n]}" if n in SL else n
def chay():
    a = sys.argv[1:]; d = g.P_(); J = []
    for k in a[:3]: os.makedirs(k, exist_ok=True)
    for n, e in d.items():
        p = f"{a[2]}/{ten(n)}.forma"; open(p, 'w').write(f'units("mm")\n{n} = {e}{" | rot(180,0,0)" if n in LAT else ""} | align(x,center,0) | align(y,center,0) | align_z0(0) | {g.MAU(n)}\n')
        J += [(p, f"{a[0]}/{ten(n)}.stl"), (p, f"{a[1]}/{ten(n)}.3mf")]
        if '--step' in a: J.append((p, f"{a[a.index('--step')+1]}/{n}.step"))
    def x(j): r = subprocess.run([F, 'eval', j[0], '--unit', 'mm', '--out', j[1]], capture_output=True, text=True); return j[1], r.returncode, r.stderr[-200:] if r.returncode else ''
    with ThreadPoolExecutor(6) as ex: R = list(ex.map(x, J))
    for r in R:
        if r[1]: print('LOI', *r)
    print(len(R), 'file')
if __name__ == '__main__': chay()
