from sdf import *
S=np.sin;C=np.cos;PI=np.pi
def seam(*pp):
    """seams (axis,pos): a dark groove with a bright lip next to it"""
    def f(q,p):
        d=np.zeros(len(q))
        for a,t in pp:
            x=q[:,a]-t;d+=np.where(np.abs(x)<.55,-.4,0)+np.where((x>.55)&(x<1.5),.16,0)
        return d,None,None
    return f
def rivets(ax,pos,k=10,also=None):
    def f(q,p):
        o=[i for i in range(3) if i!=ax];an=np.arctan2(q[:,o[1]],q[:,o[0]])*k/(2*PI)
        d=sum(np.where((np.abs(q[:,ax]-t)<.75)&(np.abs(an%1-.5)<.2),.5,0)-np.where((np.abs(q[:,ax]-t+1.4)<.5)&(np.abs(an%1-.5)<.2),.25,0) for t in pos)
        return d+(also(q,p)[0] if also else 0),None,None
    return f
def cogcrawler(ph,walk=True):
    m=Model();w=2*PI*ph;b=.5*S(2*w) if walk else .5*S(w);z=11+b
    for sd in(-1,1):
        for i,x in enumerate((-7,0,7)):
            a=w+PI*((i+(sd>0))%2);sw=4.5*C(a) if walk else 0;lf=max(0,-S(a))*4.5 if walk else 0
            hip=V(x*.8,sd*6,z-2);kn=V(x*1.3+sw*.5,sd*13.5,16+b+lf*.6);ft=V(x*1.8+sw,sd*20,.4+lf)
            m.cap(hip,kn,1.9,'copper',r2=1.4);m.gem(kn,2.3,'brass');m.spike(kn,(0,sd*1.5,4.5),1.1);mid=kn+(ft-kn)*.45+V(0,sd*1.2,.6)
            m.cap(kn,mid,2,'iron',r2=1.7);m.cap(mid,ft,1.7,'steel',r2=.2)
    # overlapping shell plates
    m.gem((-5.5,0,z-.4),(7,8.4,5.6),'brass',R=rot('y',14),det=rivets(0,(-2.5,),12))
    m.gem((-.5,0,z+.4),(6.4,9,6.4),'brass',R=rot('y',6),det=seam((1,0)))
    m.gem((4.8,0,z+.2),(5.6,7.8,5.6),'copper',R=rot('y',-8),det=seam((1,-3.4),(1,3.4)))
    m.gem((10.2,0,z-.8),(4.2,5.2,3.8),'iron')
    for sd in(-1,1):
        for x,l in((-9,5),(-4,5.6),(1.5,5)):m.spike((x,sd*7,z+2),(-2.4,sd*l,l*.7),1.5,'steel')
        for q,r in((2.6,1.5),(4.6,1)):m.ball((12.6-q*.25,sd*q,z+1.5-.2*q),r,'green',glow=.1)
        o=1.4*S(w*2 if walk else w);e=V(14.5,sd*8.6,z-3.4);m.cap((9,sd*5,z-2),e,2,'copper');m.gem(e,2.7,'brass')
        m.spike(e+V(.5,sd*.8,0),(8.5,-sd*(1+o),0),1.9,bend=(0,sd*(3+o),0));m.spike(e+V(.5,-sd*1,0),(5.4,-sd*(2.4),0),1.3,bend=(0,-sd*.4,0));m.spike(e+V(0,sd*1.4,0),(-1,sd*4,2),1.1)
    t=w*(1 if walk else .5);k=V(C(t),S(t),0);m.cyl((-3.4,0,z+5),(-3.4,0,z+11.5),1.4,'dark')
    for q in(-1,1):m.tor(V(-3.4,0,z+13.5)+k*q*3.5,(-S(t),C(t),0),2.7,1.1,'steel')
    m.gem((-3.4,0,z+13),1.9,'iron');m.cyl((-12.5,0,z),(-14,0,z),4.6,'iron',teeth=8,spin=t,tooth=2.2)
    return m
