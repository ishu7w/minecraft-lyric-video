# ================= fifth set, made for Chaar Kadam. Load after worlds8.py =================
def view(t,u,v,d,tilt=0):
    """a place in the world that is seen at (u,v) of the picture (-1..1) at time t, d metres away, and the turn that faces the camera. Call after fly()"""
    a,r_,l=campose(t); f=-r_.col[2]; x=V3((0,0,1)).cross(-f); x=x.normalized() if x.length>.05 else r_.col[0].normalized(); y=(-f).cross(x); p=a+f*d+r_.col[0]*(u*d*18/l*ASP)+r_.col[1]*(v*d*18/l)
    m=Matrix((x,f,y)).transposed()@Matrix.Rotation(rad(-tilt),3,'Y'); return tuple(p),tuple(math.degrees(q) for q in m.to_euler())
def line(ws,out,vs,loc,rot,gap=3,**k):
    """several words on one line, each with its own time: [(text, sung), ...]"""
    R_m=V3((0,0,0)); m=Matrix.Identity(3); 
    from mathutils import Euler
    m=Euler([rad(q) for q in rot]).to_matrix(); W_=[wwidth(t,k.get('style')) for t,_ in ws]; x=-(sum(W_)+gap*(len(ws)-1))/2; r=[]
    for (t,s_),w_ in zip(ws,W_): r.append(word(t,s_,out,vs,tuple(V3(loc)+m@V3(((x+w_/2)*vs,0,0))),rot,**k)); x+=w_+gap
    return r
def noshadow(obs):
    for o in obs: o.visible_shadow=False
    return obs
def solo(S,size,org=None,em=0,nm='solo',t0=None,t1=None,nf=False):
    """blocks that belong to no world"""
    obs=tomesh(facegen(S,size,org or (-size/2,)*3,lambda q:True,em),nm,size,org or (-size/2,)*3)
    if nf: nofog(obs)
    for o in obs:
        if t0 is not None: show(o,t0,t1)
    return obs
def lump(parts):
    """cloud from balls: [(x,y,z,rx,ry,rz)] -> cells"""
    S=set()
    for x,y,z,a,b,c in parts:
        for i in range(-int(a)-1,int(a)+2):
            for j in range(-int(b)-1,int(b)+2):
                for k in range(-int(c)-1,int(c)+2):
                    if (i/a)**2+(j/b)**2+(k/c)**2<=1: S.add((x+i,y+j,z+k))
    return S
