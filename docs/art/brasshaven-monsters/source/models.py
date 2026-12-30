from sdf import *
S=np.sin;C=np.cos;PI=np.pi
def bands(ax,pos,w=.45,d=-.28):
    return lambda q,p:(sum(np.where(np.abs(q[:,ax]-t)<w,d,0) for t in pos),None,None)
def leg2(m,hip,foot,bend,r,mat,mat2,jr):
    hip,foot=V(*hip),V(*foot);k=(hip+foot)/2+V(*bend);m.cap(hip,k,r*1.15,mat,r2=r*.9);m.ball(k,jr,mat2);m.cap(k,foot,r*.9,mat,r2=r*.7);return k
def cogcrawler(ph,walk=True):
    m=Model();w=2*PI*ph;b=.5*S(2*w) if walk else .6*S(w)
    for sd in(-1,1):
        for i,x in enumerate((-7,0,7)):
            a=w+PI*((i+(sd>0))%2);sw=4*C(a) if walk else 0;lf=max(0,-S(a))*4.5 if walk else 0
            hip=V(x*.8,sd*6,9+b);kn=V(x*1.25+sw*.5,sd*13,14+b+lf*.6);ft=V(x*1.7+sw,sd*18,1+lf)
            m.cap(hip,kn,1.7,'copper');m.ball(kn,2.1,'brass');m.cap(kn,ft,1.9,'iron',r2=1);m.ball(ft,1.3,'steel')
    z=11+b
    m.ball((-1,0,z),(11,9,6.5),'brass',det=lambda q,p:(np.where(np.abs(q[:,1])<.5,-.35,0)+np.where(np.abs(np.abs(q[:,0]+1)-4.6)<.5,-.3,0),None,None))
    m.tor((-1,0,z-1),(0,0,1),10.4,1.3,'copper')
    m.ball((10,0,z),(4.6,5.6,4),'copper')
    for sd in(-1,1):
        m.ball((13.4,sd*2.6,z+1.8),1.7,'green',glow=.1)
        o=1.3*S(w*2 if walk else w)
        e=V(16,sd*8.5,z-3);m.cap((9,sd*5,z-2),e,1.6,'iron');m.ball(e,2.4,'brass')
        m.cap(e,e+V(6,sd*(2+o),0),1.7,'steel',r2=.6);m.cap(e,e+V(6,-sd*(2.4+o*.4),0),1.5,'steel',r2=.6)
    # wind-up key
    t=w*(1 if walk else .5);k=V(C(t),S(t),0);m.cyl((-3,0,z+5),(-3,0,z+12),1.4,'iron')
    for q in(-1,1):m.tor(V(-3,0,z+13.5)+k*q*3.6,(-S(t),C(t),0),2.7,1.25,'steel')
    m.ball((-3,0,z+13),1.7,'steel')
    m.cyl((-11.5,0,z),(-13.5,0,z),5,'iron',teeth=9,spin=t)
    return m