def rusthound(ph,walk=True):
    m=Model();w=2*PI*ph;b=1*S(2*w) if walk else .4*S(w);z=16+b
    for sd in(-1,1):
        for fr,x in((1,9),(0,-11)):
            a=w+PI*((fr+(sd>0))%2);sw=6.5*C(a) if walk else 0;lf=max(0,-S(a))*5 if walk else 0
            hip=V(x,sd*6,z);ft=V(x+sw+(1.5 if fr else -1),sd*8,1.4+lf);kn=(hip+ft)/2+V(-3.4 if fr else 4.6,sd*1,.6);hk=ft+V(-1 if fr else -3.4,0,3.6)
            m.gem(hip,(5,3,5.8) if not fr else (4.6,3.2,5.2),'rust',R=rot('y',20 if fr else -20),det=seam((2,-1)));m.spike(hip+V(-1,sd*1.6,3),(-4,sd*2,3.6),1.4)
            m.cap(hip,kn,2.6,'copper',r2=2);m.gem(kn,2.2,'brass');m.cap(kn,hk,1.8,'iron',r2=1.4);m.cap(hk,ft,1.7,'steel',r2=1.9)
            for q in(-1.5,0,1.5):m.spike(ft+V(.6,q,-.2),(3.8,q*.6,-1),1,'steel')
    def ribs(q,p):
        t=(p[:,0]+31.2)%3.8;g=(np.abs(p[:,1])>3)&(p[:,2]<z+3)&(np.abs(t-1.9)<1)&(p[:,0]>-6)&(p[:,0]<5)
        return np.where((np.abs(p[:,1])>3)&(np.abs(t-.2)<.5)&(p[:,0]>-6)&(p[:,0]<6),.3,0)-np.where(g,.2-.12*S(w),0),'fire',g
    m.gem((4,0,z+1),(9,6.6,7.4),'rust',det=ribs);m.gem((-4,0,z+.6),(8,5,5.6),'rust',det=ribs);m.gem((-11,0,z+1),(6,5.6,6),'rust',det=seam((0,1.5)))
    for x,h,l in((-14,5,3.4),(-9,6,5),(-4,6.6,6.4),(1,7.6,7.6),(6,7.6,8)):
        m.gem((x,0,z+h),(3.2,2.8,1.7),'iron',R=rot('y',-12));m.spike((x,0,z+h+.6),(-l*.75,0,l),1.7,'steel')
    n=.8*S(w*2) if walk else .8*S(w)
    m.cap((9,0,z+2),(14,0,z+4+n),5,'dark',r2=4.4,det=lambda q,p:(np.where((q[:,2]*4)%1<.45,-.25,.15),None,None))
    h=V(18,0,z+4.6+n);m.gem(h,(6,5.4,5),'rust',det=seam((1,0)));m.gem(h+V(-.5,0,3.4),(4.6,3.4,2),'iron',R=rot('y',10))
    m.gem(h+V(7,0,-.4),(5.4,3.2,2.6),'copper',R=rot('y',12),n=26,det=seam((0,1.6)));m.gem(h+V(11.6,0,.2),(1.3,1.9,1.3),'dark')
    j=1.6+1.6*S(w if not walk else 2*w);m.gem(h+V(5.4,0,-4.6-j*.5),(5.4,2.7,1.3),'iron',R=rot('y',12+j*4))
    for sd in(-1,1):
        m.ball(h+V(4,sd*3.6,2),1.7,'fire',glow=.1);m.spike(h+V(1.6,sd*3.6,3.4),(-1.8,sd*2.4,1.8),1.3,'iron')
        m.spike(h+V(-2,sd*3.6,3),(-7,sd*3.6,6.4),2.2,'steel',bend=(0,sd*.8,.6))
        for t in(5,8,10.5):m.spike(h+V(t,sd*2.8,-1.6),(.2,sd*.3,-3.4),1,'steel')
        m.spike(h+V(8,sd*2.2,-5-j*.5),(.6,sd*.2,3),.8,'steel')
        m.cyl((-8,sd*4.4,z+4),(-15,sd*6.4,z+10),2,'copper',hole=1,det=seam((2,0)))
    pr=V(-16,0,z+2)
    for i in range(4):
        q=pr+V(-2.6,1.7*S(w+i*.9),1.6);m.cap(pr,q,1.6-.2*i,'iron' if i%2 else 'brass');pr=q
    m.spike(pr,(-5,1.4*S(w+4),2.4),1.8,'steel')
    return m
