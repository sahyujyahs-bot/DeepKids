"""Plate reconstruction from the Muller et al. 2019 rotation model (CC BY 4.0)."""
import math, collections
D='/tmp/claude-0/s/794424003747/scratchpad/rot/'  # folder with the two .rot files (Muller et al. 2019, CC BY 4.0, github.com/GPlates/gplately Notebooks/NotebookFiles/Muller_etal_2019_PlateMotionModel_v2.0_Tectonics)
rows=collections.defaultdict(list)
for fn in ('Global_250-0Ma_Rotations_2019_v2.rot','Global_410-250Ma_Rotations_2019_v2.rot'):
    for l in open(D+fn):
        l=l.split('!')[0].split()
        if len(l)<6: continue
        rows[int(l[0])].append((float(l[1]),float(l[2]),float(l[3]),float(l[4]),int(l[5])))
for p in rows: rows[p].sort(key=lambda r: r[0])
def q_of(lat,lon,ang):
    la,lo,a=math.radians(lat),math.radians(lon),math.radians(ang)
    s=math.sin(a/2); return (math.cos(a/2), s*math.cos(la)*math.cos(lo), s*math.cos(la)*math.sin(lo), s*math.sin(la))
def qm(a,b):
    return (a[0]*b[0]-a[1]*b[1]-a[2]*b[2]-a[3]*b[3], a[0]*b[1]+a[1]*b[0]+a[2]*b[3]-a[3]*b[2], a[0]*b[2]-a[1]*b[3]+a[2]*b[0]+a[3]*b[1], a[0]*b[3]+a[1]*b[2]-a[2]*b[1]+a[3]*b[0])
def qinv(a): return (a[0],-a[1],-a[2],-a[3])
def slerp(a,b,t):
    d=sum(x*y for x,y in zip(a,b))
    if d<0: b=tuple(-x for x in b); d=-d
    if d>.9995:
        r=tuple(x+(y-x)*t for x,y in zip(a,b)); n=math.sqrt(sum(x*x for x in r)); return tuple(x/n for x in r)
    th=math.acos(d); s=math.sin(th); w1=math.sin((1-t)*th)/s; w2=math.sin(t*th)/s
    return tuple(w1*x+w2*y for x,y in zip(a,b))
_c={}
def total(p,t):
    if p==0: return (1,0,0,0)
    k=(p,t)
    if k in _c: return _c[k]
    R=rows[p]; rel=None; fx=None
    for i in range(len(R)-1):
        a,b=R[i],R[i+1]
        if a[4]==b[4] and a[0]<=t<=b[0] and b[0]>a[0]:
            f=(t-a[0])/(b[0]-a[0]); rel=slerp(q_of(*a[1:4]),q_of(*b[1:4]),f); fx=a[4]; break
    if rel is None:
        r0=R[0] if t<R[0][0] else R[-1]; rel=q_of(*r0[1:4]); fx=r0[4]
    r=qm(total(fx,t),rel) if fx else rel
    _c[k]=r; return r
def rot_pt(q,lon,lat):
    la,lo=math.radians(lat),math.radians(lon)
    v=(0,math.cos(la)*math.cos(lo),math.cos(la)*math.sin(lo),math.sin(la))
    w=qm(qm(q,v),qinv(q))
    return (math.degrees(math.atan2(w[2],w[1])), math.degrees(math.asin(max(-1,min(1,w[3])))))
def reconstruct(plate,t,lon,lat,frame=701):
    q=qm(qinv(total(frame,t)),total(plate,t)) if frame else total(plate,t)
    return rot_pt(q,lon,lat)
if __name__=='__main__':
    for t in (0,60,100,140,200):
        print(t,[tuple(round(x,1) for x in reconstruct(p,t,*pt)) for p,pt in ((501,(78,20)),(201,(-60,-10)),(801,(135,-25)),(802,(0,-80)))])
