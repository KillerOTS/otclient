from PIL import Image,ImageDraw,ImageFont
import os
def ramp(stops,t):
    for (a,c),(b,d) in zip(stops,stops[1:]):
        if t<=b:
            f=(t-a)/(b-a) if b>a else 0
            return tuple(round(x+(y-x)*f) for x,y in zip(c,d))
    return stops[-1][1]
lum=lambda c:.3*c[0]+.59*c[1]+.11*c[2]
V={
 'A':dict(r=[(0,(14,10,22)),(.45,(38,30,52)),(.7,(74,56,104)),(1,(214,190,255))],mark=(150,110,215),out=(0,0,0)),
 'B':dict(r=[(0,(14,10,22)),(.45,(38,30,52)),(.7,(74,56,104)),(1,(214,190,255))],mark=(200,110,255),out=(118,62,190)),
 'C':dict(r=[(0,(34,12,66)),(.45,(82,38,140)),(.7,(136,78,205)),(1,(236,214,255))],mark=(222,186,255),out=(0,0,0)),
 'D':dict(r=[(0,(18,12,14)),(.45,(48,36,40)),(.7,(98,52,42)),(1,(255,170,80))],mark=(255,120,30),out=(0,0,0)),
}
base=[Image.open(f'crystal_{i}.png') for i in range(8)]
cols={p[:3] for im in base for p in im.get_flattened_data() if p[3] and p[:3]!=(0,0,0)}
lo=min(map(lum,cols));hi=max(map(lum,cols));print(len(cols),lo,hi)
ismark=lambda c:140<=c[0]<=170 and c[1]<=228 and c[2]>=225
def recolor(im,v):
    o=im.copy();p=o.load()
    for y in range(32):
        for x in range(32):
            c=p[x,y]
            if not c[3]:continue
            c=c[:3]
            n=v['out'] if c==(0,0,0) else v['mark'] if ismark(c) else ramp(v['r'],(lum(c)-lo)/(hi-lo))
            p[x,y]=n+(255,)
    return o
sets={'gold':None,'platinum':None,'crystal':base}
for n in('gold','platinum'):sets[n]=[Image.open(f'{n}_{i}.png') for i in range(8)]
os.makedirs('out',exist_ok=True)
for k,v in V.items():
    sets[k]=[recolor(im,v) for im in base]
    for i,im in enumerate(sets[k]):im.save(f'out/obsidian_{k}_{i}.png')
S=3;idx=[0,1,2,3,4,5,6,7];cnt=['1','2','3','4','5+','10+','25+','50+']
slot=Image.open('D:/KillerOTS/client/data/images/ui/item.png').convert('RGBA');print(slot.size)
slot=slot.resize((34,34),0)
F=ImageFont.truetype('C:/Windows/Fonts/verdanab.ttf',18);f2=ImageFont.truetype('C:/Windows/Fonts/verdana.ttf',14)
rows=[('gold','Gold coin','istniejąca'),('platinum','Platinum coin','istniejąca'),('crystal','Crystal coin','istniejąca'),
('A','A. Czarny','fioletowy połysk'),('B','B. Czarny + obwódka','fioletowa obwódka'),('C','C. Ciemny fiolet','najjaśniejszy'),('D','D. Lawowy','czarny z pomarańczem')]
L=250;cw=34*S+8;H=34*S+10
o=Image.new('RGBA',(L+8*cw+60+34*4,40+7*H+20),(56,56,58,255));d=ImageDraw.Draw(o)
for j,c in enumerate(cnt):d.text((L+j*cw+cw/2-4,22),c,font=f2,fill=(200,200,200),anchor='mm')
d.text((L+8*cw+30+68,22),'rozmiar w grze',font=f2,fill=(200,200,200),anchor='mm')
for r,(k,a,b) in enumerate(rows):
    y=40+r*H+(12 if r>2 else 0)
    d.text((14,y+34),a,font=F,fill=(235,235,235));d.text((14,y+60),b,font=f2,fill=(170,170,170))
    for j,i in enumerate(idx):
        t=slot.copy();t.alpha_composite(sets[k][i],(1,1));o.paste(t.resize((34*S,34*S),0),(L+j*cw,y))
    for j,i in enumerate((0,3,5,7)):
        t=slot.copy();t.alpha_composite(sets[k][i],(1,1));o.paste(t,(L+8*cw+30+j*34,y+34))
d.line((10,40+3*H+3,o.width-10,40+3*H+3),fill=(120,120,120),width=1)
o.convert('RGB').save('obsidian-coin-propozycje.png')