def puffs(m,o,ph,k=3,sp=7,r=2.5):
    for i in range(k):
        t=(ph+i/k)%1;rr=r*(.55+.9*t)*(1 if t<.75 else (1-t)*4)
        if rr>.7:m.ball(o+V(-3*t,1.6*S(i*2.4+t*4),sp*t),rr,'steam',edge=0)
def boilerbrute(ph,walk=True):
    m=Model();w=2*PI*ph;b=abs(S(w))*1.4 if walk else .5*S(w);ro=4.5*S(w) if walk else 0;z=25+b
    for sd in(-1,1):
        a=w+PI*(sd>0);sw=5.5*C(a) if walk else 0;lf=max(0,-S(a))*4 if walk else 0
        ft=V(sw,sd*8.4,1.8+lf);hip=V(-1,sd*7,14+b);kn=(hip+ft)/2+V(2,0,1);m.cap(hip,kn,3.4,'dark');m.gem(kn+V(1,0,0),(3.6,3.8,3.8),'brass');m.spike(kn+V(3,0,0),(4,0,2.6),1.5);m.gem((kn+ft)/2+V(0,0,1),(3.8,4,4.6),'copper',det=seam((2,0)));m.gem(ft+V(1,0,0),(5,4.2,2.4),'iron')
        for q in(-2.4,0,2.4):m.spike(ft+V(4,q,-.4),(4.6,q*.4,-.8),1.4,'steel')
    M=rot('x',ro);m.at((0,0,z),M)
    def body(q,p):
        d=rivets(2,(3.6,-3.6),14)(q,p)[0]+np.where(np.abs(np.abs(q[:,1])-5.6)<.55,np.where(q[:,0]<2,-.35,0),0)
        f=(q[:,0]>3);y,zz=q[:,1],q[:,2]+1.4;H=6.6-np.abs(y)*.28;mouth=f&(np.abs(y)<10)&(np.abs(zz)<H);tri=np.abs((y+20)%5-2.5)/2.5
        g=mouth&(np.abs(zz)<.9+(H-1.2)*tri);rim=f&~mouth&(np.abs(y)<11.4)&(np.abs(zz)<H+1.5)
        return np.where(mouth,0,d)+np.where(rim,-.5,0)+np.where(mouth&~g,.45,0)+np.where(g,.1*S(w*2)-.42+.1*np.abs(zz)*(tri<.6)-.02*np.abs(y),0),'fire',g
    m.gem((0,0,0),(12.6,13,13.6),'copper',det=body)
    for y in(-8,-4,0,4,8):
        x=12.6-abs(y)**2*.055;m.spike((x,y,5.6-abs(y)*.2),(1.2,0,-5.6),1.7,'steel')
        if abs(y)<8:m.spike((x-.4,y+2,-8+abs(y)*.2),(1.6,0,5),1.6,'steel')
    for q,R_ in((7.4,10.6),(-7.4,10.8)):m.tor((0,0,q),(0,0,1),R_,1.3,'brass',det=lambda q,p:(np.where((np.arctan2(q[:,1],q[:,0])*9/PI)%1<.3,-.35,.1),None,None))
    m.gem((4,0,14),(6,5.6,4.6),'iron',det=seam((1,0)));m.gem((8.6,0,12.4),(2.4,4.4,2),'dark')
    for sd in(-1,1):
        m.ball((9.4,sd*2.6,14.8),1.5,'fire',glow=.2);m.spike((3,sd*4.6,16),(5,sd*7.5,9),2.5,'steel',bend=(-1.6,sd*2.6,-2.4));m.gem((8,sd*4.4,11.6),(3,1.6,3.4),'brass')
    for y,x,h,r in((-5,-7,20,3),(1,-9.5,17,2.3),(6.4,-7.5,15,2)):
        m.cyl((x,y,7),(x-.8,y*1.1,h),r,'dark',hole=r*.5,r2=r*1.15,det=seam((2,0)));m.tor((x-.8,y*1.1,h-.4),(-.07,0,1),r*1.1,.9,'brass')
    for sd in(-1,1):
        a=w+PI*(sd<0);sw=6*C(a) if walk else 1.2*S(w)
        s=V(0,sd*15,7);el=s+V(sw*.4-1,sd*5,-8);f=el+V(4+sw*.8,-sd*.5,-8)
        m.gem(s,(5.4,5,5),'brass',det=seam((2,-1)));m.gem(s+V(0,sd*1,3.4),(4.6,4.4,2),'iron')
        for q in(-3,.6,4):m.spike(s+V(q,sd*2,3.6),(-.6+q*.5,sd*5,7.4),2.1,'steel')
        m.cap(s,el,2.2,'dark');m.cap(s+V(2.4,0,0),el+V(2.4,0,0),1,'steel');m.gem(el,3.4,'copper');m.spike(el+V(-2,sd*1.4,0),(-5,sd*2,1),1.5)
        m.cap(el,f,2.8,'iron');m.cyl(el+(f-el)*.25,el+(f-el)*.72,4.4,'brass',r2=4.9,det=seam((2,.2)));m.gem(f,(4.6,4.4,4),'copper')
        for q in(-3,0,3):m.spike(f+V(2.4,q*1.2,-1),(8,-q*.2,-2.4),2,'steel',bend=(1,q*.7,1.8))
        m.spike(f+V(0,-sd*3.4,0),(4.4,-sd*1.6,-1),1.4,'steel',bend=(0,-sd*1,0))
    for q in(-6,0,6):m.spike((-10,q,4),(-6,q*.3,5),2,'steel')
    m.at();puffs(m,M@V(-7.8,-5.5,21)+V(0,0,z),ph);return m
