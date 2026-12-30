"""Tiny SDF renderer that outputs Tibia-style 64x64 creature sprites.
Model space: x forward, y right, z up, units = pixels, origin on the ground under the creature.
Tibia's oblique view: screen = (X - A*Z, Y - A*Z)."""
import numpy as np
from PIL import Image
A=0.62; SS=3; N=64
def V(*a):return np.array(a,float)
def unit(v):v=np.asarray(v,float);return v/(np.linalg.norm(v)+1e-9)
def frame(axis):
    z=unit(axis);h=V(0,0,1) if abs(z[2])<.9 else V(1,0,0);x=unit(np.cross(h,z));return np.stack([x,np.cross(z,x),z])
def rot(ax,deg):
    a=np.radians(deg);c,s=np.cos(a),np.sin(a)
    return {'x':np.array([[1,0,0],[0,c,-s],[0,s,c]]),'y':np.array([[c,0,s],[0,1,0],[-s,0,c]]),'z':np.array([[c,-s,0],[s,c,0],[0,0,1]])}[ax]
L=lambda p:np.sqrt((p*p).sum(-1))
class Model:
    def __init__(s):s.parts=[];s.M=np.eye(3);s.T=V(0,0,0)
    def at(s,T=(0,0,0),M=None):s.T=np.asarray(T,float);s.M=np.eye(3) if M is None else M
    def P(s,p):return s.M@np.asarray(p,float)+s.T
    def add(s,f,mat,c,bound,det=None,glow=0,edge=1):s.parts.append(dict(f=f,mat=mat,c=np.asarray(c),b=bound,det=det,glow=glow,edge=edge))
    def ball(s,c,r,mat,**k):
        c=s.P(c);r=np.broadcast_to(np.asarray(r,float),3).copy();M=s.M.T;m=r.min()
        def f(p):
            q=(p-c)@M.T
            if r.max()==m:return L(q)-m,q
            k0=L(q/r);k1=L(q/(r*r))+1e-9;return k0*(k0-1)/k1,q
        s.add(f,mat,c,r.max(),**k)
    def gem(s,c,r,mat,R=None,n=26,**k):
        # faceted hull: flat plates and hard edges instead of a smooth ball
        c=s.P(c);r=np.broadcast_to(np.asarray(r,float),3).copy();M=(s.M if R is None else s.M@R).T
        D=np.array([(x,y,z) for x in(-1,0,1) for y in(-1,0,1) for z in(-1,0,1) if (x or y or z) and (n>=26 or abs(x)+abs(y)+abs(z)!=3 if n!=14 else abs(x)+abs(y)+abs(z)!=2)],float)
        D=D/r;D/=L(D)[:,None];H=np.sqrt(((D*r)**2).sum(1))*.97
        def f(p):
            q=(p-c)@M.T;return (q@D.T-H).max(1),q
        s.add(f,mat,c,r.max()*1.45,**k)
    def spike(s,a,d,r,mat='steel',bend=(0,0,0),**k):
        a=np.asarray(a,float);d=np.asarray(d,float);b=np.asarray(bend,float);m=a+d*.5+b
        s.cap(a,m,r,mat,r2=r*.62,**k);s.cap(m,a+d,r*.62,mat,r2=.12,**k)
    def cap(s,a,b,r1,mat,r2=None,**k):
        a,b=s.P(a),s.P(b);r2=r1 if r2 is None else r2;d=b-a;dd=d@d+1e-9;F=frame(d)
        def f(p):
            h=np.clip(((p-a)@d)/dd,0,1);return L(p-a-h[:,None]*d)-(r1+(r2-r1)*h),np.concatenate([(p-a)@F.T[:,:2],h[:,None]],1)
        s.add(f,mat,(a+b)/2,np.sqrt(dd)/2+max(r1,r2),**k)
    def box(s,c,h,mat,R=None,rd=1,**k):
        c=s.P(c);h=np.asarray(h,float)-rd;M=(s.M if R is None else s.M@R).T
        def f(p):
            q=(p-c)@M.T;d=np.abs(q)-h;return L(np.maximum(d,0))+np.minimum(d.max(-1),0)-rd,q
        s.add(f,mat,c,np.linalg.norm(h)+rd,**k)
    def cyl(s,a,b,r,mat,rd=.6,teeth=0,tooth=1.6,spin=0,hole=0,r2=None,**k):
        a,b=s.P(a),s.P(b);c=(a+b)/2;H=np.linalg.norm(b-a)/2;F=frame(b-a);r2=r if r2 is None else r2
        def f(p):
            q=(p-c)@F.T;R=np.hypot(q[:,0],q[:,1]);rr=r+(r2-r)*np.clip(q[:,2]/(2*H)+.5,0,1)
            if teeth:rr=rr+tooth*np.clip(1.6*np.cos(teeth*(np.arctan2(q[:,1],q[:,0])+spin)),-.5,.5)
            d0=R-rr
            if hole:d0=np.maximum(d0,hole-R)
            d=np.stack([d0+rd,np.abs(q[:,2])-H+rd],-1)
            return (L(np.maximum(d,0))+np.minimum(d.max(-1),0)-rd)*(.7 if teeth else 1),q
        s.add(f,mat,c,np.hypot(H,max(r,r2)+tooth*bool(teeth)),**k)
    def tor(s,c,ax,R,r,mat,**k):
        c=s.P(c);F=frame(s.M@np.asarray(ax,float))
        def f(p):
            q=(p-c)@F.T;return np.hypot(np.hypot(q[:,0],q[:,1])-R,q[:,2])-r,q
        s.add(f,mat,c,R+r,**k)
    def dist(s,p,want=False):
        best=np.full(len(p),1e9);idx=np.zeros(len(p),int)
        for i,k in enumerate(s.parts):
            lb=L(p-k['c'])-k['b'];m=lb<best
            if not m.any():continue
            d=k['f'](p[m])[0];j=np.flatnonzero(m);w=d<best[j];best[j[w]]=d[w];idx[j[w]]=i
        return (best,idx) if want else best