def rusthound(ph,walk=True):
    m=Model();w=2*PI*ph;b=1*S(2*w) if walk else .5*S(w);z=16+b
    for sd in(-1,1):
        for fr,x in((1,9),(0,-10)):
            a=w+PI*((fr+(sd>0))%2);sw=6*C(a) if walk else 0;lf=max(0,-S(a))*5 if walk else 0
            hip=V(x,sd*6.4,z-1);ft=V(x+sw+(1 if fr else -1),sd*7.6,1.6+lf);kn=(hip+ft)/2+V(-3 if fr else 3.6,sd*.8,.8)
            m.ball(hip,(5.2,3.4,5.6),'rust',det=lambda q,p:(np.where(np.abs(L(q)-3.6)<.4,-.2,0),None,None));m.cap(hip,kn,2.9,'copper');m.ball(kn,2.5,'brass');m.cap(kn,ft,2.1,'iron',r2=1.7);m.ball(ft+V(1.4,0,0),(3.4,2.5,2),'steel')
    def ribs(q,p):
        g=(np.abs(p[:,1])>3.4)&(p[:,2]<z+3.4)&(np.abs(((p[:,0]+30.6)%4.2)-2.1)<.95)&(p[:,0]>-5.2)&(p[:,0]<4)
        return np.where(np.abs(p[:,0]-5.4)<.5,-.3,0)+np.where(np.abs(p[:,0]+6.2)<.5,-.3,0)-np.where(g,.18-.1*S(w),0),'fire',g
    m.cap((-9,0,z),(8,0,z+1),7.2,'rust',r2=8.8,det=ribs)
    for x,h in((-11,1.8),(-5.5,2.6),(0,3.2),(5.5,3.4)):m.box((x,0,z+7.6+h*.25),(2.6,1.3,h),'steel',R=rot('y',-28),rd=.6)
    n=.8*S(w*2) if walk else .8*S(w)
    m.cap((9,0,z+2),(14,0,z+4+n),6,'iron',r2=5.4,det=lambda q,p:(np.where((q[:,2]*3)%1<.3,-.3,0),None,None));m.tor((12.4,0,z+3.4+n),(.9,0,.35),5.8,1.3,'brass')
    h=V(18,0,z+5+n);m.ball(h,(6.4,6.2,5.6),'rust',det=lambda q,p:(np.where(np.abs(q[:,1])<.5,-.25,0),None,None));m.box(h+V(7,0,-1),(5,3.7,2.6),'iron',rd=1.4);m.box(h+V(11.6,0,.4),(1,2,1.2),'dark',rd=.5)
    j=1.4+1.4*S(w if not walk else 2*w);m.box(h+V(6,0,-4.6-j*.5),(5,3.1,1.2),'iron',R=rot('y',10+j*3),rd=.6)
    for sd in(-1,1):
        m.ball(h+V(4.2,sd*3.8,2.4),1.7,'fire',glow=.1);m.cap(h+V(-1.5,sd*4,3.4),h+V(-3.4,sd*5.6,8.4),2.3,'iron',r2=.6)
        for t in(6,10):m.cap(h+V(t,sd*3.2,-2.6),h+V(t+.2,sd*3.3,-5),.9,'steel',r2=.4)
        m.cyl((-7,sd*4.6,z+4),(-14,sd*5.6,z+10),2.2,'dark',hole=1.1);m.tor((-13.4,sd*5.5,z+9.5),(-7,sd,6),2.2,.8,'brass')
    pr=V(-15,0,z+1)
    for i in range(3):
        q=pr+V(-3.2,1.8*S(w+i*.9),1.8);m.cap(pr,q,1.8-.25*i,'iron');pr=q
    m.ball(pr,2,'brass')
    return m
def puffs(m,o,ph,k=3,col='steam',sp=7,r=2.7):
    for i in range(k):
        t=(ph+i/k)%1
        rr=r*(.55+.9*t)*(1 if t<.75 else (1-t)*4)
        if rr>.7:m.ball(o+V(-3*t,1.6*S(i*2.4+t*4),sp*t),rr,col,edge=0)
def boilerbrute(ph,walk=True):
    m=Model();w=2*PI*ph;b=abs(S(w))*1.4 if walk else .5*S(w);ro=4.5*S(w) if walk else 0;z=25+b
    for sd in(-1,1):
        a=w+PI*(sd>0);sw=5*C(a) if walk else 0;lf=max(0,-S(a))*4 if walk else 0
        ft=V(sw,sd*8,2+lf);hip=V(-1,sd*7,14+b);m.cap(hip,(hip+ft)/2+V(1.5,0,0),4,'iron');m.cap((hip+ft)/2+V(1.5,0,0),ft+V(0,0,2),3.2,'copper');m.box(ft+V(2,0,0),(6,4,2.4),'dark',rd=1.2)
    M=rot('x',ro);m.at((0,0,z),M)
    def door(q,p):
        r=np.hypot(q[:,1],q[:,2]+1);f=(q[:,0]>5)
        gl=f&(r<6.6)&(np.abs(((q[:,1]+20.4)%4)-2)<1.3);rim=f&(np.abs(r-7.4)<1)
        riv=(np.abs(np.abs(q[:,2])-3.4)<.7)&(np.abs((np.arctan2(q[:,1],q[:,0])*9/PI)%1-.5)<.17)&~f
        return np.where(rim,-.4,0)+np.where(f&(r<6.6)&~gl,-.55,0)+np.where(riv,.3,0)+np.where((np.abs(np.abs(q[:,1])-4.5)<.4)&(q[:,0]<0),-.25,0)+np.where(gl,.12*S(w*2)-.02*r,0),'fire',gl
    m.ball((0,0,0),(13,13.5,14),'copper',det=door)
    m.tor((0,0,6.6),(0,0,1),11.6,1.3,'brass');m.tor((0,0,-6.6),(0,0,1),11.6,1.3,'brass')
    m.ball((4,0,14),(6.4,6.2,5),'iron')
    for sd in(-1,1):m.ball((9.6,sd*2.6,14.6),1.6,'fire',glow=.15)
    m.cyl((-7,-5,9),(-8,-5.6,20),3.2,'dark',hole=1.8,r2=3.8);m.tor((-8,-5.6,19.4),(-.07,0,1),3.7,1,'brass')
    m.cyl((-7.5,6,8),(-8.2,6.6,17),2.2,'dark',hole=1.2)
    m.cyl((3,11.5,5.5),(4,13,6.4),2.6,'steel')
    for sd in(-1,1):
        a=w+PI*(sd<0);sw=6*C(a) if walk else 1.2*S(w)
        s=V(0,sd*15,7);el=s+V(sw*.4-1,sd*5,-8);f=el+V(4+sw*.8,-sd*.5,-8)
        m.ball(s,5.2,'brass');m.cap(s,el,2.6,'iron');m.ball(el,3.4,'copper');m.cap(el,f,3,'iron')
        m.cyl(el+(f-el)*.35,el+(f-el)*.6,4.2,'brass');m.ball(f,(5.6,5,5),'copper');
        for q in(-1,1):m.ball(f+V(4,q*2.3,-1.5),2.1,'iron')
    m.at();puffs(m,m.T+rot('x',ro)@V(-8,-5.6,21)+V(0,0,z),ph)
    return m