def sentinel(ph,walk=True):
    m=Model();w=2*PI*ph;z=24+1.8*S(w);m.at((0,0,z),rot('y',8 if walk else 0))
    def eye(q,p):
        r=np.hypot(q[:,1],q[:,2]);f=q[:,0]>0;g=f&(r<5);sl=np.abs(q[:,1])<.9*(1-np.abs(q[:,2])/5.4)
        d=np.where(g,0,rivets(2,(-4,4),12)(q,p)[0]+np.where(np.abs(q[:,2])<.6,-.4,0)+np.where((q[:,2]>.6)&(q[:,2]<1.6),.18,0))
        return d+np.where(g,np.where(sl,-.8,np.where(r<3.2,.12,-.22)),0),'lens',g
    m.gem((0,0,0),(10,10,10),'dark',det=eye);m.tor((8.4,0,0),(1,0,0),6,1.4,'brass',det=lambda q,p:(np.where((np.arctan2(q[:,1],q[:,0])*5/PI)%1<.3,-.4,.1),None,None))
    for i in range(6):
        t=i*PI/3+PI/6;m.spike((9,6.4*C(t),6.4*S(t)),(4.4,2.6*C(t),2.6*S(t)),1.4,'steel')
    m.gem((-2,0,6),(7.6,8,3.6),'copper',det=seam((1,0)));m.gem((-6,0,-1),(5.4,8.4,6.4),'iron',det=seam((1,-3),(1,3)))
    for sd in(-1,1):m.spike((-9,sd*5,2),(-6,sd*3,4),1.9,'steel')
    for i in range(4):m.tor((0,0,10.4+i*2.3),(0,0,1),4-i*.6,1.05,'copper')
    top=V(0,0,21.6);m.cyl((0,0,9),top,1.6,'dark');m.gem(top,2.9,'steel');m.spike(top+V(0,0,1.6),(0,0,5),1.2,'steel')
    for i in range(4):
        t=i*PI/2+.4;m.spike(top,(4.4*C(t),4.4*S(t),2.4),1.1,'steel')
    ax=rot('x',14*S(w))@V(0,0,1);F=frame(ax);o=V(0,0,-1);nd=[]
    m.tor(o,ax,15.4,1.35,'brass',det=lambda q,p:(np.where((np.arctan2(q[:,1],q[:,0])*8/PI)%1<.28,-.45,.08),None,None))
    for i in range(8):
        t=w/4+i*PI/4;r=F[0]*C(t)+F[1]*S(t);tn=-F[0]*S(t)+F[1]*C(t);q=o+15.4*r
        if i%2:m.gem(q,2.2,'iron');m.spike(q,r*4.6+tn*3,1.4,'steel')
        else:m.gem(q,2.8,'steel');nd.append(q);m.spike(q,r*6.6+tn*3.4,1.9,'steel',bend=r*.8)
    for i in range(4):
        t=i*PI/2+.6;dr=3 if walk else 0;a=V(5*C(t),5*S(t),-7);k=a+V(3.4*C(t)-dr*.6,3.4*S(t),-5);e=V(-2*C(t)-dr+(S(w+i)),-2*S(t),-7)
        m.cap(a,k,1.7,'iron');m.gem(k,1.9,'brass');m.spike(k,e,1.7,'steel',bend=(.8*C(t),.8*S(t),0))
    rng=np.random.default_rng(int(round(ph*8))+3)
    for s,e in((top,nd[int(ph*8)%4]),(top,nd[(int(ph*8)+2)%4])):
        pr=s
        for i in range(1,7):
            q=s+(e-s)*i/6+(rng.normal(0,2.3,3) if i<6 else 0)+V(0,0,3*S(PI*i/6));m.cap(pr,q,.62,'bolt',glow=.05,edge=0)
            if i in(2,4):m.cap(q,q+rng.normal(0,2.6,3),.5,'bolt',edge=0)
            pr=q
    m.at();return m
