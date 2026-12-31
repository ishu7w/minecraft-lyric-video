# worlds24.py: Ambarsariya. City made of make-up, shine factory, land stitched like a phulkari, bamboo scaffold on the moon, drunk street, kohl shop
SHINY|={'mrsA','mrsB','gldP','gldQ','sdA','sdB','sdC','sdD','sdE','sdF','sdG','npA','npB','npC','npD','lpsA','lpsB','lpsC','lpsD','fcE','kohA'}
GLOWB.update({'mrsA':.22,'mrsB':.20,'sgfA':.12,'sgfB':.12,'gldP':.26,'gldQ':.20,'sdA':.16,'sdB':.16,'sdC':.16,'sdD':.16,'sdE':.16,'sdF':.18,'sdG':.12,'npA':.16,'npB':.18,'npC':.16,'npD':.18,'lpsA':.14,'lpsB':.14,'lpsC':.14,'lpsD':.14,'bsA':.16,'bsB':.18,'bsC':.16,'bsD':.16,'kohA':.03,'kohB':.10,'fcA':.06,'fcB':.06,'fcC':.10,'fcE':.07,'phF':.12,'phG':.10,'phH':.12,'phI':.10,'phJ':.12,'phA':.12,'phB':.14,'phC':.14,'phD':.16,'phE':.18,'nsA':.14,'nsB':.14,'nsC':.05,'nsW':.14,'nsX':.12,'shA':.05,'shB':.08,'shC':.07,'shD':.10,'mnD':.16})
GEMC,GOLDC='#2ee6d2','#ffb62e'; ENA=('sdA','sdB','sdC','sdD','sdE','sdF')
# ---------------------------------------------------------------- tools
def lathe(prof,b,S=None,cx=0,cy_=0,z0=0,sq=1.0):
    """round things: prof = radius at each height, b(height, distance, angle in turns) -> block"""
    S={} if S is None else S; n=len(prof)
    for z,R in enumerate(prof):
        lo=prof[z-1] if z else 0; hi=prof[z+1] if z<n-1 else 0
        for a,c in cellround(R):
            d=math.hypot(a,c)
            if d>R-1.6 or d>lo-1 or d>hi-1: S[(cx+a,cy_+int(round(c*sq)),z0+z)]=b(z,d,(math.atan2(c,a)/tau+1)%1) if callable(b) else b
    return S
def surmeS(A='sdA',B='sdC',gem=True):
    """enamel kohl bottle: foot, round belly with a gem in a gold ring (looks to +y), slim neck, stopper. 46 cells high"""
    P=[7.2,7.2,5.6,3.6,2.8,3.6]+[1.8+9.8*sin(pi*(k+.8)/21.6)**.62 for k in range(21)]+[5.2,3.6,3.2,3.0,4.0,3.0,2.8,2.7,3.6,4.8,4.8]+[3.2,2.2,3.0,3.6,3.6,3.0,2.2,1.4,.8]
    def b(z,d,th):
        k=(th*12)%1
        if z<2: return 'gldP' if z else 'gldQ'
        if z<6: return 'sdG' if z!=4 else 'gldP'
        if z<27:
            if z in(8,23): return 'gldP'
            if z in(9,22): return 'shine' if int(th*48)%3==0 else B
            if 11<=z<=20 and abs(k-.5)<.5-abs(z-15.5)/11: return B if abs(k-.5)>.30-abs(z-15.5)/16 else ('gldP' if z in(15,16) else A)
            return A
        if z<38: return 'gldP' if z in(27,31,35) else 'sdG' if z>35 else A if (int(th*8)+z)%2 else B
        return 'gldP' if z not in(41,42) else 'lpsA'
    S=lathe(P,b)
    if gem:
        for a,c in cellround(7.4):
            d=math.hypot(a,c); S[(a,11,15+c)]='gldP' if d>5.9 else 'gldQ'; S[(a,12,15+c)]='gldP' if d>5.9 else 'gldQ'
            for y in(8,9,10): S[(a,y,15+c)]='gldQ'
            if d>6.6 and int(math.atan2(c,a)/tau*16+16.5)%2==0: S[(a,13,15+c)]='shine'
    return S
def gemof(s_,t0,t1,par=None,M=None):
    """the glowing gem of the bottle: one even colour, so the end of the film can turn into its beginning"""
    a_,b_=[],[]
    for a,c in cellround(5.7): (a_ if math.hypot(a,c)<=4.6 else b_).append(((a*s_,12.7*s_,(15.5+c)*s_),(s_*1.03,s_*.9,s_*1.03)))
    r=[]
    for it,m in((a_,glowmat('gemA',GEMC,1.0)),(b_,glowmat('gemB','#a4fff0',1.25))):
        o=cubes(it,m,None,'gem'); o.visible_shadow=False; show(o,t0,t1); r.append(o)
        if par is not None: o.parent=par
        elif M is not None: setm(o,M)
    return r
GEMP=lambda s_:V3((0,13.15*s_,15.5*s_))                       # middle of the front of the gem, seen from the foot of the bottle
def lipS(c,h=34,case='sdA',win=True):
    """lipstick as a tower: enamel case with a door and windows, gold tube, slanted tip"""
    n=h//3; m=n+6
    def b(z,d,th):
        if z<n: return 'gldP' if z in(0,1,n-1,n-6) else 'sdG' if z==2 else ('warmwin' if win and int(th*20)%5 in(1,2) and z%6 in(3,4) else case)
        if z<m: return 'gldQ' if z%2 else 'gldP'
        return c
    S=lathe([6.2]*n+[4.6]*(m-n)+[3.8]*(h-m),b)
    for a,q in cellround(3.8):
        for z in range(h-6,h): 
            if z>h-3.4+q*.72 and (a,q,z) in S: del S[(a,q,z)]
        z=min(h-1,int(h-3.4+q*.72)); S[(a,q,z)]=c; S[(a,q,z-1)]=c
    if win:
        for a in(-1,0,1):
            for z in range(1,6): S[(a,6,z)]='dor1' if abs(a)<1 or z<5 else 'gldP'
    return S
def compactS(c,pan='lpsD'):
    """powder box standing open: round pan and a round mirror as its lid. Looks to +y"""
    S={}
    for a,q in cellround(10.4):
        d=math.hypot(a,q)
        for z in range(3): S[(a,q,z)]='gldP' if d>9.4 and z==2 else c
        if d<8.6: S[(a,q,2)]='puffb' if d>7.6 else pan if int(d)%3 or d<2 else 'puffa'
        for y in(-11,-10): S[(a,y,q+12)]='gldP' if d>9.2 else (c if y==-11 else 'mirrorb')
    for k in range(-2,3): S[(k,-10,1)]=S[(k,-10,2)]='gldQ'
    return S
def brushT(tip='bsB',h=16,hc='npB'):
    """make-up brush as a tree: lacquer trunk, gold ring, round crown of bristles"""
    P=[2.4,1.8]+[1.3+.5*sin(k*.2) for k in range(h-2)]+[2.6,2.8,2.8,2.6]+[3.2+3.4*sin(pi*(k+1)/17)**.8 for k in range(15)]
    return lathe(P,lambda z,d,th:('gldP' if z in(1,6) else hc) if z<h else 'gldP' if z<h+4 else ('bsA' if z<h+9+int(th*24)%3 else tip))
def polishS(c,cap='crmA'):
    """nail polish bottle as a house"""
    S={}
    for z in range(13):
        q=0 if 0<z<11 else 1
        for x in range(-7+q,8-q):
            for y in range(-6+q,7-q):
                if abs(x)+abs(y)>12-q or not(x in(-7+q,7-q) or y in(-6+q,6-q) or z in(0,12) or abs(x)+abs(y)>11-q): continue
                S[(x,y,z)]='sdG' if z==0 else 'gldP' if z==11 else c
    for x in(-5,-4,4,5):
        for z in(4,5,6,8,9): S[(x,6,z)]=S[(x,-6,z)]='warmwin'
    for y in(-3,-2,2,3):
        for z in(4,5,6,8,9): S[(7,y,z)]=S[(-7,y,z)]='warmwin'
    for x in range(-2,3):
        for z in range(1,8): 
            if abs(x)<2 and z<7: S[(x,6,z)]='dor2'
            else: S[(x,6,z)]='gldP'
    lathe([3.4,3.4]+[2.8-.05*k for k in range(12)],lambda z,d,th:'gldP' if z<2 or z==12 else cap if int(th*16)%4 else 'gldQ',S,0,0,13); return S