def hexr(s):return np.array([[int(h[i:i+2],16) for i in(0,2,4)] for h in s.split()],float)
PAL=dict(
 brass=hexr('1f0f05 482708 7a440c a9691a d29a35 f0cf74 fffbe0'),
 copper=hexr('200b07 451a0e 712d15 9c4720 c56b35 ec9f66 ffe6c8'),
 rust=hexr('170a07 34150c 5a2612 81391a a9552a cf8250 f3c39a'),
 iron=hexr('0c0c11 1f2129 363a45 525863 79808b abb3bb f0f5f8'),
 dark=hexr('08070b 15141b 25262f 393c48 565c69 868e9a d3dae0'),
 steel=hexr('10151f 26313f 435262 677889 95a6b3 ccd8df ffffff'),
 leather=hexr('120906 28160d 432716 603c23 835a38 ab8159 d6b48c'),
 steam=hexr('5b6064 7a8084 989ea2 b4b9bc cfd3d5 e6e9ea ffffff'),
 fire=hexr('5c0e04 9c2005 d64208 f77412 ffb02e ffe46c ffffe0'),
 bolt=hexr('0d3a78 1a62b4 2f92e0 55c0f8 90e2ff d0f8ff ffffff'),
 lens=hexr('06263a 0b4a66 127b9a 23b0c8 5cdce6 b8faf6 ffffff'),
 green=hexr('0c2c08 1c5510 368a1a 5dbd2a 93e34c d2fd90 fbffe4'),
)
GLOW={'fire','bolt','lens','green'}
Ld=unit(V(-.35,-.1,1));Vd=unit(V(A,A,1));Hd=unit(Ld+Vd)
def pits(q):
    # hard single-pixel wear: dark pits and bright scratches
    c=np.floor(q*np.array([.62,.62,.62])+40).astype(np.int64);h=((c[:,0]*73856093)^(c[:,1]*19349663)^(c[:,2]*83492791))%97
    return np.where(h<13,-.2,np.where(h>89,.2,0))
def grain(q):
    # soft wear pattern so large metal surfaces do not look like plastic
    a=q*np.array([.9,.8,1.0]);return (S3(a[:,0]*1.7+2*S3(a[:,1]*1.1))+S3(a[:,1]*2.1+1.5*S3(a[:,2]*1.3+1))+S3(a[:,2]*1.9+2*S3(a[:,0]*.9+2)))/3