def colossus(ph,walk=True):
    m=Model();w=2*PI*ph;b=abs(S(w))*1.2 if walk else .5*S(w);z=26+b
    def veins(sc,th=.2,also=None):
        def f(q,p):
            n=S(q[:,0]*sc+2.1*S(q[:,1]*sc*.8+1))+S(q[:,2]*sc*1.1+1.7*S(q[:,0]*sc*.9))+S(q[:,1]*sc*1.2+q[:,2]*sc*.5);g=np.abs(n)<th
            return np.where(np.abs(n)<th*2.6,-.2,0)+np.where(g,.1+.12*S(w),also(q,p)[0] if also else 0),'fire',g
        return f
    for sd in(-1,1):
        a=w+PI*(sd>0);sw=5.5*C(a) if walk else 0;lf=max(0,-S(a))*4 if walk else 0
        ft=V(sw,sd*6.8,1.8+lf);hip=V(-1,sd*5.5,17+b);kn=(hip+ft)/2+V(2.6,0,1);m.cap(hip,kn,3.6,'dark');m.gem((hip+kn)/2+V(.6,sd*1,0),(4,3.8,4.6),'iron',det=seam((2,0)))
        m.gem(kn+V(1.4,0,.6),(3,3.4,3.4),'steel');m.spike(kn+V(3,0,1.4),(4.4,0,4),1.7,'steel');m.gem((kn+ft)/2+V(.4,0,1.4),(4,4,5),'dark',det=veins(.45,.3));m.gem(ft+V(1.4,0,0),(5.4,4,2.4),'iron',det=seam((0,1)))
        for q in(-2,1.8):m.spike(ft+V(5,q,-.2),(4,q*.3,-.6),1.5,'steel')
    m.at((0,0,z),rot('z',5*S(w) if walk else 0))
    for y in(-6,0,6):m.gem((4 if y==0 else 2,y,-9),(3.4,3.2,5.6),'iron',det=seam((2,1)))
    m.gem((0,0,-3),(6.4,7.6,5),'dark');m.gem((0,0,4.6),(8.6,11.6,8.4),'dark',det=veins(.36,.3))
    m.gem((3.4,-5.4,8),(5.4,5,4),'iron',R=rot('x',-14),det=seam((1,0)));m.gem((3.4,5.4,8),(5.4,5,4),'iron',R=rot('x',14),det=seam((1,0)))
    m.tor((0,0,-3.4),(0,0,1),8,1.3,'brass',det=lambda q,p:(np.where((np.arctan2(q[:,1],q[:,0])*7/PI)%1<.3,-.4,.1),None,None))
    m.cyl((7,0,2),(9.6,0,1.6),4.2,'brass',teeth=8,tooth=2.2,spin=.2);m.ball((9.2,0,1.7),2.5,'fire',glow=.1)
    h=V(3,0,16);m.gem(h,(5,4.6,5.4),'iron',det=seam((1,0)));m.gem(h+V(3.6,0,-2.4),(2.6,3.4,3.2),'steel',det=seam((1,-1.4),(1,1.4)))
    m.box(h+V(4.6,0,1),(1.2,3.4,1),'fire',rd=.4,glow=.2);m.gem(h+V(2.6,0,3.6),(3.6,4.4,1.4),'brass',R=rot('y',14))
    for sd in(-1,1):m.spike(h+V(0,sd*3.8,2.6),(2.4,sd*8,8),2.1,'steel',bend=(0,sd*2.2,-1.6))
    for q,l in((2.4,5.6),(-.6,6.6),(-3.6,5)):m.spike(h+V(q,0,4),(-l*.45,0,l),1.5,'brass')
    for sd in(-1,1):
        a=w+PI*(sd<0);sw=5*C(a) if walk else .8*S(w)
        s=V(0,sd*14,9);m.gem(s+V(0,sd*1.4,-2.4),(5.4,4.8,3.6),'dark');m.gem(s+V(0,0,1),(6.4,5.6,3.6),'iron',R=rot('x',-sd*20),det=rivets(2,(-.6,),12));m.gem(s+V(0,-sd*1.4,4),(4.8,4.4,2.6),'steel',R=rot('x',-sd*20))
        for q,l in((-4,6),(0,8),(4,6)):m.spike(s+V(q,sd*2,3),(q*.4,sd*l*.55,l),1.8,'steel')
        el=s+V(sw*.4-1,sd*3,-10);f=el+V(6+sw*.6,-sd*1,-5);m.cap(s,el,2.8,'dark');m.gem(el,3.4,'iron');m.spike(el+V(-2,sd*1,0),(-5,sd*1.4,1.6),1.6)
        m.cap(el,f,2.8,'dark');m.gem((el+f)/2,(4.4,4,3.6),'iron',R=rot('y',35),det=seam((0,0)));m.gem(f,3.3,'dark')
        if sd>0:
            d=unit(V(.55,.12,.83));m.cap(f-d*8,f+d*14,1.2,'leather');m.spike(f-d*8,-d*4,1.3);c=f+d*17;ax=unit(np.cross(d,V(0,1,0)));F=np.stack([ax,np.cross(d,ax),d]).T
            m.box(c,(6.6,4.4,4.4),'iron',R=F,rd=.3,det=seam((0,-3.4),(0,2.6)))
            for q in(-1,1):
                m.box(c+ax*q*6.2,(1.4,5.4,5.4),'steel',R=F,rd=.3)
                for u in(-3,3):
                    for v_ in(-3,3):m.spike(c+ax*q*7+F[:,1]*u+F[:,2]*v_,ax*q*3.6,1.3,'steel')
            m.box(c,(3.4,5,2.4),'fire',R=F,rd=.2);m.spike(c+d*4,d*5,1.7)
        else:
            for q in(-2.2,0,2.2):m.spike(f+V(1.6,q,-1),(5,-q*.2,-1.6),1.5,'steel',bend=(.8,q*.4,1.2))
    m.at();return m