def bangleS(R=14,c=('npA','gldP','npD')):
    """glass bangle standing on its edge"""
    S={}
    for a,b in cellround(R+1.4):
        d=math.hypot(a,b); k=int((math.atan2(b,a)/tau+1)*36)
        if abs(d-R)<1.5:
            for y in(-1,0,1): S[(a,y,b+int(R*.62))]=('shine' if k%6==0 and abs(d-R)<.8 else c[1]) if y and abs(d-R)<.9 else c[0] if k%3 else c[2]
    return {k:v for k,v in S.items() if k[2]>=0}
def combS(n=26,c='lpsC'):
    S={}
    for x in range(-n,n+1):
        for z in(0,1,2): S[(x,0,z)]='gldP' if z==2 and x%4==0 else c
        if x%2==0: 
            h=9+int(2*sin(x*.4))
            for z in range(3,h): S[(x,0,z)]=c if z<h-1 else 'gldP'
    return S
def jhumS(c='gldP',d='lpsA'):
    """bell earring as a lamp"""
    S=lathe([.6,.6,1.6,1.6,.8]+[.9,1.6,2.6,3.6,4.4,5.0,5.2][::1],lambda z,q,th:d if z in(2,3) else c if z<9 else ('shine' if int(th*24)%2 else 'gldQ')); S={(x,y,-z):v for (x,y,z),v in S.items()}
    for i in range(12): a=i/12*tau; x,y=int(round(4.8*cos(a))),int(round(4.8*sin(a))); S[(x,y,-12)]='gldQ'; S[(x,y,-13)]='shine'
    S[(0,0,-11)]=S[(0,0,-12)]='lampbox'; return S
