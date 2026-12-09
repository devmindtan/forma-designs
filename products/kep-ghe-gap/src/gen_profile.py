# Sinh bien dang 2D kep ghe gap (mat phang XY; tuong x=0, ong ghe nam doc truc Z).
import sys
from math import *
D   = 18.0          # duong kinh ong khung ghe (do thuc te)
ri  = D/2 + (float(sys.argv[3]) if len(sys.argv) > 3 else 0.15)    # lo O18.3 (khe 0.15/phia); doi-khop-gai: 0.25 (O18.5)
t   = float(sys.argv[2]) if len(sys.argv) > 2 else 1.9   # day cang kep (doi-khop-gai v2.1: 2.5)
ro  = ri + t
T   = 4.0           # day de dan VHB
H   = 22.0          # nua chieu cao de (de dai 44; v1 60)
ao  = asin((D/2-1.25+t/2)/(ri+t/2))  # mieng mo D-2.5 -> moi cang cong 1.25
Rf  = 3.0           # bo goc noi cang-de
Rc  = 1.5           # bo goc de
cx  = T + ri        # tam ong
def P(a,r): return (cx+r*cos(a), r*sin(a))
def arc(c,r,a0,a1,n): return [(c[0]+r*cos(a0+(a1-a0)*i/n), c[1]+r*sin(a0+(a1-a0)*i/n)) for i in range(n+1)]
aj = pi - acos((cx-T)/ro)   # goc cang ngoai cham mat de
pts = []
pts += arc((Rc,-H+Rc),Rc,pi,1.5*pi,4)                 # goc (0,-H)
pts += arc((T-Rc,-H+Rc),Rc,1.5*pi,2*pi,4)              # goc (T,-H)
yj = ro*sin(aj)
# bo lom giua mat de x=T va vong ngoai: tam (T+Rf, y) cach tam ong ro+Rf
yf = -sqrt((ro+Rf)**2-(cx-T-Rf)**2)
af = atan2(yf, T+Rf-cx)                                 # huong tu tam ong toi tam bo
pts += [(T, yf)]
pts += arc((T+Rf,yf),Rf,pi,af+pi,6)[1:]
pts += arc((cx,0),ro,af,-ao,24)[1:]                     # vong ngoai duoi -> dau cang duoi
rm=(ri+ro)/2; tc=P(-ao,rm)
pts += arc(tc,t/2,-ao,-ao+pi,8)[1:]                      # dau cang bo tron (dan huong vao)
pts += arc((cx,0),ri,-ao,-2*pi+ao,60)[1:]               # vong trong (qua phia tuong)
tc=P(ao,rm)
pts += arc(tc,t/2,ao+pi,ao+2*pi,8)[1:]
pts += arc((cx,0),ro,ao,-af,24)[1:]
pts += arc((T+Rf,-yf),Rf,-af-pi,-pi,6)[1:]
pts += arc((T-Rc,H-Rc),Rc,0,0.5*pi,4)
pts += arc((Rc,H-Rc),Rc,0.5*pi,pi,4)
pts = [(round(x,3),round(y,3)) for x,y in pts]
open(sys.argv[1],'w').write(str(pts).replace(' ',''))
mo = 2*((ri+ro)/2*sin(ao) - t/2)
y = (D-mo)/2; L = (aj-ao)*rm
print(f"# do mo mieng {mo:.2f}  cong cang y={y:.2f}  L={L:.1f}  eps={1.5*t*y/L**2*100:.2f}%  cx={cx}")
B=25.0; E=2000.0; mu=0.4
P=B*t**2*E*(y/100*100)/1*0 if False else B*t**2*E*(1.5*t*y/L**2)/(6*L)
print(f"# luc uon moi cang P~{P:.0f} N, luc rut ghe ~{2*P*(mu+0.58)/(1-mu*0.58):.0f} N (PETG E~2 GPa, rong {B})")