S3=np.sin
def render(model,deg,org=(46,48),size=N,scale=1.):
    n=size*SS;g=(np.arange(n)+.5)/SS;u,v=np.meshgrid((g-org[0])/scale,(g-org[1])/scale);u=u.ravel();v=v.ravel()
    R=rot('z',deg);nrm=np.sqrt(2*A*A+1);Z=np.full(n*n,62.);act=np.arange(n*n);hit=np.zeros(n*n,bool);pid=np.full(n*n,-1)
    pos=lambda i:np.stack([u[i]+A*Z[i],v[i]+A*Z[i],Z[i]],-1)@R   # world -> model
    for it in range(64):
        d,i=model.dist(pos(act),True);h=d<.06
        hit[act[h]]=True;pid[act[h]]=i[h];Z[act]-=np.where(h,0,d*.95/nrm)
        act=act[~h&(Z[act]>-1)]
        if not len(act):break
    w=np.flatnonzero(hit);p=pos(w);e=.35;nor=np.zeros_like(p)
    for a in range(3):
        o=np.zeros(3);o[a]=e;nor[:,a]=model.dist(p+o)-model.dist(p-o)
    nor/=L(nor)[:,None]+1e-9;ao=np.clip(.35+.65*model.dist(p+nor*3.5)/3.5,0,1)
    nw=nor@R.T;df=np.clip(nw@Ld,0,1);sh=.05+.62*df**1.5*(.35+.65*ao)+.12*np.clip(nw@Vd,0,1)*ao
    sh*=.78+.22*np.clip(p[:,2]/26,0,1)
    val=np.zeros(n*n);mat=np.full(n*n,-1);names=list(PAL);edge=np.zeros(n*n)
    for i in np.unique(pid[w]):
        k=model.parts[i];m=pid[w]==i;j=w[m];s_=sh[m].copy();name=k['mat'];mm=np.full(m.sum(),names.index(name))
        if name in GLOW:s_=.45+.55*np.clip(nw[m]@Vd,0,1)**1.5
        elif name not in('leather','steam'):s_+=(.42 if name!='rust' else .22)*(np.clip(nw[m]@Hd,0,1)>.972)
        if name not in GLOW and name!='steam':s_+=.06*grain(p[m])+pits(p[m])*(1 if name in('rust','copper','brass') else .6)
        if name=='steam':s_=.35+.65*np.clip(nw[m]@Ld,0,1)
        if k['det']:
            q=k['f'](p[m])[1];r=k['det'](q,p[m])
            if r is not None:
                ds,alt,altm=r
                if ds is not None:s_=s_+ds
                if alt is not None:
                    mm=np.where(altm,names.index(alt),mm);
                    if alt in GLOW:s_=np.where(altm,.8+(ds if ds is not None else 0),s_)
        val[j]=np.clip(s_+k['glow'],0,1);mat[j]=mm;edge[j]=k['edge']
    # downsample: dominant material per pixel, mean shade, snapped to that material's ramp
    B=lambda a:a.reshape(size,SS,size,SS).transpose(0,2,1,3).reshape(size,size,SS*SS)
    bm,bv,bz,bi,be=B(mat),B(val),B(np.where(hit,Z,-99)),B(pid),B(edge);cov=(bm>=0).sum(-1)
    out=np.zeros((size,size,4),np.uint8);dep=bz.max(-1);dp=np.full((size,size),-1);solid=cov>=(SS*SS)//2
    base=np.zeros((size,size));mt=np.zeros((size,size),int)
    for y,x in zip(*np.nonzero(solid)):
        c=np.bincount(bm[y,x][bm[y,x]>=0],minlength=len(names)).astype(float)
        for g_ in GLOW:c[names.index(g_)]*=1.6
        t=c.argmax();s=bm[y,x]==t;mt[y,x]=t;base[y,x]=bv[y,x][s].mean();dep[y,x]=np.median(bz[y,x][s]);dp[y,x]=bi[y,x][s][0]
    kb=np.pad(np.where(solid,base,0),1);kw=np.pad(solid.astype(float),1);sm=sum(kb[1+i:size+1+i,1+j:size+1+j] for i in(-1,0,1) for j in(-1,0,1))/np.maximum(1,sum(kw[1+i:size+1+i,1+j:size+1+j] for i in(-1,0,1) for j in(-1,0,1)))
    shp=base+.75*(base-sm)
    for y,x in zip(*np.nonzero(solid)):
        nm=names[mt[y,x]];ix=int(round((base if nm in GLOW or nm=='steam' else shp)[y,x]*6))
        if nm not in GLOW and nm!='steam':
            far=near=False
            for dy,dx in((0,1),(1,0),(0,-1),(-1,0)):
                yy,xx=y+dy,x+dx
                if not(0<=yy<size and 0<=xx<size):continue
                if not solid[yy,xx]:
                    near|=(dy<0 or dx<0);continue
                if dp[yy,xx]!=dp[y,x]:
                    dd=dep[yy,xx]-dep[y,x]
                    if dd>1.1:far=True
                    elif dd<-1.1 and(dy<0 or dx<0):near=True
            if far:ix=min(ix-2,1)
            elif near:ix=min(max(ix+1,3),6)
        out[y,x,:3]=PAL[nm][max(0,min(6,ix))];out[y,x,3]=255
    pad=np.pad(solid,1);nb=pad[:-2,1:-1]|pad[2:,1:-1]|pad[1:-1,:-2]|pad[1:-1,2:]
    puff=np.isin(mt,[names.index('steam'),names.index('bolt')])&solid;pp=np.pad(puff,1)
    core=np.pad(solid&~puff,1);nc=core[:-2,1:-1]|core[2:,1:-1]|core[1:-1,:-2]|core[1:-1,2:]
    for y,x in zip(*np.nonzero(nc&~solid)):
        c=[PAL[names[mt[y+i,x+j]]][0] for i,j in((0,1),(1,0),(0,-1),(-1,0)) if 0<=y+i<size and 0<=x+j<size and solid[y+i,x+j] and names[mt[y+i,x+j]] not in GLOW and names[mt[y+i,x+j]]!='steam']
        out[y,x]=(*(np.mean(c,0)*.8 if c else (14,9,8)),255)
    return Image.fromarray(out,'RGBA')
