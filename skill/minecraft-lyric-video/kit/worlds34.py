# worlds34.py : Ik Tera. Tulip fields with a windmill, round place at dusk, dark forest, Nether court, three islands, tiny planet with four biomes, wrestling ground, giant dhol in the End. Mobs and a red dupatta that flies.
# ---- the dupatta: a long red cloth with gold edges. fn(t,s) -> place, s 0..1 along it
def dupatta(fn,t0,t1,n=30,wd=.34,ref=None,nm='dup'):
    A,B,G_=plainmat('dpA','#d80f2c',.42),plainmat('dpB','#ee2a42',.50),plainmat('dpG','#ffc02e',1.1); O=[]; prev=[None]*n
    for i in range(n):
        end=i<2 or i>=n-2; o=ns(cubes([((0,0,0),(wd,1,.012))],G_ if end else B if i%3==1 else A,None,nm)); o.rotation_mode='QUATERNION'
        g=ns(cubes([((q*wd*.46,0,0),(wd*.10,1,.018)) for q in(-1,1)]+([] if end or i%3 else [((0,0,0),(wd*.12,.34,.018))])+([((q*wd,.85*(1 if i else -1),0),(wd*.10,.7,.02)) for q in(-.42,-.21,0,.21,.42)] if i in(0,n-1) else []),G_,None,nm+'g')); g.parent=o
        for q in(o,g): show(q,t0,t1)
        O.append(o)
    rf=ref or (lambda t:V3((0,.25,1)))
    for f in range(int(t0*FPS)-1,int(t1*FPS)+2):
        t=max(t0,min(t1,f/FPS)); P=[V3(fn(t,i/n)) for i in range(n+1)]; R=rf(t)
        for i,o in enumerate(O):
            d=P[i+1]-P[i]; L=max(.004,d.length); d=d/L; x=d.cross(R); x=x.normalized() if x.length>.08 else V3((1,0,0)); y=x.cross(d); tw=.42*sin(i*.42-t*5.0); x2=x*cos(tw)+y*sin(tw); q=Matrix((x2,d,x2.cross(d))).transposed().to_quaternion()
            if prev[i] is not None and q.dot(prev[i])<0: q.negate()
            prev[i]=q; o.location=(P[i]+P[i+1])/2; o.scale=(1,L*1.10,1); o.rotation_quaternion=q; [o.keyframe_insert(k,frame=f) for k in('location','scale','rotation_quaternion')]
    return O
def curve34(K):          # smooth line through points K; u 0..1
    K=[V3(k) for k in K]; n=len(K)-1
    def f(u):
        u=max(0,min(.9999,u))*n; i=int(u); v=u-i; a,b,c,d=K[max(0,i-1)],K[i],K[i+1],K[min(n,i+2)]; return .5*((2*b)+(c-a)*v+(2*a-5*b+4*c-d)*v*v+(3*b-a-3*c+d)*v**3)
    return f
DRAPE=curve34([(-.21,-.20,.62),(-.21,-.215,.95),(-.215,-.17,1.30),(-.17,.05,1.425),(0,.19,1.40),(.17,.05,1.425),(.215,-.17,1.30),(.21,-.215,.95),(.21,-.20,.62)])     # how it lies round her neck, measured from her feet
# ---- mobs that pester her. act(t) -> dict(p,yaw,rx,ry,aL,aR,w,head,sc)
_mz=lambda *c:(lambda x,y,z:c[(x*7+y*13+z*5+(x*z)%3)%len(c)])
def mobskin(kind):
    if kind=='zombie':
        S_=_mz('#4f8a45','#5c9a50','#447a3c','#54924a'); face=lambda x,y,z:('#101410' if z==3 and x in(1,2,5,6) else '#3a6a34' if z==2 and x in(3,4) else '#35602f' if z==1 and 2<=x<=5 else S_(x,y,z)) if y==0 else S_(x,y,z)
        return face,_mz('#1f9aa0','#188088','#23a6ac'),lambda x,y,z:S_(x,y,z) if z<7 else '#1b8c94',lambda x,y,z:'#4a4a4a' if z<2 else _mz('#3a3a94','#32327e','#40409c')(x,y,z)
    if kind=='skeleton':
        S_=_mz('#d2d2ca','#c2c2ba','#dcdcd4','#b6b6ae'); face=lambda x,y,z:('#20201f' if z==3 and x in(1,2,5,6) else '#55554f' if z==2 and x in(3,4) else '#6a6a64' if z==1 and 1<=x<=6 and x%2 else S_(x,y,z)) if y==0 else S_(x,y,z)
        return face,lambda x,y,z:'#4a4a46' if z%3==1 and x not in(3,4) and z>2 else S_(x,y,z),S_,S_
    G=_mz('#58b84c','#7ad06a','#3f9a3a','#a0e08c','#4aa844'); M={(1,5),(2,5),(5,5),(6,5),(1,4),(2,4),(5,4),(6,4),(3,3),(4,3),(2,2),(3,2),(4,2),(5,2),(2,1),(3,1),(4,1),(5,1),(2,0),(5,0)}
    return (lambda x,y,z:'#0c120c' if y==0 and (x,z) in M else G(x,y,z)),G,G,G
