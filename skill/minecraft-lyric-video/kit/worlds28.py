# ================= worlds28.py: sets for the tribute to a captain. Everything plain: no crests, no sponsors, own cup =================
GLOWB.update({'setY':.10,'yelC':.20,'pitA':.05,'pitB':.05,'crsA':.05})
# ---------------------------------------------------------------- cricket things
def batS():
    S={}; put3(S,-2,2,0,1,0,15,'bat0'); put3(S,-2,2,-1,-1,1,9,'bat0'); put3(S,-1,1,-1,-1,10,13,'bat1'); put3(S,-2,2,0,1,0,0,'bat1'); put3(S,-1,1,0,1,16,16,'bat1'); put3(S,0,0,0,1,17,24,'nvyC'); [put3(S,0,0,0,1,z,z,'yelC') for z in(18,20,22)]; return S
def stumpS():
    S={}; [put3(S,x,x,0,0,0,15,'bat0') for x in(-3,0,3)]; [S.__setitem__((x,0,15),'bat1') for x in(-3,0,3)]; put3(S,-3,-1,0,0,16,16,'gilt'); put3(S,1,3,0,0,16,16,'gilt'); return S
def ballS(R=3.4): return {(a,b,z):'ivory' if a==0 and abs(b)+abs(z)>R else 'balR' for a in range(-4,5) for b in range(-4,5) for z in range(-4,5) if a*a+b*b+z*z<=R*R}
def cupblk(R=1.0):
    """own cup: stepped foot, thin stem, open bowl with a ball of light in it"""
    S={}; prof=[(4,2),(3.3,1),(2.2,1),(1.1,5),(1.8,1),(2.8,1),(3.6,2),(4.2,3),(4.5,2)]; z=0
    for i,(q,h) in enumerate(prof):
        for _ in range(h): [S.__setitem__((a,b,z),'nvyC' if z<2 else 'gldP') for a,b in cellround(q*R) if i<6 or math.hypot(a,b)>q*R-1.3 or z==11]; z+=1
    for sg in(-1,1): [S.__setitem__((sg*x,0,k),'gldP') for x,k in((5,16),(6,16),(7,15),(7,14),(6,13),(5,12))]
    return S
