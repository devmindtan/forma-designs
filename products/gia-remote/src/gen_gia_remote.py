import math
def rr(cx,cy,w,h,r,n=8,rb=None):
    pts=[]
    for (qx,qy,a0) in [(1,1,0),(-1,1,90),(-1,-1,180),(1,-1,270)]:
        if qy<0 and rb==0:
            pts.append((round(cx+qx*w/2,3),round(cy-h/2,3))); continue
        ox=cx+qx*(w/2-r); oy=cy+qy*(h/2-r)
        for i in range(n+1):
            a=math.radians(a0+90*i/n); pts.append((round(ox+r*math.cos(a),3),round(oy+r*math.sin(a),3)))
    return pts
def U(r,zc,top,n=32):
    # U-shaped opening profile in (x,z): arc bottom + straight sides to top
    p=[(r,top)]
    for i in range(n+1):
        a=-math.pi*i/n; p.append((round(r*math.cos(a),3),round(zc+r*math.sin(a),3)))
    p.append((-r,top)); return p
b=3;D=21;t=2.2;W=59;H=62;c=0.8
yo=b+D+t-0.5      # mặt trước ngoài
yi=b+D-0.5        # mặt trong trước
out=rr(0,yo/2,W+2*t,yo,5,rb=0)  # góc sau vuông: liền tấm lưng, không rãnh
inn=rr(0,b+D/2-0.5,W,D,3)
inn2=rr(0,b+D/2-0.5+(c+0.2)/2,W+2*c+0.4,D+c+0.2,3+c+0.2)  # vát miệng chỉ ra trước/hai bên, không lấn vào lưng
L=[]
L.append('units("mm")')
L.append(f"_lw = {W+2*t}")  # lưng bằng bề rộng túi: không gờ thừa
L.append("lung = extrude2d([(_lw/2*cos(pi*(a - ((abs(a-16)-16)+abs(abs(a-16)-16))/2*(a-16)/17)/32), 62 + 22*sin(pi*(a - ((abs(a-16)-16)+abs(abs(a-16)-16))/2*(a-16)/17)/32) - 62*((abs(a-16)-16)+abs(abs(a-16)-16))/2) for a in range(-1,34)], 0, 3) | bevel(vertical, 4, segs=6) | bevel(top_rim, 0.8, segs=2) | rot(90,0,0) | move(0, 3, 0)")
L.append(f"_hoc = extrude2d({inn}, {t}, {H+1})")  # miệng trong không vát (người dùng: để mượt, bỏ đầu vát tam giác)
# U: loft along z then rotate so z->y (rot(-90,0,0): (x,y,z)->(x,z,-y)) -> profile (x,z') with y=-z... use rot(90): y->z, z->-y
# build profile in (x, y_local=z_world); loft along local z = -y_world after rot(90,0,0)? rot(90,0,0): (x,y,z)->(x,-z,y)
# so local y -> world z, local z -> world -y. Want world y from yi-1 (inside) to yo+0.2: local z from -(yo+0.2) to -(yi-1)
u0=U(18,24,H+5); u1=U(18+c+0.2,24,H+5)
L.append(f"_u = extrude2d({u0}, {-(yo-c)}, {-(yi-1)}) | add(loft([({-(yo+0.2)}, {u1}), ({-(yo-c)}, {u0})])) | rot(90,0,0)")
L.append(f"vach = extrude2d({out}, 0, {H}) | bevel(top_rim, {c}, segs=2) | bevel(bottom_rim, {c}, segs=2) | cut(_hoc) | cut(_u)")
L.append('gia = lung | add(vach) | mat("pla", color=(0.78, 0.79, 0.81), roughness=0.5)')
# trang trí: bông tuyết khắc chìm 0.6 hai bên hông
L.append("_d = 1.2\n_v = box(0.9, 4, _d) | rot(0,0,-55) | move(1.64, 1.15, 0) | add(box(0.9, 4, _d) | rot(0,0,55) | move(-1.64, 1.15, 0))\n_arm = box(1.2, 9, _d) | move(0, 4.5, 0) | add(_v | move(0, 4.2, 0)) | add(_v | scale(0.6,0.6,1) | move(0, 7, 0))\n_fl = _arm | add(_arm | rot(0,0,60)) | add(_arm | rot(0,0,120)) | add(_arm | rot(0,0,180)) | add(_arm | rot(0,0,240)) | add(_arm | rot(0,0,300)) | add(cyl(2.4, _d, segs=6))\n_fl = _fl | cut(cyl(1.1, 2, segs=6))\ngia = gia | cut(_fl | rot(0,90,0) | move(31.7, 13.6, 33)) | cut(_fl | rot(0,90,0) | move(-31.7, 13.6, 33))")
# trang trí lưng: lưới lỗ lục giác xuyên (thấy qua chữ U) + bông tuyết khắc chìm 1.5 trên cung
L.append("_ong = cyl(2.6, 8, segs=6, axis=y) | move(-21.0, 1, 12.0) | add(cyl(2.6, 8, segs=6, axis=y) | move(-14.0, 1, 12.0)) | add(cyl(2.6, 8, segs=6, axis=y) | move(-7.0, 1, 12.0)) | add(cyl(2.6, 8, segs=6, axis=y) | move(0.0, 1, 12.0)) | add(cyl(2.6, 8, segs=6, axis=y) | move(7.0, 1, 12.0)) | add(cyl(2.6, 8, segs=6, axis=y) | move(14.0, 1, 12.0)) | add(cyl(2.6, 8, segs=6, axis=y) | move(21.0, 1, 12.0)) | add(cyl(2.6, 8, segs=6, axis=y) | move(-17.5, 1, 18.2)) | add(cyl(2.6, 8, segs=6, axis=y) | move(-10.5, 1, 18.2)) | add(cyl(2.6, 8, segs=6, axis=y) | move(-3.5, 1, 18.2)) | add(cyl(2.6, 8, segs=6, axis=y) | move(3.5, 1, 18.2)) | add(cyl(2.6, 8, segs=6, axis=y) | move(10.5, 1, 18.2)) | add(cyl(2.6, 8, segs=6, axis=y) | move(17.5, 1, 18.2)) | add(cyl(2.6, 8, segs=6, axis=y) | move(-21.0, 1, 24.4)) | add(cyl(2.6, 8, segs=6, axis=y) | move(-14.0, 1, 24.4)) | add(cyl(2.6, 8, segs=6, axis=y) | move(-7.0, 1, 24.4)) | add(cyl(2.6, 8, segs=6, axis=y) | move(0.0, 1, 24.4)) | add(cyl(2.6, 8, segs=6, axis=y) | move(7.0, 1, 24.4)) | add(cyl(2.6, 8, segs=6, axis=y) | move(14.0, 1, 24.4)) | add(cyl(2.6, 8, segs=6, axis=y) | move(21.0, 1, 24.4)) | add(cyl(2.6, 8, segs=6, axis=y) | move(-17.5, 1, 30.6)) | add(cyl(2.6, 8, segs=6, axis=y) | move(-10.5, 1, 30.6)) | add(cyl(2.6, 8, segs=6, axis=y) | move(-3.5, 1, 30.6)) | add(cyl(2.6, 8, segs=6, axis=y) | move(3.5, 1, 30.6)) | add(cyl(2.6, 8, segs=6, axis=y) | move(10.5, 1, 30.6)) | add(cyl(2.6, 8, segs=6, axis=y) | move(17.5, 1, 30.6)) | add(cyl(2.6, 8, segs=6, axis=y) | move(-21.0, 1, 36.8)) | add(cyl(2.6, 8, segs=6, axis=y) | move(-14.0, 1, 36.8)) | add(cyl(2.6, 8, segs=6, axis=y) | move(-7.0, 1, 36.8)) | add(cyl(2.6, 8, segs=6, axis=y) | move(0.0, 1, 36.8)) | add(cyl(2.6, 8, segs=6, axis=y) | move(7.0, 1, 36.8)) | add(cyl(2.6, 8, segs=6, axis=y) | move(14.0, 1, 36.8)) | add(cyl(2.6, 8, segs=6, axis=y) | move(21.0, 1, 36.8)) | add(cyl(2.6, 8, segs=6, axis=y) | move(-17.5, 1, 43.0)) | add(cyl(2.6, 8, segs=6, axis=y) | move(-10.5, 1, 43.0)) | add(cyl(2.6, 8, segs=6, axis=y) | move(-3.5, 1, 43.0)) | add(cyl(2.6, 8, segs=6, axis=y) | move(3.5, 1, 43.0)) | add(cyl(2.6, 8, segs=6, axis=y) | move(10.5, 1, 43.0)) | add(cyl(2.6, 8, segs=6, axis=y) | move(17.5, 1, 43.0)) | add(cyl(2.6, 8, segs=6, axis=y) | move(-21.0, 1, 49.2)) | add(cyl(2.6, 8, segs=6, axis=y) | move(-14.0, 1, 49.2)) | add(cyl(2.6, 8, segs=6, axis=y) | move(-7.0, 1, 49.2)) | add(cyl(2.6, 8, segs=6, axis=y) | move(0.0, 1, 49.2)) | add(cyl(2.6, 8, segs=6, axis=y) | move(7.0, 1, 49.2)) | add(cyl(2.6, 8, segs=6, axis=y) | move(14.0, 1, 49.2)) | add(cyl(2.6, 8, segs=6, axis=y) | move(21.0, 1, 49.2))\ngia = gia | cut(_ong) | cut(_fl | scale(1,1,2.5) | rot(90,0,0) | move(0, 3, 73))")
L.append('del("lung")\ndel("vach")')
print("\n".join(L))