def sentinel(ph,walk=True):
    m=Model();w=2*PI*ph;z=24+1.8*S(w);tl=8 if walk else 0
    m.at((0,0,z),rot('y',tl))
    def eye(q,p):
        r=np.hypot(q[:,1],q[:,2]);f=q[:,0]>0;g=f&(r<4.9);d=np.where(f&(np.abs(r-6)<1.1),-.35,0)+np.where((np.abs(q[:,2]+3)<.45)|((np.abs(q[:,1])<.45)&(q[:,2]>-3)),np.where(g,0,-.35),0)+np.where((np.abs(q[:,2]+1)<.7)&(np.abs((np.arctan2(q[:,1],q[:,0])*8/PI)%1-.5)<.17)&~g,.4,0)
        d=d+np.where(g,np.where(r<1.7,-.75,np.where(r<3,.15,-.12)),0);return d,'lens',g
    m.ball((0,0,0),10.5,'dark',det=eye);m.tor((8.6,0,0),(1,0,0),6,1.5,'brass')
    m.cyl((0,0,8),(0,0,12),6,'copper');m.tor((0,0,8.4),(0,0,1),6.4,1.2,'brass');m.ball((0,0,-6),(7.6,7.6,5.6),'iron')
    for sd in(-1,1):m.box((-7.5,sd*4.5,3),(2.6,1.4,3),'copper',R=rot('z',-sd*30),rd=.6)
    for i in range(3):m.tor((0,0,13+i*2.6),(0,0,1),3.6-i*.6,1.35,'copper')
    top=V(0,0,23);m.cyl((0,0,18),top,1.2,'iron');m.ball(top,3.3,'steel')
    ax=rot('x',14*S(w))@V(0,0,1);m.tor((0,0,-1),ax,16,1.5,'brass',det=lambda q,p:(np.where((np.arctan2(q[:,1],q[:,0])*6/PI)%1<.18,-.35,0),None,None))
    F=frame(ax);nd=[]
    for i in range(4):
        t=w/4+i*PI/2;q=V(0,0,-1)+16*(F[0]*C(t)+F[1]*S(t));m.ball(q,2.7,'steel');nd.append(q)
    for i in range(3):
        t=i*2*PI/3+.5;a=V(5*C(t),5*S(t),-9);k=a+V(3*C(t)-(2 if walk else 0),3*S(t),-5);e=k+V(-2*C(t)-(3+S(w+i) if walk else S(w+i)),-2*S(t),-5)
        m.cap(a,k,1.6,'iron');m.ball(k,1.7,'brass');m.cap(k,e,1.4,'steel',r2=.5)
    rng=np.random.default_rng(int(round(ph*8))+3)
    for s,e in((top,nd[int(ph*8)%4]),(top,nd[(int(ph*8)+2)%4])):
        pr=s
        for i in range(1,6):
            q=s+(e-s)*i/5+(rng.normal(0,2.1,3) if i<5 else 0)+V(0,0,3*S(PI*i/5));m.cap(pr,q,.8,'bolt',glow=.15,edge=0);pr=q
    m.at();return m