def salaiS(L=52):
    """kohl stick lying along y, middle at 0: silver rod with gold spiral, black end at -y, gold ball at both ends"""
    S={}
    for y in range(-L//2,L//2+1):
        for a,b in cellround(1.9): S[(a,y,b)]=('kohA' if y<-L//2+20 else ('gldP' if (y+int((math.atan2(b,a)/tau+1)*6))%6<2 else 'sdG'))
        if y in(-L//2+20,-L//2+21,L//2-6,L//2-5):
            for a,b in cellround(2.6): S[(a,y,b)]='gldP'
    for sg in(-1,1): ell(S,(0,sg*(L//2+2),0),(3.7,3.7,3.7),'gldP')
    return S
def goldball(loc,n,r,t0,t1,par=None,s_=.15):
    """even gold on the front of a ball, for the hidden change"""
    o=cubes([((0,0,0),(s_ if abs(n[0])<.5 else .02,s_ if abs(n[1])<.5 else .02,s_))],glowmat('goldev',GOLDC,1.0),None,'gev'); o.visible_shadow=False; show(o,t0,t1); o.location=V3(loc)+V3(n)*r
    if par: o.parent=par
    return o
# ---------------------------------------------------------------- 1. the city made of make-up
def makeup(w):
    r=random.Random(5); far='#f8b48c'
    pat_=lambda x,y:(lambda d,u,v:'mrsA' if d in(9,17) else 'gldQ' if d in(10,18) else 'mrsB' if (u%6==0 and v%6==0) else 'sgfB' if d<9 else 'sgfA' if (u//3+v//3)%2 else 'sgfB')(int(math.hypot(x+.5,y+.5)),x,y)
    paving(w,-13,14,-20,10,pat_); slabg(w,-150,150,-160,70,-.02,far,.10)
    BIG=surmeS(); multi('surme',[(BIG,.3,TR(PX,-9.4,0))],w,.04); M=TR(PX-.0,-9.4,0); gemof(.3,-1,w.tout-.5/FPS,None,M)
    halo(w,[(tuple(V3((PX,-9.4,0))+GEMP(.3)+V3((0,.5,0))),9)],GEMC,.34,1.7,.10,near_=7); lamp(w,(PX,-4.3,4.6),GEMC,120,.6)
    # steps and rings of gold round its foot
    S={}
    for a,b in cellround(13):
        d=math.hypot(a,b); S[(a,b,0)]='gldP' if d>12 else 'sdC' if int((math.atan2(b,a)/tau+1)*28)%2 else 'mrsA'
        if d<10.5: S[(a,b,1)]='gldP' if d>9.5 else 'mrsB'
    multi('ring',[(S,.3,TR(PX,-9.4,-.02))],w,.05)
    LP=[lipS('lpsA',36,'sdA'),lipS('lpsB',30,'sdB'),lipS('lpsC',42,'sdE'),lipS('lpsD',33,'sdF'),lipS('lpsA',46,'sdD')]; PO=[polishS('npA'),polishS('npB','inkb'),polishS('npC'),polishS('npD','inkb')]; BR=[brushT('bsB'),brushT('bsC',20,'npC'),brushT('bsD',14,'lpsA')]; CP=[compactS('sdC'),compactS('sdB','lpsB')]; BG=[bangleS(),bangleS(12,('npC','gldP','npA')),bangleS(16,('npB','gldP','npC'))]; CB_=combS()
    P=[(LP[0],.30,TR(PX-5.6,-9.6,0)),(LP[1],.28,TR(PX+5.6,-10.6,0)),(LP[2],.34,TR(PX-10.2,-13,0)),(LP[3],.33,TR(PX+10.4,-14,0)),(LP[4],.36,TR(PX+4.4,-18,0)),(LP[2],.4,TR(PX-4.8,-20,0)),
       (PO[2],.27,TR(PX-6.4,-3.4,0)@RZ(-1.2)),(PO[0],.26,TR(PX-6.6,1.6,0)@RZ(-1.55)),(PO[3],.27,TR(PX-6.8,6.4,0)@RZ(-1.7)),(PO[1],.27,TR(PX+6.4,-4.4,0)@RZ(1.2)),(PO[3],.27,TR(PX+7.2,.6,0)@RZ(1.5)),(PO[0],.27,TR(PX+7.2,6,0)@RZ(1.7)),
       (BR[0],.20,TR(PX-3.7,-4.7,0)),(BR[1],.20,TR(PX+3.8,-5.2,0)),(BR[2],.17,TR(PX-4.4,-.8,0)),(BR[0],.16,TR(PX-4.3,3.9,0)),(BR[1],.17,TR(PX+4.8,2.6,0)),(BR[2],.2,TR(PX-8.6,-8,0)),(BR[0],.22,TR(PX+8.4,-9,0)),
       (CP[0],.16,TR(PX+3.7,-2.4,0)@RZ(.5)),(CP[1],.15,TR(PX-4.0,-2.9,0)@RZ(-.6)),(CP[0],.2,TR(PX-10.6,-3,0)@RZ(-1.3)),(BG[0],.20,TR(PX-3.0,-7.2,0)@RZ(.3)),(BG[1],.20,TR(PX+3.1,-7.6,0)@RZ(-.3)),(BG[2],.30,TR(PX-11.4,3.6,0)@RZ(1.4)),
       (CB_,.14,TR(PX-5.2,-1.9,0)@RZ(1.57)),(CB_,.14,TR(PX+5.5,-1.6,0)@RZ(1.57)),(LP[0],.36,TR(PX-11.5,-1.4,0)@RZ(-1.5)),(LP[3],.32,TR(PX-10.6,8.4,0)@RZ(-1.5)),(LP[1],.34,TR(PX+12,-6,0)@RZ(1.5))]
    multi('town',P,w)
    F_=[]
    for i in range(46):
        a=rad(r.uniform(-14,194)) ; q=r.uniform(24,66); s_=.42+.012*q; F_.append(((LP+PO+BR)[r.randrange(12)],s_,TR(PX-q*cos(a),4-q*abs(sin(a))-4,-.2)@RZ(r.uniform(0,6))))
    multi('ftown',F_,w,.05,False)
    J=jhumS(); JL=[]; hl=[]; 
    for x,y,z in((-2.5,-3.0,5.6),(2.6,-3.3,6.0),(-4.6,.9,5.0),(-4.9,3.0,5.5),(3.8,-.4,5.4),(-1.5,-5.2,7.2),(1.7,-5.6,7.6),(-6.0,-1.0,6.2)): JL.append((J,.075,TR(PX+x,y,z))); hl.append(((PX+x,y,z-.85),1.6)); threads(w,[((PX+x,y,12),z)],'#ffd890',.5,.018)
    multi('jhum',JL,w,.12,False); halo(w,hl,'#ffc870',.5)
    for a,b,s_ in(((-7,-2,6.6),(3.4,-9,8.4),1.2),((7,-3,6.8),(-3.4,-9,8.4),1.2),((-7,7,6.2),(-6,-6,6.8),1.0)): garland(w,(PX+a[0],a[1],a[2]),(PX+b[0],b[1],b[2]),s_,('#ff5a8a','#ffffff','#ffd060'),.17,26)
    puffs(w,[(PX+x,y,z,s_,i%6,.3) for i,(x,y,z,s_) in enumerate(((-17,-34,15,1.0),(15,-38,19,1.2),(-30,-20,17,1.1),(2,-52,27,1.5),(-34,4,20,1.1),(-26,16,14,.9),(30,-22,22,1.2)))],('puffa','sadcl','puffa'),.12)
    for x,y,z,e,c in((-4,3,5,260,'#ffe0c8'),(4,2,5,240,'#ffd0d8'),(-5,-5,6,260,'#ffc8a0')): lamp(w,(PX+x,y,z),c,e,.8)
    fall(w,('#ff7aa8','#ffc0d0','#fff0e4','#ffd45c'),420,(PX-7,PX+7,-9,6,0,8),(.35,.25,-.8),.12,.6,2.6,'petal',.42,701,1.0); orbs(w,('#ffe0a0','#ff9ac0','#8affea'),70,(PX-7,PX+7,-9,5,.4,7),.055,.8,.25,7,.5,702)
# ---------------------------------------------------------------- 2. the shine factory
def gearS(R,c='gldQ',d='fcC',th=3):
    S={}; n=int(R*1.6)
    for a,b in cellround(R+1.8):
        q=math.hypot(a,b); k=(math.atan2(b,a)/tau+1)*n
        if q>R and k%1>.5: continue
        if 3.2<q<R-3.2 and abs(((math.atan2(b,a)/tau+1)*6)%1-.5)>.17: continue
        for y in range(th): S[(a,y,b)]='gldP' if q<1.6 else d if q<3.2 else c
        if q<=1.6: S[(a,th,b)]='fcC'
    return S
def geartree(w,items,t0,t1):
    """turning wheels on the walls: (place, turn about z, radius, cell, degrees per second, colours)"""
    for i,(p,rz,R,s_,v,c) in enumerate(items):
        e=empty('gear'); e.location=p; e.rotation_euler=(0,0,rad(rz)); e2=empty('gears'); e2.parent=e; kid(noshadow(solo(gearS(R,*c),s_,(-s_/2,-s_,-s_/2),.10,'gear',SP(w)[0],w.tout+.7)),e2)
        for f in range(int(t0*FPS)-1,int((t1+.8)*FPS)+2): e2.rotation_euler=(0,rad(v*(f/FPS-t0)),0); e2.keyframe_insert('rotation_euler',index=1,frame=f)
        for f,z in((w.tout*FPS+4,p[2]),(w.tout*FPS+14,p[2]-20)): e.location=(p[0],p[1],z); e.keyframe_insert('location',frame=f)
def bristleS(R=6,h=30,A='brs',B='bsC'):
    """upright round brush of the washing machine"""
    return lathe([R*.6,2]+[R+.9*(k%2) for k in range(h-4)]+[2,R*.6],lambda z,d,th:'gldP' if z<2 or z>h-3 else ('bsB' if (z//3+int(th*6))%2 else 'bsC') if d>2.4 else 'gldQ')
def factory(w,V,tp):
    """V: speed of the belt; tp: gold starts to pour. Belt along y at x=PX, its top at z=.90"""
    r=random.Random(9); T0,T9=w.tin,w.tout; X0=PX
    paving(w,-9,10,-15,9,lambda x,y:'gldQ' if x in(-5,6) else 'fcE' if (x//2+y//2)%2 else 'fcB'); slabg(w,-60,60,-60,40,-.02,'#12404a',.05)
    S={}                                                                         # walls: teal panels, red pillars, arched glowing windows, gold bands
    def wall(P,n,H,win):
        for u in range(n):
            for z in range(H):
                k=u%9; b='fcC' if k==0 else 'gldQ' if z in(3,H-3) else 'fcB' if z<3 else 'fcA'
                if win and 2<=k<=7 and 6<=z<=17-abs(k-4.5)*1.2: b='gldP' if k in(2,7) or z>16-abs(k-4.5)*1.2 or z==6 else 'warmwin'
                S[P(u,0,z)]=b
                if k==0: S[P(u,1,z)]='fcC' if z%5 else 'gldP'
                if z in(3,H-3): S[P(u,1,z)]='gldP' if u%2 else 'gldQ'
    wall(lambda u,d,z:(u-20,-27+d,z),43,30,True); wall(lambda u,d,z:(-17+d,u-28,z),46,30,True); wall(lambda u,d,z:(18-d,u-28,z),46,30,True)
    for y in(-24,-15,-7,12):                                                   # iron roof beams
        for x in range(-17,19): S[(x,y,26)]='fcC'; S[(x,y,25)]='gldQ' if x%3 else 'fcC'
        for x in range(-17,19):
            if (x//2)%2: S[(x,y,24)]='fcC'
    emit(w,S,.5,(.25,0,0),near=nof,nm='hall'); B={}
    for y in range(-120,56):                                                     # the belt
        for sg in(-6,6):
            for z in(3,4,5): B[(sg,y,z)]='gldP' if z==5 else 'fcC' if (y//4)%2 else 'fcB'
            if y%6==0: B[(sg+(1 if sg>0 else -1),y,4)]='gldP'
        if y%14==0:
            for z in range(0,3): [B.__setitem__((x,y,z),'fcC') for x in(-6,6)]
        if y%14==0: [B.__setitem__((x,y,2),'gldQ') for x in range(-5,6)]
    emit(w,B,.15,(X0-.075,0,0),near=nof,nm='belt')
    for k,c in enumerate(('#3c3056','#5a4a7e')):
        o=cubes([((X0,-20+i*.30,.855),(1.62,.27,.09)) for i in range(110) if i%2==k],plainmat('slat'+c,c,.10,.4),w,'slat'); anim(o,lambda t:((0,V*(t-T0),0),),T0,T9+.6)
    BS=bristleS(); BB=[]                                                         # brushes
    for i,(sg,y) in enumerate([(sg,y) for y in(-4.6,-6.9,-9.2) for sg in(-1,1)]):
        e=empty('bris'); e.location=(X0+sg*1.55,y,.25); kid(noshadow(solo(BS,.085,(-.042,-.042,0),.12,'bris',SP(w)[0],T9+.7)),e)
        for f in range(int(T0*FPS)-1,int((T9+.7)*FPS)+2): e.rotation_euler=(0,0,rad(sg*400*(f/FPS-T0))); e.keyframe_insert('rotation_euler',index=2,frame=f)
        for f,z in((T9*FPS+4,.25),(T9*FPS+14,-20)): e.location[2]=z; e.keyframe_insert('location',index=2,frame=f)
        BB.append(((X0+sg*1.55,y,1.5),1))
    A={}                                                                         # the gate with the sign, 0.15 m cells, middle x=0
    for x in range(-26,27):
        for z in range(44,60):
            ed=x in(-26,26) or z in(44,59); A[(x,0,z)]='gldP' if ed else 'nsC'; A[(x,-1,z)]='fcC'
            if ed and (x+z)%2==0: A[(x,1,z)]='lampbox'
        h=int(4*(1-(x/27)**2)); [A.__setitem__((x,0,60+k),'fcC' if k<h-1 else 'gldP') for k in range(h)]
    for sg in(-1,1):
        for z in range(44):
            for a in range(22,26): A[(sg*a,0,z)]=A[(sg*a,-1,z)]='gldP' if z%8==0 or a in(22,25) else 'fcC'
    emit(w,A,.15,(X0-.075,-3.2,0),near=nof,nm='gate'); halo(w,[((X0+x*.15,-2.9,z*.15),.8) for x in range(-26,27,4) for z in(44,59)],'#ffc860',.5)
    TK_={}                                                                       # tanks with melted gold, pipes, vats
    tank=lathe([7,7]+[6.4]*16+[5.4,4,2.4],lambda z,d,th:'gldP' if z in(1,8,17) else 'waxglow' if 10<=z<=14 and int(th*18)%3==1 else 'fcC' if z<2 or z>17 else 'fcB' if int(th*18)%3 else 'fcA'); vat=lathe([5,6,7,7.6,8,8.2,8.2],lambda z,d,th:'gldP' if z>5 else 'fcC' if z%2 else 'fcB')
    for a,b in cellround(7): vat[(a,b,5)]='waxhot' if (a+b)%3 else 'waxglow'
    mach=machineS(); lev=leverS_()
    multiw('mach',[(tank,.25,TR(X0+5.6,-3.6,0)),(tank,.27,TR(X0-6.0,-7.4,0)),(tank,.25,TR(X0+6.4,3.4,0)),(tank,.22,TR(X0-6.4,4.8,0)),(vat,.22,TR(X0+4.4,-7.4,0)),(vat,.22,TR(X0-4.2,-10,0)),(mach,.10,TR(X0-2.05,-2.55,0)),(lev,.05,TR(X0+1.62,1.0,0))],w,.03)
    pour(w,X0+4.4,-7.5,8.5,7.6,.9,3); pour(w,X0-4.2,-10.1,9,8,.9,4); halo(w,[((X0+4.4,-6.6,1.8),3.4),((X0-4.2,-9.2,1.8),3.4),((X0+5.6,-1.7,3),2.6),((X0-6.0,-5.4,3),2.6)],'#ffb040',.5)
    PP={}
    for z,y,c in((13,-24,'gldQ'),(15,-24,'fcC'),(19,-24,'gldQ')):
        for x in range(-16,18): PP[(x,y,z)]=c if x%6 else 'gldP'
    for x,c in((-15,'gldQ'),(-13,'fcC'),(16,'gldQ'),(14,'fcC')):
        for y in range(-24,16): PP[(x,y,20)]=c if y%6 else 'gldP'
        for z in range(0,20): PP[(x,-22+abs(x)%5,z)]=c if z%6 else 'gldP'
    emit(w,PP,.5,(.25,0,0),near=nof,nm='pipe'); 
    geartree(w,[((X0-6.6,-12.6,5.6),180,15,.17,70,('gldQ','fcC')),((X0-2.9,-12.7,8.4),180,11,.17,-96,('gldP','npC')),((X0+6.4,-12.6,6.0),180,16,.17,-66,('gldQ','npA')),((X0+2.6,-12.7,8.9),180,10,.17,104,('gldP','fcC')),((X0+7.9,-1.0,5.6),90,14,.17,80,('gldQ','npA')),((X0+7.9,3.4,7.2),90,10,.17,-112,('gldP','npC')),((X0-7.9,-2.2,5.4),-90,14,.17,-80,('gldQ','npA')),((X0-7.9,2.4,7.0),-90,10,.17,112,('gldP','fcC')),((X0-2.3,-2.55,2.98),180,5,.07,150,('gldP','npA'))],T0,T9)
    for a,b in(((-7,-11,8.6),(7,-11,8.6)),((-7,-6,9.4),(7,-6,9.4)),((-7,-1.7,9.7),(7,-1.7,9.7))): lampstring(w,(X0+a[0],a[1],a[2]),(X0+b[0],b[1],b[2]),1.3,('#ffd070','#ff8a5a','#ffd070'),14,.22)
    for x,y,z,e,c in((-3,4,5,300,'#fff0d8'),(4,3,4,240,'#ffd8a0'),(0,-7,6,420,'#ffb860'),(0,-1,6.5,160,'#ffe0b0')): lamp(w,(X0+x,y,z),c,e,.8)
    orbs(w,('#ffd070','#ffb040','#fff0c0'),70,(X0-6,X0+6,-11,4,.4,7),.05,.7,.5,7,.5,711); fall(w,('#ffc23c','#ffe08a','#fff2c0'),300,(X0-6,X0+6,-11,4,0,8),(.1,.1,-.9),.06,.4,3.0,'box',1.3,712,1.0)
def machineS():
    """polishing machine, 0.13 m cells, looks to +y"""
    S={}; X=10
    for x in range(-X,X+1):
        for z in range(0,26):
            for y in(-6,5):
                b='gldP' if x in(-X,X) or z in(0,25) else 'fcC' if z<4 else 'npC' if z<18 else 'fcC'
                if y==5 and 9<=z<=16 and abs(x)<9: b='nsC' if 10<=z<=15 and abs(x)<8 else 'gldP'
                S[(x,y,z)]=b
        for y in range(-5,5): S[(x,y,25)]='fcC'
    for y in range(-6,6):
        for z in range(26): S[(-X,y,z)]=S[(X,y,z)]='fcC' if y not in(-6,5) else 'gldP'
    for x in(-7,-5,-3): S[(x,6,6)]='lampbox'; S[(x+10,6,6)]='npA'
    for x in range(-6,7):
        for z in range(18,24): 
            if (x/6)**2+((z-20.5)/3)**2<=1: S[(x,6,z)]='gldP' if (x/6)**2+((z-20.5)/3)**2>.55 else 'eyew'
    lathe([2.4]*12+[3.2,3.2],lambda z,d,th:'fcC' if z%4 else 'gldP',S,5,-1,26); return S
def leverS_():
    """box with a slot, for the big lever. 0.05 m cells"""
    S={}
    for x in range(-5,6):
        for y in range(-7,8):
            for z in range(17): 
                if x in(-5,5) or y in(-7,7) or z==16: S[(x,y,z)]='gldP' if (x in(-5,5) and y in(-7,7)) or z in(0,16) else 'fcC'
    for y in range(-4,5): S[(0,y,16)]='nsC'
    return S
def goldpour(w,x,y,z1,z0,ta,tb,wd=.34,Y=None):
    """stream of melted gold between ta and tb: falls from z1 to z0"""
    rr=random.Random(4); its=[((x+rr.uniform(-wd/2,wd/2),y+rr.uniform(-wd/3,wd/3),(z0+z1)/2),(rr.uniform(.06,.14),rr.uniform(.06,.14),z1-z0)) for _ in range(9)]
    for k,(c,e) in enumerate((('#ffb62e',.9),('#ffd870',1.3),('#ff9a1c',.8))):
        o=cubes([((p[0]-x,p[1]-y,p[2]-z1),s_) for i,(p,s_) in enumerate(its) if i%3==k],plainmat('gpr'+c,c,e,.25),None,'gpour'); o.visible_shadow=False; show(o,ta,tb+.22)
        for t,zz,sc in((ta,z1,.02),(ta+.16,z1,1),(tb,z1,1),(tb+.2,z0+.02,.02)): o.delta_location=(0,0,0); o.location=(x,y,zz if t<tb+.1 else z0); o.scale=(1,1,sc); o.keyframe_insert('location',index=2,frame=t*FPS); o.keyframe_insert('scale',frame=t*FPS)
        for f in range(int(ta*FPS)-1,int((tb+.25)*FPS)+2): o.location[1]=Y(f/FPS) if Y else y; o.keyframe_insert('location',index=1,frame=f)
def bucketS():
    S=lathe([4.2+.24*k for k in range(11)],lambda z,d,th:'gldP' if z in(0,1,9,10) else 'fcC')
    for a,b in cellround(5.8): S[(a,b,9)]='waxhot'
    return S
# ---------------------------------------------------------------- 3. the land stitched like a phulkari
def hh(x,y):
    """height of the stitched hills in half-metre cells"""
    d=math.hypot(x-1,y*1.0); 
    if d<11: return 0
    k=(d-11)*.30*(1+.55*sin(x*.21+1.0)*cos(y*.17)); return max(0,min(24,int(k)))
def stitch(x,y,pal):
    d=abs((x+4)%10-5)+abs((y+4)%10-5)
    if d==0: return pal[5]
    if d==1: return pal[4]
    if d==2: return pal[2]
    if d==3: return pal[3]
    if d in(5,6): return pal[0]
    if d>=9: return pal[4] if d==10 else pal[2]
    return pal[1] if d in(4,8) else pal[0]
PPA=('phC','phI','phB','phD','phE','phA'); PPB=('kohA','kohB','kohB','kohA','sdG','kohB'); PPC=('phF','phJ','phD','phC','phE','phA')
def tasselT(p,h=11,R=6,r_=1):
    """round tree of thread: bands of stitches, long tassels all round"""
    S=lathe([2.2]+[1.3]*(h-1),lambda z,d,th:p[4] if z%3==0 else p[0]); q=h+R-1
    def b(x,y,z): k=(int((math.atan2(y,x)/tau+1)*16)+z)%4; return p[3] if (z-q)%4==0 else p[2] if k==0 else p[1] if k==1 else p[0]
    T={}; ell(T,(0,0,q),(R,R,R*.92),b); S.update({k:v for k,v in T.items() if ((k[0]/R)**2+(k[1]/R)**2+((k[2]-q)/(R*.92))**2)>.55})
    for i in range(12):
        a=i/12*tau; x,y=int(round((R-.6)*cos(a))),int(round((R-.6)*sin(a))); n=4+i%3
        for z in range(n): S[(x,y,q-2-z)]=p[4] if z==0 else p[(3,2,5)[i%3]]
    return S
def spoolS(c,d='timw'):
    P=[6,6]+[4.8]*10+[6,6]; return lathe(P,lambda z,q,th:('waln' if q<5 else 'pinew') if z in(0,1,12,13) else c if (z+int(th*3))%2 else c)
def needleS(h=70):
    S={}
    for z in range(h):
        for a,b in cellround(1.6 if 6<z<h-12 else .9 if z<=6 else 1.9 if z<h-2 else 1.0):
            if h-11<z<h-3 and a==0: continue
            S[(a,b,z)]='mirror' if (a+b)%2 else 'sdG'
    return S
BK_=[k for k in ('pink','gold','white') if k in PET]; BK_=(BK_+list(PET))[:3]
def stitchland(w,HS):
    """HS: the three faces of the land (threads, black kohl, flowers): three worlds that flip into each other"""
    PS=(PPA,PPB,PPC); FC=('#d83a78','#1c1628','#2a9a58')
    for k,W_ in enumerate(HS):
        p=PS[k]; r=random.Random(3); G_={}
        for x in range(-38,41):
            for y in range(-62,17):
                h=hh(x,y); b=stitch(x,y,p)
                if k==2 and h==0 and (x*7+y*13)%17==0: b='phE'
                G_[(x,y,h-1)]=b
                lo=min(hh(x+a,y+c) for a,c in((1,0),(-1,0),(0,1),(0,-1)))
                for z in range(lo,h-1): G_[(x,y,z)]=p[1] if (h-z)%2 else p[2]
        emit(W_,G_,.5,(.25,0,0),near=nof,nm='land'); slabk(W_,-120,120,-140,60,-.55,FC[k],.10)
        q=[tasselT(p),tasselT((p[2],p[3],p[0],p[4],p[5],p[1]),13,7),tasselT((p[3],p[2],p[1],p[0],p[4],p[5]),9,5)]; M=[]
        for i,(x,y,s_) in enumerate(((-4.3,-3.0,.20),(4.5,-3.6,.21),(-6.6,-7.5,.27),(6.9,-8.5,.28),(-3.0,-9.0,.24),(3.0,-10.5,.25),(-10,-13,.36),(10.6,-14,.38),(-7,2.0,.24),(7.2,1.6,.24),(1.6,-16,.36),(-15,-6,.4),(16,-6,.42),(-6,-20,.44),(8,-22,.46))):
            M.append((q[i%3],s_,TR(PX+x,y,hh(int((PX+x)*2),int(y*2))*.5-.05)@RZ(i)))
        multiw('ttree',M,W_,.05)
        if k==2:
            fl=[]; cs=('poppy','tulip','dandelion','daisy','cornflower','tulip')
            FL_={}
            for x in range(-26,29):
                for y in range(-34,9):
                    if math.hypot(x-1,y)<3.2 or r.random()>.42: continue
                    FL_[(x,y,hh(x,y))]=cs[r.randrange(6)]
            emit(W_,FL_,.5,(.25,0,0),near=nof,em=.34,nm='flow')
            blooms(W_,[((PX+x,y,z),.10,c,W_.tin+.05+.03*i,.9) for i,(x,y,z,c) in enumerate(((-2.6,-1.6,1.0,BK_[0]),(2.7,-1.9,1.2,BK_[1]),(-3.6,-4.6,1.9,BK_[2]),(3.9,-5.2,2.1,BK_[0]),(-1.6,-6.6,1.7,BK_[1]),(2.0,-7.2,1.9,BK_[2])))])
    # things that stay: a sun of thread, spools, a needle with its thread, kites of cloth
    Q={}
    for a,b in cellround(17):
        d=math.hypot(a,b); k=int((math.atan2(b,a)/tau+1)*24)
        Q[(a,0,b)]='phE' if d<2 else 'phD' if d<5 else ('phB' if k%2 else 'phC') if d<8 else 'phE' if d<9 else 'phD' if d<13 and k%2 else 'phB' if d<13 else 'phC' if d<14 else ('phD' if k%3 else None)
        if Q[(a,0,b)] is None: del Q[(a,0,b)]
    o=noshadow(prop(w,Q,.62,(PX-7.5,-46,20),0,.55,'tsun')); halo(w,[((PX-7.5,-45,20.2),40)],'#ffb060',.42,1.6,.05,near_=20)
    SPS=[spoolS(c) for c in('phA','phH','phD','phF','phG')]; M=[(SPS[i%5],s_,TR(PX+x,y,hh(int((PX+x)*2),int(y*2))*.5)@RZ(i)@(RX(0) if i%3 else TR(0,0,1.2)@RX(1.57))) for i,(x,y,s_) in enumerate(((-5.6,-4.8,.17),(5.8,-5.8,.18),(-9.2,-9.6,.24),(9.0,-11,.26),(-1.8,-13,.28),(-12,-18,.4),(13,-19,.42)))]
    M+=[(needleS(),.16,TR(PX+5.4,-13,2.0)@RY(.30)@RX(-.1))]; multiw('spool',M,w,.04)
    puffs(w,[(PX+x,y,z,s_,i%6,.3) for i,(x,y,z,s_) in enumerate(((-18,-40,24,1.1),(17,-42,27,1.2),(26,-24,20,1.0),(-28,-18,22,1.0)))],('puffa','puffb','sadcl'),.10)
    lamp(w,(PX-3,4,5),'#ffe6d0',320,.8); lamp(w,(PX+4,2,4),'#ffc8d8',240,.8)
def skyjar(w,t0,tk,te):
    """the giant bottle in the sky: tips over at tk, black kohl runs out until te. Gives the empty"""
    e=empty('sjar'); S=surmeS('sdF','sdE'); S={k:v for k,v in S.items() if k[2]<38}; kid(noshadow(solo(S,.17,(-.085,-.085,-3.4),.12,'sjar',t0,w.tout-.5/FPS)),e); gemof(.17,t0,w.tout-.5/FPS,e); [setattr(o,'location',(0,0,-3.4)) for o in e.children if o.name.startswith('gem')]
    anim(e,lambda t:((PX+2.6-.5*sm(t,tk-.5,tk),-5.4,8.6+.12*sin(t*3)),(6*sin(t*2),-118*sm(t,tk-.42,tk-.02),14)),t0,w.tout+.6,True); return e
def kohlpour(x,y,z1,z0,ta,tb,wd=2.6):
    """wide black stream with sparkles"""
    rr=random.Random(6); n=int(wd*9); its=[((x-wd/2+wd*(i+.5)/n,y+rr.uniform(-.12,.12),0),(wd/n*1.05,.3+rr.uniform(0,.2),z1-z0)) for i in range(n)]
    for k,(c,e) in enumerate((('#15101e',.02),('#221a34',.05),('#3a2c5c',.12))):
        o=cubes([((p[0],p[1],-(z1-z0)/2),s_) for i,(p,s_) in enumerate(its) if (i*7)%3==k],plainmat('kpr'+c,c,e,.25),None,'kpour'); o.visible_shadow=False; show(o,ta,tb+.3)
        for t,zz,sc in((ta,z1,.02),(ta+.17,z1,1),(tb,z1,1),(tb+.28,z0+.02,.02)): o.location=(0,0,zz if t<tb+.1 else z0); o.scale=(1,1,sc); o.keyframe_insert('location',frame=t*FPS); o.keyframe_insert('scale',frame=t*FPS)
def clothS(nx,ny,sag=0):
    """her chunni, two layers: stitched on top, a night full of stars below"""
    S={}; r=random.Random(8)
    for a in range(-nx,nx+1):
        for b in range(-ny,ny+1):
            z=int(round(-sag*(a/nx)**2+1.2*sin(b*.35))); ed=abs(a)==nx or abs(b)==ny
            S[(a,b,z+1)]='gilt' if ed else ('phB' if (a+b)%2 else 'phD') if abs(a)>nx-3 or abs(b)>ny-3 else bagh(a,b); q=r.random(); S[(a,b,z)]='gilt' if ed else 'shine' if q<.022 else 'phE' if q<.05 else 'navy_wool'
    return S
# ---------------------------------------------------------------- 4. the scaffold on the moon
MOC=V3((PX,-6.6,3.0)); MOR=16; MOS=.31
def moonyard(w,wd):
    """wd: world of the dust, that leaves when he has wiped it off"""
    r=random.Random(12); M,D={},{}
    for a in range(-MOR-2,MOR+3):
        for b in range(-4,MOR+3):
            for c in range(-MOR-2,MOR+3):
                d=math.sqrt(a*a+b*b+c*c)
                if MOR-1.4<d<=MOR+.35: M[(a,b,c)]='moond' if nz(a+c*.7,b+c*.3,.24,3)>.20 else 'moonb'
                elif MOR+.35<d<=MOR+1.35 and b>1: D[(a,b,c)]='mnD' if nz(a,c,.4,5)>-.25 else 'clfB'
    org=tuple(MOC-V3((MOS/2,)*3)); noshadow(emit(w,M,MOS,org,near=nof,em=.62,nm='moon')); noshadow(emit(wd,D,MOS,org,near=nof,em=.20,nm='dust'))
    halo(w,[(tuple(MOC-V3((0,3.0,0))),19)],'#d8e4ff',.50,1.4,.05,near_=9)
    B={}                                                                         # bamboo: 0.125 m cells, x from PX
    def pole(x0,y0,z0,x1,y1,z1):
        n=int(max(abs(x1-x0),abs(y1-y0),abs(z1-z0))*8)
        for i in range(n+1):
            u=i/max(1,n); q=[int(round(v*8)) for v in(lerp(x0,x1,u),lerp(y0,y1,u),lerp(z0,z1,u))]
            for d in((0,0,0),(1,0,0),(0,1,0)): B[(q[0]+d[0],q[1]+d[1],q[2]+d[2])]='gldQ' if i%9==0 else 'bmb'
    for x in(-5.6,-3.0,3.0,5.6):
        for y in(-1.5,2.4): 
            if y>0 and abs(x)<4: pole(x,y,-16,x,y,-.1)
            else: pole(x,y,-16,x,y,7.0)
    for z in(3.6,6.4): pole(-6.4,-1.5,z,-2.6,-1.5,z); pole(2.6,-1.5,z,6.4,-1.5,z)
    for z in(-3.2,-6.4,-9.6,-13): pole(-6.4,-1.5,z,6.4,-1.5,z); pole(-6.4,2.4,z,6.4,2.4,z)
    for x in(-5.6,5.6): pole(x,-1.5,0,x,2.4,3.4); pole(x,-1.5,3.6,x,2.4,3.6)
    for z in range(-14,3,3): pole(-5.6,2.4,z,-3.0,2.4,z+2.6); pole(5.6,2.4,z,3.0,2.4,z+2.6)
    for x in range(-52,53):
        for y in range(-13,21): B[(x,y,-1)]=('bmb','oak_planks','bmb','spruce_planks')[(x//4)%4] if x%4 else 'waln'
        for y in(-14,21): B[(x,y,-1)]='bmb'; B[(x,y,-2)]='bmb'
    emit(w,B,.125,(PX,0,0),near=nof,nm='bamb')
    for x in(-5.6,-3.0,3.0,5.6): 
        for z in(3.6,6.4): cubes([((PX+x+.06,-1.44,z+.06),(.34,.34,.34))],plainmat('rope','#d83a3a',.12),w,'rope')
    bk=lathe([4,4.4,4.8,5.2,5.6,6],lambda z,d,th:'gldP' if z in(0,5) else 'npC')
    for a,b in cellround(5): bk[(a,b,5)]='foam' if (a*b)%3 else 'shine'; 
    for a,b in cellround(3.4): bk[(a,b,6)]='foam'
    multi('bkt',[(bk,.05,TR(PX+1.9,.5,0)),(bk,.05,TR(PX-2.3,.7,0)),(bk,.045,TR(PX-2.75,.35,0))],w,.1)
    for sg in(-1,1): lampstring(w,(PX+sg*5.6,2.3,3.5),(PX+sg*3.0,-1.4,6.3),.5,('#ffb050','#ff7a5a','#ffd890'),8,.18)
    # the old town far below
    Z=-34; S={}; crowdcity(S,random.Random(4),[NIGHT,JHA,FEST,FEST2],-110,112,-190,60,64); emit(w,S,.5,(0,0,Z),near=nof,nm='town'); slabk(w,-160,160,-220,90,Z-.2,'#141c4a',.10); pts=[((PX+r.uniform(-50,50),r.uniform(-90,26),Z+r.uniform(2,12)),r.uniform(1.4,3.0)) for _ in range(150)]
    o=cubes([(p,(.5,.5,.5)) for p,_ in pts],plainmat('twl','#ffc060',5,fog=False),w,'twl'); o.visible_shadow=False; halo(w,pts,'#ffb050',.5)
    puffs(w,[(PX+x,y,z,s_,i%6,.4) for i,(x,y,z,s_) in enumerate(((-24,-34,-16,1.3),(22,-40,-14,1.4),(-34,-60,-6,1.6),(36,-64,-4,1.7),(0,-70,-20,1.8),(-15,-22,-22,1.0),(17,-20,-24,1.0)))],('skyb','cobwet','nightst'),.06)
    st=[((PX+r.uniform(-60,60),-r.uniform(50,80),r.uniform(-14,70)),(k,k,k)) for k in(r.uniform(.12,.34) for _ in range(420))]; o=cubes(st,plainmat('str4','#eaf0ff',4,fog=False),w,'str4'); o.visible_shadow=False
    for x,y,z,e,c in((-3,4,4,260,'#d8e4ff'),(3.5,3,3,200,'#ffe0c0')): lamp(w,(PX+x,y,z),c,e,.8)
    fall(w,('#ffffff','#cfe4ff','#ffd8f0'),80,(PX-4.5,PX+4.5,-1.6,2,0,6),(.1,.1,.8),.045,.5,1.4,'box',.8,721,1.6); orbs(w,('#e8f0ff','#a8c4ff','#ffe0a0'),60,(PX-6,PX+6,-3,3,.2,7),.06,.8,.4,8,.5,722)
def bubble(w,items,t0,t1):
    """soap bubbles: thin block shells with a bright corner. (place, radius in m, rise per second)"""
    for i,(p,R,v) in enumerate(items):
        s_=R/4; it=[((a*s_,b*s_,c*s_),(s_*.96,)*3) for a in range(-4,5) for b in range(-4,5) for c in range(-4,5) if 3.4<math.sqrt(a*a+b*b+c*c)<=4.2 and (abs(a)+abs(b)+abs(c))%2==0]; e=[((-1.6*s_,2.9*s_,2.4*s_),(s_*1.3,)*3)]
        for q,m in((it,plainmat('bub%d'%(i%3),('#bfe4ff','#ffc8ec','#c8ffe8')[i%3],.55)),(e,plainmat('bubh','#ffffff',3))):
            o=cubes(q,m,None,'bub'); o.visible_shadow=False; show(o,t0,t1); anim(o,lambda t,p=p,v=v,i=i:((p[0]+.25*sin(t*1.7+i),p[1]+.1*sin(t*1.3+i*2),p[2]+v*(t-t0)),(20*sin(t+i),0,30*t)),t0,t1,True)
# ---------------------------------------------------------------- 5. the drunk street
NSP=[PL('nsA','nsW','shutr','warmwin','warmwin','teald','tealdome',('curt','mari','curt'),'gilt','nsC'),PL('nsX','giltcarv','shutg','warmwin','warmwin','mahog','rosedome',('teald','mari','teald'),'gilt','nsB'),PL('nsB','nsW','shutb','warmwin','warmwin','bluedoor','tealdome',('mari','white','mari'),'gilt','nsA'),PL('burgst','giltcarv','shutr','warmwin','warmwin','teald','rosedome',('sunh','curt','sunh'),'gilt','nsX')]
def drunkstreet(w,t0,t1):
    r=random.Random(17); k=0
    for sg,x in((-1,-4.9),(1,5.0)):
        for y,wd,fl in((3.4,16,3),(-5.0,16,2),(-13.4,16,3),(-22,16,3)):
            H={}; haveli(H,lambda u,d,z,wd=wd:(d,u-wd//2,z) if True else None,wd,fl,NSP[k%4],random.Random(60+k),7,.8,True,.7); e=empty('swh'); kid(solo(H,.5,(0,0,0),.03,'swh',SP(w)[0],t1+.7),e); base=RZ(0 if sg<0 else pi)
            rig(e,lambda t,x=x,y=y,sg=sg,k=k,base=base:TR(PX+x,y,-.25+.12*sin(t*2.2+k))@RY(rad((7.0*sin(t*1.9+k*1.3)+sg*3)*sm(t,t0+.3,t0+1.2)*(1-sm(t,t1-.05,t1+.5))))@RX(rad(4.5*sin(t*1.6+k*2.1)*sm(t,t0+.3,t0+1.2)))@base@(TR(0,0,0)),t0,t1+.7); k+=1
            for tt,q in((t1+.02,1),(t1+.40,.01)): e.scale=(q,)*3; e.keyframe_insert('scale',frame=tt*FPS)
    seablocks(w,-.55,(PX-7,PX+7,-34,8),.5,.17,('#8a2a8c','#c83a7c','#5a1c78','#e88a3c','#a8307c'),31,.75,3.2,1.6,lambda x,y:math.hypot(x-PX,y)<1.5,False,None,.35,.16)
    D0={(a,b,-1):'nsC' if math.hypot(a,b)<5.6 else 'gilt' for a,b in cellround(6.4)}; D0.update({(a,b,z):'nsC' for a,b in cellround(6.4) for z in(-2,-3)}); noshadow(emit(w,D0,.25,(PX-.125,-.125,0),near=nof,nm='disc')); mandala(w,PX,0,1.52,.055,('#ffc84a','#d0246c','#fff0d8','#18a094'),.012,12,.22,'rng5'); slabk(w,-60,60,-90,40,-2.3,'#3a1050',.08)
    # at the end: a tower and a huge warm moon
    G={}; tower(G,0,0,0,7,30,NSP[1]); tower(G,-15,-4,0,5,22,NSP[0]); tower(G,15,-4,0,5,24,NSP[2]); e=empty('swt'); kid(noshadow(solo(G,.5,(0,0,0),.05,'swt',SP(w)[0],t1+.6)),e); rig(e,lambda t:TR(PX,-37,-1)@RY(rad(7*sin(t*1.7+1)*sm(t,t0+.3,t0+1.2))),t0,t1+.6)
    for tt,q in((t1+.02,1),(t1+.40,.01)): e.scale=(q,)*3; e.keyframe_insert('scale',frame=tt*FPS)
    glowball(w,'moon',9,1.35,MOONC,1.5,(PX+3,-74,34),'y',None,'#ffb070'); halo(w,[((PX+3,-72,34),46)],'#ff9ac0',.42,1.5,.05,near_=20)
    for y,z in((-1.5,5.2),(-5.5,5.8),(-10,6.4),(-16,7.4)): lampstring(w,(PX-4.6,y,z),(PX+4.7,y-.6,z+.3),1.1,('#ffc060','#ff6aa0','#6ae8d8'),12,.21)
    J=jhumS(); PO_=potS('terracotta','white',4); it=[J,PO_,surmeS('sdB','sdE'),J,surmeS('sdD','sdC'),PO_]
    for i,(x,y,z,s_) in enumerate(((-2.6,-2.2,2.6,.075),(2.7,-2.6,3.4,.085),(-1.8,-4.6,4.4,.03),(2.0,-5.4,2.2,.08),(3.1,-.9,1.9,.024),(-3.1,-.6,3.7,.08),(-2.9,-7,2.4,.034),(1.2,-8,5.2,.09),(-3.0,1.2,2.2,.07))):
        e=empty('drf'); kid(noshadow(solo(it[i%6],s_,(-s_/2,-s_/2,0),.16,'drf',SP(w)[0],t1+.4)),e); anim(e,lambda t,x=x,y=y,z=z,i=i:((PX+x+.35*sin(t*1.5+i),y+.2*sin(t*1.2+i*2),z+.35*sin(t*1.8+i*1.7)),(26*sin(t*1.3+i),30*sin(t*1.7+i*2),40*t+i*50)),t0,t1+.4,True)
        for tt,q in((t1+.02,1),(t1+.36,.01)): e.scale=(q,)*3; e.keyframe_insert('scale',frame=tt*FPS)
    for x,y,z,e_,c in((-3,3.4,4.4,300,'#ffd8c0'),(3.4,2.6,3.6,240,'#ff9ac8'),(0,-6,5,380,'#ffa060'),(0,-14,6,380,'#ff70b0')): lamp(w,(PX+x,y,z),c,e_,.8)
    fall(w,('#ff7aa8','#ffc84a','#fff0e4','#8af0dc'),420,(PX-5,PX+5,-12,4,0,8),(.9,.3,-.25),.13,1.0,3.0,'flower',.45,731,1.0); orbs(w,('#ffc070','#ff8ac0','#8affea'),80,(PX-5,PX+5,-14,4,.4,8),.06,1.2,.2,8,.55,732)
# ---------------------------------------------------------------- 6. his kohl shop
def MINI(k):
    """small lacquer bottle, 12-17 cells high"""
    A=('npB','lpsA','npC','npD','sdA','lpsC','sdD','npA','sdE')[k%9]; B=('gldP','sdG','gldP','lpsA','gldP','sdG')[k%6]; n=7+k%3
    return lathe([3.4,2.2]+[1.6+(2.6+.5*(k%3))*sin(pi*(q+.7)/(n+.4))**.7 for q in range(n)]+[1.3]*(3+k%3)+[2.0,1.2,.6],lambda z,d,th:'gldP' if z in(0,1,n+2) or z>n+4+k%3 else (B if z-2==n//2 else A) if z<n+2 else 'sdG')
def florS(c,d='#'):
    """flower for a bottle: stem, two leaves, six petals. Looks to +y"""
    S={(0,0,z):'stlawb' for z in range(6)}; S[(1,0,2)]=S[(2,0,3)]=S[(-1,0,3)]=S[(-2,0,4)]='stlaw'
    for a,b in cellround(3.4):
        q=math.hypot(a,b); k=(math.atan2(b,a)/tau+1)*6%1
        if q<1.2: S[(a,1,b+9)]='mari'; S[(a,2,b+9)]='sunh'
        elif q<2.4 or abs(k-.5)<.33: S[(a,1 if q<2.6 else 0,b+9)]=c
    return S
def kohlshop(w,wf):
    """wf: world of the flowers, that grow out of every bottle"""
    r=random.Random(21); S={}; H=58; X=30                                          # 0.125 m cells, x from PX
    def wall(P,n,seed):
        rr=random.Random(seed)
        for u in range(n):
            for z in range(H+4):
                b='shA' if z>1 else 'mahog'
                if 2<=z<11: b='shC' if (u%5) and (z-2)%4 else 'mahog'
                S[P(u,0,z)]=b if z<11 else ('nsC' if (z-11)%8<7 else 'teald')
                if z>=11 and (z-11)%8==0: 
                    for d in(1,2,3,4): S[P(u,d,z)]='gilt' if d==4 else 'mahog'
                if z>=11 and u%15==0:
                    for d in(1,2,3): S[P(u,d,z)]='mahog' if d<3 else 'giltcarv'
                if z>=11 and (z-11)%8>=6 and (u%15) in(1,2,13,14): 
                    if (z-11)%8==7 or u%15 in(1,14): S[P(u,3,z)]='gilt'
                if z<11 and z in(2,10): S[P(u,1,z)]='gilt'
    wall(lambda u,d,z:(u-X,-22+d,z),2*X+1,1); wall(lambda u,d,z:(-X+d,u-22,z),46,2); wall(lambda u,d,z:(X-d,u-22,z),46,3); emit(w,S,.125,(PX-.06,0,0),near=nof,nm='shelf')
    paving(w,-6,7,-5,7,lambda x,y:'shA' if (x//2)%2 else 'waln'); mandala(w,PX,.25,1.9,.055,('#ffc84a','#d0246c','#fff0d8','#18a094'),.05,12,.10,'rng6'); slabk(w,-30,30,-30,30,-.03,'#5a3a24',.05)
    C_={}                                                                        # counter, 0.1 m cells
    for x in range(-27,28):
        for z in range(0,10):
            C_[(x,3,z)]='gilt' if z in(0,8) or x%9==0 else 'mahog' if (x%9) in(1,8) or z in(1,7) else ('teald' if (x//9)%2 else 'npA') if (abs(x%9-4.5)+abs(z-4))>2 else 'mari'
            C_[(x,-3,z)]='shA'
        for y in range(-4,5): C_[(x,y,10)]='gilt' if y==4 else 'waln' if (x//3)%2 else 'walnd'
    for z in range(10): [C_.__setitem__((sg*27,y,z),'shA') for y in range(-3,4) for sg in(-1,1)]
    emit(w,C_,.1,(PX,-1.45,0),near=nof,nm='count')
    MB=[MINI(k) for k in range(18)]; FL=[florS(c) for c in('bougp','sunh','white','lpsB','iriA','npA')]; M,G_=[],[]
    def row(P,n,rz):
        for q in range(6):
            for i in range(n):
                k=r.randrange(18); s_=.043+.005*r.random(); m=P(i,q); M.append((MB[k],s_,TR(*m)@RZ(rz+r.uniform(-.2,.2)))); top=(9+k%3+3+k%3+1)*s_
                if r.random()<.86: G_.append((FL[r.randrange(6)],.044+.010*r.random(),TR(m[0],m[1],m[2]+top)@RZ(rz+r.uniform(-.4,.4))@RY(r.uniform(-.25,.25))))
    z_=lambda q:(11+8*q+1)*.125
    row(lambda i,q:(PX-3.34+i*.515,-2.40,z_(q)),14,0); row(lambda i,q:(PX-X*.125+.33,-1.9+i*.46,z_(q)),9,-pi/2); row(lambda i,q:(PX+X*.125-.38,-1.9+i*.46,z_(q)),9,pi/2)
    for i,x in enumerate((-2.4,-2.05,-1.7,1.75,2.1,2.45)): k=(i*5)%18; M.append((MB[k],.04,TR(PX+x,-1.25,1.1))); G_.append((FL[i],.04,TR(PX+x,-1.25,1.1+(13+2*(k%3))*.04)))
    multiw('minib',M,w,.06); multiw('minif',G_,wf,.22)
    BD={}                                                                        # carved shop board that hangs in front of the shelves
    for x in range(-24,25):
        for z in range(-6,7):
            e=x in(-24,24) or z in(-6,6)
            if abs(x)+abs(z)>28: continue
            BD[(x,0,z)]='gilt' if e or abs(x)+abs(z)==28 else 'shB' if abs(x)>20 else 'mahog'; BD[(x,-1,z)]='mahog'
    for x in range(-24,25,3): BD[(x,1,6)]=BD[(x,1,-6)]='lampbox' if abs(x)<23 else 'gilt'
    multiw('board',[(BD,.085,TR(PX,-1.25,3.90))],w,.06); threads(w,[((PX+x,-1.3,7),4.4) for x in(-1.6,1.6)],'#c89040',.3,.03); halo(w,[((PX+x*.085,-1.05,3.90+z*.51),.5) for x in range(-21,24,6) for z in(-1,1)],'#ffc860',.5)
    J=jhumS(); multiw('jh6',[(J,.05,TR(PX+x,y,z)) for x,y,z in((-2.5,-.7,3.9),(2.5,-.7,3.9),(-3.0,.8,4.3),(3.0,.8,4.3),(-1.4,-1.9,4.9),(1.4,-1.9,4.9))],w,.14); halo(w,[((PX+x,y,z-.6),1.3) for x,y,z in((-2.5,-.7,3.9),(2.5,-.7,3.9),(-3.0,.8,4.3),(3.0,.8,4.3))],'#ffc070',.5); threads(w,[((PX+x,y,8),z) for x,y,z in((-2.5,-.7,3.9),(2.5,-.7,3.9),(-3.0,.8,4.3),(3.0,.8,4.3),(-1.4,-1.9,4.9),(1.4,-1.9,4.9))],'#c89040',.3,.014)
    garland(w,(PX-3.6,-1.0,4.9),(PX+3.6,-1.0,4.9),.7,('#ff9a1c','#ffd23c','#ff4f8a'),.15,30); garland(w,(PX-3.7,1.6,4.6),(PX-3.6,-2.2,4.7),.5,('#ff9a1c','#ffd23c'),.15,18); garland(w,(PX+3.7,1.6,4.6),(PX+3.6,-2.2,4.7),.5,('#ff9a1c','#ffd23c'),.15,18)
    for x,y,z,e,c in((-2.5,3,3.6,150,'#ffe8d0'),(2.8,2.4,3.2,120,'#ffd8c0'),(0,-.6,4.4,110,'#ffc070'),(-2.4,-1.2,2.6,60,'#ffb060'),(2.4,-1.2,2.6,60,'#ffb060')): lamp(w,(PX+x,y,z),c,e,.6)
    fall(w,('#ff7aa8','#fff0e4','#ffc84a','#8af0dc'),200,(PX-3.4,PX+3.4,-2.2,1.6,0,5),(.15,.1,-.6),.09,.5,2.4,'petal',.42,741,1.8); orbs(w,('#ffd890','#ff9ac0'),40,(PX-3.4,PX+3.4,-2,2,.4,5),.04,.6,.2,7,.5,742)
