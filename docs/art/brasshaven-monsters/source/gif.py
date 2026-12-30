from ap import *
from PIL import ImageDraw,ImageFont
import re
b=open('D:/KillerOTS/map/brasshaven/build.py').read()
import random;random.seed(2)
st=[int(x) for x in re.findall(r'\d+',re.search(r'STREET\s*(?:,\s*\w+)*\s*=\s*(.*)',b)[1])][:6];print(st)
g=[sprite(groups(1,i)[0]['ids'][0]) for i in st[:1]];gg=groups(1,st[0])[0];tiles=[sprite(x) for x in gg['ids'][:gg['w']*gg['h']]]
F=ImageFont.truetype('C:/Windows/Fonts/verdanab.ttf',15);f2=ImageFont.truetype('C:/Windows/Fonts/verdana.ttf',12)
R=[('cogcrawler','Cogcrawler','nakręcany krab',['damaged_worker_golem','golden_servant','iron_servant']),('rusthound','Rust Hound','zardzewiały ogar',['rustheap_golem']),('boilerbrute','Boiler Brute','chodzący kocioł',['glooth_golem','walker']),('sentinel','Galvanic Sentinel','lewitujący strażnik',['metal_gargoyle']),('colossus','Forge Colossus','rycerz z kuźni',['war_golem'])]
Wt=170;C=132;cols=['S','E','N','W','stoi','zwłoki','stary golem'];W=Wt+7*C+8;H=26+5*C
bg=Image.new('RGB',(W,H),(40,40,42))
w,h=gg['w'],gg['h']
floor=Image.new('RGBA',(7*64,5*64))
for y in range(10):
    for x in range(14):floor.paste(tiles[(y%h)*w+x%w],(x*32,y*32))
fl=floor.resize((7*128,5*128),0)
def old(n):
    t=open(f'D:/KillerOTS/server/data-otservbr-global/monster/constructs/{n}.lua').read();g=[x for x in groups(2,int(re.search(r'lookType = (\d+)',t)[1])) if isinstance(x,dict)][-1];k=len(g['ids'])//4
    return [sprite(g['ids'][(int(p*k/8))*4+2]) for p in range(8)]
O={r[0]:old(r[3][0]) for r in R}
fr=[]
for p in range(8):
    o=bg.copy();d=ImageDraw.Draw(o)
    for c,t in enumerate(['przód','w prawo','tył','w lewo','stoi','zwłoki','oryginał Tibii']):d.text((Wt+c*C+64,13),t,font=f2,fill=(200,200,200),anchor='mm')
    for r,(n,a,s,_) in enumerate(R):
        d.text((10,26+r*C+50),a,font=F,fill=(240,240,240));d.text((10,26+r*C+72),s,font=f2,fill=(170,170,170))
        ims=[Image.open(f'fr/{n}/walk_{k}_{p}.png') for k in(2,1,0,3)]+[Image.open(f'fr/{n}/idle_2_{p//2}.png'),Image.open(f'fr/{n}/corpse.png'),O[n][p]]
        for c,im in enumerate(ims):
            t=fl.crop((c*128,r*128,c*128+128,r*128+128));i2=im.resize((128,128),0);t.alpha_composite(i2);o.paste(t.convert('RGB'),(Wt+c*C,26+r*C))
    fr.append(o)
pal=fr[0].quantize(256,dither=0);q=[f.quantize(palette=pal,dither=0) for f in fr]
q[0].save('nowe-potwory-v2.gif',save_all=True,append_images=q[1:],duration=130,loop=0);fr[3].save('nowe-potwory-v2.png')
