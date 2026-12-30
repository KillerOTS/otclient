import sys,os
from multiprocessing import Pool
os.environ.setdefault('OMP_NUM_THREADS','1')
from models import *
DEG=[270,0,90,180] # N E S W
def job(a):
    n,k,p,d=a;f,o,sc=ALL[n];im=render(f(p/(8 if k=='walk' else 4),k=='walk'),DEG[d],o,scale=sc);os.makedirs('fr/'+n,exist_ok=True);im.save(f'fr/{n}/{k}_{d}_{p}.png');return a,im.getbbox()
if __name__=='__main__':
    names=sys.argv[2:] or list(ALL);full=sys.argv[1]=='full'
    J=[(n,'walk',p,d) for n in names for p in(range(8) if full else (0,2)) for d in range(4)]+([(n,'idle',p,d) for n in names for p in range(4) for d in range(4)] if full else [])
    bb={}
    with Pool(12) as P:
        for a,b in P.imap_unordered(job,J):
            q=bb.get(a[0]);bb[a[0]]=b if q is None else (min(q[0],b[0]),min(q[1],b[1]),max(q[2],b[2]),max(q[3],b[3]))
    print(bb)
    o=Image.new('RGBA',(8*130,len(names)*130),(95,95,90,255))
    for r,n in enumerate(names):
        for d in range(4):
            for c,p in enumerate((0,2)):
                im=Image.open(f'fr/{n}/walk_{d}_{p}.png').resize((128,128),0);o.paste(im,((d*2+c)*130,r*130),im)
    o.save('sheet.png')
    z=Image.new('RGBA',(4*330,len(names)*330),(95,95,90,255))
    for r,n in enumerate(names):
        for d in range(4):
            im=Image.open(f'fr/{n}/walk_{d}_0.png').resize((320,320),0);z.paste(im,(d*330,r*330),im)
    z.save('zoom.png')