def colossus(ph,walk=True):
    m=Model();w=2*PI*ph;b=abs(S(w))*1.2 if walk else .5*S(w);z=26+b
    def veins(sc,th=.13):
        def f(q,p):
            n=S(q[:,0]*sc+2.1*S(q[:,1]*sc*.8+1))+S(q[:,2]*sc*1.1+1.7*S(q[:,0]*sc*.9))+S(q[:,1]*sc*1.2+q[:,2]*sc*.5);g=np.abs(n)<th*1.7
            return np.where(np.abs(n)<th*3.6,-.12,0)+np.where(g,-.12+.12*S(w),0),'fire',g
        return f
    for sd in(-1,1):
        a=w+PI*(sd>0);sw=5.5*C(a) if walk else 0;lf=max(0,-S(a))*4 if walk else 0
        ft=V(sw,sd*6.5,2+lf);hip=V(-1,sd*5.5,17+b);kn=(hip+ft)/2+V(2.4,0,1);m.cap(hip,kn,4.2,'dark');m.ball(kn+V(1,0,0),3.4,'iron');m.cap(kn,ft+V(0,0,2),3.9,'dark',r2=4.4);m.box(ft+V(2,0,0),(6,3.8,2.4),'iron',rd=1)
    m.at((0,0,z),rot('z',5*S(w) if walk else 0))
    m.ball((0,0,-6),(6.5,8,5),'iron');m.ball((0,0,4),(9,12,9.5),'dark',det=veins(.42))
    m.tor((0,0,-3),(0,0,1),8.2,1.4,'brass')
    m.cyl((8,0,4),(10,0,3.6),4.6,'brass',teeth=8,spin=w/8*0+.2);m.ball((9.6,0,3.7),2.7,'fire',glow=.12)
    h=V(3,0,16);m.ball(h,(5.2,5,5.8),'iron');m.box(h+V(4.2,0,-1.6),(1.6,3.4,3.4),'dark',rd=.8)
    m.box(h+V(4.9,0,.9),(1.2,3.3,.9),'fire',rd=.4,glow=.2);m.box(h+V(0,0,5.4),(4.8,1,2),'brass',rd=.6)
    for sd in(-1,1):m.cap(h+V(0,sd*4.4,2.6),h+V(1,sd*9,7.4),1.8,'steel',r2=.5)
    for sd in(-1,1):
        a=w+PI*(sd<0);sw=5*C(a) if walk else .8*S(w)
        s=V(0,sd*14,10);m.ball(s,(6.4,6,5.6),'iron');m.tor(s+V(0,0,-1),(0,sd*.5,1),5.8,1.1,'brass');m.cap(s+V(0,sd*1,4),s+V(0,sd*3,9.5),1.7,'steel',r2=.4)
        el=s+V(sw*.4-1,sd*3,-10);f=el+V(6+sw*.6,-sd*1,-5);m.cap(s,el,3.2,'dark');m.ball(el,3.4,'iron');m.cap(el,f,3.4,'dark',r2=4);m.ball(f,3.6,'iron')
        if sd>0:
            d=unit(V(.55,.12,.83));m.cap(f-d*7,f+d*15,1.3,'leather');c=f+d*17;ax=unit(np.cross(d,V(0,1,0)));F=np.stack([ax,np.cross(d,ax),d]).T
            m.box(c,(7.6,4.8,4.8),'iron',R=F,rd=1);
            for q in(-1,1):m.box(c+ax*q*6,(1.2,5.4,5.4),'brass',R=F,rd=.6)
            m.box(c,(3,5.1,2),'fire',R=F,rd=.4)
    m.at();return m
ALL=dict(cogcrawler=(cogcrawler,(41,43),.98),rusthound=(rusthound,(42,44),.88),boilerbrute=(boilerbrute,(45,46),.88),sentinel=(sentinel,(47,51),1.),colossus=(colossus,(46,46),.88))
# ---- wrecks (corpse items), one 64x64 sprite each
def _wreck(parts):
    m=Model();parts(m);return m
def w_cog(m):
    m.at((0,0,4),rot('x',160));m.ball((0,0,0),(11,9,6.5),'brass',det=lambda q,p:(np.where(np.abs(q[:,1])<.5,-.35,0),None,None));m.tor((0,0,0),(0,0,1),10.4,1.3,'copper');m.at()
    for i in range(6):
        t=i*PI/3+.3;a=V(9*C(t),9*S(t),5);k=a+V(4*C(t+.5),4*S(t+.5),5);m.cap(a,k,1.7,'copper');m.ball(k,2,'brass');m.cap(k,k+V(5*C(t-.8),5*S(t-.8),-7),1.7,'iron',r2=.9)
    m.cyl((17,9,.5),(17,9,2.5),4.6,'iron',teeth=9,hole=1.4);m.tor((-15,8,1.4),(0,0,1),2.7,1.2,'steel');m.tor((-10,11,1.4),(0,0,1),2.7,1.2,'steel')
