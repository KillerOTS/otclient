"""Corpse stages 2 and 3: the stage 1 model rusts through, loses plates and collapses."""
from models import *
from multiprocessing import Pool
def lump(p,s,o):
    p=p/s+o;return (S(p[:,0]+1.7*S(p[:,1]*.9+o))+S(p[:,1]*1.1+1.5*S(p[:,2]*.8))+S(p[:,2]*1.2+1.3*S(p[:,0]*.7+2*o)))/3
def decay(m,st,seed):
    cut=(.3,.12)[st-2];wall=(1.7,1.3)[st-2];top=(99,8.5)[st-2]
    for k in m.parts:
        f0,d0,mat,big=k['f'],k['det'],k['mat'],k['b']>6
        def f(p,f0=f0,big=big):
            d,q=f0(p);h=(lump(p,4.2,seed)-(cut if big else cut+.22))*4.2*.55
            if big:d=np.maximum(d,-(d+wall))
            return np.maximum(np.maximum(d,h),p[:,2]-top-1.5*lump(p,3,seed+1)),q
        def det(q,p,d0=d0,mat=mat):
            r=d0(q,p) if d0 else None;ds=np.zeros(len(p)) if r is None or r[0] is None else np.asarray(r[0],float)
            ds=ds-(.06,.13)[st-2]
            if r is not None and r[1] is not None:ds=np.where(r[2],-.3,ds) # embers and lights are out
            return ds,'rust',lump(p,2.6,seed+5)>(.25,-.12)[st-2]
        k['f']=f;k['mat']='dark' if mat in GLOW else mat
        if mat=='brass' and st==3:k['mat']='copper'
        k['det']=None if mat=='leather' else det;k['glow']=0
    rng=np.random.default_rng(int(seed*10)+st)
    for i in range((5,9)[st-2]): # flakes and scrap around it
        t=rng.uniform(0,2*PI);r=rng.uniform(15,21);m.gem((r*C(t),r*.8*S(t),.6),(rng.uniform(1,2.2),rng.uniform(.9,1.7),.8),('rust','dark','rust','iron')[i%4],R=rot('z',rng.uniform(0,90)))
    return m
SEED=dict(cogcrawler=1.3,rusthound=2.1,boilerbrute=.4,sentinel=3.2,colossus=4.4)
def g(a):
    n,st=a;f,o,s=WRECK[n];m=Model();f(m);im=render(decay(m,st,SEED[n]),0,o,scale=s);im.save(f'fr/{n}/corpse_{st}.png');return n,st,im.getbbox()
if __name__=='__main__':
    with Pool(10) as p:print(p.map(g,[(n,s) for n in WRECK for s in(2,3)]))
    z=Image.new('RGBA',(5*264,3*264),(95,95,90,255))
    for i,n in enumerate(WRECK):
        for r,s in enumerate(('','_2','_3')):im=Image.open(f'fr/{n}/corpse{s}.png').resize((256,256),0);z.paste(im,(i*264,r*264),im)
    z.save('decay.png')
