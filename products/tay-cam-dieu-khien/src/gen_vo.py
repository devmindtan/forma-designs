"""Sinh bien dang vo tay cam (SDF hop lai muot) -> cac duong bao lech (offset) cho loft/extrude Forma.
Chay: python3 gen_vo.py > vo.inc (dan vao tay_cam.forma)."""
import math
def sbox(x,y,cx,cy,hx,hy,r):
    qx=abs(x-cx)-hx+r; qy=abs(y-cy)-hy+r
    return math.hypot(max(qx,0),max(qy,0))+min(max(qx,qy),0)-r
def scap(x,y,ax,ay,bx,by,r):
    px,py=x-ax,y-ay; dx,dy=bx-ax,by-ay
    h=max(0,min(1,(px*dx+py*dy)/(dx*dx+dy*dy)))
    return math.hypot(px-dx*h,py-dy*h)-r
def smin(a,b,k):
    h=max(0,min(1,0.5+0.5*(b-a)/k)); return b*(1-h)+a*h-k*h*(1-h)
# THAN: hop giua quanh man (0,8) nua 42 x 34 R12; 2 tay nam = capsule (+-52,6)->(+-48,-30) R21; hop muot k 10
def sdf(x,y):
    a=sbox(x,y,0,8,43.5,34,9)
    l=scap(x,y,-55,6,-55,-31,18); r=scap(x,y,55,6,55,-31,18)
    return smin(a,smin(l,r,4),10)
def grip(x,y):
    return scap(x,y,55,2,55,-31,18)
O=(0.0,2.0)
def contour(f,off,n=220,O=O):
    pts=[]
    for i in range(n):
        t=2*math.pi*i/n; c,s=math.cos(t),math.sin(t)
        lo,hi=0.0,150.0
        assert f(O[0],O[1])+off<0
        # tia: tim diem xa nhat co f+off<0 (lay bien ngoai cung)
        rr=[k*0.25 for k in range(600)]
        last=0
        for r in rr:
            if f(O[0]+c*r,O[1]+s*r)+off<0: last=r
        lo,hi=last,last+0.25
        for _ in range(30):
            m=(lo+hi)/2
            if f(O[0]+c*m,O[1]+s*m)+off<0: lo=m
            else: hi=m
        pts.append((round(O[0]+c*lo,3),round(O[1]+s*lo,3)))
    return pts
def dedup(p):
    q=[]
    for a in p:
        if not q or math.hypot(a[0]-q[-1][0],a[1]-q[-1][1])>0.05: q.append(a)
    if math.hypot(q[0][0]-q[-1][0],q[0][1]-q[-1][1])<0.05: q.pop()
    return q
def fmt(p):
    p=dedup(p)
    return "["+",".join(f"({x},{y})" for x,y in p)+"]"
out=[]
# vo ngoai: day 26 (z -13..13), bo canh tren R5, canh duoi R5
def offz(z,R=5,top=13,bot=-13):
    d=max(0,z-(top-R),(bot+R)-z)
    return R-math.sqrt(max(0,R*R-d*d))
# BAC THANG 0.5 mm thay loft (loft tam giac hoa nap da giac lom sai): moi bac lap 0.01 vao bac lon hon ben duoi/tren.
def terrace(extra, zlo, zhi, ztop, zbot, step=0.5):
    parts=[f"extrude2d({fmt(contour(sdf,extra))}, {zlo}, {zhi})"]
    z=zhi
    while z < ztop-1e-6:
        z2=min(z+step,ztop); parts.append(f"extrude2d({fmt(contour(sdf,offz(z2)+extra))}, {round(z-0.01,3)}, {round(z2,3)})"); z=z2
    z=zlo
    while z > zbot+1e-6:
        z2=max(z-step,zbot); parts.append(f"extrude2d({fmt(contour(sdf,offz(z2)+extra))}, {round(z2,3)}, {round(z+0.01,3)})"); z=z2
    return parts[0]+"".join(" | add("+q+")" for q in parts[1:])
out.append("_ngoai = "+terrace(0,-8,8,13,-13))
out.append("_trong = "+terrace(2,-8,8,11.01,-11.01))
out.append(f"_go_ngoai = extrude2d({fmt(contour(sdf,2.7))}, -2, 0)")
out.append(f"_go_cau = extrude2d({fmt(contour(sdf,1.9))}, 0, 1.5)")
out.append(f"_go_trong = extrude2d({fmt(contour(sdf,3.9))}, -3, 2)")
# u tay nam mat sau: vom thap xuong z -19
# vom bat dau tu z -8 (cho vo bat dau bo R5) -> thanh ben lien mach, mat cat 1/4 elip sau 11, thu vao 9
import math as _m
zg=[-8,-10,-12,-14,-15.5,-17,-18,-18.7,-19]; rg=[round(9*(1-_m.sqrt(max(0,1-((-8-z)/11.2)**2))),3) for z in zg]
out.append("_u = loft(["+",".join(f"({z},{fmt(contour(grip,o-0.6,160,(55,-15)))})" for z,o in zip(zg,rg))+f"]) | mirror(\"x\") | intersect(extrude2d({fmt(contour(sdf,0))}, -20, -7.9))")
print("\n".join(out))