def w_hound(m):
    m.at((0,0,7),rot('z',20)@rot('x',75));m.cap((-9,0,0),(8,0,0),6.6,'rust',r2=8,det=lambda q,p:(np.where(np.abs(((p[:,0]+30)%4.2)-2.1)<.4,-.3,0),None,None))
    for x in(-10,9):
        for s in(-1,1):m.cap((x,s*4,-3),(x+3*s,s*5,-15),2.4,'copper',r2=1.8)
    m.at();h=V(19,13,5);m.ball(h,(6,6,5),'rust');m.box(h+V(6,3,-1.5),(5,3.4,2.4),'iron',R=rot('z',25),rd=1.3);m.ball(h+V(3,3.4,3),1.6,'dark')
    m.cyl((-17,-8,2),(-8,-13,2),2.2,'dark',hole=1.1)
    m.cyl((-13,13,.5),(-13,13,2.5),4,'brass',teeth=8,hole=1.4)
def w_brute(m):
    m.at((0,0,9),rot('z',35)@rot('y',70));m.ball((0,0,0),(12,13,13),'copper',det=lambda q,p:(np.where(np.abs(np.abs(q[:,1])-4.5)<.4,-.25,0)+np.where(q[:,2]>8.5,-.8,0),None,None));m.tor((0,0,8.6),(0,0,1),9.4,1.5,'brass');m.tor((0,0,-5),(0,0,1),11.6,1.3,'brass');m.at()
    m.ball((19,-8,4),(6,6,5),'iron');m.cap((-10,-14,3),(-20,-10,3),3,'iron');m.ball((-22,-9,4.5),5,'copper');m.cap((3,17,3),(12,19,3),3,'iron');m.ball((15,19,4.5),5,'copper')
    m.cyl((-14,10,3.4),(-20,17,3.4),3.4,'dark',hole=1.9);m.ball((20,6,1.4),(3,2.4,1.6),'fire',glow=-.35);m.ball((17,9,1),(2,2,1.2),'fire',glow=-.5)
def w_sent(m):
    m.at((0,0,8),rot('z',50)@rot('y',50));m.ball((0,0,0),10,'dark',det=lambda q,p:(np.where((q[:,0]>7),-.6,0)+np.where(np.abs(q[:,2])<.5,-.3,0),None,None));m.tor((7.6,0,0),(1,0,0),6,1.4,'brass');m.at()
    m.tor((3,3,2),(.12,.1,1),16.5,1.5,'brass');
    for t in(.4,2.2,4):m.ball(V(3+16.5*C(t),3+16.5*S(t),2.4),2.6,'steel')
    for i in range(3):m.tor((-13-i*2.4,-6-i*1.4,3.4),(-.86,-.5,0),3.5-i*.5,1.3,'copper')
    m.ball((-21,-11,3),3,'steel')
def w_col(m):
    vein=lambda q,p:(np.where(np.abs(S(q[:,0]*.45+2*S(q[:,1]*.4))+S(q[:,2]*.5+q[:,1]*.3))<.2,.02,0),'fire',np.abs(S(q[:,0]*.45+2*S(q[:,1]*.4))+S(q[:,2]*.5+q[:,1]*.3))<.14)
    m.at((-2,-2,7),rot('z',30));m.ball((0,0,0),(12,11,8),'dark',det=vein);m.tor((-8,0,0),(1,0,.3),8,1.4,'brass');m.ball((3,-14,-1),(6.2,6,5.4),'iron');m.ball((4,14,-1),(6.2,6,5.4),'iron');m.cap((-10,-5,-2),(-22,-8,-3),4,'dark');m.cap((-10,5,-2),(-20,10,-3),4,'dark');m.box((-22,11,-3.4),(3,4,4),'iron');m.at()
    h=V(16,2,5);m.ball(h,(5.2,5,5.6),'iron');m.box(h+V(3.6,3,.4),(1.5,3.2,1),'dark',R=rot('z',40),rd=.4);m.box(h+V(0,0,5),(4.6,1,1.8),'brass',rd=.6)
    m.cap((6,20,1.6),(20,14,1.6),1.3,'leather');m.box((22,13,4.6),(4.4,6.6,4.4),'iron',R=rot('z',-22),rd=1);m.box((22,13,4.6),(1.4,7.4,5),'brass',R=rot('z',-22),rd=.5)
WRECK=dict(cogcrawler=(w_cog,(43,45),.95),rusthound=(w_hound,(39,40),.85),boilerbrute=(w_brute,(40,42),.85),sentinel=(w_sent,(40,42),.88),colossus=(w_col,(40,42),.86))
