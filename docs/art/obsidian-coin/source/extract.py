import json,lzma,struct,sys
from PIL import Image
D='D:/KillerOTS/client/data/things/1532/'
cat=json.load(open(D+'catalog-content.json'))
b=open(D+next(c['file'] for c in cat if c['type']=='appearances'),'rb').read()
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
want={3031:'gold',3035:'platinum',3043:'crystal'}
def sheet(f):
    d=open(D+f,'rb').read();p=0
    while d[p]==0:p+=1
    p+=5
    while d[p]&0x80:p+=1
    p+=1
    l=d[p];ds=struct.unpack('<I',d[p+1:p+5])[0];p+=13
    o=lzma.LZMADecompressor(format=lzma.FORMAT_RAW,filters=[dict(id=lzma.FILTER_LZMA1,lc=l%9,lp=l//9%5,pb=l//45,dict_size=ds)]).decompress(d[p:])
    off=struct.unpack('<I',o[10:14])[0]
    return Image.frombytes('RGBA',(384,384),o[off:off+384*384*4],'raw','BGRA',0,-1)
for n,o in fields(b):
    if n!=1:continue
    f=list(fields(o));i=next(v for k,v in f if k==1)
    if i not in want:continue
    ids=[];info={}
    for k,v in f:
        if k==2:
            for a,c in fields(v):
                if a==3:
                    for x,y in fields(c):
                        if x==5:
                            if isinstance(y,int):ids.append(y)
                            else:
                                q=0
                                while q<len(y):
                                    z,q=vi(y,q);ids.append(z)
                        else:info[x]=y
    print(want[i],ids,info)
    for n2,s in enumerate(ids):
        c=next(c for c in cat if c['type']=='sprite' and c['firstspriteid']<=s<=c['lastspriteid'])
        assert c['spritetype']==0,c
        k=s-c['firstspriteid'];im=sheet(c['file']).crop((k%12*32,k//12*32,k%12*32+32,k//12*32+32))
        px=im.load()
        for y in range(32):
            for x in range(32):
                if px[x,y][:3]==(255,0,255):px[x,y]=(0,0,0,0)
        im.save(f'{want[i]}_{n2}.png')