def mob34(kind,act,t0,t1,s_=1.0,eyes=None,shades=False,rose=False):
    fc,bd,ar,lg=mobskin(kind); e=empty('mob'+kind); O=[]
    def j(par,loc): o=empty('mbj'); o.parent=par; o.location=[k*PXS for k in loc]; return o
    mid=j(e,(0,0,16)); root=j(mid,(0,0,-16)); cr=kind=='creeper'; thin=2 if kind=='skeleton' else 4
    def add(V,org,par,sc=1): o=skinbox('mob',V,org,par,(0,0,0),sc,.03); show(o,t0,t1); O.append(o)
    hz=18 if cr else 24; hd=j(root,(0,0,hz)); add(fill(8,8,0,8,fc),(4,4,0),hd); add(fill(8,4,0,12,bd),(4,2,0),j(root,(0,0,6 if cr else 12)))
    if cr: L=[j(root,(x,y,6)) for x,y in((-2,-4),(2,-4),(-2,4),(2,4))]; [add(fill(4,4,0,6,lg),(2,2,6),q) for q in L]; A=[]
    else: L=[j(root,(x,0,12)) for x in(-2,2)]; [add(fill(thin,thin,0,12,lg),(thin/2,thin/2,12),q) for q in L]; A=[j(root,(sg*(4+thin/2),0,22)) for sg in(-1,1)]; [add(fill(thin,thin,0,12,ar),(thin/2,thin/2,10),q) for q in A]
    ex=lambda it,c,em,par:(lambda o:(setattr(o,'parent',par),show(o,t0,t1)))(ns(cubes([(tuple(k*PXS for k in a),tuple(k*PXS for k in b)) for a,b in it],plainmat('mb'+c+str(em),c,em,fog=False),None,'mobx')))
    ez=5 if cr else 3.5
    if eyes: ex([((sg*2,-4.12,ez),(2,.3,1.0 if not cr else 2)) for sg in(-1,1)],eyes,7.0,hd)
    if shades: ex([((sg*2.05,-4.5,ez+.1),(3.0,.7,2.1)) for sg in(-1,1)]+[((0,-4.4,ez+.7),(8.4,.5,.6))]+[((sg*4.2,-1.5,ez+.7),(.4,5.5,.6)) for sg in(-1,1)],'#0b0b12',.02,hd); ex([((sg*2.05-.8,-4.92,ez+.6),(.8,.1,.5)) for sg in(-1,1)],'#9ad8ff',2.0,hd)
    if rose:
        R_=[((0,0,k),(.7,.7,1)) for k in range(0,8)]; h=A[1] if A else root; q=j(h,(0,-1.5,-10) if A else (0,-5.2,8)); q.rotation_euler[0]=rad(78 if A else 0); ex(R_+[((1,0,4),(1.6,.5,.7))],'#2f9a3a',.3,q); ex([((0,0,8.6),(3,3,2)),((0,0,10),(2,2,1.6)),((1.6,0,9),(1,2,1.6)),((-1.6,0,9),(1,2,1.6)),((0,-1.6,9),(2,1,1.6))],'#ff2448',1.1,q)
    for f in range(int(t0*FPS)-1,int(t1*FPS)+2):
        t=max(t0,min(t1,f/FPS)); a=act(t); e.location=a['p']; e.rotation_euler=(0,0,rad(a.get('yaw',0))); k=s_*a.get('sc',1); e.scale=(k,)*3; mid.rotation_euler=(rad(a.get('rx',0)),rad(a.get('ry',0)),0); hd.rotation_euler=[rad(q) for q in a.get('head',(0,0,0))]; w=a.get('w',0)
        for o,ks in((e,('location','rotation_euler','scale')),(mid,('rotation_euler',)),(hd,('rotation_euler',))): [o.keyframe_insert(q,frame=f) for q in ks]
        for i,o in enumerate(L): o.rotation_euler=(rad(w*(1 if i in(0,3) else -1)),0,0); o.keyframe_insert('rotation_euler',frame=f)
        for o,q in zip(A,(a.get('aL',-80),a.get('aR',-80))): o.rotation_euler=(rad(q),0,0); o.keyframe_insert('rotation_euler',frame=f)
    return e
def moving34(S,size,P,t0,t1,em=.1,nm='mov',shadow=True):
    """blocks that go along P(t) -> (x,y,z,yaw)"""
    e=empty(nm); O=kid(solo(S,size,(-size/2,-size/2,0),em,nm,t0,t1),e)
    for o in O: o.visible_shadow=shadow
    for f in range(int(t0*FPS)-1,int(t1*FPS)+2): p=P(max(t0,min(t1,f/FPS))); e.location=p[:3]; e.rotation_euler=(rad(p[4]) if len(p)>4 else 0,0,rad(p[3])); [e.keyframe_insert(k,frame=f) for k in('location','rotation_euler')]
    return e
def duck34(c='white'): S={}; put3(S,-1,1,-2,2,1,3,c); put3(S,-1,1,-3,-2,4,6,c); S[(0,3,3)]=S[(0,3,4)]=c; [S.__setitem__((x,-4,4),'gilt') for x in(-1,0,1)]; [S.__setitem__((x,-3,5),'inkb') for x in(-1,1)]; [S.__setitem__((x,0,0),'gilt') for x in(-1,1)]; return S
# ---- round flower of small blocks: hub of the sails and top of the parasol
def ros34(R=15,c=('curt','ivory','gilt','teal_wool'),ax='z'):
    S={}
    for a,b in cellround(R):
        d=math.hypot(a,b); k=abs(cos(4*math.atan2(b,a))); b_=c[2] if d<2.2 or d>R-1.2 else c[0] if d<4.2 or d>R-2.6 else c[0] if d<4.5+(R-7.5)*k else c[3] if (a*a+b*b)%7==0 else c[1]; h=int((1-(d/R)**2)*3); S[(a,b,h) if ax=='z' else (a,-h,b)]=b_
    return S
