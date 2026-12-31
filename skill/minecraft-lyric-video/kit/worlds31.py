# ================= made for Headliner: film premiere, stronghold hall of paintings, village seen from the sky, sea trench, mushroom roller coaster, two cities one upside down, nonsense meadow, dark lounge with one lamp, big stage, dawn lake. Load after worlds30.py =================
GLOWB.update({'mrqe':.95,'seal':1.5,'xpgr':1.1,'whtt':.05,'thea':.10,'theb':.06,'pt0':.42,'pt1':.42,'pt2':.42,'pt3':.42,'pt4':.42,'pt5':.42,'wpap':.02,'thru':.05,'nrwh':.03,'mycl':.05})
nof31=lambda q:False
def movehalo(w,P,s_,c,k,t0,t1,nm='mh',size=None,near_=.05):
    """soft light that follows a place, only from t0 to t1 (the older one was visible from the start of its world)"""
    o=halo(w,[((0,0,0),s_)],c,k,1.6,.06,near_=near_); o.animation_data_clear(); show(o,t0,t1)
    for f in range(int(t0*FPS)-1,int(t1*FPS)+2):
        o.location=P(f/FPS); o.keyframe_insert('location',frame=f)
        if size: o.scale=(max(.001,size(f/FPS)),)*3; o.keyframe_insert('scale',frame=f)
    return o
def nospec(l): l.data.specular_factor=0; return l
def glant(e,s,t0,t1,em=5.0,nm='glt'):
    """small gold hand lantern with a block of light in it. s = height in metres; the ring (top) is at the empty e, it hangs down from there"""
    S={}; put3(S,-1,0,-1,0,-1,-1,'gilt'); put3(S,-2,1,-2,1,-2,-2,'gilt'); put3(S,-4,3,-4,3,-3,-3,'gilt'); put3(S,-3,2,-3,2,-4,-4,'giltcarv'); [put3(S,a,a,b,b,-11,-5,'gilt') for a in(-4,3) for b in(-4,3)]; put3(S,-4,3,-4,3,-12,-12,'gilt'); put3(S,-3,2,-3,2,-13,-13,'giltcarv'); c=s/13
    kid(noshadow(solo(S,c,(0,0,0),.25,nm,t0,t1)),e); o=ns(cubes([((0,0,-8*c),(5.2*c,5.2*c,6.2*c))],plainmat('gltcore','#ffc24a',em,fog=False),None,nm)); o.parent=e; show(o,t0,t1); return e
LCORE=lambda p,s:V3((p[0],p[1]-2.6*s/13,p[2]-8*s/13))                # middle of the front of the light in a lantern of height s that hangs at p
def pops(w,items,c='#ffffff',k=1.8,dt=.07):
    """camera flashes: (second, place, size)"""
    for t,p,s_ in items: o=halo(w,[(p,s_)],c,k,1.5,0); o.animation_data_clear(); show(o,t,t+dt)