def shirtS(c='yelC',d='nvyC'):
    S={}; put3(S,-6,6,0,1,0,16,c); put3(S,-6,6,0,1,0,0,d)
    for sg in(-1,1):
        for k in range(5): put3(S,min(sg*7,sg*(7+k)),max(sg*7,sg*(7+k)),0,1,15-k,16-k,c) if k<1 else None
        for x in range(7,11): put3(S,sg*x,sg*x,0,1,9+(10-x)//3,16-(x-7)//2,c)
        put3(S,sg*11,sg*11,0,1,9,14,d)
    put3(S,-2,2,-1,-1,16,16,d); put3(S,-2,2,2,2,16,16,d); put3(S,-1,1,0,0,15,16,None); [S.pop(k) for k in[k for k,v in S.items() if v is None]]
    for y in(-1,2): 
        f=(lambda x:x) if y<0 else (lambda x:-x)
        for x in range(-3,4): S[(f(x),y,12)]=S[(f(x),y,11)]=d
        for k in range(8): x=3-k//2; S[(f(x),y,10-k)]=S[(f(x-1),y,10-k)]=d
    return S
def gloveS(c='ivory',d='nvyC'):
    S={}; put3(S,-2,2,0,2,0,3,d); put3(S,-3,3,0,2,4,7,c); [put3(S,x,x,0,2,8,10-(abs(x)>2),c) for x in(-3,-1,1,3)]; put3(S,4,5,0,1,4,6,c); return S
# ---------------------------------------------------------------- people in the stands: two boxes and arms, they jump on the beat
def _bx(x0,x1,y0,y1,z0,z1,vs,fs,mi,m):
    n=len(vs); vs+=[(x,y,z) for x in(x0,x1) for y in(y0,y1) for z in(z0,z1)]; F=[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(1,5,7,3)]; fs+=[tuple(n+q for q in f) for f in F]; mi+=[m]*5
def fans(w,items,cols,jump=.35,seed=5,arms=True,em=.10,sp=1.0):
    """items: (x,y,z,yaw). cols: shirt colours. They bounce in a wave that runs round the ground"""
    r=random.Random(seed); K=len(cols); mats_=[plainmat('fan'+c,c,em) for c in cols]+[plainmat('fsk'+c,c,em*.7) for c in('#b07850','#8c5a38')]+[plainmat('fhr','#1c1512',.02)]; G_=[[],[]]
    for x,y,z,yaw in items: G_[1 if arms and r.random()<.42 else 0].append(((x,y,z),(r.random(),(math.atan2(y,x)/tau)%1.0,r.random()),r.uniform(.92,1.10)))
    out_=[]
    for a_ in(0,1):
        for k in range(K):
            it=[q for i,q in enumerate(G_[a_]) if i%K==k]; vs,fs,mi=[],[],[]
            if not it: continue
            _bx(-.27,.27,-.16,.16,0,.72,vs,fs,mi,k); _bx(-.17,.17,-.17,.17,.74,1.06,vs,fs,mi,K+(k%2)); _bx(-.19,.19,-.19,.19,1.0,1.14,vs,fs,mi,K+2)
            if a_: [_bx(sg*.32-.07,sg*.32+.07,-.07,.07,.5,1.36,vs,fs,mi,K+(k%2)) for sg in(-1,1)]
            g=NT('fan%s%d%d%d'%(w.name,seed,a_,k)); c_=g.at('c','FLOAT_VECTOR'); rr=g.sep(g.at('r','FLOAT_VECTOR')); u=g.sin(g.add(g.mul(g.T,6.776*sp),g.mul(g.add(rr[1],g.mul(rr[0],.10)),18.85))); h=g.mul(g.m('MAXIMUM',u,0),jump*(1.5 if a_ else .7))
            o=mod(fxinst('fans%d%d'%(a_,k),it,vs,fs,mats_,w,mi,False),g.end(g.v('ADD',g.v('ADD',c_,g.xyz(0,0,h)),g.v('SCALE',g.P,g.life(w,.3,.25))))); out_.append(o)
    return out_
# ---------------------------------------------------------------- the ground: bowl of seats, roof ring, light towers. Middle = (PX,0)
RDX,RDY=31,35
def stadium(w,shirts=('#ffcf12','#ffb400','#ffe04a'),full=1.0,lit=1.0,seat='setY',jump=.35,seed=11,rows=15,strip=True,roof=True):
    r=random.Random(seed); S={}; rad_=lambda x,y:math.hypot(x/RDX,y/RDY)
    for x in range(-RDX-2,RDX+2):
        for y in range(-RDY-2,RDY+2):
            d=rad_(x+.5,y+.5)
            if d<1.06: S[(x,y,-1)]='ivory' if .885<d<.905 else 'crsA' if strip and -2<=x<2 and -11<=y<11 else ('pitA' if ((y+40)//4)%2 else 'pitB') if d<1 else 'conB'
    emit(w,S,1.0,(PX,0,0),near=nof,nm='turf'); B={}; it=[]
    for i in range(720):                                         # tiers
        th=i/720*tau
        for k in range(rows):
            q=k+(2 if k>=7 else 0); R=1.10+q*.0385; x,y=int(round(RDX*R*cos(th))),int(round(RDY*R*sin(th))); z=int(1+k*.95+(2.2 if k>=7 else 0))
            if (x,y) not in B or B[(x,y)][0]<z: B[(x,y)]=(z,k)
    T_={}
    for (x,y),(z,k) in B.items():
        gap=(int((math.atan2(y/RDY,x/RDX)/tau+1)*28)%1==0 and int(((math.atan2(y/RDY,x/RDX)/tau+1)*28*7))%7==0)
        for j in range(max(-1,z-3),z+1): T_[(x,y,j)]='conA' if j<z or gap else seat if (k!=7) else 'conB'
        if not gap and r.random()<full*.93: it.append((PX+x+.5+r.uniform(-.12,.12),y+.5+r.uniform(-.12,.12),z+1.0,0)); 
        if not gap and full>.6 and r.random()<.55: it.append((PX+x+.05+r.uniform(-.1,.1),y+.05,z+1.0,0))
    if roof:
        for i in range(900):
            th=i/900*tau
            for k in range(9): R=1.62+k*.034; x,y=int(round(RDX*R*cos(th))),int(round(RDY*R*sin(th))); T_[(x,y,21+k//3)]='conB' if (i//18)%2 or k==0 else 'ivory'
    emit(w,T_,1.0,(PX,0,0),near=nof,nm='bowl')
    if it: fans(w,it,shirts,jump,seed)
    BD={}
    for i in range(1500): th=i/1500*tau; x,y=int(round(RDX*1.055*cos(th)*2)),int(round(RDY*1.055*sin(th)*2)); [BD.__setitem__((x,y,z),'nvyC' if (i//50)%2 else 'yelC' if seat=='setY' else 'rwB') for z in range(2)]
    emit(w,BD,.5,(PX,0,0),near=nof,nm='boards')
    TW={}; put3(TW,-1,1,-1,1,0,62,'iron'); put3(TW,-9,9,-1,1,62,76,'conB'); [put3(TW,x,x+1,-2,-2,z,z+1,'lampbox' if lit>.05 else 'conA') for x in range(-8,8,3) for z in range(63,76,3)]
    PT=[(sx*RDX*1.42,sy*RDY*1.36) for sx in(-1,1) for sy in(-1,1)]
    multiw('towers',[(TW,.55,TR(PX+x,y,0)@RZ(math.atan2(y,x)-pi/2)) for x,y in PT],w,1.2*lit)
    if lit>.05: halo(w,[((PX+x*.98,y*.98,38),17) for x,y in PT],'#fff4d8',.75*lit); spots(w,[((PX+x*.97,y*.97,38),(PX+x*.1,y*.1,0),(PX+x*.2,y*.2,0),5.5,'#fff0d0',lit) for x,y in PT],.12*lit)
    return it
# ---------------------------------------------------------------- A. dressing room at night
def dressroom(w):
    r=random.Random(21); S={}; q=.125
    for x in range(-30,30):
        for y in range(-46,11): S[(x,y,-1)]='slatefloor' if (x//4+y//4)%2 else 'conB'
        for z in range(0,34):
            k=(x+40)%10; S[(x,11,z)]='walnd'; 
            if k in(0,): put3(S,x,x,4,10,0,24,'walnc')
        put3(S,x,x,4,10,24,25,'walnc'); put3(S,x,x,3,3,24,25,'gilt'); put3(S,x,x,3,10,18,18,'waln'); put3(S,x,x,1,10,4,4,'mahog'); put3(S,x,x,2,10,0,3,'walnd') if (x+40)%10 in(0,1) else None
        for z in range(26,34): S[(x,11,z)]='conB'
    for y in range(-46,11):
        for z in range(0,34): S[(29,y,z)]='nvyC' if z<10 else 'conA'; S[(-30,y,z)]=None if -14<=y<=-3 and 11<=z<=25 else 'nvyC' if z<10 else 'conA'
    for y in(-14,-9,-3): put3(S,-30,-30,y,y,11,25,'waln')
    S={k:v for k,v in S.items() if v}; emit(w,S,q,(PX,0,0),near=nof,nm='droom')
    P_=[(batS(),.045,TR(PX-1.42,.62,.60)@RX(rad(-9))),(gloveS(),.030,TR(PX-.62,.55,.63)),(gloveS('ivory','yelC'),.030,TR(PX-.86,.60,.63)@RZ(.5)),(ballS(),.022,TR(PX+.78,.50,.72)),(cupblk(.8),.022,TR(PX+1.65,.95,2.38)),(cupblk(.8),.022,TR(PX-1.55,.95,2.38))]
    BG={}; put3(BG,-9,9,-4,4,0,7,'nvyC'); put3(BG,-9,9,-3,3,8,8,'yelC'); put3(BG,-4,-4,-5,5,0,9,'yelC'); put3(BG,4,4,-5,5,0,9,'yelC'); BO={}; put3(BO,-1,1,-4,3,0,1,'ivory'); put3(BO,-1,1,0,3,2,4,'ivory'); put3(BO,-1,1,-4,3,0,0,'balR')
    P_+=[(BG,.045,TR(PX+1.55,-.35,0)@RZ(-.4)),(BO,.035,TR(PX-.62,-.02,0)@RZ(.2)),(BO,.035,TR(PX-.86,-.08,0)@RZ(-.15)),(shirtS('dark_wool','iron'),.050,TR(PX-2.45,.85,1.18)),(shirtS('blue_wool','ivory'),.050,TR(PX+2.45,.85,1.18))]
    multiw('dprops',P_,w,.06); rainfx(w,420,(PX-9,PX-3.9,-5,2,-1,5),11,.5,.008,'#a8c4ff',.9,5,.4)
    LM={}; put3(LM,-3,3,-3,3,0,1,'inkb'); put3(LM,-2,2,-2,2,-1,-1,'lampbox'); multiw('dlamp',[(LM,.05,TR(PX+.1,-.35,3.15))],w,1.2); halo(w,[((PX+.1,-.35,3.06),2.6)],'#ffd8a0',.55); spots(w,[((PX+.1,-.3,3.1),(PX+.2,.35,.6),(PX-.3,.35,.6),1.1,'#ffe2b0',1.0)],.16)
    lamp(w,(PX+.1,-.5,2.7),'#ffd8a0',95,.4); lamp(w,(PX-3.2,-1.4,2.2),'#7aa0ff',80,.8); lamp(w,(PX+1.4,-2.2,1.6),'#8898c8',22,1.0)
    fall(w,('#ffe8c0','#fff4e0'),160,(PX-2,PX+2,-2.4,.6,.2,3.1),(.05,.03,-.06),.012,.35,.6,'box',1.4,77,.5)
# ---------------------------------------------------------------- B. the tunnel to the field (walk towards +y)
TUL=11.5
def tunnelset(w):
    r=random.Random(22); S={}; q=.25
    for y in range(-34,int(TUL/q)):
        for x in range(-8,8): S[(x,y,-1)]='conB' if (x+y)%7 else 'conA'; S[(x,y,13)]='conB'
        for z in range(0,13):
            for x,sg in((-8,-1),(7,1)): S[(x,y,z)]='yelC' if z in(5,6) else 'nvyC' if z<5 else ('conA' if y%8 else 'conB')
    emit(w,S,q,(PX,0,0),near=nof,nm='tun')
    a,b=SP(w); m=plainmat('tuL','#fff2d0',5,fog=False); o=ns(cubes([((PX+sg*1.55,y*1.5-7.6,3.10),(.10,1.0,.06)) for sg in(-1,1) for y in range(13)],m,None,'tunl')); on(o,w)
    G_=ns(cubes([((PX,TUL+3.2,1.6),(9,.05,7))],plainmat('tuW','#fff6dc',3.2,fog=False),None,'tunw')); on(G_,w); halo(w,[((PX,TUL+1.0,1.7),11)],'#fff0c8',.95,1.6)
    spots(w,[((PX+x,TUL+2,2.9),(PX+x*.5-.5,-4,.1),(PX+x*.5+.5,-4,.1),1.4,'#fff0d0',1.0) for x in(-1,.1,1.1)],.22)
    for y in(-4,1.5,6.5): lamp(w,(PX,y,2.7),'#ffe8c0',55,.6)
    lamp(w,(PX,TUL-1.0,1.8),'#fff0d0',420,1.2); fall(w,('#fff0d0','#ffe0a0'),240,(PX-1.7,PX+1.7,-6,10,.1,3),(0,-.5,-.05),.014,.3,.6,'box',2.0,78,.6)
# ---------------------------------------------------------------- D. the field in Ranchi, dawn
def maidan(w):
    r=random.Random(23); S={}; q=.5
    for x in range(-70,70):
        for y in range(-34,96): g_=nz(x,y,.09,2)+.45*nz(x,y,.31,5); S[(x,y,-1)]='pitB' if g_>.16 and not(abs(x)<7 and -14<y<13) else 'erdA' if (x*7+y*3)%9 else 'terracotta'
    emit(w,S,q,(PX,0,0),near=nof,nm='mai'); W_={}; 
    for x in range(-26,27):
        for z in range(0,17+(1 if (x//3)%5 else -2)): put3(W_,x,x,0,1,z,z,'brickh' if (x+z*3)%11 else 'bricks')
        if (x//3)%5: put3(W_,x,x,-1,2,17,17,'plaster')
    emit(w,W_,.25,(PX,5.2,0),near=nof,nm='mwall'); T_={}
    for x,y,h,lf in((-9,3,8,'oak_leaves'),(9,5,9,'dark_leaves'),(-15,12,10,'lime_leaves'),(15,14,9,'oak_leaves'),(-5,17,11,'dark_leaves'),(6,19,10,'lime_leaves'),(22,22,11,'oak_leaves'),(-24,24,12,'dark_leaves')): treeas(T_,x,y,0,lf,'oak_log',h,r)
    for x,y,wl,rf in((-15,20,'hcream','roofc'),(-4,24,'hsky','roofv'),(8,23,'hpink','roofc'),(19,27,'hmint','roofo'),(-27,30,'hlem','roofv')): house(T_,x,y,0,8,6,5+(x%3),wl,'waln',rf,'plaster')
    emit(w,T_,.8,(PX,0,0),near=nof,nm='mtree'); K_=[]
    for i,(x,y,z,c,d) in enumerate(((-4.2,9,7.2,'curt','lemonb'),(3.4,12,9.0,'teal_wool','ivory'),(-8,16,11.5,'orange_wool','blue_wool'),(8.5,18,12.5,'purple_wool','lemonb'),(.6,20,14,'curt','ivory'))): e=empty('kt%d'%i); obs=multi('kt%d'%i,[(kiteS(c,d),.07,TR(0,0,0))],None,.15); [show(o,*SP(w)) for o in obs]; kid(obs,e); anim(e,lambda t,x=x,y=y,z=z,i=i:((PX+x+.9*sin(t*1.3+i*2),y,z+.6*sin(t*1.9+i)),(8*sin(t*2+i),14*sin(t*1.6+i),0)),w.tin,min(w.tout,DUR),True)
    multiw('mprops',[(stumpS(),.055,TR(PX,3.6,0)),(batS(),.040,TR(PX+1.35,3.9,0)@RX(rad(-14)))],w,.05)
    glowball(w,'sunR',9,1.5,'#ffc870',2.4,(PX-13,92,13),'y',None,'#ff9a50'); halo(w,[((PX-13,90,13),58)],'#ffa860',.55,1.6,.04,near_=20); puffs(w,[(PX-22,70,24,1.2,1,0),(PX+18,74,20,1.4,2,0),(PX+2,80,30,1.0,3,0)],em=.3)
    fall(w,('#ffd0a0','#ffb070'),260,(PX-5,PX+5,-5,8,.1,4),(.7,.1,-.12),.03,.5,1,'box',.7,79,1.0); fall(w,('#7ac04a','#d8c040'),70,(PX-7,PX+7,-4,8,0,7),(.5,0,-.7),.09,.6,3,'petal',.2,80,1.2)
# ---------------------------------------------------------------- E. railway platform at night, two trains
def railst(w,ta,tb):
    r=random.Random(24); S={}; q=.25; a,b=SP(w)
    for x in range(-70,70):
        for y in range(-9,12): S[(x,y,-1)]='yelC' if y==10 else 'ivory' if y==11 else 'pave' if (x//4+y//4)%2 else 'conA'; S[(x,y,-2)]='conB'
        for y in range(-9,-8): S[(x,y,-1)]='yelC'
        for y in list(range(12,60))+list(range(-40,-9)): S[(x,y,-6)]='gravel' if False else ('conB' if (x*5+y*3)%7 else 'conA')
        for y in(17,23,-15,-21): S[(x,y,-5)]='iron'
    emit(w,S,q,(PX,0,0),near=nof,nm='plat'); RF={}; put3(RF,-70,70,-8,10,40,40,'conB'); put3(RF,-70,70,-9,-9,38,41,'nvyC'); put3(RF,-70,70,11,11,38,41,'nvyC')
    for x in(-60,-31,31,60): put3(RF,x-1,x+1,6,8,0,40,'iron'); put3(RF,x-2,x+2,5,9,0,4,'yelC')
    multiw('prf',[(RF,.115,TR(PX,.2,0))],w,.10); BD={}; put3(BD,-46,46,0,1,0,17,'yelC'); put3(BD,-46,46,-1,-1,0,0,'inkb'); put3(BD,-46,46,-1,-1,17,17,'inkb'); [put3(BD,x,x,-1,-1,0,17,'inkb') for x in(-46,46)]; [put3(BD,x,x+2,0,1,-20,-1,'iron') for x in(-40,38)]
    multiw('board',[(BD,.055,TR(PX,2.15,2.05))],w,.22); BN={}; put3(BN,-9,9,-2,2,4,5,'waln'); put3(BN,-9,9,2,2,6,10,'waln'); [put3(BN,x,x,-2,2,0,3,'inkb') for x in(-8,8)]; CS={}; put3(CS,-6,6,-2,2,0,7,'mahog'); put3(CS,-6,6,-2,2,4,4,'gilt')
    multiw('pbench',[(BN,.085,TR(PX-2.2,1.2,0)),(CS,.055,TR(PX-1.45,.35,0)),(CS,.05,TR(PX-1.45,.35,.44)@RZ(.2)),(BN,.085,TR(PX+3.4,1.2,0))],w,.08)
    LPS=bridgelamp('iron'); PL=[(-3.3,1.6),(3.3,1.6),(-7.4,1.6),(7.4,1.6)]; multiw('plamp',[(LPS,.19,TR(PX+x,y,0)) for x,y in PL],w,.5); halo(w,[((PX+x,y,2.5),2.4) for x,y in PL],'#ffd090',.6); lamp(w,(PX-1.6,-1.8,2.6),'#ffe0b0',85,.8); lamp(w,(PX+2,-1.2,2.4),'#a0bcff',60,.8)
    wg={k:('railm' if v in('snow','packed_snow') else v) for k,v in wagonS(r).items()}
    for nm,y,z,rz,x0,v in(('trA',4.3,-1.02,180,-34,17.0),('trB',7.6,-1.02,0,46,-26.0)):
        e=empty(nm); obs=multi(nm,[(wg,.125,TR((i*81-40)*.125,0,0)) for i in range(-2,3)],None,.12); [show(o,a,b) for o in obs]; kid(obs,e); anim(e,lambda t,y=y,z=z,rz=rz,x0=x0,v=v:((PX+x0+v*(t-ta),y,z+.012*sin(t*31)),(0,0,rz)),ta,tb,True)
    puffs(w,[(PX-5,6,4.8,.18,1,5),(PX+4,7,5.4,.2,2,6)],('nuffa','nuffb','cdC'),em=.25); stars(w,260,(0,0,10),160,200,.75,59,3.0); trail([(PX-16+k*3.2,3.9,1.0+.05*sin(k)) for k in range(11)],'#ffd070',ta+.2,tb-.2,.02,6,.5,(a,b))
# ---------------------------------------------------------------- F. practice nets at sunset
def nets(w):
    r=random.Random(25); S={}
    for x in range(-60,60):
        for y in range(-40,80): S[(x,y,-1)]='crsA' if abs(x)<3 and y<16 else 'pitA' if ((x+60)//6)%2 else 'pitB'
    emit(w,S,.5,(PX,0,0),near=nof,nm='nt'); it=[]; po=[]
    for sg in(-1,1):
        for k in range(26): it.append(((PX+sg*2.6,-4+k*.5,1.6),(.014,.014,3.2)))
        for k in range(8): it.append(((PX+sg*2.6,2.2,.4*k+.2),(.014,12.6,.014)))
        for k in range(4): po.append(((PX+sg*2.6,-4+k*4.2,1.65),(.09,.09,3.3)))
    for k in range(12): it.append(((PX-2.6+k*.47,8.6,1.6),(.014,.014,3.2)))
    for k in range(8): it.append(((PX,8.6,.4*k+.2),(5.2,.014,.014)))
    o=cubes(it,plainmat('netl','#e8ecf4',.25),w,'netl'); o.visible_shadow=False; cubes(po,plainmat('netp','#28407c',.1),w,'netp')
    multiw('nprops',[(stumpS(),.055,TR(PX,1.2,0))]+[(ballS(),.022,TR(PX+r.uniform(-2.2,2.2),r.uniform(-1,7),.08)) for _ in range(26)]+[(batS(),.040,TR(PX-2.2,3.4,0)@RX(rad(-12)))],w,.06); T_={}
    for x,y,h,lf in((-12,14,9,'gold_leaves'),(11,15,10,'maple_leaves'),(-20,24,12,'maple_leaves'),(20,26,12,'gold_leaves'),(-3,30,12,'dark_leaves'),(6,32,13,'gold_leaves')): treeas(T_,x,y,0,lf,'oak_log',h,r)
    emit(w,T_,.8,(PX,0,0),near=nof,nm='ntree'); glowball(w,'sunS',11,1.6,'#ff9440',2.6,(PX+8,90,13),'y',None,'#ff6a3c'); halo(w,[((PX+8,88,13),66)],'#ff8440',.6,1.6,.04,near_=20); fall(w,('#ffb84a','#ff7a3a','#ffe08a'),240,(PX-5,PX+5,-4,8,0,6),(.6,.1,-.6),.07,.6,3,'petal',.4,81,1.2)
# ---------------------------------------------------------------- I. rain on the ground at night
def rainfield(w):
    stadium(w,('#2a6ae0','#3c7cf0','#1c4cb0','#ffffff'),.8,.8,'setG',.25,13); water(w,-.03,-26,27,-22,26,'#16304a',.72,.04,.05)
    rainfx(w,1100,(PX-9,PX+9,-7,13,0,11),11,.42,.007,'#bcd4ff',1.0,8,1.0); rings(w,190,(PX-7,PX+7,-5,11),.0,'#c8e4ff',.30,1.4); lamp(w,(PX-2,-2.4,2.8),'#cfe0ff',85,.8); lamp(w,(PX+2.2,1.8,3.0),'#ffe8b0',90,.8)
# ---------------------------------------------------------------- J. five steps with five cups
STEPD,STEPH=2.4,.95
def fivesteps(w):
    S={}; q=.25
    for k in range(5):
        for x in range(-15,15):
            for y in range(int((k*STEPD-1.2)/q),int(((k+1)*STEPD-1.2)/q)): put3(S,x,x,y,y,int(k*STEPH/q),int(k*STEPH/q),'yelC' if y==int((k*STEPD-1.2)/q) or x in(-15,14) else 'nvyC')
            y=int((k*STEPD-1.2)/q); put3(S,x,x,y,y,int((k-1)*STEPH/q)+1,int(k*STEPH/q),'yelC' if k*STEPH/q-1<int(k*STEPH/q) and x in(-15,14) else 'nvyC') if k else None
    for x in range(-60,60):
        for y in range(-40,-4): S[(x,y,0)]='conB' if (x//3+y//3)%2 else 'nvyC'
    emit(w,S,q,(PX,0,-.25),near=nof,nm='steps'); P_=[]
    for k in range(5):
        for sg in(-1,1): L_={}; put3(L_,-3,3,-3,3,0,9,'yelC'); put3(L_,-4,4,-4,4,9,10,'nvyC'); P_.append((L_,.055,TR(PX+sg*1.62,k*STEPD+.35,k*STEPH)))
    multiw('plinth',P_,w,.12); spots(w,[((PX+sg*7,k*STEPD+2,13),(PX+sg*1.2,k*STEPD,0),(PX+sg*2.4,k*STEPD+.5,0),1.4,c,s_) for k in range(5) for sg,c,s_ in((-1,'#ffd84a',1.6),(1,'#fff0b0',1.3))],.30)
    puffs(w,[(PX+sg*(11+k*1.5),k*4+2,.2+k*.6,.45,k%5,1) for k in range(5) for sg in(-1,1)],('cldN','cldM','cldN'),em=.3); fall(w,('#ffd020','#ffe88a','#ffffff','#ffb400'),480,(PX-6,PX+6,-5,14,0,12),(.15,.1,-1.6),.06,.4,6,'box',1.0,82,1.2)
    [lamp(w,(PX+(1.1 if k%2 else -1.1),k*STEPD-1.7,k*STEPH+2.3),'#ffe6b0',85,.8) for k in range(1,5)]; lamp(w,(PX-2.2,-2.4,3.2),'#ffe6b0',110,.8); lamp(w,(PX+2.4,3.0,5.0),'#fff0c8',150,.9); lamp(w,(PX-2,8.0,7.0),'#ffe0a0',170,.9)
# ---------------------------------------------------------------- K, L. the ground after everybody has gone
def aloneset(w,lit=.10):
    stadium(w,('#ffcf12',),0,lit,'setY',0,14); multiw('kprops',[(stumpS(),.055,TR(PX+.95,1.15,0)),(batS(),.045,TR(PX+1.28,1.02,0)@RX(rad(-13))),(gloveS(),.032,TR(PX+.62,.75,0)@RZ(.4)),(gloveS(),.032,TR(PX+.40,.88,0)@RZ(-.3))],w,.06)
    fall(w,('#ffd020','#f4f0e4'),60,(PX-8,PX+8,-4,14,.05,1.2),(1.5,.3,-.05),.07,.5,5,'box',.3,83,1.2); orbs(w,('#ffe08a','#ffd050'),46,(PX-6,PX+6,-2,14,.3,4.5),.035,.8,.15,6,.5,84)
    lamp(w,(PX-1.5,-2.2,2.4),'#ffd8a0',48,.8); lamp(w,(PX+2.4,2.4,3.2),'#90b0ff',110,.9); stars(w,520,(0,0,10),160,200,.75,59,3.4)
# ---------------------------------------------------------------- M. the sky above the ground: stars join into a 7
SV7=[(-3.0,4.6),(-1.0,4.6),(1.0,4.6),(3.0,4.6),(2.2,2.6),(1.3,.6),(.5,-1.4),(-.3,-3.4),(-1.0,-5.2)]
def skyseven(w,ta,tb,Y=26,Z=16):
    a,b=SP(w); stars(w,900,(0,0,10),170,220,.8,61,3.6); aurora(w,[(-90,90,120,24,50,'#ffd050','#ff9a5a',2.0),(-100,80,128,36,56,'#6a7aff','#a070ff',5.0)],.8)
    puffs(w,[(PX+x,y,z,s_,i%5,1) for i,(x,y,z,s_) in enumerate(((-14,24,-6,1.4),(13,26,-7,1.5),(-4,34,-9,1.8),(6,16,-8,1.2),(-20,44,-4,1.8),(22,46,-5,1.8)))],('cldN','cldM','cldN'),em=.3); halo(w,[((PX,30,-14),60)],'#ffc840',.5,1.6,.05,near_=12)
    orbs(w,('#ffcf4a','#ffb020','#ffe8a0'),190,(PX-14,PX+14,6,34,-6,20),.10,.8,1.1,7,.6,85)
    for i,(x,z) in enumerate(SV7): o=ns(cubes([((0,0,0),(.42,.42,.42)),((0,0,0),(1.05,.10,.10)),((0,0,0),(.10,.10,1.05))],plainmat('sv7','#ffdc6a',9,fog=False),None,'sv')); t_=ta+.06*i; show(o,t_,b); anim(o,lambda t,x=x,z=z,t_=t_,i=i:((PX+x,Y,Z+z),(0,45*sin(t*1.5+i),0),max(.01,sm(t,t_,t_+.18)*(1+.18*sin(t*7+i*2)))),t_,min(tb,DUR),True,True)
    trail([(PX+x,Y,Z+z) for x,z in SV7[:4]],'#ffd860',ta+.35,ta+.65,.16,7,9,(a,b)); trail([(PX+x,Y,Z+z) for x,z in SV7[3:]],'#ffd860',ta+.60,ta+1.05,.16,7,9,(a,b)); halo(w,[((PX,Y+.5,Z),17)],'#ffc040',.45,1.8,near_=1.5)