HUB34=(0,20.0,17.75)          # from (PX,0,0)
TUL=('tulP','tulW','tulR','tulY','tulV')
def hill34(x,y): return 0 if y<4 else min(6,1+int((y-4)//3))
def tulipfield(w,SA,ta,tb):
    """terraced tulip stripes, two canals, a path with steps up to a windmill. SA(t): angle of the sails. ta,tb: when it is there"""
    W=w.W; r=random.Random(34); cut=w.leave=='cut'
    for x in range(-27,29):
        for y in range(-13,40):
            h=hill34(x,y); a=abs(x); can=7<=a<=8 and y<4; z0=-3 if y<4 else h-3
            if can: W[(x,y,-2)]='dirt'; continue
            for z in range(z0,h): W[(x,y,z)]='dirt'
            W[(x,y,h-1)]='path' if a<=1 else 'grass_top'
            if a==1 and y>=4 and (y-4)%3==0: W[(x,y,h-1)]='stone_bricks'
            if a<=1: continue
            if a==2: (W.__setitem__((x,y,h),'daisy') if r.random()<(.18 if -4<y<12 else .5) else None); continue
            if a==3 and -4<y<12: (W.__setitem__((x,y,h),'daisy') if r.random()<.25 else None); continue
            if a in(6,9) and y<4: (W.__setitem__((x,y,h),'tall_grass') if r.random()<.5 else None); continue
            q=(a-3)%4
            if q<3 and r.random()<.95 and not(math.hypot(x-.5,y-24)<5): W[(x,y,h)]=TUL[((a-3)//4*2+(x<0)+y//30)%5]
    for x,y,l in((-15,13,'cherry'),(17,16,'cherry'),(-23,24,'cherry'),(24,28,'oak'),(-10,30,'oak'),(13,33,'cherry')): tree(W,x,y,hill34(x,y),l,r.randint(5,8),r)
    for x in(-2,3): [W.__setitem__((x,14,z),'cherry_log') for z in range(4,9)]                       # the arch over the path
    for x in range(-3,5): W[(x,14,9)]='cherry_planks'
    emit(w); T_={}
    for k in range(27):                                                                             # the mill, half metre blocks
        q=7.4-k*.13
        for a,b in cellround(q):
            if math.hypot(a,b)>q-1.6 or k in(0,26): T_[(a,b,k)]='mhcarv' if k in(0,9,26) else 'warmwin' if k in(5,6,14,15,21,22) and (abs(a)<1.5 or abs(b)<1.5) else 'curt' if k in(10,25) else 'plaster'
    for k in range(9): [T_.__setitem__((a,b,27+k),'curt' if k%3 else 'gilt') for a,b in cellround(4.4*(1-(k/9)**1.6))]
    put3(T_,-1,1,-8,-7,0,4,'dor3'); [T_.__setitem__((a,b,10),'waln') for a,b in cellround(9.4) if math.hypot(a,b)>6]; [T_.__setitem__((a,b,11),'white') for a,b in cellround(9.4) if math.hypot(a,b)>8.5 and (a+b)%2]
    put3(T_,0,0,-7,-3,23,23,'mahog'); emit(w,T_,.5,(PX-.25,24-.25,6),near=lambda q:False,nm='mill34')
    B={}
    for dx,dz in((1,0),(0,1),(-1,0),(0,-1)):
        px,pz=(-dz,dx)
        for k in range(1,29):
            B[(dx*k,0,dz*k)]='waln'
            if k>5:
                for q in range(1,6): B[(dx*k+px*q,0,dz*k+pz*q)]='white' if (k//3)%2 else 'curt'
    H=V3((PX+HUB34[0],HUB34[1],HUB34[2])); O=solo(B,.25,(-.125,)*3,.12,'sails',ta,tb)+solo(ros34(15,ax='y'),.1,(-.05,-.35,-.05),.22,'hub',ta,tb)
    for o in O:
        o.location=H
        for f in range(int(ta*FPS)-2,int(tb*FPS)+3): o.rotation_euler=(0,rad(SA(f/FPS)),0); o.keyframe_insert('rotation_euler',index=1,frame=f)
    if not cut or ta>1:
        for o in O:
            for t,q in((ta,.01),(ta+.38,1)): o.scale=(q,)*3; o.keyframe_insert('scale',frame=t*FPS)
    q=.95 if cut else 1; water(w,-.35,-8,-6,-14,4,'#3aa0d8',.85,.03,.05,2,None,.8); water(w,-.35,7,9,-14,4,'#3aa0d8',.85,.03,.05,2,None,.8); probe(w,-.35,PX,-5,7.5,9.5)
    puffs(w,[(-26,60,24,1.6,1,.5),(24,66,30,1.9,2,.4),(4,80,40,2.2,3,.3),(-40,76,36,2.0,4,.4),(42,70,22,1.5,5,.5)],em=.25)
    butterflies(w,(('#ffffff','#ffd86a'),('#ffb0d0','#ff6aa8')),26,(-7,8,-3,14,.6,4),.22,341); fall(w,('#ff8ab8','#ffffff','#ffd24a','#e02a3c'),210,(-10,11,-6,20,0,10),(.9,.3,-.35),.10,.7,2.6,'petal',.45,342,1.6)
    orbs(w,('#fff0b0',),26,(-8,9,-3,12,.4,4),.035,.6,.12,4,.4,343)
# ---- the round place at dusk
def rounds34(w,SA):
    W={}; r=random.Random(35)
    for x in range(-54,55):
        for y in range(-54,55):
            d=math.hypot(x,y)*.5; a=math.atan2(y,x)
            if d>27: continue
            if d<2.0: b='tilrose' if (x//2+y//2)%2 else 'mhcarv'
            elif d<2.6: b='mhl'
            elif d<3.05: b='whpave'
            elif d<5.4: b='wetline' if 4.05<d<4.35 and int(a/tau*36)%3==0 else 'wetroad'
            elif d<5.9: b='mhcarv' if int(a/tau*60)%2 else 'curt'
            elif d<14: k=int(d-5.9); b=('sandst','courtb','court','sandst','cordome')[k%5] if (int(a/tau*48)+k)%6 else 'gilt' if k%2 else 'teald'
            else: b='court' if (x+y)%5 else 'courtb'
            W[(x,y,-1)]=b
            if 2.6<=d<3.05 and not(y<0 and abs(x)<3): W[(x,y,0)]=r.choice(('tulR','tulY','tulP','tulW')) if r.random()<.8 else 'tall_grass'
    emit(w,W,.5,(PX-.25,-.25,0),near=lambda q:False,nm='rnd34'); V=w.W
    wl=(('plaster','spruce_log','roofc'),('hpink','spruce_log','roofv'),('hcream','oak_log','rooft'),('hsky','spruce_log','roofo'),('hmint','oak_log','roofc'))
    for i,(x,y,wd) in enumerate(((-17,13,7),(-9,17,7),(-1,19,8),(8,17,7),(16,13,7),(-21,4,7),(20,4,7))): a_,b_,c_=wl[i%5]; house(V,x,y,0,wd,6,4+i%3,a_,b_,c_,'brickh',faces='y')
    LA=(8,40,140,172,204,240,300,336); [lamppost(V,round(6.9*cos(rad(a))),round(6.9*sin(rad(a))),0,3,'dkbark') for a in LA]
    emit(w); P=[]; COL=(('awning','white','gilt','awning'),('teal_wool','white','gilt','awning2'),('purple_wool','ivory','gilt','pink_wool'),('orange_wool','white','gilt','yellow_wool'),('blue_wool','ivory','gilt','navy_wool'),('pink_wool','white','gilt','curt'))
    for i,(x,y) in enumerate(((-8.6,3.4),(-9.0,-.6),(-8.3,-4.4),(8.4,3.6),(9.1,-.4),(8.5,-4.2),(-11.8,1.6),(11.9,1.4),(-11.6,-3.2),(11.7,-3.0),(-7.4,-12.4),(7.6,-12.6))):
        S=ros34(12,COL[i%6]); P+=[(S,.1,TR(PX+x,y,2.35)@RZ(i)),({(0,0,z):'waln' for z in range(24)},.1,TR(PX+x,y,0))]
        for k in range(5): q=r.uniform(0,tau); P.append(({(a,b,c):('barrel' if c<3 else ('melon','pumpkin','mari','lemonb','coralb')[(k+i)%5]) for a in range(-2,3) for b in range(-2,3) for c in range(4)},.13,TR(PX+x+.8*cos(q),y+.8*sin(q),0)@RZ(q)))
    multi('stalls',P,w,.10)
    cs=['#ffd27a','#ff8a5a','#ffd27a','#ff6aa8']; pts=[(PX+round(6.9*cos(rad(a))),round(6.9*sin(rad(a)))+.5,4.1) for a in LA]
    for i in(0,1,2,3,4,6,7): garland(w,pts[i],pts[(i+1)%8],.55 if i!=1 else 1.0,cs,.13)
    probe(w,.0,PX,0,6.2,6.2); wet(w,.006,PX-6,PX+6,-6,6,.30,.35,'#ffe0c8',.04)
    halo(w,[((p[0],p[1],3.6),1.5) for p in pts],'#ffb05a',.45)
    for p in(pts[0],pts[1],pts[2],pts[4],pts[7]): lamp(w,(p[0]*.86+PX*.14,p[1]*.86,3.3),'#ffb060',95,.5)
    lamp(w,(PX,-1.0,3.6),'#ffd8b0',60,.8)
    for o in kid(solo(ros34(15),.1,(-.05,-.05,0),.22,'canopy',w.tin,w.tout-HF),empty('cnp')): pass
    e=o.parent; e.location=(PX,0,2.55)
    for f in range(int(w.tin*FPS)-2,int(w.tout*FPS)+3): e.rotation_euler=(0,0,-rad(SA(f/FPS))); e.keyframe_insert('rotation_euler',index=2,frame=f)
    kid(solo({(0,0,z):'gilt' if z%6==0 else 'mahog' for z in range(26)},.1,(-.05,-.05,-2.6),.1,'cpole',w.tin,w.tout-HF),e)
    fall(w,('#ff9ac0','#ffd86a','#ffffff'),130,(-9,10,-7,10,0,9),(.4,.2,-.5),.09,.6,2.4,'petal',.5,352,1.6); orbs(w,('#ffd27a','#ff9ad0'),40,(-9,10,-6,9,1,6),.045,.6,.15,5,.5,353); stars(w,240,(PX,40,30),60,150,.5,9,2.5)
# ---- the dark oak forest
def forest34(w,eyesat=()):
    W=w.W; r=random.Random(36)
    for x in range(-24,26):
        for y in range(-10,34):
            W[(x,y,-1)]='dkgrass' if nz(x,y,.2)>-.25 else 'moss'; W[(x,y,-2)]='dirt'; near=abs(x)<=3 and -7<y<4
            if not near and r.random()<.24: W[(x,y,0)]=r.choice(('tall_grass','tall_grass','poppy','cornflower','tulV'))
            if abs(x-.5)<1.6 and y<14: W[(x,y,-1)]='dkpath' if r.random()<.8 else 'moss'; W.pop((x,y,0),None)
    T=[(-6,4),(6,6),(-9,-2),(10,0),(-6,11),(8,13),(-12,9),(13,10),(-8,17),(11,19),(-16,2),(17,5),(-15,17),(17,17),(-8,27),(12,28),(-20,10),(21,12)]
    for x,y in T:
        h=r.randint(9,12)
        for a in(0,1):
            for b in(0,1): [W.__setitem__((x+a,y+b,z),'dkbark') for z in range(h)]
        for a in range(-4,6):
            for b in range(-4,6):
                for c in range(-1,3):
                    if math.hypot(a-.5,b-.5)+abs(c-.5)*.8<4.6 and r.random()<.93 and not(abs(x+a-.5)<3 and y+b<9 and c<2) : W.setdefault((x+a,y+b,h+c),'dark_leaves')
        for q in((-1,0),(2,1),(0,-1),(1,2)): (W.setdefault((x+q[0],y+q[1],0),'dkbark') if r.random()<.6 else None)
    for x,y,h,R in((-7,9,5,3),(9,5,4,2),(-12,4,6,3),(4,17,6,3),(14,8,5,3)):                                    # giant red mushrooms
        [W.__setitem__((x,y,z),'rshrs') for z in range(h)]
        for a in range(-R,R+1):
            for b in range(-R,R+1):
                e=max(abs(a),abs(b)); 
                if abs(a)==R and abs(b)==R: continue
                for c in((h-1,h-2) if e==R else (h,)): W[(x+a,y+b,c)]='rshrc'
    for x,y in((-3,3),(4,2),(-4,-3)): W[(x,y,0)]='dkbark'; W[(x,y,1)]='lantern'
    emit(w); lamp(w,(-2.5,3.5,2.0),'#ffa850',45,.4); lamp(w,(4.5,2.5,2.0),'#ffa850',40,.4)
    halo(w,[((-2.5,3.5,1.5),1.3),((4.5,2.5,1.5),1.3),((-3.5,-2.5,1.5),1.0)],'#ffb050',.55)
    glowball(w,'moon34',15,.78,'#d9541c',.95,(PX+3.4,62,25),'y'); halo(w,[((PX+3.4,61,25),38)],'#ff9a58',.34,1.7,.03,near_=9); stars(w,420,(PX,40,30),70,170,.6,11,3)
    orbs(w,('#c8ff70','#ffe27a'),90,(-9,10,-3,14,.3,5),.035,.9,.08,6,.6,362); fall(w,('#8a5a30','#b0803a'),70,(-8,9,-4,12,0,9),(.3,.1,-.5),.10,.6,2.2,'petal',.2,363,1.6)
    raybeam(w,[((PX+2.6,30,17),(PX-1,2,0),1.6),((PX+4,30,18),(PX+4.6,6,0),1.2)],'#a8c4ff',.05,1.0) if 0 else None
    probe(w,.0,PX,-1.5,4.5,4.5); wet(w,.008,PX-3,PX+3,-6,2.4,.22,.55,'#a8c8ff',.06)
def crack34(p0,t,t1,c='#ff9a30',R=4.2,seed=1,n=9,z=.03):
    """glowing cracks that run out over the ground"""
    r=random.Random(seed); G={}
    for i in range(n):
        a=i/n*tau+r.uniform(-.25,.25); x=y=0.0; d=0
        while d<R*r.uniform(.6,1): a+=r.uniform(-.55,.55); st=.10; x+=st*cos(a); y+=st*sin(a); d=math.hypot(x,y); G.setdefault(min(7,int(d/R*8)),[]).append(((round(x/.07)*.07,round(y/.07)*.07,0),(.075*(1.5-d/R),.075*(1.5-d/R),.02)))
    for k,it in G.items(): o=ns(cubes(it,plainmat('crk'+c,c,5,fog=False),None,'crack')); o.location=(p0[0],p0[1],z); show(o,t+k*.022,t1)
# ---- the Nether court
def court34(w):
    W=w.W; r=random.Random(37)
    for x in range(-8,10):
        for y in range(-7,14):
            d=math.hypot(x-.5,y-.5+.5)
            if d<5.4 or (abs(x-.5)<2.6 and 3<y<13): W[(x,y,-1)]='gblk' if (4.3<d<5.4 or abs(abs(x-.5)-2)<.6 and y>5) and (x+y)%2 else 'pblk' if (x*2+y)%5 else 'blks'; W[(x,y,-2)]='blks'; (W.__setitem__((x,y,-3),'bslt') if (x+y)%3 else None)
    for a in range(0,360,45):
        x,y=round(5.6*cos(rad(a+22))+.0),round(5.6*sin(rad(a+22))); 
        if y>4 or y<-3: continue
        [W.__setitem__((x,y,z),'nbrk') for z in range(-1,2)]; W[(x,y,2)]='gblk'; W[(x,y,3)]='shrm'
    portalframe(W,12,0,r,-2,2,8,False)
    for x in range(-30,32):
        for y in range(-12,46):
            a=abs(x-.5); 
            if a>9+2.5*nz(x,y,.2,3) and y>-6: h=int((a-9)*.35+2*nz(x,y,.18,5)); [W.__setitem__((x,y,z),'nyl' if z==h-1 else 'nrk') for z in range(max(-5,h-3),h)] if h>-5 else None
            c=19+int(4*nz(x,y,.12,11)); W[(x,y,c)]='nrk'
            if nz(x,y,.3,14)>.47: W[(x,y,c-1)]='glowstone'
            if r.random()<.05: [W.__setitem__((x,y,c-u),'nrk') for u in range(1,r.randint(2,6))]
    for x,y,h in((-12,2,8),(12,4,9),(-13,12,11),(14,15,10),(-17,7,9),(18,9,8),(-11,22,10),(12,26,12)): z=max(-1,int((abs(x-.5)-9)*.35)); crimT(W,x,y,z,h,r,3)
    for x,y in((-7,17),(8,18),(-10,27),(10,30)): [W.__setitem__((x+a,y+b,z),'bslt') for a,b in((0,0),(1,0),(0,1),(-1,0),(0,-1)) for z in range(-6,r.randint(4,9) if (a or b) else 13)]
    emit(w); lm=flowmat('lavasea34',LAVAC,2.0,px=8,sc=.42,sp=.8,dist=1.2,flow=(0,.25,0)); sheet_('lsea34',[(-40,-22,-3.4),(42,-22,-3.4),(42,70,-3.4),(-40,70,-3.4)],lm,w)
    lf=flowmat('lavafall34',LAVAC,2.8,px=8,sc=.8,sp=.3,dist=.6,flow=(0,0,3.2)); q=[]
    for x,y,wd in((-8,19,3),(9,21,3),(-3,32,3),(5,34,2),(-19,14,2),(18,18,3)): q+=[(x,y,-3.4),(x+wd,y,-3.4),(x+wd,y,17),(x,y,17)]
    sheet_('lfall34',q,lf,w); pm=flowmat('portal34',PORTC,2.0,fog=False); sheet_('prt34',[(-1,12.5,0),(2,12.5,0),(2,12.5,7),(-1,12.5,7)],pm,w,w.tin+.36,w.tout-HF)
    probe(w,.0,PX,0,6,6.5); wet(w,.006,PX-5,PX+5,-5.5,5.5,.20,.7,'#ffd0b0',.04)
    for x,y,z,c,e_,s_ in((-7,1,-1,'#ff6a1c',330,1.4),(8,1,-1,'#ff6a1c',330,1.4),(.5,-6.4,-1.2,'#ff8a30',240,1.5),(.5,11,3,'#a050ff',240,1),(.5,-2.6,4.6,'#ffb078',95,1.2),(-8,17,3,'#ff7a20',500,1.5)): lamp(w,(x,y,z),c,e_,s_).data.specular_factor=0
    halo(w,[((PX,12,3.5),9)],'#a050ff',.38); fall(w,('#ff8a2c','#ffc040','#ff5a18'),330,(PX-9,PX+9,-6,20,-3,10),(.25,.1,1.1),.05,.5,3,'box',3.0,371,1.0)
# ---- three islands over a mirror sea
ISL34=((4.5,4.2,'desert'),(.1,2.8,'snow'),(-4.3,1.4,'jungle'))          # middle y, height, kind (4 m long each); the raft at y -9.6, height 0
def isles34(w):
    W=w.W; r=random.Random(38)
    for yc_,zc,k in ISL34:
        S={}; top,sub=(('sand','sandst'),('packed_snow','snow'),('grass_top','dirt'))[('desert','snow','jungle').index(k)]
        for x in range(-13,14):
            for y in range(-4,4):
                d=math.hypot((x+.5)/12.0,(y+.5)/4.6); n_=.12*noise.noise(V3((x*.3,y*.3,yc_)))
                if d+n_<1:
                    dp=int(2+7*max(0,1-d)**.8+2*r.random())
                    for z in range(-dp,0): S[(x,y,z)]=top if z==-1 else sub if z>-4 else 'stone'
        P=lambda x,y,z,b:S.__setitem__((x,y,z),b)
        for y in range(-4,4): [P(x,y,-1,'path' if k=='jungle' else 'sandst' if k=='desert' else 'ice') for x in(-1,0,1)]
        if k=='desert':
            for x,y,h in((-5,2,5),(5,-2,4),(8,2,6),(-8,-1,4)): [P(x,y,z,'cactus') for z in range(h)]; P(x+1,y,h-2,'cactus'); P(x+1,y,h-1,'cactus')
            [P(-7+a,1+b,c,'sandst') for c in range(4) for a in range(-3+c,4-c) for b in range(-3+c,4-c) if abs(-7+a)>3]
        elif k=='snow':
            for x,y,h in((-5,1,5),(6,1,6),(-9,0,4),(9,-1,4)):
                [P(x,y,z,'spruce_log') for z in range(h)]
                for z in range(1,h+3): q=max(0,int((h+3-z)*.55)); [P(x+a,y+b,z,'packed_snow' if z%2 else 'spruce_leaves') for a in range(-q,q+1) for b in range(-q,q+1) if abs(a)+abs(b)<=q+1 and (a or b or z>=h)]
            put3(S,4,5,-1,0,0,1,'white'); put3(S,4,5,-1,0,2,3,'white'); P(4,-2,2,'orange_wool')
        else:
            for x,y,h in((-7,1,8),(7,2,9),(-10,-1,7),(10,-1,7)):
                [P(x,y,z,'jlog') for z in range(h)]; [P(x+a,y+b,h+c,'jng_leaves') for a in range(-3,4) for b in range(-3,4) for c in range(-1,2) if math.hypot(a,b)+abs(c)<3.6]
                [P(x-1,y,z,'cvin') for z in range(2,h)]
            for _ in range(26): x,y=r.randint(-10,10),r.randint(-3,3); (S.setdefault((x,y,0),r.choice(('tall_grass','tulO','tulR','melon'))) if abs(x)>1 and (x,y,-1) in S else None)
        for sx in(-3,3):                                                                                # the gate at the front edge
            for z in range(0,8): P(sx,-4,z,{'desert':'sandcarv','snow':'icecarv','jungle':'mossst'}[k])
            P(sx,-4,-1,sub)
        for x in range(-3,4): P(x,-4,7,{'desert':'sandcarv','snow':'icecarv','jungle':'mossst'}[k])
        emit(w,S,.5,(PX-.25,yc_,zc),near=lambda q:False,nm='isl34')
    S={}
    for x in range(-3,4):
        for y in range(-4,4): S[(x,y,-1)]='oak_planks' if x%2 else 'spruce_planks'
    for x in(-3,3):
        for y in(-4,3): [S.__setitem__((x,y,z),'spruce_log') for z in range(-3,2)]; S[(x,y,2)]='lantern'
    emit(w,S,.5,(PX-.25,-9.6,0),near=lambda q:False,nm='raft34')
    for i,(x,y,z,q) in enumerate(((-22,14,7,1.0),(24,22,10,1.3),(-30,44,14,1.9),(16,52,18,1.6),(34,60,8,2.2))):                      # far floating islands
        K={}
        for a,b in cellround(6): dp=int(1+5*(1-math.hypot(a,b)/6.2)); [K.__setitem__((a,b,-c-1),'grass_top' if c==0 else 'dirt' if c<2 else 'stone') for c in range(dp)]
        tree(K,0,0,0,('cherry','oak')[i%2],5,r); tree(K,-3,2,0,'cherry',4,r); emit(w,K,q,(PX+x,y,z),near=lambda q_:False,nm='far34')
    water(w,-1.25,-70,71,-60,110,'#0aa0be',.95,.02,.04,3,None,.92); probe(w,-1.25,PX,-6,26,30)
    glowball(w,'sun34',13,.75,'#ffe6b0',3.2,(PX-9,120,17),'y'); halo(w,[((PX-9,118,17),46)],'#ffb070',.55,1.7,.03,near_=9)
    puffs(w,[(-50,96,20,2.6,1,.8),(44,104,26,3.0,2,.7),(8,120,40,3.2,3,.6),(-30,80,34,2.2,4,.9),(60,90,14,2.4,5,.8),(-64,110,10,2.6,2,.8)],em=.35)
    fall(w,('#ffffff','#ffd0a0','#ffb0c8'),150,(-10,11,-20,12,-1,12),(-.8,2.4,-.3),.09,.7,2.4,'petal',.6,382,2.0); orbs(w,('#fff2c0',),40,(-10,11,-20,8,0,8),.04,.6,.2,5,.5,383)
# ---- the tiny planet
RP34=4.6
def planet34(w,e):
    """round world with four quarters (blossom, desert, snow, Nether) and a track round it, hung on the empty e"""
    R=RP34; r=random.Random(39); c0=V3((PX,0,-R)); n=int(R/.25)+3; S={}; Q=(('lawn','lawnb','dirt'),('sand','dune','sandst'),('packed_snow','snow','ice'),('nrk','nyl','magma'))
    qd=lambda p:int(((math.degrees(math.atan2(-p.y,p.z))+45)%360)//90)
    for x in range(-n,n+1):
        for y in range(-n,n+1):
            for z in range(-n,n+1):
                p=V3((x+.5,y+.5,z+.5))*.25; d=p.length
                if d<R-.9 or d>R+.4: continue
                q=noise.noise(p*.5+V3((7,0,0))); a=abs(p.x); lim=R-.18 if a<.95 else R+(.22 if q>.15 and a>1.3 else 0); K=Q[qd(p)]
                if d<=lim: S[(x,y,z)]=(('lakeice','sandst','ice','lava')[qd(p)] if q<-.34 and a>1.2 else K[0] if q>-.05 else K[1]) if d>lim-.42 else K[2]
    kid(solo(S,.25,tuple(c0),.10,'plan34',w.tin,w.tout-HF),e); P=[]
    rd=[{(x,y,-1):('gilt' if x in(-6,6) else ('whpave','curt')[(y+3)//3%2] if x in(-5,5) else 'pinkst') for x in range(-6,7) for y in range(-3,4)} for k in range(1)]; N_=int(tau*R/.7)
    for i in range(N_): P.append((rd[0],.115,TR(*c0)@RX(i/N_*tau)@TR(0,0,R+.0)))
    put_=lambda S_,s_,ang,lat,rz=0,dz=0:P.append((S_,s_,TR(*c0)@RX(rad(ang))@RY(lat/R)@TR(0,0,R+dz-.06)@RZ(rad(rz))))
    def tr(k,h=6):
        S_={}
        [S_.__setitem__((0,0,z),k[0]) for z in range(h)]; [S_.__setitem__((a,b,h+c),k[1]) for a in range(-3,4) for b in range(-3,4) for c in range(-2,3) if math.hypot(a,b,c)<3.3 and r.random()<.95]; return S_
    CH_,CR_=tr(('cherry_log','cherry_leaves')),tr(('crim_log','cwart')); CA={**{(0,0,z):'cactus' for z in range(7)},(1,0,3):'cactus',(1,0,4):'cactus',(-1,0,4):'cactus',(-1,0,5):'cactus'}; PY={(a,b,c):'sandst' if c%2 else 'sandcarv' for c in range(6) for a in range(-6+c,7-c) for b in range(-6+c,7-c)}
    FI={**{(0,0,z):'spruce_log' for z in range(3)},**{(a,b,z):('spruce_leaves','packed_snow')[z%2] for z in range(2,10) for a in range(-3,4) for b in range(-3,4) if abs(a)+abs(b)<=max(0,(10-z)//2)}}; IG={(a,b,c):'snow' for a in range(-4,5) for b in range(-4,5) for c in range(5) if 3.2<math.hypot(a,b,c)<4.6 and not(abs(a)<2 and b<0 and c<3)}; SP={(a,b,z):'bslt' for z in range(9) for a,b in cellround(2.2-z*.22)}; HO=house34()
    K=((CH_,HO,CH_,FI and CH_),(CA,PY,CA,CA),(FI,IG,FI,FI),(CR_,SP,CR_,SP))
    def hut(a_,b_,c_):                                                             # a small lit house of the land it stands on
        S_={(x,y,z):('warmwin' if z==1 and (x+y)%2 else a_) for z in range(4) for x in range(-3,4) for y in range(-2,3) if abs(x)==3 or abs(y)==2}
        S_.update({(x,y,4+k):b_ for k in range(4) for x in range(-4+k,5-k) for y in range(-3,4) if abs(x)==4-k or k==3}); S_.update({(0,-2,0):c_,(0,-2,1):c_}); return S_
    DH,NH=hut('sandcarv','mahog','dkbark'),hut('nbrk','cwart','glowstone'); OB={**{(a,b,-1):'lakeice' for a in range(-5,6) for b in range(-4,5) if math.hypot(a/5.4,b/4.4)<1},**{(4,3,z):'cherry_log' for z in range(7)},**{(4+a,3+b,7):'dark_leaves' for a in range(-3,4) for b in range(-3,4) if a*b==0 or abs(a)==abs(b)<3}}
    K=((CH_,HO,CH_,HO),(DH,PY,DH,OB,CA),(FI,IG,FI,FI),(CR_,SP,NH,CR_)); seen=[]
    for i in range(1100):                                                           # most of them on the side the camera flies along, none on top of each other
        a=r.uniform(0,360); sg=1 if r.random()<.80 else -1; l=sg*r.uniform(1.75,5.6); q=int(((a+45)%360)//90); k=r.choice(K[q]); s_=r.uniform(.11,.16) if k in(CA,CH_,FI,CR_) else r.uniform(.13,.17); g_=.55 if k in(CA,) else .95 if k in(CH_,FI,CR_) else 1.25
        p_=V3((R*sin(l/R),-R*cos(l/R)*sin(rad(a)),R*cos(l/R)*cos(rad(a))))
        if any((p_-o_).length<(g_+h_)*.50 for o_,h_ in seen): continue
        seen.append((p_,g_)); put_(k,s_,a,l,r.choice((0,90,180,270)))
    print('INFO_planet',len(seen))
    for i in range(24): put_({**{(0,0,z):'dkbark' for z in range(7)},(0,0,7):'lantern'},.075,i*15,1.0 if i%2 else -1.0)
    kid(multi('plt34',P,None,.10),e); [show(o,w.tin,w.tout-HF) for o in e.children]
def house34():
    S={}
    for z in range(5):
        for x in range(-4,5):
            for y in range(-3,4):
                if abs(x)==4 or abs(y)==3: S[(x,y,z)]='warmwin' if z in(2,3) and (x+y)%3==0 else 'spruce_log' if abs(x)==4 and abs(y)==3 else 'plaster'
    for k in range(5): [S.__setitem__((x,y,5+k),'roofc') for x in range(-5+k,6-k) for y in range(-4,5) if abs(x)==5-k or k==4]
    return S
# ---- the wrestling ground
def arena34(w0,w1):
    """w0: a world that is always there (its blocks go into one collection, seen from above during the fall). Gives back (blocks, crowd groups)"""
    W=w0.W; r=random.Random(40)
    for x in range(-24,26):
        for y in range(-24,26):
            d=math.hypot(x-.0,y-.0)
            if d<7.6: W[(x,y,-1)]='white' if 5.4<d<6.3 else ('terracotta','mudr','terracotta','clyR')[(x*3+y*5+int(d))%4]
            elif d<8.6: W[(x,y,-1)]=W[(x,y,0)]='curt' if (x+y)%2 else 'gilt'
            elif d<17:
                k=int((d-8.6)/1.4); h=k; b=('awning','ivory','navy_wool','ivory','teal_wool','ivory')[k%6]
                if abs(x)<=2 and y>0: W[(x,y,-1)]='path'; continue
                [W.__setitem__((x,y,z),b if z==h else 'stone_bricks') for z in range(-1,h+1)]
            elif d<18.4: [W.__setitem__((x,y,z),'bricks' if z%4 else 'gilt') for z in range(-1,9)] if not(abs(x)<=2 and y>0) else None
    for x in(-4,-3,3,4): [W.__setitem__((x,9,z),'sandcarv' if z%3 else 'gilt') for z in range(-1,9)]
    for x in range(-5,6): W[(x,9,6)]=W[(x,9,7)]='curt' if x%2 else 'orange_wool'; W[(x,9,8)]='gilt'
    for x,y in((-13,-9),(13,-9),(-13,11),(13,11)):
        [W.__setitem__((x,y,z),'iron') for z in range(4,14)]; [W.__setitem__((x+a,y,14+b),'waxhot') for a in(-1,0,1) for b in(0,1,2)]
    emit(w0,W,1,(PX-.5,-.5,0),near=lambda q:False,nm='ar34'); G=[]
    IT=[[],[],[]]
    for k in range(6):
        R=9.3+k*1.4; m=int(tau*R/.95)
        for i in range(m):
            a=i/m*tau+k*.1; x,y=R*cos(a),R*sin(a)
            if (abs(x)<3.4 and y>0) or r.random()<.10: continue
            IT[r.randrange(3)].append((PX+x,y,k+1.0,math.degrees(a)-90,0))
    for g in IT: G.append(smallcrowd34(g,r))
    return G
def smallcrowd34(items,r):
    P_=[]; C_=('orange_wool','curt','teal_wool','yellow_wool','white','navy_wool','pink_wool','green_wool','ivory'); H_=('mari','curt','teal_wool','inkb','waln','pink_wool','yellow_wool'); V=[]
    for i in range(26):
        S={}; c=r.choice(C_); h=r.choice(H_); put3(S,-2,1,-1,0,0,4,c); put3(S,-3,-3,-1,0,(3 if i%2 else 0),(8 if i%2 else 4),c); put3(S,2,2,-1,0,(3 if i%3 else 0),(8 if i%3 else 4),c); put3(S,-2,1,-2,1,5,8,'nrst'); put3(S,-2,1,-2,1,9,9,h); (put3(S,-1,0,-1,0,10,10,h) if i%2 else None); [S.__setitem__((x,-2,7),'inkb') for x in(-2,1)]; V.append(S)
    for i,(x,y,z,yaw,_) in enumerate(items): P_.append((V[i%26],.115,TR(x,y,z)@RZ(rad(yaw))))
    return multi('crowd34',P_,None,.10)
# ---- the giant dhol in the End
RD34=6.6
def drum34(w):
    W={}; r=random.Random(41); R=RD34
    for x in range(-18,19):
        for y in range(-18,19):
            d=math.hypot(x,y)*.5
            if d<=R: W[(x,y,-1)]='ivory'
            elif d<=R+.55: W[(x,y,-1)]=W[(x,y,0)]='gilt'; W[(x,y,-2)]='gilt'
            elif d<=R+.95: W[(x,y,-1)]=W[(x,y,-2)]='giltcarv'
            for z in range(-34,-2):
                q=R+2.6*(1-((z+18)/16)**2)
                if q-.6<d<=q+.05: a=int(math.atan2(y,x)/tau*28); zz=(z+(a%2)*8)%16; W[(x,y,z)]='gilt' if abs(zz-8)<2 and False else 'ivory' if (int(math.atan2(y,x)/tau*112)+ (z if a%2 else -z))%8==0 else 'curt' if z%9 else 'gilt'
    emit(w,W,.5,(PX-.25,-.25,0),near=lambda q:False,nm='dr34'); V=w.W
    for i in range(16):                                                                                                       # End islands and pillars round it
        a=i/16*tau+.2; q=r.uniform(20,44); x,y,z=int(q*cos(a)),int(q*sin(a)),r.randint(-12,3); n=r.randint(3,7)
        for u,v in cellround(n): [V.__setitem__((x+u,y+v,z-c),'ends') for c in range(int(1+4*(1-math.hypot(u,v)/(n+.3))))]
        if i%3==0: chorus(V,x,y,z+1,r)
        if i%3==1: [V.__setitem__((x+u,y+v,z+c),'obsid') for u,v in cellround(1.6) for c in range(1,r.randint(9,15))]; V[(x,y,z+15)]='amth'
    emit(w,near=lambda q:False); probe(w,.0,PX,0,6.6,6.6); wet(w,.006,PX-5.6,PX+5.6,-5.6,5.6,.10,.42,'#ffe8ff',.05)
    stars(w,620,(PX,10,10),70,170,.42,13,3.6); [rework(o,w.tin,w.tout+.10) for o in(skypic(w,'neb_violet.png',(PX+20,120,40),120,(PX,0,0),1.2),skypic(w,'galaxy.png',(PX-44,110,62),70,(PX,0,0),1.4)) if o]
    fall(w,('#d08aff','#ff8ad8','#8ad0ff'),160,(-9,10,-8,14,-3,10),(.1,.1,.8),.05,.7,3,'box',3.2,411,1.2)
    for x,y,z,c,e_,s_ in((-6,-4,4,'#ff8ad0',170,1.2),(7,-3,4,'#8aa8ff',170,1.2),(.5,-4,6,'#ffe6c8',170,1.4),(.5,9,5,'#c07aff',300,1.6)): lamp(w,(x,y,z),c,e_,s_).data.specular_factor=.2
def dholfloat(w,P,s_,t0,t1):
    for i,(x,y,z,rz) in enumerate(P): moving34(dhol32('curt' if i%2 else 'mahog'),s_,lambda t,x=x,y=y,z=z,rz=rz,i=i:(PX+x,y,z+.25*sin(t*3+i)+.35*max(bump(t,q,.16) for q in(18.07,18.69,19.37)),rz+20*sin(t*1.4+i),12*sin(t*2+i)),t0,t1,.15,'dfl',False)