ALL=dict(cogcrawler=(cogcrawler,(41,42),.95),rusthound=(rusthound,(42,44),.86),boilerbrute=(boilerbrute,(44,46),.84),sentinel=(sentinel,(47,50),.92),colossus=(colossus,(45,47),.82))
def w_cog(m):
    m.at((0,0,4),rot('x',160));m.gem((0,0,0),(11,9,6.5),'brass',det=lambda q,p:(np.where(np.abs(q[:,1])<.5,-.35,0),None,None));m.tor((0,0,0),(0,0,1),10.4,1.3,'copper');m.at()
    for i in range(6):
        t=i*PI/3+.3;a=V(9*C(t),9*S(t),5);k=a+V(4*C(t+.5),4*S(t+.5),5);m.cap(a,k,1.7,'copper');m.gem(k,2,'brass');m.cap(k,k+V(5*C(t-.8),5*S(t-.8),-7),1.7,'iron',r2=.9)
    m.cyl((17,9,.5),(17,9,2.5),4.6,'iron',teeth=9,hole=1.4);m.tor((-15,8,1.4),(0,0,1),2.7,1.2,'steel');m.tor((-10,11,1.4),(0,0,1),2.7,1.2,'steel')
def w_hound(m):
    for x in(-8,-3,2,7):m.spike((x*.95-1,x*.34-6.4,10),(-3,-6,3),1.8,'steel')
    m.spike((17,9,9),(-6,-4,4),2,'steel');m.spike((17,16,8),(-5,5,3),2,'steel')
    m.at((0,0,7),rot('z',20)@rot('x',75));m.cap((-9,0,0),(8,0,0),6.6,'rust',r2=8,det=lambda q,p:(np.where(np.abs(((p[:,0]+30)%4.2)-2.1)<.4,-.3,0),None,None))
    for x in(-10,9):
        for s in(-1,1):m.cap((x,s*4,-3),(x+3*s,s*5,-15),2.4,'copper',r2=1.8)
    m.at();h=V(19,13,5);m.gem(h,(6,6,5),'rust');m.box(h+V(6,3,-1.5),(5,3.4,2.4),'iron',R=rot('z',25),rd=1.3);m.gem(h+V(3,3.4,3),1.6,'dark')
    m.cyl((-17,-8,2),(-8,-13,2),2.2,'dark',hole=1.1)
    m.cyl((-13,13,.5),(-13,13,2.5),4,'brass',teeth=8,hole=1.4)
