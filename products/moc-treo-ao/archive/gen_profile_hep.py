import math
# --- params (mm) ---
PT, PH = 6.0, 68.0          # plate thickness (x), height (y)
B = 15.0                     # width (extrusion, z)
y0, Rc, xa = 24.0, 12.5, 14.5  # arm centreline height, bend radius, bend start x
L3 = 12.0                    # vertical lip length after bend
t0, t1 = 12.0, 8.5            # thickness root -> tip
Rf = 6.0                     # top root fillet
Rb = 8.5                     # bottom fillet = xa-PT so it ends tangent where the bend starts (no step)
Rp = 3.0                     # plate corner radius
# centreline samples
cl=[]
for i in range(0,11):        # straight from plate .. xa
    x=PT+0.5+ (xa-(PT+0.5))*i/10; cl.append(((x,y0),(1,0)))
for i in range(1,25):        # arc -90 -> 0, centre (xa, y0+Rc)
    a=-math.pi/2+ (math.pi/2)*i/24
    cl.append(((xa+Rc*math.cos(a), y0+Rc+Rc*math.sin(a)),(-math.sin(a),math.cos(a))))
for i in range(1,9):
    cl.append(((xa+Rc, y0+Rc+L3*i/8),(0,1)))
# arc length param for thickness
s=[0]
for k in range(1,len(cl)):
    (x1,y1),_=cl[k-1]; (x2,y2),_=cl[k]; s.append(s[-1]+math.hypot(x2-x1,y2-y1))
S=s[-1]
def th(k): return t0+(t1-t0)*s[k]/S
outer=[];inner=[]
for k,((x,y),(tx,ty)) in enumerate(cl):
    nx,ny=-ty,tx; h=th(k)/2
    outer.append((x-nx*h,y-ny*h)); inner.append((x+nx*h,y+ny*h))
# tip cap
(xe,ye),(tx,ty)=cl[-1]; nx,ny=-ty,tx; h=t1/2
cap=[]
for i in range(1,12):
    a=math.atan2(-ny,-nx)+math.pi*i/12   # from outer side round over the top to inner
    cap.append((xe+h*math.cos(a), ye+h*math.sin(a)))
yb=outer[0][1]; yt=inner[0][1]
def arc(cx,cy,r,a0,a1,n=6):
    return [(cx+r*math.cos(a0+(a1-a0)*i/n), cy+r*math.sin(a0+(a1-a0)*i/n)) for i in range(n+1)]
pts=[]
pts+=arc(Rp,Rp,Rp,math.pi,1.5*math.pi)                # bottom-left plate corner
pts+=arc(PT-Rp*0.5,Rp*0.5,Rp*0.5,1.5*math.pi,2*math.pi,3)  # bottom-right small round
pts+=arc(PT+Rb,yb-Rb,Rb,math.pi,0.5*math.pi,12)       # bottom bracket fillet (concave)
pts+=[p for p in outer if p[0]>PT+Rb+0.05]
pts+=cap
pts+=[p for p in reversed(inner) if p[0]>PT+Rf+0.05]
pts+=arc(PT+Rf,yt+Rf,Rf,1.5*math.pi,math.pi)          # top fillet (concave)
pts+=arc(PT-Rp*0.5,PH-Rp*0.5,Rp*0.5,0,0.5*math.pi,3)  # top-right
pts+=arc(Rp,PH-Rp,Rp,0.5*math.pi,math.pi)              # top-left
# dedupe
out=[]
for p in pts:
    p=(round(p[0],3),round(p[1],3))
    if not out or abs(p[0]-out[-1][0])+abs(p[1]-out[-1][1])>1e-3: out.append(p)
if abs(out[0][0]-out[-1][0])+abs(out[0][1]-out[-1][1])<1e-3: out.pop()
poly="["+",".join("(%g,%g)"%p for p in out)+"]"
# --- physics ---
W=3*9.81; SF=3
d= xa+ (Rc*0.3)          # load seat ~ bottom of bend, a bit beyond xa
M=W*SF*(d-PT)            # moment at root (plate face)
sig=6*M/(B*t0**2)
sig_nom=sig/SF
inner_r=Rc-t0/2; Kc=1+ t0/(2*inner_r)*0.6   # rough curved-beam inner-fibre factor
throat=xa+Rc-t1/2-PT
# section at bottom fillet: effective depth where fillet meets plate
print("# yb=%.2f yt=%.2f throat=%.1f tip_y=%.1f"%(yb,yt,throat,ye+h))
print("# M(SFx3)=%.0f N.mm  sigma_root=%.1f MPa (nominal %.1f)  curved Kc~%.2f -> %.1f MPa"%(M,sig,sig_nom,Kc,sig*Kc))
import sys
open(sys.argv[1] if len(sys.argv)>1 else 'hook_poly.txt','w').write(poly)
