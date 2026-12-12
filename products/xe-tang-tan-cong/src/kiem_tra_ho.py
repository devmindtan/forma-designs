# Kiem tra ho: to DO moi chi tiet ben trong, render vo tu 6 huong (+ lat up) -> cho nao lo mau do la ho.
# Chay trong thu muc san pham: python3 src/kiem_tra_ho.py ; roi render --scene kt.forma / kt_f.forma.
import re,sys
src=open('src/sung.forma').read(); tail=open('work/sung.tail').read()
s=src+tail
names=list(dict.fromkeys(re.findall(r'^([a-z][a-z_0-9]*) = ',s,re.M)))
dels=set(re.findall(r'^del\("([a-z_0-9]+)"\)',s,re.M))
parts=[n for n in names if n not in dels and not n.startswith('_')]
inner={'pis','br','banh_rang_kep','banh_rang_servo','lo_xo','lo_xo_bang','dd','d1','d2','d3','d4','d5','ctht','or_piston','or_dau','xi_lanh','nap_xi_lanh'}
out=s
for n in parts:
    if n in inner: out+=f'{n}_R = {n} | mat("do", color=(0.95,0.1,0.1))\ndel("{n}")\n'
D='/tmp/claude-1000/s/014418429207/scratchpad/'
open(D+'kt.forma','w').write(out)
names2=[n for n in parts if n not in inner]+[n+'_R' for n in parts if n in inner]
open(D+'kt_f.forma','w').write(out+''.join(f'{n}_f = {n} | rot(180,0,0)\ndel("{n}")\n' for n in names2))