def w_brute(m):
    for x,y in((-23,-12),(-24,-8),(-22,-5)):m.spike((x,y,4),(-6,0,-2),1.8,'steel')
    for y in(17,20,23):m.spike((17,y,4),(6,0,-2),1.8,'steel')
    m.spike((19,-12,7),(1,-6,5),2.1,'steel');m.spike((22,-5,7),(6,4,3),2.1,'steel')
    m.at((0,0,9),rot('z',35)@rot('y',70));m.gem((0,0,0),(12,13,13),'copper',det=lambda q,p:(np.where(np.abs(np.abs(q[:,1])-4.5)<.4,-.25,0)+np.where(q[:,2]>8.5,-.8,0),None,None));m.tor((0,0,8.6),(0,0,1),9.4,1.5,'brass');m.tor((0,0,-5),(0,0,1),11.6,1.3,'brass');m.at()
    m.gem((19,-8,4),(6,6,5),'iron');m.cap((-10,-14,3),(-20,-10,3),3,'iron');m.gem((-22,-9,4.5),5,'copper');m.cap((3,17,3),(12,19,3),3,'iron');m.gem((15,19,4.5),5,'copper')
    m.cyl((-14,10,3.4),(-20,17,3.4),3.4,'dark',hole=1.9);m.ball((20,6,1.4),(3,2.4,1.6),'fire',glow=-.35);m.ball((17,9,1),(2,2,1.2),'fire',glow=-.5)
