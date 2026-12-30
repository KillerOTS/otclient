from models import *
def _wreck(f):
    m=Model();f(m);return m
from multiprocessing import Pool
def g(n):
    f,o,s=WRECK[n];im=render(_wreck(f),0,o,scale=s);im.save(f'fr/{n}/corpse.png');return n,im.getbbox()
if __name__=='__main__':
    with Pool(5) as p:print(p.map(g,WRECK))
    z=Image.new('RGBA',(5*264,264),(95,95,90,255))
    for i,n in enumerate(WRECK):im=Image.open(f'fr/{n}/corpse.png').resize((256,256),0);z.paste(im,(i*264,0),im)
    z.save('wrecks.png')