CLOUD=[(0,0,0,11,5,7),(-10,0,-2,7,4,5),(10,0,-2,7,4,5),(-5,0,5,6,4,5),(6,0,4,7,4,5)]
def facecloud(sad):
    P=lump(CLOUD); zb=min(k[2] for k in P); S={k:('sadcd' if k[2]<-4 else 'sadcl') if sad else ('pigp' if k[2]<-5 else 'joycl') for k in P}
    fy=lambda x,z:max([k[1] for k in P if k[0]==x and k[2]==z] or [0]); 
    def put_(x,z,b,o=1): S[(x,5+o-1,z)]=b; [S.setdefault((x,q,z),b) for q in range(fy(x,z),5+o-1)]
    for sg in (-1,1):
        if sad:
            for a in range(-1,2):
                for b in range(-2,2): put_(sg*5+a,b+1,'navy_wool')
            put_(sg*5+1,2,'shine',2); [put_(sg*(3+a),5-(a//2),'sadcd') for a in range(5)]
            for b in range(-7,-1): put_(sg*5,b,'tear'); 
            put_(sg*5+sg,-6,'tear')
        else:
            for a,b in ((-2,0),(-1,1),(0,2),(1,1),(2,0)): put_(sg*5+a,b+1,'navy_wool'); put_(sg*5+a,b,'navy_wool') if a in(-2,2) else None
            for a in range(-1,2): put_(sg*8+a,-2,'pigd')
    if sad:
        for a,b in ((-3,-5),(-2,-4),(-1,-3),(0,-3),(1,-3),(2,-4),(3,-5)): put_(a,b,'navy_wool')
    else:
        for a in range(-4,5):
            for b in range(-6,-1):
                if b>=-2 or abs(a)<=4-(-2-b)*.9: put_(a,b,'pigd' if b<=-5 else 'shine' if b==-2 and abs(a)<4 else 'curtd')
    return S
def sunface(R=12):
    S={}
    for a in range(-R-1,R+2):
        for b in range(-R-1,R+2):
            d=math.hypot(a,b)
            if d<=R+.3: S[(a,0,b)]=S[(a,-1,b)]='sunc' if d>R-1.1 else 'sunh' if d<R-5 and False else 'sunf'
    f=lambda x,z,b,o=1:S.__setitem__((x,o,z),b)
    for sg in (-1,1):
        for a in range(-2,2):
            for b in range(0,4):
                if b<3 or a not in(-2,1): f(sg*5+a,b,'navy_wool')
        f(sg*5-1,2,'shine',2); f(sg*5-2,2,'shine',2); [f(sg*(3+a),5+(a+1)//2,'mesa1') for a in range(6)]            # eyebrows lifted at the outside: cheeky
        for a in range(-1,2):
            for b in (-3,-2): f(sg*8+a,b,'sunc')
    for a in range(-5,7): z=-5-int(round((1-((a-.5)/6)**2)*2.4)); f(a,z,'mesa1'); f(a,z+1,'mesa1') if abs(a)<5 else None
    f(6,-4,'mesa1'); f(7,-3,'mesa1'); return S
def cactus(W,x,y,z,h,r):
    for k in range(h): W[(x,y,z+k)]='cactus' if k%2 else 'cactusb'
    for sg in r.sample((-1,1),r.choice((1,2))):
        k=r.randint(1,max(1,h-3)); W[(x+sg,y,z+k)]='cactus'
        for q in range(1,3): W[(x+sg,y,z+k+q)]='cactusb'
    W[(x,y,z+h)]='tulip'
def mesa(W,x,y,z,rx,ry,h,seed):
    for a in range(-rx-2,rx+3):
        for b in range(-ry-2,ry+3):
            q=math.hypot(a/rx,b/ry)+.22*nz(x+a,y+b,.25,seed)
            if q<1:
                for k in range(z-1,z+h):
                    if q<1-(.16 if k>h*.35 else 0)-(.14 if k>h*.7 else 0) and (q>.55 or k>h-3): W[(x+a,y+b,k)]=('mesa1','mesa1','mesa2','mesa1','mesa3','mesa2','mesa1')[(k+int(seed))%7]
def dhoop(w,yc,ys):
    """burning road: a huge cheeky sun follows them. Camera at +y looking -y"""
    global NC
    r=w.r; W=w.W; NC=yc; Y0=int(yc)
    lx=lambda y:.5+(5*sin((y-Y0)*.045) if y<Y0-16 else 0)*min(1,max(0,(Y0-16-y)/14))
    hf=lambda x,y:max(0,int(2.6*nz(x,y,.055,2)+max(0,abs(x-lx(y))-6)*.17)) if abs(x-lx(y))>4 else 0
    H=ground(w,-58,60,Y0-80,Y0+18,hf,lambda x,y:'duneb' if nz(x*.4,y*1.6,.16,7)>.12 else 'dune','mesa3',lambda x,y:(('mesa2' if abs(abs(x-lx(y))-1.5)<.6 and (y*7+x)%5 else 'path' if (x*13+y*7)%9==0 else 'dustroad') if abs(x-lx(y))<3.1 else ('teal_wool' if y%4==0 else 'mari' if y%4==2 else 'mesa3') if abs(x-lx(y))<4 else None),lambda x,y,h:r.choice(('tall_grass','poppy','dandelion','poppy')) if abs(x-lx(y))>4.4 and r.random()<.045 else None)
    for x,y,a,b,h in ((-30,-40,8,7,20),(-44,-62,10,9,30),(33,-46,9,7,24),(47,-66,11,9,34),(-20,-66,5,5,14),(22,-70,6,5,16),(-52,-20,8,8,18),(54,-22,8,8,20)): mesa(W,x,Y0+y,H.get((x,Y0+y),0),a,b,h,x)
    for x,y,h in ((-7,-5,5),(9,-8,6),(-10,-15,7),(12,-19,6),(-14,-28,7),(17,-33,7),(-7,-24,4),(6,3,3),(-6,5,3),(-5,1,2),(5,8,3),(-6,10,4),(19,-9,6),(-19,-10,6)): cactus(W,x,Y0+y,H.get((x,Y0+y),0),h,r)
    for x,y in ((6,-13),(-5,-9)): W[(x,Y0+y,H.get((x,Y0+y),0))]='pumpkin'; W[(x+1,Y0+y,H.get((x+1,Y0+y),0))]='barrel'
    for k in range(7): W[(-12+k//3,Y0-2-k,1+int(3*sin(k/6*pi)))]='white'
    emit(w,near=near)
    S=sunface(); obs=solo(S,2.0,(-1,-1,-1),0,'sunface',nf=True); R_o=cubes([((0,0,0),(.01,.01,.01))]+[((q*sin(a),-1,q*cos(a)),(s_,2,s_)) for a in np.linspace(0,tau,17)[:-1] for q,s_ in ((29,3.4),(33,2.6),(37 if int(a/tau*16+.5)%2 else 34,1.8))],plainmat('sunray','#ffb02c',1.4,fog=False),None,'sunray')
    for o in obs+[R_o]: o.visible_shadow=False; show(o,-1,w.tout+.75)
    for f in range(-4,int((w.tout+.9)*FPS)+1):
        t=f/FPS; k=1-.98*sm(t,w.tout+.1,w.tout+.7); 
        for o in obs+[R_o]: o.location=V3(ys)+V3((1.6*sin(t*2.2),7*sm(t,1.2,4.6),1.2*abs(sin(t*pi/.958)))); o.scale=(k,)*3; o.rotation_euler=(0,rad((14*t if o is R_o else 5*sin(t*2.2))),0); [o.keyframe_insert(p,frame=f) for p in ('location','scale','rotation_euler')]
    clouds(w,70,5,'#fff0d0',.8,-90,Y0-90,45,4); clouds(w,70,5,'#fff0d0',.8,95,Y0-90,45,9); flurry(w,['#ffd890','#fff4d0'],240,(-8,9,Y0-8,Y0+12,.1,5),(-1.6,.6,.2),.035,.9)
HOLE=(-7,-3)                                                        # the hollow tree stands in both forests, same place (x, y from the couple)
def hollow(W,x,y,bark,h):
    for a in range(-3,4):
        for b in range(-3,1):
            if abs(a)==3 and b in(-3,0): continue
            for k in range(-1,h): W[(x+a,y+b,k)]=bark
    for a in range(-1,2):
        for k in range(1,5):
            if not(k==4 and a): W[(x+a,y,k)]='shadow'
    for a,b in ((-4,-1),(4,-1),(-4,0),(4,0),(-3,1),(3,1),(5,0),(-5,0)):
        for k in range(-1,3-abs(a)//2): W[(x+a,y+b,k)]=bark
def chaanv(w,yc,troll):
    """a forest shoots up and a roof of leaves unrolls over the road. Camera at +y looking -y"""
    global NC
    r=w.r; W=w.W; NC=yc; Y0=int(yc); hx_,hy=HOLE[0],Y0+HOLE[1]
    H=ground(w,-36,38,Y0-70,Y0+22,lambda x,y:0 if abs(x-.5)<9 else max(0,int(1.8*nz(x,y,.08,3)+(abs(x-.5)-9)*.10)),lambda x,y:'meadow' if nz(x,y,.09,5)>.05 else 'shgrass','dirt',lambda x,y:'path' if abs(x-.5)<2.6 else None,lambda x,y,h:r.choice(('tulip','daisy','cornflower','lavender','tall_grass','tall_grass','poppy')) if abs(x-.5)>3 and r.random()<.24 and not(-13<x<-1 and Y0-4<y<Y0+12) else None)
    hollow(W,hx_,hy,'oak_log',15)
    for sd in (-1,1):
        for i,y in enumerate(range(Y0-66,Y0+20,8)):
            x=.5+sd*(7.5+(i%2)); x=int(math.floor(x)); 
            if sd<0 and abs(y-hy)<7: continue
            for a in (0,1):
                for b in (0,1):
                    for k in range(-1,14): W[(x+a,y+b,k)]='oak_log' if i%3 else 'cherry_log'
            for k in range(3): W[(x-sd*(k+1)+(sd<0),y,10+k)]=W[(x-sd*(k+1)+(sd<0),y,11+k)]='oak_log'
            for a,b in ((-1,0),(2,1),(0,-1),(1,2)): W[(x+a,y+b,0)]='oak_log'
    for _ in range(26): x,y=r.choice((-1,1))*r.randint(15,34),Y0+r.randint(-66,18); treeas(W,x,y,H.get((x,y),0),r.choice(('lime_leaves','oak_leaves','cherry_leaves')),'oak_log',r.randint(6,9),r)
    emit(w,near=near); L={}
    for y in range(Y0-66,Y0+20):
        for x in range(-15,17):
            z=13+int(2.4*cos((x-.5)/16*pi/2)+1.6*nz(x,y,.16,9)); 
            if r.random()<.93: L[(x,y,z)]=(('lime_leaves','oak_leaves','cherry_leaves','gold_leaves','lime_leaves')[int((nz(x,y,.10,4)+.5)*5)%5])
            if r.random()<.55: L[(x,y,z+1)]='oak_leaves'
            if abs(x-.5)>4 and r.random()<.05:
                for k in range(1,r.randint(2,5)): L[(x,y,z-k)]=r.choice(('cherry_leaves','lime_leaves'))
    grown(w,L,1,(0,0,0),troll,lambda c:max(0,.05+.026*math.hypot(c[0]-.5,(c[1]-yc)*.8)),nm='roof',leave='cut')
    rays(w,'',[((x,Y0+y,15),(x-5,Y0+y+6,0),1.3) for x,y in ((-3,-8),(5,-12),(1,-20),(-6,-26),(8,-30),(3,-3),(-1,-38),(9,-18))],'#fff0b0',1.4,.26,troll+.3)
    clouds(w,60,8,'#ffffff',.8,0,Y0-90,120,6); flurry(w,['#ffb8d8','#fff0b0','#c8f08a'],260,(-8,9,Y0-13,Y0+9,.2,10),(.4,.3,-1.1),.07,.8)
def eyes(w,items):
    """pairs of eyes in the dark that open and blink: (x,y,z,size,colour,delay)"""
    rr=random.Random(6)
    for i,(x,y,z,s_,c,dl) in enumerate(items):
        o=cubes([((sg*s_*1.1,0,0),(s_,.1,s_)) for sg in (-1,1)],plainmat('eyes'+c,c,5,fog=False),None,'eyes'); o.location=(x,y,z); o.visible_shadow=False; show(o,w.tin+dl,w.tout+.25); bl=w.tin+dl+rr.uniform(.8,1.7)
        for t,q in ((w.tin+dl,.02),(w.tin+dl+.16,1),(bl,1),(bl+.07,.05),(bl+.15,1),(w.tout,1),(w.tout+.2,.02)): o.scale=(1,1,q); o.keyframe_insert('scale',frame=t*FPS)
def andhera(w,yc):
    """dark forest full of eyes, two shadow giants bend over them. Camera at +y looking -y"""
    global NC
    r=w.r; W=w.W; NC=yc; Y0=int(yc); hx_,hy=HOLE[0],Y0+HOLE[1]
    H=ground(w,-34,36,Y0-56,Y0+20,lambda x,y:0 if abs(x-.5)<9 else max(0,int(2.2*nz(x,y,.09,3)+(abs(x-.5)-9)*.14)),lambda x,y:'dkgrass','dkbark',lambda x,y:'dkpath' if abs(x-.5-.8*sin(y*.4))<2.2 else None,lambda x,y,h:'lavender' if abs(x-.5)>3.5 and r.random()<.09 and not(-13<x<-1 and Y0-4<y<Y0+12) else None)
    for y in range(Y0+9,Y0+18):
        for x in range(-2,4):
            for z in range(0,6):
                if x in(-2,3) or z in(0,5) or y==Y0+17: W[(x,y,z)]='dkbark' if y==Y0+9 else 'shadow'
    for x,y,h in ((9,-6,13),(-10,-13,14),(7,-15,12),(-6,-20,13),(12,-24,15),(-14,-27,14),(4,-30,13),(-3,-37,15),(16,-12,14),(-17,-8,13),(20,-32,16),(-22,-36,16),(10,5,12),(-13,8,13),(24,-20,15),(-24,-18,15)):
        y+=Y0; z0=H.get((x,y),0); dx=0
        for k in range(h+1):
            if k in(4,8): dx+=r.choice((-1,1))
            for a in (0,1):
                for b in (0,1): W[(x+dx+a,y+b,z0+k)]='dkbark'
        for q in range(7):
            a=q/7*tau+r.random(); 
            for k in range(2,r.randint(5,8)): W[(int(x+dx+cos(a)*k),int(y+sin(a)*k*.8),z0+h-1+int(1.6*sin(k*.6))-(k>5))]='dkbark'
        for a in range(-6,7):
            for b in range(-5,6):
                if math.hypot(a,b*1.2)<5.6+nz(x+a,y+b,.3)*2 and r.random()<.72: W.setdefault((x+dx+a,y+b,z0+h+1+(abs(a)+abs(b)<5)),'dark_leaves')
    for i in range(26):
        sd=r.choice((-1,1)); x=int(.5+sd*r.randint(4,15)); y=Y0+r.randint(-26,4)
        if -13<x<-1 and y>Y0-5: continue
        z=H.get((x,y),0); c=r.choice(('mushc','mushp')); h=r.choice((1,1,2,3)); 
        for k in range(h): W[(x,y,z+k)]='ivory'
        W[(x,y,z+h)]=c
        if h>1:
            for a,b in ((1,0),(-1,0),(0,1),(0,-1)): W[(x+a,y+b,z+h)]=c
        if i%3==0: lamp(w,(x+.5,y+1.6,z+h+.6),{'mushc':'#50f0e0','mushp':'#c080ff'}[c],120,.6)
    emit(w,near=near); cols=('#ffd84a','#ffe89a','#c08aff','#6af0ff','#ff7a6a')
    eyes(w,[(r.uniform(-15,16),Y0+r.uniform(-24,-9),r.uniform(1.4,11),r.uniform(.22,.62),cols[i%5],.25+r.random()*1.3) for i in range(30)])
    for sd,dl in ((-1,.35),(1,.6)):
        giant(w,'shade',5.6,lambda t,sd=sd:dict(pos=(PX+sd*8.2,YB-13,0),yaw=180+sd*(-24),body=(20+10*sm(t,w.tin,w.tin+2.2)+2*sin(t*2+sd),0,4*sin(t*1.7+sd)),head=(4,0,10*sin(t*1.3+sd)),armL=(-96-14*sin(t*2.4+sd),22,0),armR=(-96+14*sin(t*2.1),-22,0),elbL=(-38,0,0),elbR=(-38,0,0)),'#d49aff',dl)
    for x,y in ((-6,-6),(7,-5)): lamp(w,(x,yc+y,7),'#8a6aff',900,2)
    flurry(w,['#ffe88a','#8affea'],90,(-9,10,Y0-14,Y0+5,.3,7),(.15,.1,.25),.06,5)
def moonball(R=13):
    S={}
    for a in range(-R-1,R+2):
        for b in range(-R-1,R+2):
            for c in range(-R-1,R+2):
                d=math.sqrt(a*a+b*b+c*c)
                if R-1.6<d<=R+.35: S[(a,b,c)]='moond' if nz(a+c*.7,b+c*.3,.24,3)>.23 else 'moonb'
    fy=lambda x,z:min([k[1] for k in S if k[0]==x and k[2]==z] or [0])
    for sg in (-1,1):
        for a,b in ((-2,1),(-1,0),(0,0),(1,0),(2,1)): S[(sg*4+a,fy(sg*4+a,b+1)-1,b+1)]='dkpath'
        for a in range(-1,2): S[(sg*7+a,fy(sg*7+a,-2)-1,-2)]='pigp'
    for a,b in ((-3,-3),(-2,-4),(-1,-5),(0,-5),(1,-5),(2,-4),(3,-3)): S[(a,fy(a,b)-1,b)]='dkpath'
    return S
def deck(R=13):
    """what hangs on the moon: {cell: block}, and when each part comes (0..1)"""
    S={}; T_={}
    for i in range(1500):
        s_=i/1500; la=rad(62-124*s_); lo=s_*tau*5.5-pi/2; q=R+1.1; k=(int(round(q*cos(la)*cos(lo))),int(round(q*cos(la)*sin(lo))),int(round(q*sin(la)+2.2*sin(lo*3)*cos(la)*.45)))
        if k[1]<-5 and abs(k[0])<9 and -6<k[2]<3: continue                    # keep its face free
        if k not in S: S[k]='shine' if i%23==0 else ('mari','marid','mari','sunh')[(i//9)%4]; T_[k]=s_
    for j in range(13):
        a=j/13*tau; x,y=int(round(9.5*cos(a))),int(round(9.5*sin(a))); L=4+(j*5)%7; z0=-int(math.sqrt(max(0,R*R-90)))
        for k in range(L): S[(x,y,z0-1-k)]='gold' if k%2 else 'mesa3'; T_[(x,y,z0-1-k)]=.45+j*.03
        for a_ in (0,1):
            for b_ in (0,1):
                for c_ in (0,1,2): S[(x+a_,y+b_,z0-L-1-c_)]='lampbox' if j%2 else 'lampbox_pink'; T_[(x+a_,y+b_,z0-L-1-c_)]=.5+j*.03
    for sg in (-1,1):                                                          # bow on top
        for a in range(1,7):
            for b in range(-1-a//2,2+a//2): S[(sg*a,-2,R+3+b)]=S[(sg*a,-1,R+3+b)]='curt' if (a+b)%3 else 'pigd'; T_[(sg*a,-2,R+3+b)]=T_[(sg*a,-1,R+3+b)]=.8+a*.02
    for b in range(-1,2): S[(0,-2,R+3+b)]=S[(0,-3,R+3+b)]='gold'; T_[(0,-2,R+3+b)]=T_[(0,-3,R+3+b)]=.8
    for q in range(-17,18):                                                    # two lines of little flags in front
        for z0,sg in ((10,1),(-9,1)):
            z=int(z0-5*(1-(q/17)**2)); y=-R-2+int((q/17)**2*8); S[(q,y,z)]='ivory'; T_[(q,y,z)]=.25+abs(q)*.012
            if q%3==0: 
                for k in (1,2): S[(q,y,z-k)]='rb%d'%((q//3)%7); T_[(q,y,z-k)]=.3+abs(q)*.012
    return S,T_
def moon(w,loc,size,t0,span):
    obs=nofog(emit(w,moonball(),size,(-size/2,)*3,near=lambda q:True,nm='moonball')); S,T_=deck(); g=grown(w,S,size,(-size/2,)*3,t0,lambda c:span*T_.get(tuple(int(round(c[k]/size)) for k in range(3)),0),nm='deck'+w.name,near_=lambda q:True,leave='cut' if w.leave=='cut' else 'grow'); nofog(g)
    for o in obs+g: o.visible_shadow=False
    drift(w,obs+g,loc,lambda t:(0,0,.5*sin(t*1.3),0,2.0*sin(t*1.1),5*sin(t*.9)),2); return obs
def carpet(t0,t1,fz=None):
    """the flying carpet under the couple: rows that ripple; it unrolls at t0"""
    cols=['curt','sunh','navy_wool','curt','mari','curt','navy_wool','sunh','curt']; nx,ny=26,36; s_=.17
    for j in range(ny):
        S={}
        for i in range(nx):
            a,b=min(i,nx-1-i),min(j,ny-1-j); m=min(a,b); d=abs(i-12.5)/1.0+abs(j-17.5)
            S[(i,0,0)]='gold' if m==0 else 'curt' if m in(1,4) else 'navy_wool' if m in(2,3) and (i+j)%4 else 'sunh' if m in(2,3) else ('gold' if int(d)%7==0 else 'teal_wool' if d<5 else 'curt' if d<11 else 'purple_wool' if d<18 else 'curt')
        if j in(0,ny-1):
            for i in range(0,nx,2): S[(i,-1 if j==0 else 1,0)]='gold'
        for o in solo(S,s_,(-nx*s_/2,-s_/2,-s_)): 
            o.visible_shadow=False; a=t0+abs(j-17.5)*.016; show(o,a,t1)
            for f in range(int(a*FPS)-1,int(t1*FPS)+2):
                t=f/FPS; far=abs(j-17.5)/17.5; o.location=(PX,YB+(j-17.5)*s_*.98,.05+(.02+.16*far**1.5)*sin(t*6.5-j*.34)+.10*far**3); o.rotation_euler=(.18*far*cos(t*6.5-j*.34),.02*sin(t*3),0); q=min(1,max(.01,(t-a)/.12)); o.scale=(q,1,1); [o.keyframe_insert(p,frame=f) for p in ('location','rotation_euler','scale')]
def falak(w,yc,tup):
    """up into the sky on a carpet: the village falls away, clouds rush past, the moon gets decorated. The moon is at +y"""
    global NC
    r=w.r; NC=yc; Y0=int(yc); E={}; H={}
    for x in range(-75,77):
        for y in range(Y0-75,Y0+77):
            rv=abs(x-14-13*sin((y-Y0)*.05)); h=int(3*nz(x,y,.05,2)+max(0,math.hypot(x,y-Y0)-52)*.35); h=max(0,h); H[(x,y)]=h; E[(x,y,h-1)]='blue_wool' if rv<3.2 else 'path' if abs(y-Y0-6*sin(x*.07))<1.3 or abs(x+9)<1.2 else ('meadow' if nz(x,y,.07,6)>0 else 'shgrass') if (x//13+(y-Y0)//11)%3 else 'mustard' if False else 'gold_leaves' if (x//13+(y-Y0)//11)%2 else 'shgrass'
            if rv<3.2: E[(x,y,-1)]='blue_wool'
    for i in range(46):
        x,y=r.randint(-55,55),Y0+r.randint(-55,55)
        if abs(x-14-13*sin((y-Y0)*.05))<9: continue
        house(E,x,y,H[(x,y)],7,6,4,r.choice(('plaster','bricks','white','terracotta')),'spruce_log',r.choice(('shingle','spruce_planks','bricks')))
        for a in range(-1,8): E[(x+a,y+7,H[(x,y)])]='lampbox' if a%4==0 else E.get((x+a,y+7,H[(x,y)]),'shgrass')
    for _ in range(150):
        x,y=r.randint(-70,70),Y0+r.randint(-70,70)
        if abs(x-14-13*sin((y-Y0)*.05))>6 and (x,y,H[(x,y)]) not in E: tree(E,x,y,H[(x,y)],'oak',r.randint(4,7),r)
    fall=lambda t:-3-150*(1-(1-min(1,max(0,(t-tup)/3.2)))**2.2)
    drift(w,emit(w,E,1,(0,0,0),near=lambda q:False,nm='earth'),(0,0,0),lambda t:(0,0,fall(t)),1)
    rr=random.Random(8)
    for i in range(34):                                                        # clouds rush down past them
        a=rr.uniform(0,tau); d=rr.uniform(9,34); x,y=PX+d*cos(a),yc+d*sin(a)-3; t1=tup+.12+rr.random()*1.25; it=[((rr.randint(-3,3)*1.0,rr.randint(-2,2)*1.0,rr.random()),(rr.randint(2,5),rr.randint(2,4),1.3)) for _ in range(5)]
        o=cubes(it,plainmat('upcloud'+str(i%3),('#e8d8ff','#c8c4f8','#ffd8ec')[i%3],.42,1),None,'upcloud'); o.visible_shadow=False; show(o,t1-.05,min(12.74,t1+1.9)); 
        for f in range(int(t1*FPS)-2,int((t1+1.95)*FPS)+1,2): o.location=(x,y,34-52*(f/FPS-t1)*(1 if t1<tup+1.6 else .75)); o.keyframe_insert('location',frame=f)
    for z,n,c in ((-24,60,'#c8b8f8'),(-34,40,'#f0b8dc')): 
        o=clouds(w,z,n,c,.40,0,Y0+10,120,int(-z)); drift(w,[o],(0,0,0),lambda t:(0,0,-60*(1-sm(t,tup+1.4,tup+3.0))),2)
    moon(w,(PX,yc+33,17.5),1.0,13.85,1.35)
    stars(w,520,(0,Y0,10),190,250,.95,6,3); skypic(w,'neb_violet.png',(-90,Y0+170,95),120,(0,Y0,0),.9); skypic(w,'galaxy.png',(95,Y0+160,110),66,(0,Y0,0),1.3); skypic(w,'neb_violet.png',(60,Y0-190,60),120,(0,Y0,0),.7)
    for k,(x,y,z,c) in enumerate(((-10,20,9,'#ffb060'),(11,20,9,'#ff9ad0'),(.5,17,22,'#fff0c0'))): lamp(w,(x,yc+y,z),c,1500,2)
    flurry(w,['#ffe6a0','#ffc0e8','#c8e0ff'],380,(-9,10,Y0-8,Y0+20,-3,12),(.1,.1,-.9),.06,3)
def glowmat(name,c,k=1.0):
    """one even colour that no light changes: for hidden changes, the same in both worlds"""
    m=bpy.data.materials.get(name)
    if m: return m
    m=bpy.data.materials.new(name); nt=m.node_tree; nt.nodes.clear(); e=nt.nodes.new('ShaderNodeEmission'); e.inputs[0].default_value=(*lin(c),1); e.inputs[1].default_value=k; o=nt.nodes.new('ShaderNodeOutputMaterial'); nt.links.new(e.outputs[0],o.inputs[0]); return m
def patch(loc,size,mat,t0,t1):
    o=cubes([(tuple(loc),size)],mat,None,'patch'); o.visible_shadow=False; show(o,t0,t1); return o
def gloom(g,d,t0,t1):
    """a rain cloud that slides in front of the camera, to fly into: g = middle of its front, d = the way the camera flies"""
    rr=random.Random(4); d=V3(d).normalized(); its=[[],[],[]]; its[0].append(((0,0,0),(2.4,2.4,2.4)))
    for _ in range(46):
        x,y,z=rr.uniform(-5,5),rr.uniform(-3,3),rr.uniform(-2.2,2.2); 
        if (x/5)**2+(y/3)**2+(z/2.2)**2>1: continue
        q=d*4+V3((round(x),round(y),round(z))); k=0 if z>.6 else 1 if z>-.8 else 2; its[k].append((tuple(q),(rr.randint(2,4),rr.randint(2,3),rr.randint(1,3))))
    for it,c in zip(its,('gloomA','gloomB','gloomC')):
        o=cubes(it,GL[c],None,'gloom'); o.visible_shadow=False; show(o,t0,t1)
        for f in range(int(t0*FPS)-1,int(t1*FPS)+2): t=f/FPS; o.location=V3(g)+V3((26*(1-sm(t,t0,t0+.75)),6*(1-sm(t,t0,t0+.75)),0)); o.keyframe_insert('location',frame=f)
def udaasi(w,yc,gx):
    """blue rainy park: a crying cloud rains only on her. Camera at +y looking -y"""
    global NC
    r=w.r; W=w.W; NC=yc; Y0=int(yc)
    pud=lambda x,y:nz(x,y,.14,5)>.16 and abs(x-.5)>1.2
    for x in range(-44,46):
        for y in range(Y0-62,Y0+20):
            p_=abs(y-yc-.6)<4.2 or abs(x-.5-9)<2 or abs(x+13)<2; W[(x,y,-1)]=('wetroad' if pud(x,y) and p_ else 'blpaveb' if (x+y)%2 else 'blpave') if p_ else 'blgrass'
            if not p_ and r.random()<.10 and not(y>Y0+2 and abs(x)<7): W[(x,y,0)]=r.choice(('tall_grass','cornflower','lavender'))
    for x,y in ((-6,-7),(8,-7),(-13,-13),(15,-14),(-22,-20),(24,-22),(-3,-25),(5,-32),(-30,-34),(33,-36)): treeas(W,x,Y0+y,0,'dark_leaves' if (x+y)%2 else 'spruce_leaves','spruce_log',r.randint(6,9),r)
    for i,x in enumerate(range(-42,44,12)):
        h=r.randint(12,26); k_='ADDA'[i%4]
        for a in range(10):
            for b in range(3):
                for z in range(h):
                    if b==2: W[(x+a,Y0-52+b,z)]='pier'+k_ if a%3==0 or z%4==3 else ('winlit' if r.random()<.38 else 'win')+k_
                    elif z==h-1 or a in(0,9): W[(x+a,Y0-52+b,z)]='pier'+k_
    for x,y in ((-4,-4),(6,-5),(-10,-9),(13,-9)): lamppost(W,x,Y0+y,0,5); lamp(w,(x+.5,Y0+y+1.2,4.6),'#ffb860',260,.5)
    emit(w,near=near)
    B={}; n=18                                                                 # bench
    for a in range(-n,n):
        for b in range(0,4): B[(a,b,3)]='oak_planks'
        for z in (6,7,9,10): B[(a,-1,z)]='oak_planks'
    for a in (-n+2,n-3):
        for z in range(0,11): B[(a,-1,z)]='metal'
        for z in range(0,3): B[(a,3,z)]='metal'
    emit(w,B,.125,(PX+gx,yc-.22,0),near=lambda q:True,nm='bench')
    c=noshadow(emit(w,facecloud(True),.34,(-.17,)*3,near=lambda q:True,nm='sadcloud')); drift(w,c,(PX+gx-.6,yc-6.5,7.6),lambda t:(.15*sin(t*2),0,.22*sin(t*2.6),0,2.5*sin(t*1.7),0),2)
    for sg in (-1,1):                                                          # streams of tears that hit the ground
        it=[((0,0,-k*.55),(.42,.42,.5)) for k in range(14)]; o=cubes(it,plainmat('tears','#6ad0ff',.8,.2),None,'tstream'); o.visible_shadow=False; showcut(o,w)
        for f in range(int(w.tin*FPS)-1,int(w.tout*FPS)+2): t=f/FPS; o.location=(PX+gx-.6+sg*1.7,yc-4.5,5.3-(t*7%.55)); o.keyframe_insert('location',frame=f)
    clouds(w,34,40,'#5a6ea8',.16,0,Y0-40,90,5)
SHADE=lambda x,y,z:'#1a1530'
def critter(k):
    S={}
    if k=='sheep': fillb(S,-4,4,-3,4,0,9,'wool'); fillb(S,-3,3,-7,-3,6,11,'sheepf'); fillb(S,-4,4,-6,-1,10,13,'wool'); [S.__setitem__((x,-8,9),'navy_wool') for x in(-3,2)]; [S.__setitem__((x,-4,8),'sheepf') for x in(-4,3)]
    if k=='pig': fillb(S,-4,4,-3,4,0,9,'pigp'); fillb(S,-4,4,-8,-2,6,13,'pigp'); fillb(S,-2,2,-9,-8,7,10,'pigd'); [S.__setitem__((x,-9,11),'navy_wool') for x in(-4,3)]; [S.__setitem__((x,-4,13),'pigd') for x in(-4,-3,2,3)]
    if k=='cow': fillb(S,-4,4,-3,4,0,10,'cowb'); fillb(S,-4,4,-7,-2,8,15,'cowb'); fillb(S,-3,3,-8,-7,8,11,'wool'); [S.__setitem__((x,-4,z),'white') for x in(-5,4) for z in(14,15)]; [S.__setitem__((x,y,z),'wool') for x,y,z in ((-2,3,3),(-1,3,3),(-2,3,4),(1,3,7),(2,3,7),(2,3,6),(0,-3,14),(1,-3,14))]
    if k=='chick': fillb(S,-3,3,-3,3,0,7,'wool'); fillb(S,-2,2,-5,-2,6,11,'wool'); fillb(S,-1,1,-7,-5,8,9,'mari'); fillb(S,-1,1,-6,-5,6,8,'curt'); fillb(S,-1,1,-4,-2,11,13,'curt')
    return S
def latife(w,yc,top):
    """theatre: animals laugh in the seats; at `top` the curtain opens on a laughing cloud. Stage behind them at -y, camera in the seats at +y"""
    global NC
    r=w.r; W=w.W; NC=yc; Y0=int(yc); BU=[]
    for x in range(-13,15):
        for y in range(Y0-8,Y0+5): W[(x,y,-1)]='stagew' if ((x//1)%2) else 'stagewb'; W[(x,y,-2)]='spruce_planks'
        for z in (-4,-3): W[(x,Y0+4,z)]='curtd' if x%2 else 'gold'
        if x%2==0: BU.append((x+.5,Y0+4.5,.14))
        for y in range(Y0+5,Y0+30): W[(x,y,-5)]='curtd' if abs(x-.5)<1.6 else 'navy_wool'
    for sd in (-1,1):                                                          # arch and side walls
        x0=-13 if sd<0 else 11
        for z in range(-4,17):
            for a in range(3):
                for b in range(2): W[(x0+a,Y0+2+b,z)]='marble' if z%7 and a==1 else 'gold' if z%7==0 or b else 'curt'
        for y in range(Y0+4,Y0+30):
            for z in range(-4,18): W[(-14 if sd<0 else 14,y,z)]='gold' if z in(3,10,17) else 'curt' if (y//2)%2 else 'curtd'
            if (y-Y0)%6==0:
                for z in (4,11): BU.append((-12.7 if sd<0 else 13.7,y+.5,z+.5))
    for x in range(-13,14):
        for z in range(15,20):
            for b in range(2): W[(x,Y0+2+b,z)]='gold' if z in(15,19) else 'curtd' if (x+z)%2 else 'curt'
        for z in (15.5,19.5): BU.append((x+.5,Y0+4.12,z))
    for x in range(-10,12):                                                    # short red drape under the arch
        for z in range(12+int(1.6*abs(sin((x-.5)*.42))),15): W[(x,Y0+2,z)]='curt' if x%2 else 'curtd'
    kinds=['sheep','pig','cow','chick','pig','sheep','chick','cow']; k=0
    for row_,y in enumerate((8,12,16,20)):
        for x in range(-11,13,3):
            if abs(x-.5)<2: continue
            z=-4+row_; fillb(W,x-1,x+2,Y0+y+1,Y0+y+2,z,z+2,'curt'); fillb(W,x-1,x+2,Y0+y-1,Y0+y+1,z,z+1,'curtd')
            for q in range(z-1,z): fillb(W,x-1,x+2,Y0+y-1,Y0+y+2,q,q+1,'spruce_planks')
            S=critter(kinds[k%8]); ph=k*1.7; k+=1; o=noshadow(emit(w,S,.155,(0,0,0),near=lambda q:False,nm='crit')); drift(w,o,(x+.5,Y0+y+.2,z+1.0),lambda t,ph=ph:(0,0,(.10+.35*sm(t,18.9,19.4)*(1+.8*sm(t,top-.1,top+.2)))*abs(sin(t*pi/.32+ph)),10*sin(t*9+ph)*sm(t,18.9,19.4),6*sin(t*7+ph),12*sin(t*1.7+ph)),2)
    fillb(W,8,10,Y0-5,Y0-3,0,2,'barrel'); fillb(W,-9,-7,Y0-4,Y0-3,0,1,'pumpkin'); W[(8,Y0-5,2)]='melon'
    for x in range(-60,62):                                                    # the joy land behind the curtain
        for y in range(Y0-90,Y0-8):
            h=int(max(0,2+3*sin(x*.12)+2.5*sin((y-Y0)*.11+x*.05)+max(0,abs(x)-20)*.3)); 
            for z in range(h-2,h): W[(x,y,z-1)]=('pasgrass' if (x//7+y//7)%2 else 'meadow') if z==h-1 else 'dirt'
            if h and r.random()<.12 and y>Y0-50: W[(x,y,h-1)]=r.choice(('tulip','poppy','daisy','sunflower','cornflower'))
    emit(w,near=near); cubes([(q,(.34,.34,.34)) for q in BU],plainmat('bulb','#ffd890',2.4),w,'bulbs').visible_shadow=False
    for sg in (-1,1):                                                          # curtain halves
        S={}
        for a in range(0,24):
            for z in range(0,30): S[(-sg*a if sg>0 else a,1 if a%4 in(1,2) else 0,z)]='gold' if z==0 else 'curt' if a%4 in(1,2) else 'curtd'
        obs=emit(w,S,.5,(0,0,0),near=lambda q:True,nm='curtain')
        for o in obs:
            for f in range(int(w.tin*FPS)-2,int((w.tout+1)*FPS)+1): t=f/FPS; o.location=(PX+sg*11.6+(0 if sg<0 else -.5),yc-5.4,0); q=1-.86*sm(t,top-.12,top+.62); o.scale=(q*(1+.012*sin(t*3)),1,1); [o.keyframe_insert(p,frame=f) for p in('location','scale')]
    c=noshadow(emit(w,facecloud(False),.62,(-.31,)*3,near=lambda q:True,nm='joycloud')); drift(w,c,(PX,yc-24,8.6),lambda t:(.5*sin(t*4),0,1.0*abs(sin(t*pi/.479))-2*(1-sm(t,top,top+.5)),0,7*sin(t*pi/.479),0),1)
    grown(w,rainbowS(15),1.6,(PX-.8,yc-44,-3),top+.10,lambda c_:.8*(math.atan2(max(0,c_[2]+3),(c_[0]-PX))/pi),em=.15,nm='joybow')
    rr=random.Random(5)
    for i in range(16):
        c_=('#ff5a7a','#ffd23c','#4ac0f4','#8ae06a','#b070f0','#ff9a3c')[i%6]; x,y=PX+rr.uniform(-13,13),yc-rr.uniform(9,20); it=[((0,0,0),(1.1,1.1,1.3)),((0,0,.05),(1.35,.9,.9)),((0,0,.05),(.9,1.35,.9)),((0,0,-.75),(.3,.3,.2)),((0,0,-1.6),(.05,.05,1.6))]; o=cubes(it,plainmat('ball'+c_,c_,.25,.3),None,'balloon'); showcut(o,w) if False else show(o,top+.05,w.tout+.4); o.visible_shadow=False; v=rr.uniform(2.2,4.2); ph=rr.random()*6
        for f in range(int(top*FPS)-1,int((w.tout+.5)*FPS)+1,3): t=f/FPS; o.location=(x+.5*sin(t*2+ph),y,-2+rr.random()*0+v*(t-top)+i*.45-4); o.keyframe_insert('location',frame=f)
    neon(w,MARK,PX-2.9,Y0+4.05,16.0,.215,'lampbox')
    for x,y,z,c_,e in ((-7,6,7,'#ffd8a0',900),(8,6,7,'#ffb0d0',900),(.5,3,9,'#fff0d0',700),(.5,-14,12,'#fff4e0',2400)): lamp(w,(x,yc+y,z),c_,e,1.2)
def joy(t,yb):
    for i,(x,y,z) in enumerate(((-6,-7,6),(7,-7,7),(0.5,-9,10),(-3,-8,3),(5,-8,3))): burst(t+.05*i,(x,yb+y,z),['#ff5a7a','#ffd23c','#4ac0f4','#8ae06a'],60,4.5,.17,2.6,1.6,1.0,i+3)
def notevox(two=True):
    S={}; fillb(S,0,3,0,1,0,2,'K'); fillb(S,2,3,0,1,1,9,'K')
    if two: fillb(S,6,9,0,1,0,2,'K'); fillb(S,8,9,0,1,1,9,'K'); fillb(S,2,9,0,1,8,10,'K')
    else: S[(3,0,8)]=S[(4,0,7)]=S[(4,0,6)]='K'
    return S
def sargam(w,ya,yb_):
    """a road made of a giant piano; keys go down and light up under their feet. Camera in front at +y looking -y"""
    global NC
    r=w.r; NC=(ya+yb_)/2; Y0=int(ya); p=.80; n0=int((ya-60)/p); n1=int((yb_+1.7)/p); W=w.W
    path=[(k/60,cy(k/60)) for k in range(int(w.tin*60),int(min(w.tout+.5,DUR)*60))]; wt=[]; bk=[]; hot=[]
    for k in range(n0,n1):
        y=(k+.5)*p; hit=next((t for t,c in path if c+.15>=y),None) if ya-.2<y<yb_+.4 else None
        (hot if hit else wt).append((k,y,hit) if hit else ((-1.4,y,-.35),(11.0,p*.86,.7)))
        if k%7 in(0,1,3,4,5): bk.append(((3.2+1.5,y+p/2,.17),(5.4,p*.52,.62)))
    cubes([((-1.0,(n0+k*2+1)*p,-.62),(12.4,2*p,.3)) for k in range((n1-n0)//2)],plainmat('keybed','#2a1c40',.03),w,'keybed'); cubes(wt,plainmat('keyw','#fff8ea',.10,.18),w,'keysw'); cubes(bk,plainmat('keyb','#1a1a24',.02,.12),w,'keysb')
    for i,(k,y,hit) in enumerate(hot):
        c=('#ff5a6a','#ff9a3c','#ffdc4a','#5fd86a','#4ac0f4','#5a7af0','#b070f0')[i%7]
        for q,(m,dz,sc) in enumerate(((plainmat('keyw','#fff8ea',.10,.18),0,1),(plainmat('keyg'+c,c,.85,.3),.006,1.004))):
            o=cubes([((-1.4,y,-.35+dz),(11.0*sc,p*.86*sc,.7))],m,None,'key'); 
            if q==0: w.wave(o)
            else: show(o,hit-.03,99); o.visible_shadow=False; w.wave(o,False)
            for t,z in ((hit-.06,0),(hit+.03,-.13),(hit+.30,-.13),(hit+.55,0)): o.location=(0,0,z); o.keyframe_insert('location',frame=t*FPS)
    for y in range(int(n0*p),int(n1*p)+1):                                      # the piano's body on the right, edge on the left
        for z in range(-2,3): W[(7,y,z)]='gold' if z==2 else 'vinylb' if y%9 else 'gold'; W[(8,y,z)]='vinyl'
        for z in range(-3,0): W[(-8,y,z)]='vinyl' if z<-1 else 'gold'
        if y%9==0: W[(7,y,3)]='lampbox'
    for i in range(9):                                                         # organ towers
        for sd in (-1,1):
            x=.5+sd*(15+i%3*4); y=Y0-52+i*8.5
            for q in range(5):
                h=10+int(8*sin((q+1)/6*pi))+i%3*3
                for a in (0,1):
                    for b in (0,1):
                        for z in range(-14,h): W[(int(x+sd*q*2.4)+a,int(y)+b,z)]='shadow' if z in(h-4,h-5) and b==1 else ('gold' if q%2 else 'mesa3') if z>-3 else 'marble'
    emit(w,near=near)
    G=[]
    for k in range(5):                                                         # note lines that wave over the road
        for x in np.arange(-26,27,.5): G.append(((x,yb_-22+.02*x*x*.0,STAFF(x,k)),(.52,.16,.13)))
    o=cubes(G,plainmat('staff','#fff4c8',1.5),w,'staff'); o.visible_shadow=False
    cols=('#ff5a8a','#ffd23c','#4ac0f4','#8ae06a','#c890ff','#ff9a3c')
    for i in range(24):
        c=cols[i%6]; x=r.uniform(-14,15); y=yb_-r.uniform(5,40); z=r.uniform(2.2,13); s_=r.uniform(.10,.24)
        if abs(x-.5)<3.4 and y>yb_-14: x+=5*(1 if x>.5 else -1)
        o=cubes([((a*s_-.6,0,q*s_),(s_*1.02,s_*1.5,s_*1.02)) for a,_,q in notevox(i%3>0)],plainmat('note'+c,c,.9),w,'note'); o.visible_shadow=False; drift(w,[o],(x,y,z),lambda t,i=i:(.5*sin(t*1.7+i),1.4*(t-w.tin),.6*sin(t*pi/.958+i),0,14*sin(t*pi/.958+i),0),2)
    clouds(w,-16,60,'#ffc8d8',.45,0,Y0-20,110,9); clouds(w,-26,50,'#c8a8f0',.40,0,Y0-20,120,4); clouds(w,74,7,'#ffd0d8',.7,-70,Y0-120,60,7); clouds(w,74,7,'#ffd0d8',.7,80,Y0-120,60,8); glowball(w,'eve',10,2.6,'#fff0b8',2.6,(-34,Y0-170,34),'y',None,'#ffb060')
    flurry(w,['#ffd890','#ffb0d8','#b8e8ff'],340,(-8,9,Y0-10,Y0+18,.3,9),(.2,.5,.3),.06,1.5)
STAFF=lambda x,k:6.2+k*.95+1.3*sin(x*.24+1.0)
def kadam4(w,I,L):
    """four floating islands, one step each; every island wakes up when they land. I: middle (y,z) of each, L: landing times"""
    global NC
    r=w.r; NC=I[-1][0]; Y0=int(I[0][0]); B={}
    tops=['steps','dune','shgrass','moonb','pasgrass']; und=['dkpath','mesa1','dirt','moond','cherry_planks']
    for k,(y,z) in enumerate(I):
        if k==0: continue
        n=(3.0,4.2,4.4,4.4,6.6)[k]; S={}; isl(S,0,int(round(y)),0,n,tops[k],und[k],.3,1,1,.9,k)
        for q,b in S.items(): B[(q[0],q[1],q[2]+int(round(z)))]=b
    w.W.update(B); emit(w,near=near)
    def bloom_(k,S): grown(w,S,1,(0,0,int(round(I[k][1]))),L[k-1]-.05,lambda c,y=I[k][0]:.05+.07*math.hypot(c[0]-PX,c[1]-y),nm='wake%d'%k,near_=lambda q:False)
    y=int(round(I[1][0])); S={}; cactus(S,-3,y-1,0,4,r); cactus(S,3,y-2,0,3,r); fillb(S,2,4,y+1,y+2,0,1,'mesa2'); S[(-2,y-3,0)]='pumpkin'; bloom_(1,S)
    y=int(round(I[2][0])); S={}; tree(S,4,y-3,0,'oak',4,r); tree(S,-4,y-2,0,'oak',4,r); [S.setdefault((a,y+b,0),c) for a,b,c in ((-3,0,'tulip'),(-2,-2,'daisy'),(3,1,'poppy'),(-3,1,'lavender'),(2,-1,'cornflower'))]; bloom_(2,S)
    y=int(round(I[3][0])); S={}
    for a,b,h in ((-3,-2,4),(3,-2,5),(-4,0,3),(4,0,3),(0,-4,6)):
        for q in range(h): S[(a,y+b,q)]='gold' if q%2 else 'mesa3'
        S[(a,y+b,h)]='lampbox' if h%2 else 'lampbox_pink'
    for a in range(-4,5): S[(a,y-3,0)]='mari' if a%2 else 'marid'
    bloom_(3,S)
    y=int(round(I[4][0])); S={}; treeas(S,-7,y-3,0,'cherry_leaves','cherry_log',5,r); treeas(S,7,y-3,0,'cherry_leaves','cherry_log',5,r); [S.pop(q) for q in list(S) if abs(q[0]-.5)<3.6]
    for a in range(-7,8):
        for b in range(-6,7):
            if 1.9<math.hypot(a-.5,b)<6 and r.random()<.42: S.setdefault((a,y+b,0),r.choice(('tulip','poppy','daisy','lavender','cornflower','tulip')))
    bloom_(4,S)
    for k in range(1,5): x=(-3,3,-3,3)[k-1]; lamp(w,(PX,I[k][0]-2,I[k][1]+3.5),('#ffc070','#d8ff90','#ffe0a0','#ffb0d8')[k-1],160,.8,delay=None)
    for a,b,c,n,t_ in ((-26,-26,-8,7,'pasgrass'),(27,-34,-3,8,'shgrass'),(-40,-60,8,10,'dune'),(42,-70,12,10,'pasgrass'),(-18,-6,-22,5,'shgrass'),(21,-4,-24,5,'dune')):
        D={}; isl(D,a,Y0+b,c,n,t_,'dkpath',.2); treeas(D,a,Y0+b,c,r.choice(('cherry_leaves','gold_leaves','lime_leaves')),'oak_log',6,r)
        for q in range(-24,0): D[(a,Y0+b+n-1,c+q)]=D[(a+1,Y0+b+n-1,c+q)]='cryb'
        emit(w,D,1.0,(0,0,0),near=lambda q:False,nm='isle')
    moon(w,(PX,Y0-62,16),1.55,w.tin+.5,.9)
    stars(w,560,(0,Y0,0),180,250,.95,8,3); skypic(w,'neb_violet.png',(-110,Y0-190,90),130,(0,Y0,0),.9); skypic(w,'galaxy.png',(80,Y0-170,120),70,(0,Y0,0),1.3)
    for z,n,c in ((-30,80,'#e89ad0'),(-42,60,'#9a86e8')): clouds(w,z-16,n,c,.45,0,Y0,140,int(-z))
    flurry(w,['#ffe6a0','#ffc0e8','#b8e0ff'],520,(-12,13,Y0-10,int(I[-1][0])+14,-30,8),(.1,.2,.4),.06,2.4)