def w_sent(m):
    for i in range(6):
        t=i*PI/3+.4;m.spike((3+16.5*C(t),3+16.5*S(t),2.4),(5*C(t)+2*S(t),5*S(t)-2*C(t),1),1.9,'steel')
    m.at((0,0,8),rot('z',50)@rot('y',50));m.gem((0,0,0),10,'dark',det=lambda q,p:(np.where((q[:,0]>7),-.6,0)+np.where(np.abs(q[:,2])<.5,-.3,0),None,None));m.tor((7.6,0,0),(1,0,0),6,1.4,'brass');m.at()
    m.tor((3,3,2),(.12,.1,1),16.5,1.5,'brass');
    for t in(.4,2.2,4):m.ball(V(3+16.5*C(t),3+16.5*S(t),2.4),2.6,'steel')
    for i in range(3):m.tor((-13-i*2.4,-6-i*1.4,3.4),(-.86,-.5,0),3.5-i*.5,1.3,'copper')
    m.gem((-21,-11,3),3,'steel')
def w_col(m):
    for x,y in((4,-17),(9,-14),(-3,13),(2,15)):m.spike((x,y,8),(1,-4 if y<0 else 4,6),1.9,'steel')
    m.spike((16,-2,8),(1,-7,5),2,'steel');m.spike((17,6,8),(6,5,4),2,'steel')
    vein=lambda q,p:(np.where(np.abs(S(q[:,0]*.45+2*S(q[:,1]*.4))+S(q[:,2]*.5+q[:,1]*.3))<.2,.02,0),'fire',np.abs(S(q[:,0]*.45+2*S(q[:,1]*.4))+S(q[:,2]*.5+q[:,1]*.3))<.14)
    m.at((-2,-2,7),rot('z',30));m.gem((0,0,0),(12,11,8),'dark',det=vein);m.tor((-8,0,0),(1,0,.3),8,1.4,'brass');m.gem((3,-14,-1),(6.2,6,5.4),'iron');m.gem((4,14,-1),(6.2,6,5.4),'iron');m.cap((-10,-5,-2),(-22,-8,-3),4,'dark');m.cap((-10,5,-2),(-20,10,-3),4,'dark');m.box((-22,11,-3.4),(3,4,4),'iron');m.at()
    h=V(16,2,5);m.gem(h,(5.2,5,5.6),'iron');m.box(h+V(3.6,3,.4),(1.5,3.2,1),'dark',R=rot('z',40),rd=.4);m.box(h+V(0,0,5),(4.6,1,1.8),'brass',rd=.6)
    m.cap((6,20,1.6),(20,14,1.6),1.3,'leather');m.box((22,13,4.6),(4.4,6.6,4.4),'iron',R=rot('z',-22),rd=1);m.box((22,13,4.6),(1.4,7.4,5),'brass',R=rot('z',-22),rd=.5)
WRECK=dict(cogcrawler=(w_cog,(43,45),.95),rusthound=(w_hound,(39,40),.85),boilerbrute=(w_brute,(40,42),.85),sentinel=(w_sent,(40,42),.88),colossus=(w_col,(40,42),.86))
