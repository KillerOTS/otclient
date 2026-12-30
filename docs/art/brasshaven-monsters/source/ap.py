import sys,json,lzma,struct,functools
from PIL import Image
D='D:/KillerOTS/client/data/things/1532/'
cat=json.load(open(D+'catalog-content.json'))
raw=open(D+next(c['file'] for c in cat if c['type']=='appearances'),'rb').read()
def vi(b,p):
    r=s=0
    while 1:
        x=b[p];p+=1;r|=(x&127)<<s;s+=7
        if x<128:return r,p
def fields(b):
    p=0
    while p<len(b):
        k,p=vi(b,p);t=k&7
        if t==0:v,p=vi(b,p)
        elif t==2:
            n,p=vi(b,p);v=b[p:p+n];p+=n
        elif t==5:v=b[p:p+4];p+=4
        else:v=b[p:p+8];p+=8
        yield k>>3,v
@functools.lru_cache(200)
def sheet(f):
    d=open(D+f,'rb').read();p=0
    while d[p]==0:p+=1
    p+=5
    while d[p]&0x80:p+=1
    p+=1
    l=d[p];ds=struct.unpack('<I',d[p+1:p+5])[0];p+=13
    o=lzma.LZMADecompressor(format=lzma.FORMAT_RAW,filters=[dict(id=lzma.FILTER_LZMA1,lc=l%9,lp=l//9%5,pb=l//45,dict_size=ds)]).decompress(d[p:])
    off=struct.unpack('<I',o[10:14])[0]
    im=Image.frombytes('RGBA',(384,384),o[off:off+384*384*4],'raw','BGRA',0,-1)
    px=im.load()
    for y in range(384):
        for x in range(384):
            if px[x,y][:3]==(255,0,255):px[x,y]=(0,0,0,0)
    return im
sprcat=[c for c in cat if c['type']=='sprite']
def sprite(s):
    c=next(c for c in sprcat if c['firstspriteid']<=s<=c['lastspriteid'])
    w,h=[(32,32),(32,64),(64,32),(64,64)][c['spritetype']]
    k=s-c['firstspriteid'];n=384//w
    return sheet(c['file']).crop((k%n*w,k//n*h,k%n*w+w,k//n*h+h))
def groups(kind,oid):
    for n,o in fields(raw):
        if n!=kind:continue
        f=list(fields(o))
        if next(v for k,v in f if k==1)!=oid:continue
        out=[]
        for k,v in f:
            if k==2:
                g=dict(ids=[]);
                for a,c in fields(v):
                    if a==1:g['fixed']=c
                    if a==3:
                        for x,y in fields(c):
                            if x==5:
                                if isinstance(y,int):g['ids'].append(y)
                                else:
                                    q=0
                                    while q<len(y):z,q=vi(y,q);g['ids'].append(z)
                            elif x==6:g['anim']=[(a2,list(fields(b2)) if isinstance(b2,bytes) else b2) for a2,b2 in fields(y)]
                            elif x==9:g.setdefault('boxes',[]).append(list(fields(y)))
                            else:g[{1:'w',2:'h',3:'d',4:'layers',7:'bs',8:'opaque'}.get(x,x)]=y
                out.append(g)
            elif k==3:out.append(('flags',[(a,list(fields(b)) if isinstance(b,bytes) else b) for a,b in fields(v)]))
        return out