def flyer(P,t0,t1,s_,c,c2,hz=4.0,ph=0,beak='sunf',em=.22,wl=8):
    """a bird or a bat that flaps along the path P(t)"""
    e=empty('fly31'); S={}; put3(S,-1,1,-3,3,-1,1,c); put3(S,-1,1,-5,-4,0,2,c); S[(0,-6,1)]=beak; put3(S,-1,1,4,6,0,0,c2); kid(noshadow(solo(S,s_,(-s_/2,-s_/2,0),em,'fly31',t0,t1)),e)
    for sg in(-1,1):
        D={(sg*i,y,0):(c if i<wl-2 else c2) for i in range(wl) for y in range(-2,3-i//3)}; q=empty('wng31'); q.parent=e; kid(noshadow(solo(D,s_,(-s_/2,-s_/2,0),em,'fly31',t0,t1)),q); anim(q,lambda t,sg=sg:((sg*1.5*s_,0,.5*s_),(0,-sg*(8+46*sin(t*hz*tau+ph)),0)),t0,t1,True)
    flypath(e,P,t0,t1); return e
def sheep31(c='wool',f='sheepf'):
    S={}; put3(S,-4,3,-6,6,6,13,c); put3(S,-3,2,-9,-7,9,14,f); put3(S,-3,2,-8,-7,14,15,c); [S.__setitem__((x,-10,12),'inkb') for x in(-3,2)]; [S.__setitem__((x,-10,10),'pink_wool') for x in(-1,0)]; [put3(S,a,a+1,b,b+1,0,5,f if c=='wool' else c) for a in(-4,2) for b in(-5,4)]; return S
def moo31():
    S={}; put3(S,-4,3,-6,6,6,13,'red_wool'); [S.__setitem__(k,'white') for k in list(S) if nz(k[0]+k[1],k[1]*1.0+k[2],.30,7)>.16]; put3(S,-3,2,-10,-7,9,14,'red_wool'); put3(S,-2,1,-11,-11,9,11,'white'); [S.__setitem__((x,-11,12),'inkb') for x in(-3,2)]; [put3(S,x,x,-8,-8,15,16,'ivory') for x in(-4,3)]; [put3(S,a,a+1,b,b+1,0,5,'red_wool') for a in(-4,2) for b in(-5,4)]
    for x,y,z in((-2,-2,14),(1,3,14),(-1,-9,15)): put3(S,x,x,y,y,z,z+1,'ivory'); put3(S,x-1,x+1,y-1,y+1,z+2,z+2,'dinr'); S[(x,y,z+3)]='dinr'
    return S
def cat31(c='inkb'):
    """a cat that sits, seen from the front (-y)"""
    S={}; put3(S,-2,2,-1,3,0,7,c); put3(S,-2,-1,-2,-2,0,4,c); put3(S,1,2,-2,-2,0,4,c); put3(S,-3,3,-3,1,8,12,c); [S.__setitem__((sg*3,y,13),c) for sg in(-1,1) for y in(-1,0)]; [S.__setitem__((sg*2,y,13),c) for sg in(-1,1) for y in(-1,0)]; [S.__setitem__((sg*3,-1,14),c) for sg in(-1,1)]; [S.__setitem__((sg*2,-4,10),'xpgr') for sg in(-1,1)]; S[(0,-4,9)]='pink_wool'; put3(S,3,5,3,3,0,0,c); put3(S,5,5,3,3,0,5,c); return S
def fish31(a='autA',b='white'):
    S={}
    for y in range(-6,7):
        h=int(3.4*sin((y+7)/13.5*pi)+.6); put3(S,-1 if abs(y)<4 else 0,1 if abs(y)<4 else 0,y,y,-h,h,b if y in(-2,3) else a)
    put3(S,0,0,7,9,-3,3,a); put3(S,0,0,-1,2,4,5,a); [S.__setitem__((x,-4,1),'inkb') for x in(-1,1)]; return S
def swim31(P,t0,t1,s_,S,em=.2): e=empty('swim31'); kid(noshadow(solo(S,s_,None,em,'swim31',t0,t1)),e); flypath(e,P,t0,t1); return e
def still31(S,s_,M,w,nm='st31',em=0): return multiw(nm,[(S,s_,M)],w,em)
# ---- 1. film premiere at night
HFY=9.0
def hpremiere(w):
    W=w.W; r=random.Random(3)
    for x in range(-28,30):
        for y in range(-12,34):
            if y>=9 and abs(x)<=10: continue
            X=abs(x); W[(x,y,-1)]='curt' if X<=1 else 'gilt' if X==2 and False else 'burgfl' if (x+y)%2 else 'nightfl'
    for x0,y0,wd,h,b in((-20,8,8,13,'tower1lit'),(13,8,8,15,'tower2lit'),(-28,16,8,20,'twA'),(21,15,8,19,'twB'),(-16,24,9,24,'twC'),(9,24,9,27,'twA'),(-4,30,9,31,'twB')):
        for x in range(x0,x0+wd):
            for y in range(y0,y0+7):
                if x in(x0,x0+wd-1) or y==y0:
                    for z in range(h): W[(x,y,z)]=b if (z%2 or b[0]!='t' or b[1]=='w') and r.random()<.86 else 'tower3' if b[1]=='o' else 'twE'
                W[(x,y,h)]='flo0'
    emit(w,near=nof31); S={}
    for x in range(-20,21):
        X=abs(x)
        for z in range(0,28):
            if X<=3 and z<=7: continue
            b='nrbk' if z<=1 else 'theb'; y=0
            if X in(5,6,13,14,20): b='gilt' if z in(2,24,25) else 'thea' if z>1 else 'nrbk'; S[(x,-1,z)]=b; S[(x,-2,z)]=b if z in(2,24,25) or z<2 else S[(x,-1,z)]
            elif z in(2,10,26,27): b='gilt' if z in(2,26) else 'thea'
            elif 7<X<12 and 3<=z<=9: b='curt' if z in(3,9) or X in(8,11) and False else ('pt4' if x<0 else 'pt1') if False else 'curtd'
            elif 7<X<12 and 13<=z<=22: b='warmwin' if z%5 else 'gilt'
            S[(x,0,z)]=b
        for k in range(28,40-int(X*.62)//2*2):
            S[(x,0,k)]='gilt' if x%4==0 else 'thea' if k%3 else 'theb'
            if x%4==0: S[(x,-1,k)]='gilt'
    for sg in(-1,1):                                                      # dark way in, red carpet goes on
        for y in range(1,22):
            for z in range(0,8): S[(sg*4,y,z)]='limoK'
    for x in range(-4,5):
        for y in range(0,22): S[(x,y,-1)]='curt' if abs(x)<=2 else 'limoK'; S[(x,y,8)]='limoK'
        for z in range(8): S[(x,22,z)]='limoK'
    for x in(-4,4): put3(S,x,x,-1,-1,0,7,'gilt'); 
    put3(S,-4,4,-1,-1,8,8,'gilt')
    for x in range(-11,12):                                               # the lit box over the door
        for y in range(-6,0):
            for z in range(9,18):
                if y==-6 or z in(9,17) or x in(-11,11): S[(x,y,z)]='gilt' if (x in(-11,11) or z in(9,17)) and y==-6 else 'mrqe' if y==-6 or z==9 else 'nrbk'
    for x in range(-7,8):                                                 # sign for the name
        for z in range(19,26): S[(x,-3,z)]='gilt' if x in(-7,7) or z in(19,25) else 'nrbk'
    emit(w,S,.5,(PX-.25,HFY,0),near=nof31,nm='thea'); BX=[]; y=HFY-3.12
    for i in range(24): x=PX-5.75+.5*i; BX+=[(x,y,4.72),(x,y,8.76)]
    for z in range(8): BX+=[(PX-5.75,y,4.72+.5*z),(PX+5.75,y,4.72+.5*z)]
    BU=[(PX-5+x*.83,HFY-2.7+.8*k,4.42) for x in range(13) for k in range(3)]
    for k,c in enumerate(('#ffd46a','#fff0c0')):
        bulbs(w,BX[k::2],c,.15,.75,.42,4); m=bpy.data.materials['blb'+c]; emkey(m,[(i*.326/2,(6.5 if (i+k)%2 else 1.6)) for i in range(-1,20)])
    bulbs(w,BU,'#ffe0a0',.13,.8,.35,4); bulbname(w,MARK,(PX,HFY-1.72,10.95),.225,'#ff5a4a',.34); P=[]; RO=[]
    for sg in(-1,1):
        L_=[]
        for i in range(8):
            y=-5.2+1.55*i; S={}; put3(S,-2,1,-2,1,0,0,'gilt'); put3(S,-1,0,-1,0,1,12,'gilt'); put3(S,-1,0,-1,0,13,14,'giltcarv'); P.append((S,.07,TR(PX+sg*2.05,y,0))); L_.append((PX+sg*2.05,y,.92))
        for a,b in zip(L_,L_[1:]): RO+=[(tuple(V3(a).lerp(V3(b),(j+.5)/8)-V3((0,0,.30*4*((j+.5)/8)*(1-(j+.5)/8)))),(.055,.20,.06)) for j in range(8)]
        for y in(-3.6,5.2):
            S={}; put3(S,-4,3,-4,3,0,6,'gilt'); put3(S,-3,2,-3,2,7,8,'hedge'); ball30(S,0,0,13,4.6,('hedge','jng_leaves','hedge'),r); ball30(S,0,0,21,3.2,('hedge','jng_leaves','hedge'),r); P.append((S,.08,TR(PX+sg*(5.0 if y<0 else 4.6),y,0)))
    on(ns(cubes(RO,plainmat('rope31','#c8102e',.22),None,'rope')),w); multiw('posts',P,w); CR=[]; FLS=[]
    for sg in(-1,1):
        for i in range(15):
            x,y=PX+sg*r.uniform(2.55,4.5),-2.6+i*.62; CR.append((x,y,0,sg*-1*r.uniform(55,105),False)); FLS.append((x-sg*.55,y-.1,1.62+r.uniform(-.1,.2)))
    smallcrowd(w,CR,r,'press'); r.shuffle(FLS); pops(w,[(.16+.092*i+r.uniform(-.03,.03),FLS[i%len(FLS)],r.choice((1.3,1.9,2.6))) for i in range(30)],'#f4f8ff',1.5)
    spots(w,[((PX-9,17,9),(PX-20,34,44),(PX-1,34,48),2.6,'#fff0c8',2.9),((PX+9,17,9),(PX+20,34,44),(PX+2,34,48),2.6,'#ffe0b0',2.4),((PX-15,22,10),(PX-30,40,40),(PX-9,40,50),3.0,'#ffd0a0',3.3),((PX+15,22,10),(PX+30,40,40),(PX+9,40,50),3.0,'#fff4d8',2.7)],.34)
    fall(w,('#ffd24a','#fff0b0','#ffb02a'),300,(PX-5,PX+5,-1.2,8,0,9),(.15,-.05,-1.0),.055,.4,3.4,'box',.9,601,1.3); wet(w,.004,-16,18,-12,9,.18,.80,'#ffe8e0',.025); probe(w,.004,.5,-1,9,9); halo(w,[((PX,HFY-3.6,6.7),12)],'#ffc860',.22,1.7)
    for x,y,z,c,e_ in((PX,3.4,4.2,'#ffd68c',430),(PX-2.8,-2.6,2.8,'#ffe6c8',130),(PX+3,-1.2,2.6,'#ff9a70',110),(PX,-4.2,1.8,'#fff0dc',46)): nospec(lamp(w,(x,y,z),c,e_,1.2))
# ---- 2. stronghold hall with paintings of his past
HOLE=lambda x,y:math.hypot(x,y+.1)<3.7
def hhall(w,tb):
    """tb = the floor breaks"""
    W=w.W; r=random.Random(12); ST=('stone_bricks','stone_bricks','mossy','stone_bricks','cobble','dsbr','mossy')
    for x in range(-5,6):
        for y in range(-13,11):
            if not HOLE(x,y): W[(x,y,-1)]='curt' if abs(x)<=1 else r.choice(('stone_bricks','mossy','dsbr'))
            W[(x,y,8)]='dsbr' if y%4==0 or abs(x)==5 else r.choice(('stone_bricks','cobble'))
    for y in range(-13,11):
        for x in(-5,5):
            for z in range(0,9): W[(x,y,z)]='dscz' if z==0 or z==6 else r.choice(ST)
        if y%4==0:
            for sg in(-1,1):
                for z in range(9): W[(sg*4,y,z)]='dscz' if z in(0,5) else 'dsbr'
                W[(sg*3,y,7)]=W[(sg*3,y,6)]=W[(sg*2,y,7)]='dsbr'
    for x in range(-5,6):
        for z in range(9): W[(x,8,z)]='dscz' if z in(0,2,8) or abs(x)==4 else 'dslt'; W[(x,-14,z)]='limoK'
    emit(w,near=nof31); 
    for b,f in(('curt',lambda x,y:HOLE(x,y) and abs(x)<=1),('mossy',lambda x,y:HOLE(x,y) and abs(x)>1 and (x*3+y*5)%3==0),('stone_bricks',lambda x,y:HOLE(x,y) and abs(x)>1 and (x*3+y*5)%3!=0)):
        for o in sandfall(f,tb,0,9,b): show(o,w.tin,tb+1.05)
    P=[]; HL=[]; k=0
    for sg in(-1,1):
        for y in(-10,-6,-2,2,6):
            a=('pt0','pt3','pt1','pt4','pt2','pt5','pt0','pt3','pt4','pt1')[k]; k+=1; x=PX+sg*4.47
            F_r={}; put3(F_r,-1,0,-9,8,-9,8,None); F_r={(q[0],q[1],q[2]):('gilt' if (q[1]+q[2])%3 else 'giltcarv') for q in F_r if q[0]==0 and (q[1] in(-9,8) or q[2] in(-9,8))}
            P+=[({(0,0,0):a},1.78,TR(x+sg*.86,y,2.75)),(F_r,.11,TR(x-.03*sg,y,2.75))]; P+=[({(z//2%2,0,z):'gilt' for z in range(6)},.05,TR(x-.2*sg,y,3.80))]; HL.append(((x-sg*.25,y,3.72),2.0))
            tx=PX+sg*3.35; L_={}; put3(L_,-1,0,-1,0,0,8,'waln'); put3(L_,-2,1,-2,1,8,9,'iron'); put3(L_,-1,0,-1,0,10,11,'shrm'); P.append((L_,.06,TR(tx,y+2,2.05)))
    for x,y,z,a,rz,sz in((-2.45,2.9,2.55,'pt1',.36,1.5),(2.55,3.1,2.65,'pt2',-.36,1.5),(-3.15,4.9,5.75,'pt3',.30,1.6),(3.2,5.1,5.85,'pt5',-.30,1.6)):
        M=TR(PX+x,y,z)@RZ(rz); B_r={(q,0,k):('gilt' if (q+k)%3 else 'giltcarv') for q in range(-9,10) for k in range(-9,10) if abs(q)>7 or abs(k)>7}
        P+=[({(0,0,0):a},sz,M@TR(0,sz/2+.02,0)),(B_r,sz/15.2,M@TR(0,-.02,0))]; P+=[({(0,0,k):'chrome' if k%2 else 'netA' for k in range(int((8-z-sz*.6)/.09))},.09,M@TR(q*sz*.42,0,sz*.62)) for q in(-1,1)]; HL.append(((PX+x,y-.5,z+.3),2.6))
    TORCH=[(PX+sg*3.35,y+2,2.74) for sg in(-1,1) for y in(-10,-6,-2,2,6) if y+2<8]; tongues(w,[(p,.42,.12) for p in TORCH],3); halo(w,[(p,2.6) for p in TORCH],'#ffa040',.40); halo(w,HL,'#ffe0a0',.13)
    for x,y,n in((-3.1,1.2,34),(3.0,3.4,40),(-1.9,5.2,28),(2.2,-4.2,30),(-2.6,-6.4,36),(3.2,-8,30),(1.2,6.4,22)): P.append((chainS(n),.085,TR(PX+x,y,8-n*.085)))
    for sg in(-1,1):                                                      # chains over the end wall
        for i in range(34): u=i/33; P.append(({(0,0,0):'chrome',(1,0,1):'netA'},.115,TR(PX-4.3*sg+8.6*sg*u,7.72,7.8-6.2*u)))
    WEB=[]
    for cx,cy_,cz,d in((-4.4,7.4,7.9,1),(4.4,7.4,7.9,-1),(-4.4,-.4,7.9,1),(4.4,-.4,7.9,-1)):
        for i in range(5): a=i/4*pi/2; WEB+=[((PX+cx+d*q*cos(a)*.16,cy_,cz-q*sin(a)*.16),(.035,.02,.035)) for q in range(1,10)]
        for q in(3,6,9): WEB+=[((PX+cx+d*q*cos(a/12*pi/2)*.16,cy_,cz-q*sin(a/12*pi/2)*.16),(.035,.02,.035)) for a in range(13)]
    on(ns(cubes(WEB,plainmat('web31','#dfe6ea',.30),None,'web')),w); multiw('hallp',P,w,.04); water(w,-.94,-5,6,-13,9,'#24383a',.92,.03,.02,1,mir=.6) if False else None; wet(w,.004,-5,6,-13,-4,.10,.72,'#e8fff0',.04); wet(w,.004,-5,6,4,9,.10,.72,'#e8fff0',.04); probe(w,.004,.5,-1,6,10)
    for i in range(5): flyer(lambda t,i=i:(PX+2.4*sin(t*1.9+i*1.7),1+i*1.1+1.6*cos(t*1.5+i),4.9+.5*i*.6+.5*sin(t*3+i*2)),w.tin,w.tout,.05,'dkbark','inkb',5.5,i,'inkb',.05)
    for x,y,z,c,e_ in((PX-2.4,1.6,3.2,'#ffb060',150),(PX+2.6,-.8,3.0,'#ffb868',130),(PX,4.8,5.2,'#ffd090',230),(PX,-3.6,2.2,'#d8f0e0',60),(PX,-9,3.5,'#ffb060',120)): nospec(lamp(w,(x,y,z),c,e_,1.2))
    orbs(w,('#ffe0a0','#c0f0c0'),46,(PX-3.6,PX+3.6,-6,7,.3,6),.028,.4,.12,6,.4,605,1.0,4,1.2)
def chest31(P_,t0,t1,op,s_=.062):
    """a locked chest; P_(t) = place of its foot, op(t) = degrees the lid is open"""
    e=empty('chest'); q=empty('lid'); q.parent=e; S={}; put3(S,-7,6,-5,4,0,8,'waln'); [put3(S,a,a,b,b,0,8,'gilt') for a in(-7,6) for b in(-5,4)]; put3(S,-7,6,-5,4,0,0,'walnd'); put3(S,-7,6,-5,-5,8,8,'gilt'); L_={}; put3(L_,-7,6,-9,0,0,3,'waln'); [put3(L_,a,a,b,b,0,3,'gilt') for a in(-7,6) for b in(-9,0)]; put3(L_,-7,6,-9,0,4,4,'walnd'); put3(L_,-1,1,-10,-10,-3,1,'gilt'); L_[(0,-11,-1)]='inkb'
    kid(solo(S,s_,(0,0,0),.10,'chest',t0,t1),e); kid(solo(L_,s_,(0,0,0),.10,'chest',t0,t1),q); g=ns(cubes([((0,-.5*s_,8.6*s_),(12.4*s_,8.4*s_,.4*s_))],plainmat('chglow','#ffd870',4.0,fog=False),None,'chest')); g.parent=e; show(g,t0,t1); anim(e,lambda t:(P_(t),(0,0,0)),t0,t1,True); anim(q,lambda t:((0,4*s_,9*s_),(-op(t),0,0)),t0,t1,True); return e
# ---- 3. the village from the sky
def hvillage(w,zg):
    W=w.W; r=random.Random(23); PR=7.2
    FT=('whtt','cherry_leaves','whtt','lime_leaves','whtt','lawnb','gold_leaves','whtt','lime_leaves','whtt','cherry_leaves','hay')
    WZ=((-14,15,17,27),(-14,15,-25,-14),(-10,11,9.4,16))                  # quiet fields where the words grow
    def wz(x,y): return any(a<=x<=b and c<=y<=d for a,b,c,d in WZ)
    for x in range(-34,36):
        for y in range(-54,56):
            d=math.hypot(x,y); a=int((x+48)//8+3*((y+60)//9)); edge=(x+48)%8==0 or (y+60)%9==0
            if d<PR: W[(x,y,-3)]='sand' if d>PR-1.6 else 'ocnA'; continue
            if d<PR+1.6: W[(x,y,-1)]='sandst' if d<PR+.8 else 'cobble'; W[(x,y,-2)]='sandst'; continue
            if wz(x,y): W[(x,y,-1)]='hedge' if x in(-14,15) and False else 'lawn' if (x+y)%2 else 'lawnb'; continue
            if abs(y+x*.12-1)<1.6 or (abs(x-1.5*sin(y*.2)-9)<1.4 and y<0) or (abs(x+11+1.5*sin(y*.17))<1.4 and y>0): W[(x,y,-1)]='path'; continue
            b=FT[a%12]; row=(x if a%2 else y)%3!=0; h=0 if b=='lawnb' or not row else 1; W[(x,y,-1)]='path' if edge else 'lawnb' if b!='whtt' or not row else 'dirt'
            if h and not edge: W[(x,y,0)]=b
            if b=='lawnb' and not edge and r.random()<.16: W[(x,y,0)]=r.choice(('poppy','sunflower','tulip'))
    for x,y,wd,dp,wl,rf in((12,3,7,6,'mudw','thatch'),(-19,3,7,6,'mudw','brickh'),(20,-10,6,6,'plaster','thatch'),(-22,-12,7,6,'mudw','thatch'),(17,13,6,5,'plaster','brickh'),(-24,20,7,6,'mudw','brickh'),(19,29,7,6,'mudw','thatch'),(-12,33,7,6,'plaster','thatch'),(4,36,7,6,'mudw','brickh'),(-18,-34,7,6,'mudw','thatch'),(6,-36,7,6,'plaster','brickh'),(22,-28,6,6,'mudw','thatch'),(-28,-24,5,5,'mudw','brickh'),(26,2,6,6,'mudw','brickh')):
        for a in range(-1,wd+1):
            for b in range(-1,dp+1): W[(x+a,y+b,0)]=W.get((x+a,y+b,0)) if False else 'mudw'; [W.pop((x+a,y+b,k),None) for k in(0,)]; W[(x+a,y+b,-1)]='path'
        house(W,x,y,0,wd,dp,3,wl,'oak_log',rf,'cobble')
    for i in range(46):
        x,y=r.randint(-32,33),r.randint(-50,50)
        if math.hypot(x,y)<13 or wz(x-3,y) or wz(x+3,y) or wz(x,y+3) or wz(x,y-3): continue
        for k in range(3): W[(x,y,k)]='oak_log'
        ball30(W,x,y,4,r.choice((2.2,2.6,3.0)),r.choice((('oak_leaves','hedge','oak_leaves'),('lime_leaves','oak_leaves','lime_leaves'),('gold_leaves','oak_leaves','gold_leaves'))),r,.85)
    for x,y in((8,-9),(-9,8.5),(10,9),(-8,-10),(14,-2),(-14,-3)): put3(W,int(x),int(x)+1,int(y),int(y)+1,0,1,'hay')
    emit(w,None,1,(0,0,zg),near=nof31); water(w,zg-.35,-9,10,-9,10,'#2a9ab4',.78,.03,.05,1,skip=lambda x,y:math.hypot(x,y)>PR+.6,mir=.40); LP=[]
    for _ in range(26): a,q=r.uniform(0,tau),r.uniform(4.6,6.7); LP.append(((PX+q*cos(a),q*sin(a),zg-.28),(r.uniform(.6,1.1),)*2+(.08,)))
    on(ns(cubes(LP,plainmat('lpd31','#4fa84a',.12),None,'lpd')),w); on(ns(cubes([((p[0],p[1],p[2]+.16),(.34,.34,.24)) for p,_ in LP[::3]],plainmat('lts31','#ff8ac0',.4),None,'lts')),w)
    puffs(w,[(PX+a,b,c,s_,i%6,.3) for i,(a,b,c,s_) in enumerate(((-6.5,3.5,-8,.22),(6.5,-4.5,-10,.24),(-8.5,-6,-16,.30),(9,6.5,-18,.30),(-12,14,-13,.42),(13,-13,-14,.42),(11,15,-22,.36),(-11,-1,-24,.34)))])
    for i in range(7): flyer(lambda t,i=i:(PX-9+7*(t-4.9)+1.6*(i%3)-abs(i-3)*1.3,-7+4.5*(t-4.9)+(i-3)*1.7,zg+15+.3*sin(t*4+i)),w.tin,w.tout,.10,'white','inkr',3.2,i*.7,em=.3)
    for i in range(10): S=sheep31('wool'); still31(S,.10,TR(PX+r.uniform(-7,7)+(9 if i%2 else -11),r.uniform(-8,8)-3*(i%3),zg)@RZ(r.uniform(0,tau)),w,'vsheep',.1) if i<8 else None
# ---- 4. the sea trench
def hocean(w,ZBf):
    W=w.W; r=random.Random(34); CO=('corA','corB','corC','coralb','kelpb')
    for z in range(-44,18):
        for x in range(-16,18):
            for y in range(-7,20):
                q=5.4+(1.4*nz(x+y,z,.16,1)+1.0*nz(x*2+y,z*1.5,.3,2)); back_=15+1.5*nz(x,z,.15,4)
                if y>=back_ and y<back_+1.4 and z<-9: W[(x,y,z)]='ocnA' if nz(x,z,.3,5)>0 else 'dslt'
                d=abs(x)-q-.10*max(0,z+44)*.2
                if 0<=d<1.3 and y<15 and z<-3+3*nz(x,y,.2,6): W[(x,y,z)]='seal' if r.random()<.030 else 'dslt' if nz(x+y,z,.35,7)>-.05 else 'ocnA' if r.random()<.6 else 'kohB'
                elif y==-7 and abs(x)<q+1 and z<3: W[(x,y,z)]='seal' if r.random()<.02 else 'dslt'
    for (x,y,z),b in list(W.items()):
        if b!='seal' and r.random()<.05 and (x,y,z+1) not in W: 
            c=r.choice(CO)
            for k in range(r.randint(1,4)): W[(x,y,z+1+k)]=c
    emit(w,near=nof31); S={}                                               # sunken palace behind
    for lv,(a,h) in enumerate(((13,0),(11,5),(8,10),(5,15))):
        for x in range(-a,a+1):
            for y in range(-a//2,a//2+1):
                for z in range(h,h+5):
                    if abs(x)==a or y==-(a//2) or z==h+4: S[(x,y,z)]='seal' if (x%6==0 and z==h+2) else 'dinb' if (z-h)==4 else 'cisB' if (x+z)%2 else 'teald'
    for sg in(-1,1): [put3(S,sg*17-1,sg*17+1,-6+b,-4+b,0,9,'cisB') for b in(0,)]; put3(S,-2,2,-7,-7,0,4,'seal')
    emit(w,S,.5,(PX-.25,13.5,-7.5),near=nof31,nm='monu')
    raybeam(w,[((PX+a,b,16),(PX+a*.55+1,b-2,-10),wd) for a,b,wd in((-6,8,2.6),(-1.5,10,3.0),(4,9,2.4),(8,11,3.2),(1.5,3,1.5),(-3.4,2,1.4))],'#a8f4ff',.13)
    for x,y,z,s_,c1,c2,sd in((-3.6,4.2,1.2,.62,'#ff7ad8','#ffd0f4',1),(3.9,5.4,-.6,.80,'#7ad8ff','#e0faff',2),(-4.4,7.8,-3.6,1.0,'#b08aff','#f0e0ff',3),(2.6,8.6,4.4,.66,'#ffb870','#fff0d0',4),(3.4,1.6,-9,.7,'#ff7ad8','#ffd0f4',5),(-3.2,.4,-14,.9,'#7ad8ff','#e0faff',6),(1.8,-2.6,-19,.9,'#b08aff','#f0e0ff',7)): medusa(w,lambda t,x=x,y=y,z=z,sd=sd:(PX+x+.3*sin(t+sd),y,z+.5*sin(t*1.4+sd)+.5*(t-w.tin)),s_,c1,c2,sd)
    whale(w,lambda t:(PX-9+7.5*(t-w.tin),11.6,3.4+.5*sin(t*1.7),0,4*sin(t*1.3)),.30,w.tin,w.tout); bubbles(w,170,(PX-5,PX+5,-4,9,-22,16),3.4,.085,'#d8fbff',1.0,35,1.2)
    for i in range(9): koi(w,lambda t,i=i:(PX+4.4*cos(t*1.5+i*.7),4+3*sin(t*1.5+i*.7),-1.6+i*.55+.3*sin(t*3+i)),w.tin,w.tout,'#ffb040','#fff0c0',.26,40+i,2.2)
    halo(w,[((PX,1,-38),26)],'#2ad8d0',.42,1.5); halo(w,[((PX,1,-38),9)],'#ffd870',.9,1.5); halo(w,[((PX,11,-1),18)],'#40c8e0',.24,1.8)
    for x,y,z,c,e_ in((PX-2.6,-2.6,3,'#c8f8ff',170),(PX+3,2,2,'#60d8ff',170),(PX,1,-12,'#40e0d0',420),(PX,8,4,'#50c8ff',420),(PX,-1,9,'#a0f0ff',300)): nospec(lamp(w,(x,y,z),c,e_,1.4))
# ---- 5. roller coaster over mushroom islands
def hcoaster(w,yy,zz,t0,t1,zs,SUN):
    """the track is the way of the cart itself: yy(t), zz(t) for t0..t1. zs = height of the sea"""
    r=random.Random(45); P=[(yy(t0+(t1-t0)*i/420),zz(t0+(t1-t0)*i/420)) for i in range(421)]; Q=[P[0]]
    for p in P[1:]:
        if math.hypot(p[0]-Q[-1][0],p[1]-Q[-1][1])>.30: Q.append(p)
    vs,fs,v2,f2=[],[],[],[]; PRT=[]
    def bar(vs,fs,p,q,x,wd,ht):
        d=V3((0,q[0]-p[0],q[1]-p[1])).normalized(); u=V3((0,-d.z,d.y)); u=u if u.z>0 else -u; n=len(vs)
        for a in(p,q):
            for sx,sz in((-1,-1),(1,-1),(1,1),(-1,1)): b=V3((x+sx*wd/2,a[0],a[1]))+u*(sz*ht/2); vs.append(tuple(b))
        fs.extend([(n,n+1,n+5,n+4),(n+1,n+2,n+6,n+5),(n+2,n+3,n+7,n+6),(n+3,n,n+4,n+7)])
    for i,(p,q) in enumerate(zip(Q,Q[1:])):
        for sg in(-1,1): bar(vs,fs,p,q,PX+sg*.52,.08,.12); bar(v2,f2,(p[0],p[1]-.34),(q[0],q[1]-.34),PX+sg*.62,.16,.30)
        a=math.atan2(q[1]-p[1],q[0]-p[0]); PRT.append(({(x,0,0):'spruce_log' for x in range(-4,4)},.20,TR(PX+.1,p[0],p[1]-.17)@Matrix.Rotation(a,4,'X')))
        if i%6==0:
            n=int((p[1]-zs+1.4)/.24)
            if n>1:
                for sg in(-1,1): PRT.append(({(0,0,-k):'oak_log' if (k//9)%2 else 'spruce_log' for k in range(n)},.24,TR(PX+sg*.78+.12*0,p[0],p[1]-.62)))
                for k in range(6,n,12): PRT.append(({(x,0,0):'oak_planks' for x in range(-3,4)},.24,TR(PX,p[0],p[1]-.62-k*.24)))
    te=w.tout
    for o in(ns(meshob('rail31',vs,fs,[plainmat('rail31','#fff0c0',1.1,.25)],None,False)),meshob('beam31',v2,f2,[plainmat('beam31','#c8342e',.10)],None,False)):
        show(o,w.tin,te+.30)                                              # the rails drop away when the night comes
        for f in range(int(te*60)-1,int((te+.32)*60)+2): u=max(0,f/60-te); o.location.z=-46*u*u; o.keyframe_insert('location',index=2,frame=f/2)
    multiw('trestle',PRT,w,.03)
    for i in range(0,len(Q)-1,3):
        pass
    LB=[(PX+sg*.86,q[0],q[1]+.10) for q in Q[::4] for sg in(-1,1)]; bulbs(w,LB[::2],'#ffd060',.09,.55,.32,4); bulbs(w,LB[1::2],'#7affd0',.09,.55,.30,4); W=w.W; IS=[]
    CP=('dinr','mushp','mushc','dinr','mushp','dinr')
    for i,(x,y,R) in enumerate(((-15,9,6),(16,15,7),(-19,30,8),(20,36,9),(-32,18,8),(35,24,9),(-13,48,6),(15,56,7),(-38,48,11),(40,56,12),(-3,90,9),(-26,74,10),(28,84,11),(-12,-8,4),(13,-5,4))):
        for a,b in cellround(R):
            d=math.hypot(a,b); h=int((R-d)*.45+1.2*nz(x+a,y+b,.25,3))
            for k in range(-3,h+1): W[(x+a,y+b,k)]=('mycl' if k==h else 'mycs' if k==h-1 else 'dirt') if d<R-1.2 or k<h else 'sand'
        h0=int(R*.45); CL=CP[i%6]; shroom(W,x,y,h0,max(3,int(R*.72)),int(R*1.25)+r.randint(0,4),CL,'ivory','ivory' if CL=='dinr' else 'shine',i)
        for _ in range(4): a_,q=r.uniform(0,tau),R*.62; (shroom(W,int(x+q*cos(a_)),int(y+q*sin(a_)),max(0,h0-2),2,r.randint(3,6),r.choice(CP),'ivory','ivory',i+7) if R>=7 else None)
        IS.append((x,y,h0))
    emit(w,None,1,(0,0,zs+.2),near=nof31); MO=[]
    for (x,y,h0),a,b,rz in zip(IS,(4,-4,5,-5,3,-3,2,-2),(-4,-4,-5,-5,-3,-4,-5,-5),(.5,-.7,.3,-.4,.8,-.2,.1,.4)): MO.append((moo31(),.13,TR(PX+x+a,y+b,zs+.2+max(0,int(h0-2)))@RZ(rz)))
    multiw('moo',MO,w,.08); water(w,zs,-60,62,-24,110,'#1fb0a8',.94,.04,.05,2,mir=.50); probe(w,zs,.5,20,30,40)
    halo(w,[((x+.5,y-R_*.2,zs+R_*1.9),R_*2.6) for (x,y,_),R_ in zip(IS[:10],(7,8,9,10,8,9,8,9,11,12))],'#ff9ad0',.05,1.8); puffs(w,[(PX+a,b,c,s_,i%6,v) for i,(a,b,c,s_,v) in enumerate(((-34,60,18,.8,.5),(36,70,16,.9,-.5),(-58,90,30,1.1,.5),(60,100,30,1.2,.4),(-13,24,10,.34,.6),(14,30,12,.36,-.6),(-22,44,20,.5,.4),(24,50,24,.5,-.4)))])
    fall(w,('#ffb0e0','#fff0a0','#a0ffe0'),260,(PX-9,PX+9,-6,34,zs,12),(.4,.2,.8),.09,.5,2,'box',1.4,611,1.6)
    for x,y,z,c,e_ in((PX-3.5,22,4,'#fff0c0',500),(PX+4,8,4,'#ffc0e8',400),(PX-3,0,4,'#fff0d0',240)): nospec(lamp(w,(x,y,z),c,e_,1.4))
def cart31(t0,t1,s_=.125):
    """the red and gold cart with a round nose and a lamp"""
    S=mcart(); S={k:('gilt' if v=='iron' else 'curt' if v in('curt',) else v) for k,v in S.items()}; put3(S,-6,5,-9,-9,1,4,'curt'); put3(S,-4,3,-10,-10,1,3,'curt'); put3(S,-1,0,-11,-11,2,3,'lampbox'); put3(S,-6,5,-9,-9,5,5,'gilt'); e=empty('cart31'); kid(solo(S,s_,(0,0,0),.12,'cart31',t0,t1),e); return e
# ---- 6. two cities, one hangs upside down over the other
CH_=15.0                                                                 # half the way between the two roofs
def _tower31(W,x0,y0,wd,dp,z0,z1,b,up,r,ed):
    fz=(lambda z:z) if not up else (lambda z:int(2*CH_)-1-z)
    for x in range(x0,x0+wd):
        for y in range(y0,y0+dp):
            e=x in(x0,x0+wd-1) or y in(y0,y0+dp-1)
            if e:
                for z in range(z0,z1): W[(x,y,fz(z))]=b
            W[(x,y,fz(z1))]=ed if e else 'flo0'
def hcity(w,up,seed):
    """one of the two cities: roof (x -3..3, y -3..3) with its top at z=0, or the same hanging from z=2*CH_"""
    W=w.W; r=random.Random(seed); fz=(lambda z:z) if not up else (lambda z:int(2*CH_)-1-z); TB=('twA','twB','twC','twD','twA','twB'); ED=('neoP','neoC','neoV','neoG','neoY'); TOP=[]
    for x in range(-4,5):
        for y in range(-5,5):
            e=x in(-4,4) or y in(-5,4); W[(x,y,fz(-1))]='neoV' if e else 'nightfl' if (x+y)%2 else 'burgflb'
            if e: [W.__setitem__((x,y,fz(z)),r.choice(TB[:2])) for z in range(-18,-1)]
    for gx in range(-5,6):
        for gy in range(-1,7):
            if gx==0 and gy<1: continue
            x0=gx*7-2+(1 if gx>0 else -1 if gx<0 else 0)*2; y0=gy*7+1; far=max(abs(gx)-1,0)*2.6+gy*.7
            if gx==0: h=-7-r.randint(0,4)
            else: h=int(min(11,-3+far+r.uniform(-1.5,4.0))) if abs(gx)>1 or gy>0 else -2-r.randint(0,2)
            wd,dp=r.choice((5,6)),r.choice((5,6)); _tower31(W,x0,y0,wd,dp,-18,h,r.choice(TB),up,r,r.choice(ED)); TOP.append((x0+wd/2,y0+dp/2,h+1))
            if h>0 and r.random()<.7: [W.__setitem__((x0+2,y0+2,fz(h+1+k)),'iron') for k in range(r.randint(2,5))]
    emit(w,near=nof31); sg=-1 if up else 1; Z_=lambda z:2*CH_-z if up else z; ks=('heart','star','moon','fish','note','bolt'); ks=[k for k in ks if k in SHP]
    for i,(x,y,z) in enumerate(TOP):
        if i%5==0 and abs(x)>4 and y<34 and not up: neonsign(w,SHP[ks[(i//5)%len(ks)]],(x,y-3.2,Z_(z+1.6)),1.3,('#ff3aa8','#40f0ff','#ffd040','#a060ff')[i//5%4],'#ffffff',True)
    halo(w,[((x,y-3,Z_(z)),7) for x,y,z in TOP[::3]],'#ff50c8',.20,1.8); halo(w,[((x,y-3,Z_(z)),7) for x,y,z in TOP[1::3]],'#40c8ff',.18,1.8)
    P=[]
    for x,y in((-3.0,3.0),(3.4,2.6)):
        S={}; put3(S,-4,3,-4,3,0,6,'metal'); put3(S,-3,2,-5,-5,1,5,'netA'); put3(S,-2,1,-3,2,7,7,'iron'); P.append((S,.12,TR(PX+x,y,2*CH_ if up else 0)@(Matrix.Rotation(pi,4,'Y') if up else Matrix.Identity(4))))
    multiw('acs',P,w,.05)
    for x,y,z,c,e_ in((PX-3,-1.6,2.8,'#ff70d0',150),(PX+3,1.2,2.8,'#50c8ff',170),(PX,-3.6,1.8,'#ffe6ff',70),(PX,5,1,'#a060ff',300)): nospec(lamp(w,(x,y,Z_(z)),c,e_,1.2))
def traffic31(w,t0,t1,n=16):
    """light trails that shoot along the gap between the cities"""
    r=random.Random(8)
    for i in range(n):
        x,z=r.choice((-1,1))*r.uniform(1.6,3.8),r.uniform(6,24); a=t0+(t1-t0-.4)*i/n; d=i%2; trail([(PX+x+.5*sin(k),(52-9.5*k if d else -8+9.5*k),z+.8*cos(k*.8+i)) for k in range(7)],('#ff50c0','#50e8ff','#ffd050','#b070ff')[i%4],a,a+.45,.05,6,.35,(t0,t1))
# ---- 7. sunny meadow where nothing makes sense
def sunflow31(w,p,s_=.085,rz=0,nm='sfl'):
    """a tall sunflower with a big square face to -y; p = middle of the face"""
    S={}
    for a in range(-10,11):
        for b in range(-10,11):
            d=math.hypot(a,b); th=math.atan2(b,a)
            if d<4.6: S[(a,-1,b)]='walnd' if (a+b)%2 else 'waln'
            elif d<6.1+3.6*abs(cos(th*6))**.7: S[(a,0,b)]='yellow_wool' if (a*3+b)%4 or d<7 else 'sunh'
    n=int((p[2])/s_)+1; [put3(S,-1,0,1,2,-k,-k,'hedge') for k in range(4,n)]; [put3(S,sg*k-1,sg*k,1,2,-n//2+k//2,-n//2+k//2+1,'lime_leaves') for sg in(-1,1) for k in range(2,8)]; return multiw(nm,[(S,s_,TR(*p)@RZ(rad(rz)))],w,.12)
def hmeadow(w,SP_):
    W=w.W; r=random.Random(56); FLW=('daisy','sunflower','tulip','daisy','dandelion','cornflower','sunflower')
    for x in range(-40,42):
        for y in range(-10,64):
            d=max(abs(x)-14,y-26); h=int(max(0,d*.22+1.6*nz(x,y,.09,2))) if d>0 else 0; b='meadow' if nz(x,y,.25,3)>-.2 else 'grass'
            for z in range(max(-2,h-2),h+1): W[(x,y,z-1)]=b if z==h else 'dirt'
            if r.random()<(.42 if max(abs(x),abs(y))<16 else .16) and not(abs(x)<=2 and -5<y<2): W[(x,y,h)]=FLW[int((nz(x,y,.16,8)+.8)*4.2)%7] if r.random()<.8 else 'tall_grass'
    for i,(x,y) in enumerate(((-9,7),(11,10),(-20,17),(21,20),(-12,28),(11,31))): sz=(3,3,4,4,4,5)[i]; [W.__setitem__((x,y,k),'oak_log') for k in range(3+sz//2)]; ball30(W,x,y,5+sz//2,sz,('lime_leaves','oak_leaves','lime_leaves'),r,.8)
    emit(w,near=nof31)
    for i,(x,y,z,s_) in enumerate(((-5.6,7.5,5.4,.36),(6.0,8.6,5.8,.38),(-16,18,12,.62),(17,20,13,.66),(-7.5,24,6.2,.5))):   # trees that hang in the air upside down
        T_={}; cherryT(T_,0,0,0,4,random.Random(60+i),4,('cherry_leaves','lime_leaves','gold_leaves')[i%3],'oak_log'); [ [T_.__setitem__((a,b,-1-int((2.6-math.hypot(a,b))*.8*k)),'dirt' if k else 'grass') for k in(0,1)] for a,b in cellround(2.4)]; e=empty('uptree'); kid(noshadow(solo({(a,b,-c):v for (a,b,c),v in T_.items()},s_,None,.10,'uptree',w.tin,w.tout)),e); anim(e,lambda t,x=x,y=y,z=z,i=i:((PX+x,y,z+.25*sin(t*2+i)),(4*sin(t*1.4+i),4*cos(t*1.2+i),14*(t-w.tin)+40*i)),w.tin,w.tout,True)
    P=[]; D={}                                                             # stairs and a door to nowhere
    for i in range(14): put3(D,-5,4,i*3,i*3+2,i*2,i*2+1,'whpave' if i%2 else 'dlgC'); 
    put3(D,-5,4,42,46,26,27,'whpave'); [put3(D,a,a,44,44,28,46,'gilt') for a in(-5,4)]; put3(D,-5,4,44,44,46,47,'gilt'); put3(D,-4,3,44,44,28,45,'dor1'); [put3(D,a,a+1,43,43,b,b+4,'sunf') for a in(-3,1) for b in(31,38)]; P.append((D,.11,TR(PX+2.7,2.2,.0)@RZ(-.42))); multiw('stairs31',P,w,.06)
    for i,(x,y,z,c,rz) in enumerate(((-2.5,2.6,2.9,'wool',60),(2.7,3.0,3.6,'pink_wool',-70),(-5.4,8,4.2,'yellow_wool',90),(5.8,9.4,3.2,'wool',-40),(1.0,11,4.4,'blue_wool',160))):   # sheep with wings
        e=empty('flsh'); kid(noshadow(solo(sheep31(c),.075,(0,0,-.5),.14,'flsh',w.tin,w.tout)),e)
        for sg in(-1,1): q=empty('shw'); q.parent=e; kid(noshadow(solo({(sg*a,b,0):'white' for a in range(9) for b in range(-3,4-a//3)},.075,(0,0,0),.25,'flsh',w.tin,w.tout)),q); anim(q,lambda t,sg=sg,i=i:((sg*.30,0,.42),(0,-sg*(12+40*sin(t*17+i)),0)),w.tin,w.tout,True)
        anim(e,lambda t,x=x,y=y,z=z,i=i,rz=rz:((PX+x+.5*sin(t*1.5+i),y,z+.22*sin(t*3+i)),(6*sin(t*2+i),0,rz+20*sin(t*1.3+i))),w.tin,w.tout,True)
    for i,(a,b) in enumerate((('autA','white'),('blue_wool','sunf'),('pink_wool','white'),('autA','white'),('sunf','inkb'))): swim31(lambda t,i=i:(PX+3.8*cos(t*1.3+i*1.26),1.6+2.6*sin(t*1.3+i*1.26),1.3+.52*i+.2*sin(t*3+i)),w.tin,w.tout,.050,fish31(a,b),.22)
    pm=flowmat('upfall',('#2a8ae0','#4ab0f4','#a8e4ff','#ffffff'),.75,K=[(w.tin,.75),(15.47,.75),(15.54,.01)],px=6,sc=.7,sp=1.0,flow=(0,0,-3.0)); sheet_('upfall',[(-7,12.9,0),(-4.4,12.9,0),(-4.4,12.9,26),(-7,12.9,26)],pm,w); halo(w,[((-5.7,12.4,.6),5)],'#e0f8ff',.5)
    big=noshadow(sunflow31(w,(PX,-2.55,1.36))); [(o.animation_data_clear(),show(o,w.tin,14.20)) for o in big]; [sunflow31(w,(PX+x,y,z),s_,rz,'sfl%d'%i) for i,(x,y,z,s_,rz) in enumerate(((-3.0,.9,1.7,.060,18),(3.0,-.2,1.5,.055,-20),(-4.6,3.6,2.4,.080,12),(4.9,3.2,2.2,.075,-14),(-2.4,5.6,2.0,.07,6)))]
    puffs(w,[(PX+a,b,c,s_,i%6,v) for i,(a,b,c,s_,v) in enumerate(((-30,60,20,.9,.5),(32,64,24,.9,-.5),(-62,90,34,1.2,.4),(64,90,32,1.2,.4)))]); fall(w,('#ffe27a','#ffffff','#ffb0d0'),220,(PX-7,PX+7,-1.4,14,.1,9),(.5,.1,.45),.075,.5,2.2,'petal',.35,621,1.3); butterflies(w,(('#ff8ad0','#fff0fa'),('#ffd24a','#ff8a3a'),('#7ad0ff','#f0fbff')),14,(PX-4,PX+4,-1,6,.7,4),.20,6,1.1,1.5)
    for x,y,z,c,e_ in((PX-3,-3,3,'#fff4d8',110),(PX+3,-2,2.6,'#ffe0b0',80)):
        l=nospec(lamp(w,(x,y,z),c,e_,1.2)); l.data.animation_data_clear(); [(setattr(l.data,'energy',v),l.data.keyframe_insert('energy',frame=t*FPS)) for t,v in((w.tin,e_),(15.47,e_),(15.53,0))]
# ---- 8. dark lounge with one lamp
def throne31():
    """red and gold throne to -y. The seat is 5 cells high (0.36 m at size .072)"""
    S={}; put3(S,-6,5,-5,4,0,2,'gilt'); put3(S,-5,4,-6,3,3,4,'thru'); [put3(S,a,a+1,-6,4,3,9,'gilt') for a in(-8,6)]; [put3(S,a,a+1,-7,3,10,10,'giltcarv') for a in(-8,6)]; put3(S,-8,7,4,5,0,29,'gilt'); put3(S,-6,5,3,3,5,27,'thru'); [put3(S,a,a+1,4,5,30,34,'gilt') for a in(-8,6)]; put3(S,-3,2,4,5,30,33,'giltcarv'); put3(S,-1,0,3,5,34,36,'crym'); return S
def hlounge(w):
    W=w.W; r=random.Random(67)
    for x in range(-7,8):
        for y in range(-8,8): W[(x,y,-1)]='nrbk' if (x+y)%2 else 'nrwh'; W[(x,y,6)]='walnd'
    for x in range(-7,8):
        for z in range(6): W[(x,6,z)]='walnc' if z in(0,1) and x%2 else 'waln' if z<=1 else 'walnd' if z==5 else 'wpap'
    for sg in(-1,1):
        for y in range(-8,7):
            for z in range(6): W[(sg*6,y,z)]='waln' if z<=1 else 'walnd' if z==5 else 'wpap'
    for x in(-5,-4,4,5):
        for z in range(0,5): W[(x,5,z)]=('bshA','bshB','bshC','bshD')[(x+z)%4]
    emit(w,near=nof31); P=[(throne31(),.072,TR(PX,.62,0))]; T_={}; put3(T_,-1,0,-1,0,0,9,'gilt'); [T_.__setitem__((a,b,10),'walnd') for a,b in cellround(5)]; put3(T_,-4,3,-4,3,0,0,'gilt') if False else None
    for sg in(-1,1): P.append((T_,.075,TR(PX+sg*1.75,.9,0)))
    P.append((gramS(),.040,TR(PX-1.75,.95,.84)@RZ(pi*.86))); C_={}; put3(C_,-3,2,-3,2,0,0,'gilt'); put3(C_,-2,1,-2,1,1,4,'ruinjalil') if False else None; P.append((cat31(),.045,TR(PX+1.75,.85,.84)@RZ(-.35)))
    PT={}; put3(PT,-8,7,0,0,-10,9,'gilt'); P+=[({(0,0,0):'pt4'},1.25,TR(PX-2.4,5.95-.03+.60,3.2)),(PT,.09,TR(PX-2.4,5.96,3.2)),({(0,0,0):'pt3'},1.25,TR(PX+2.4,5.95+.57,3.2)),(PT,.09,TR(PX+2.4,5.96,3.2))]
    multiw('loung',P,w,.03); BL=[]
    for k in range(13): BL.append(((PX,5.86,1.75+k*.24),(2.3,.05,.14)))    # window with blinds, city light behind
    on(ns(cubes(BL,plainmat('blind31','#3a2418',.02),None,'blind')),w); on(ns(cubes([((PX,5.92,3.2),(2.3,.02,3.1))],plainmat('blg31','#ff9a50',.55,fog=False),None,'blg')),w); halo(w,[((PX,5.4,3.2),5)],'#ff8a40',.18,1.7)
    PAL={}; put3(PAL,-3,2,-3,2,0,6,'terracotta'); ball30(PAL,0,0,13,5.2,('hedge','jng_leaves','hedge'),r); multiw('plt',[(PAL,.10,TR(PX+sg*4.0,2.4,0)) for sg in(-1,1)],w,.02)
    wet(w,.004,-7,8,-8,6,.20,.84,'#fff0dc',.02); probe(w,.004,.5,0,7,8); orbs(w,('#ffd890',),50,(PX-3,PX+3,-3,4,.4,4.6),.020,.35,.10,6,.35,631,1.0,4,1.0)
def lampL(w,t0,t1,on_,swing,K=((0,1),)):
    """the hanging lamp: on_(t) 0..1, swing(t) degrees. Turns about its hook at the ceiling"""
    e=empty('lampL'); S={}
    for k in range(8): [S.__setitem__((a,b,-k),'gilt' if k in(0,7) else 'mahog') for a,b in cellround(1.2+k*.72) if math.hypot(a,b)>k*.72-.4 or k<1]
    put3(S,0,0,0,0,1,62,'iron'); q=empty('lampQ'); q.parent=e; q.location=(0,0,-2.92); kid(noshadow(solo(S,.047,None,.10,'lampL',t0,t1)),q)
    m=plainmat('lampLb','#ffd890',6.0,fog=False); o=ns(cubes([((0,0,-.29),(.23,.23,.19))],m,None,'lampL')); o.parent=q; show(o,t0,t1); emkey(m,[(t0+i/60,6.5*on_(t0+i/60)+.03) for i in range(int((t1-t0)*60)+1)])
    l=nospec(lamp(w,(0,0,0),'#ffcf8a',0,.25)); l.data.animation_data_clear(); l.data.use_shadow=True; l.parent=q; l.location=(0,0,-.62); l2=nospec(lamp(w,(0,0,0),'#ffb868',0,1.2)); l2.data.animation_data_clear(); l2.location=(PX,-2.6,2.0)
    for i in range(int((t1-t0)*60)+2): t=t0+i/60; [(setattr(a.data,'energy',v*on_(t)),a.data.keyframe_insert('energy',frame=t*FPS)) for a,v in((l,300),(l2,55))]
    anim(e,lambda t:((PX,-.25,5.9),(3*sin(t*2.1),swing(t),0)),t0,t1,True); return e,q
# ---- 9. the big stage
SLED=8.0
def hstage(w,ton):
    """dark until ton, then everything comes on (the bright things belong to the second world, see hshow)"""
    W=w.W; r=random.Random(78); S={}
    for x in range(-16,17):
        for y in range(-7,20):
            for z in(-3,-2,-1): (S.__setitem__((x,y,z),'stgf' if z==-1 else 'neoP' if False else 'inkb') if z==-1 or y==-7 or abs(x)==16 else None)
    emit(w,S,.5,(PX-.25,0,0),near=nof31,nm='stg')
    for x in range(-34,36):
        for y in range(-40,14):
            if not(abs(x)<=8 and y>=-4): W[(x,y,-3)]='flo0'
    emit(w,near=nof31); T_={}                                              # truss over the stage
    for z0,y0 in((0,0),(0,40)):
        for x in range(-90,91): [T_.__setitem__((x,y0+b,z0+c),'chrome') for b in(0,5) for c in(0,5) if True]; (([T_.__setitem__((x,y0+k,z0+k),'metal') for k in range(6)] if x%6==0 else None))
    P=[(T_,.10,TR(PX,-1.2,8.8))]; TV={}; [put3(TV,a,a,b,b,0,95,'chrome') for a in(0,5) for b in(0,5)]; [TV.__setitem__((k%6,0,z*8+k%8),'metal') for z in range(12) for k in range(6)]; P+=[(TV,.10,TR(PX+sg*8.6-.25,-1.2,-.4)) for sg in(-1,1)]
    SPK={}; put3(SPK,-5,4,-4,3,0,17,'inkb')
    for z,q in((4,3.2),(12,3.2)): [SPK.__setitem__((a,-5,z+b),'netA' if math.hypot(a,b)>q-1.2 else 'chrome' if math.hypot(a,b)<1.3 else 'blks') for a,b in cellround(q)]
    for sg in(-1,1):
        for k in range(4): P.append((SPK,.115,TR(PX+sg*6.4,-.6+.10*k,2.05*k)))
        P.append((SPK,.085,TR(PX+sg*3.5,-2.6,-.0)@RZ(sg*.5)))
    [rework(o,w.tin,w.tout+.03) for o in (multiw('truss',P,w,.02) or [])]; G=[{},{},{},{}]
    for a in range(-25,26):
        for b in range(27):
            d=math.hypot(a,b-12); q=int((math.atan2(b-12,a)/tau+.5)*28)%2; k=3 if int(d) in(6,7,14,15,22,23) and (a+b)%2==0 else 2 if d<4.2 else q; G[k][(a,0,b)]='x'
    for k,(c,hi) in enumerate((('#ff1f90',1.15),('#5a18c8',.95),('#3a0f9c',.9),('#30e8ff',1.6))):
        m=plainmat('ledb%d'%k,c,.0,.5,fog=False); bc=[n for n in m.node_tree.nodes if n.type=='BSDF_PRINCIPLED'][0].inputs['Base Color']; bc.default_value=(.010,.006,.016,1) if not bc.is_linked else bc.default_value; on(ns(cubes([((PX+x*.375,SLED,.35+z*.375),(.34,.10,.34)) for x,_,z in G[k]],m,None,'ledb')),w); K_=[(w.tin,.004),(ton-.034,.008)]
        for n in range(8): t=ton+n*.163; K_+=[(t,hi*(1.5 if n in(0,3) else 1.05) if (n+k)%2 or k>1 else hi*.55)]
        emkey(m,K_)
    FR_=[((PX+sg*9.6,SLED-.1,5.3),(.25,.25,10.6)) for sg in(-1,1)]+[((PX,SLED-.1,z),(19.4,.25,.25)) for z in(.1,10.5)]; on(ns(cubes(FR_,metal('ledf','#c8a860',.25,.10),None,'ledf')),w)
    CR=[]
    for y in range(26):
        for x in range(-22,23): (CR.append((PX+x*.60+r.uniform(-.14,.14),-4.7-y*.70+r.uniform(-.14,.14),-1.5,180)) if r.random()<.92 else None)
    fans(w,CR,('#2a2444','#3a2444','#20304a','#442434','#2c2c3c'),.34,9,True,.03,1.42); rework(wet(w,.004,-7,8,-4,9,.22,.90,'#ffe8ff',.02),w.tin,w.tout+.05); rework(probe(w,.004,.5,2,8,7),w.tin,w.tout+.02); return CR
def hshow(w,CR,t9):
    """everything that shines, from the hit on"""
    r=random.Random(79); C4=('#ff3aa8','#40e8ff','#ffd040','#a060ff'); spots(w,[((PX+x,-1.0,8.7),(PX+x*.3-3,-3.4+.2*x,0),(PX+x*.6+3,.6,0),1.5,c,p_) for x,c,p_ in((-7,C4[0],1.3),(-4.6,C4[1],1.0),(-2.2,C4[2],1.5),(2.2,C4[2],1.2),(4.6,C4[1],1.4),(7,C4[0],1.1))],.55)
    LZ=[]
    for sg in(-1,1):
        for k in range(9): a=rad(-6+k*9); LZ.append(((PX+sg*7.6,3.2,7.6),(PX+sg*7.6-sg*30*sin(a),3.2-34*cos(a),7.6+3.4*sin(k*1.7)),(PX+sg*7.6-sg*30*sin(a+.24),3.2-34*cos(a+.24),6.2+3.4*sin(k*1.7+1)),.10,C4[(k+(sg>0))%2],1.3+.1*k))
    spots(w,LZ,2.6); spots(w,[((PX+x,SLED+1.5,-1),(PX+x*1.5,SLED+4,40),(PX+x*2.0,SLED+4,40),1.6,c,2.0) for x,c in((-12,C4[0]),(-9,C4[1]),(9,C4[1]),(12,C4[0]))],.8)
    for k,x in enumerate((-5.6,-4.2,-2.8,2.8,4.2,5.6)): h=3.4 if abs(x)>4 else 2.5; fall(w,('#fff0a0','#ffc030','#ff7a18','#ff3a10'),70,(PX+x-.24,PX+x+.24,2.9,3.4,.05,h),(.15*(-1)**k,0,7.5),.15,.25,5,'box',1.9,660+k,2.2)
    halo(w,[((PX+x,3.0,1.4),4.4) for x in(-5,-3,3,5)],'#ff8a30',.40); halo(w,[((PX+x,-1.4,8.6),2.6) for x in(-7,-4.6,-2.2,2.2,4.6,7)],'#ffffff',.8); halo(w,[((PX,SLED-1,5),19)],'#ff50b0',.22,1.7)
    LS=[((x+r.choice((-.32,.32)),y-.05,z+1.55+r.uniform(-.1,.3)),(.05,.05,.30)) for x,y,z,_ in r.sample(CR,min(210,len(CR)))]
    for k,c in enumerate(C4): o=on(ns(cubes(LS[k::4],plainmat('stick31'+c,c,4.0,fog=False),None,'stick31')),w); anim(o,lambda t,k=k:((.10*sin(t*9.6+k),0,.10*abs(sin(t*9.63/2+k*.3))),),w.tin,t9)
    fall(w,('#ffd24a','#ff5ab0','#60e8ff','#ffffff'),620,(PX-9,PX+9,-14,6,-1,10),(.2,-.1,-1.5),.085,.5,4,'box',.8,641,1.5)
    for x,y,z,c,e_ in((PX-4,-2.4,4,C4[0],420),(PX+4,-2.4,4,C4[1],420),(PX,-3.2,3.4,'#fff4e0',190),(PX,4.6,3,'#ffb060',300),(PX,-9,4,'#c060ff',700)): nospec(lamp(w,(x,y,z),c,e_,1.4))
# ---- 10. lake at dawn
def hlake(w):
    W=w.W; r=random.Random(89); IS=((-7,5.5,3.0),(8,7,3.4),(-14,13,4.4),(15,16,5),(-4.4,18,3.6),(6,24,4.4),(-24,24,6),(25,28,6),(-6.4,-2.4,1.8),(7.4,-1.6,1.9))
    for x in range(-60,62):
        for y in range(-10,84):
            l=max(R-math.hypot(x+.5-a,y+.5-b)+1.1*nz(x,y,.35,3) for a,b,R in IS); far=max(0,(y-52-6*nz(x,y,.06,2))*.62,(abs(x)-38-6*nz(x,y,.07,1))*.5)
            if far>0:
                h=int(min(26,far+3.2*nz(x,y,.10,4)+9*max(0,nz(x*.6,y*.6,.10,5)))); [W.__setitem__((x,y,z),('snow' if h>13 and z>h-4 else 'grass' if h<6 and z==h-1 else 'mossst' if h>6 else 'dirt')) for z in range(max(-1,h-5),h)]
            elif l>0:
                h=1 if l>1.6 else 0; W[(x,y,-1)]='sand' if l<.8 else 'dirt'; W[(x,y,0)]='grass' if h else 'grass'; 
                if r.random()<.30: W[(x,y,1)]=r.choice(('tulip','daisy','tall_grass','lavender','tulip'))
    for i,(a,b,R) in enumerate(IS[:8]): cherryT(W,int(a),int(b),1,3+int(R>4)*2,r,3 if R<4 else 4)
    emit(w,near=nof31); water(w,-.12,-60,62,-12,56,'#e8a0b0',.96,.02,.018,2,mir=.66); rework(probe(w,-.12,.5,8,16,18),w.tin+.06,99); P=[]; HL=[]; D={}
    for y in range(-30,14):                                               # jetty of planks
        for x in range(-9,10): (D.__setitem__((x,y,0),'whpave' if False else 'cherry_planks') if y%5 or abs(x)==9 else D.__setitem__((x,y,0),'cherry_log'))
    for y in range(-28,14,10):
        for x in(-9,9): put3(D,x,x,y,y,-4,6 if y>-20 else 1,'cherry_log')
    P.append((D,.18,TR(PX-.09,.0,-.18)))
    for sg in(-1,1): P.append((lantS('gbry'),.055,TR(PX+sg*1.62,2.25,1.12))) ; HL.append(((PX+sg*1.62,2.25,1.30),1.7))
    for i in range(26):                                                   # lanterns that float on the lake
        a,b=r.uniform(-11,11),r.uniform(3.5,26)
        if any(math.hypot(a-x,b-y)<R+.8 for x,y,R in IS) or abs(a)<1.9 and b<4: continue
        S={}; put3(S,-3,2,-3,2,0,0,'waln'); put3(S,-2,1,-2,1,1,5,'waxglow'); put3(S,-3,2,-3,2,6,6,'gilt'); P.append((S,.085,TR(PX+a,b,-.12)@RZ(r.random()))); HL.append(((PX+a,b,.2),2.0))
    multiw('lakep',P,w,.06); halo(w,HL,'#ffb860',.42,1.8); LP=[]
    for _ in range(60): a,b=r.uniform(-9,9),r.uniform(-3,14); (LP.append(((PX+a,b,-.10),(r.uniform(.3,.6),)*2+(.04,))) if abs(a)>2.0 and not any(math.hypot(a-x,b-y)<R+.4 for x,y,R in IS) else None)
    on(ns(cubes(LP,plainmat('lpd31','#4fa84a',.12),None,'lpd')),w); on(ns(cubes([((p[0],p[1],p[2]+.10),(.20,.20,.16)) for p,_ in LP[::2]],plainmat('lts32','#ff9ac8',.6),None,'lts')),w)
    for i in range(6): flyer(lambda t,i=i:(PX-13+6.5*(t-20.8)+1.4*i,15+1.5*sin(i*2),5.8+.8*i*.5+.5*sin(t*2.2+i)),w.tin+.1,99,.085,'white','ivory',2.6,i*.9,em=.35)
    fall(w,('#ffb4d6','#ffe0ee','#ff8ab8'),430,(PX-8,PX+8,1.2,15,-.1,10),(.5,.05,-.7),.10,.5,2.2,'petal',.30,651,1.3); fall(w,('#ffb4d6','#ffe0ee'),70,(PX-4,PX+4,-4,-1.4,-.1,5),(.5,.05,-.7),.055,.3,2.2,'petal',.30,653,1.3); puffs(w,[(PX-40,82,24,1.0,1,.4),(PX+38,84,27,1.0,2,.4),(PX-70,100,40,1.3,3,.3),(PX+72,100,42,1.3,4,.3)])
    raybeam(w,[((PX-10,24,18),(PX-3,4,0),3.4),((PX+11,26,19),(PX+4,5,0),3.2)],'#ffd8c0',.07)
    for x,y,z,c,e_ in((PX-2.6,-2.4,2.6,'#ffe4d8',90),(PX+2.8,-1.4,2.4,'#ffc0c8',80)): nospec(lamp(w,(x,y,z),c,e_,1.2))
