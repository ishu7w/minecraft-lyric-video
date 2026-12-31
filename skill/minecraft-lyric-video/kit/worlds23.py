# worlds23.py: High On You. Heart roller coaster in truck-art colours, a house he circles while the seasons turn over, giant chess hall, treasure vault
SHINY|={'cheg','chei','vltf','vltg'}
GLOWB.update({'tkA':.22,'tkB':.24,'tkC':.26,'tkD':.24,'scoA':.10,'scoB':.10,'scoC':.16,'scoD':.08,'qnA':.20,'qnB':.20,'qnC':.22,'qnD':.22,'qnE':.20,'hallw':.08,'halld':.05,'chei':.05,'chbd':.16,'safg':.26,'vltg':.12,'stbo':.06,'rdwi':.08,'gaut':.06})
# ---------------------------------------------------------------- tools
def setm(o,M,f=None):
    o.rotation_mode='QUATERNION'; l,q,s_=M.decompose(); o.location=l; o.rotation_quaternion=q
    if f is not None: o.keyframe_insert('location',frame=f); o.keyframe_insert('rotation_quaternion',frame=f)
def rig(e,fn,t0,t1):
    """moves an empty with a whole matrix: fn(t)"""
    e.rotation_mode='QUATERNION'; pq=None
    for f in range(int(t0*FPS)-1,int(t1*FPS)+2):
        l,q,_=fn(f/FPS).decompose()
        if pq and pq.dot(q)<0: q.negate()
        pq=q.copy(); e.location=l; e.rotation_quaternion=q; e.keyframe_insert('location',frame=f); e.keyframe_insert('rotation_quaternion',frame=f)
def atm(obs,M):
    for o in obs: setm(o,M)
    return obs
def tag(text,s_,c,em=1.2,edge=None):
    """small block letters: middle at 0, facing -y"""
    if text==MARK: s_*=min(1,24/wwidth(text))
    x=-wwidth(text)/2; it=[]
    for ch in text:
        g=F[ch]
        for r in range(7):
            for a in range(len(g[0])):
                if g[r][a]=='1': it.append((((x+a+.5)*s_,0,(3-r)*s_),(s_*1.02,)*3))
        x+=len(g[0])+1
    o=cubes(it,plainmat('tag'+c,c,em),None,'tag'); o.visible_shadow=False; return o
def ell(S,c,r,b):
    """solid rounded block body. b(x,y,z) or a block name"""
    for x in range(int(c[0]-r[0])-1,int(c[0]+r[0])+2):
        for y in range(int(c[1]-r[1])-1,int(c[1]+r[1])+2):
            for z in range(int(c[2]-r[2])-1,int(c[2]+r[2])+2):
                if ((x-c[0])/r[0])**2+((y-c[1])/r[1])**2+((z-c[2])/r[2])**2<=1: S[(x,y,z)]=b(x,y,z) if callable(b) else b
def wheelT():
    """painted wheel, used on the coaster car and on the scooter (one hidden change)"""
    S={}
    for a,b in cellround(7.4):
        d=math.hypot(a,b); k=int(((math.atan2(b,a)/tau+1)*5)%1*2)
        c='mahog' if d>6.6 else 'gilt' if d>5.6 else 'mari' if d<1.7 else ('curt' if k else 'gilt') if d<4.6 else 'tkA'
        for y in(0,1): S[(a,y,b)]=c
        if d<3.0: S[(a,-1,b)]='mari'
        if 5.6<d<=6.6 and k: S[(a,-1,b)]='shine' if int(d*7+a)%5==0 else 'gilt'
    return S
def wheelo(par,loc,rz,size,t0,t1,spin):
    """a turning wheel, front to -y (then turned by rz)"""
    e=empty('whl'); e.parent=par; e.location=loc; e.rotation_euler=(0,0,rad(rz)); e2=empty('whs'); e2.parent=e; kid(noshadow(solo(wheelT(),size,(-size/2,-size,-size/2),.16,'whl',t0,t1)),e2)
    for f in range(int(max(t0,-.1)*FPS)-1,int(min(t1,DUR)*FPS)+2): e2.rotation_euler=(0,spin(f/FPS),0); e2.keyframe_insert('rotation_euler',index=1,frame=f)
    return e
# ---------------------------------------------------------------- A. the coaster
SL=rad(-36); CS_,SN_=cos(SL),sin(SL); TF=TR(PX,0,0)@RX(SL)
TK=lambda x,s_,h:V3((PX+x,s_*CS_-h*SN_,s_*SN_+h*CS_))          # place on the track: side, along, above
SA=lambda t:9.0*t+1.3*t*t
CARM=lambda t:TR(*TK(0,SA(t),0))@RX(SL)
def coachS(A,B,C,seat=True):
    """truck-art car, 0.1 m cells, front to +y"""
    S={}
    for y in range(-12,12):
        for x in range(-8,8):
            S[(x,y,0)]='gilt' if x in(-8,7) or y in(-12,11) else 'mahog'; S[(x,y,1)]='mahog'
        for sg in(-8,7):
            for z in range(1,7): S[(sg,y,z)]='gilt' if z in(1,6) else B if z==5 else A
            if y%4<2: S[(sg,y,7)]='mari' if y%8<4 else 'marid'
            o_=sg+(1 if sg>0 else -1)
            if y%3==0: 
                for z in range(-3,1): S[(o_,y,z)]=('scoC','mari','gilt','scoC')[z+3] if y%6 else ('mari','scoD','gilt','mari')[z+3]
            if y%6==2:
                for q in((0,3),(1,3),(-1,3),(0,4),(0,2)): S[(o_,y+q[0],q[1])]='shine' if q==(0,3) else 'scoC'
    for x in range(-8,8):
        for z in range(1,7): S[(x,11,z)]='gilt' if z in(1,6) else C
        h=15-int((abs(x+.5)/8)**2.4*8) if seat else 7
        for z in range(1,h+1): S[(x,-12,z)]='gilt' if z==h or x in(-8,7) else B if (abs(x+.5)+abs(z-8))<4 else A
        if seat and x%2==0: S[(x,-12,h+1)]='mari' if x%4==0 else 'scoC'
    if seat:
        for x in range(-7,7):
            for y in range(-10,-3): S[(x,y,2)]=S[(x,y,3)]='curt' if (x//2)%2 else 'scoC'; S[(x,y,4)]='curt' if (x//2)%2 else 'scoC'
            for z in range(4,12): S[(x,-11,z)]='curt' if (x//2)%2 else 'scoC'
        for p in((-1,-12,12),(0,-12,12),(-2,-12,11),(1,-12,11),(-1,-12,10),(0,-12,10),(-1,-12,11),(0,-12,11)): S[(p[0],p[1]-1,p[2])]='hrt'
    else:
        for x in range(-7,7):
            for y in range(-11,11): S[(x,y,6)]=C if (x//3+y//3)%2 else A; 
        r=random.Random(5)
        for _ in range(70): S[(r.randint(-7,6),r.choice((-11,-10,-9,8,9,10)),7)]=r.choice(('mari','marid','blos1','scoC'))
    return S
def archS(hw,h,A,B,C,plate=True):
    """painted gate over the track, 0.25 m cells"""
    S={}
    for sg in(-1,1):
        for z in range(-6,h+3):
            for a in range(3):
                for y in(0,1): S[(sg*(hw+a)-(sg<0),y,z)]='gilt' if z%8==0 else (A if (z//4)%2 else B)
        for k in range(5): S[(sg*(hw+1)-(sg<0),0,h+3+k)]=S[(sg*(hw+1)-(sg<0),1,h+3+k)]='gilt' if k>2 else C
    for x in range(-hw,hw):
        c=int(6*cos((x+.5)/hw*pi/2)**.8+1.5*abs(cos((x+.5)/hw*pi*2)))
        for z in range(h,h+3+c):
            for y in(0,1): S[(x,y,z)]='gilt' if z in(h,h+2+c) else (C if z>h+2+c-3 else A if (x//2)%2 else B)
        n=int(3+2.5*abs(sin((x+.5)*.62)))
        for z in range(h-n,h): S[(x,0,z)]='mari' if (x+z)%3 else 'marid'
        if x%4==0: S[(x,-1,h+1)]='lampbox'
    for x in(-1,0): 
        for k in range(4): S[(x,0,h+9+k)]='gilt' if k<3 else 'shine'
    return S
def melasky(w,t1):
    """evening sky with a painted roller coaster, fields and a fair far below"""
    r=random.Random(23); T9=t1-.5/FPS
    def pin(o,M=TF,sh_=False): setm(o,M); o.visible_shadow=sh_; show(o,-1,T9); return o
    s0,s1=-46,84; n=int((s1-s0)/.8)
    for x in(-.62,.62): pin(cubes([((x,s0+(s1-s0)*(i+.5)/30,-.16),(.13,(s1-s0)/30,.12)) for i in range(30)],plainmat('raila','#ffc83c',.5,.3),None,'rail'))
    pin(cubes([((0,s0+(s1-s0)*(i+.5)/30,-.55),(.42,(s1-s0)/30,.42)) for i in range(30)],plainmat('railb','#f0357c',.18),None,'rail'))
    for k,c in enumerate(('#17a8a4','#ff5a9c','#ffd23c')): pin(cubes([((0,s0+i*.8,-.30),(1.9,.26,.10)) for i in range(n) if i%3==k],plainmat('slp'+c,c,.22),None,'slp'))
    pts=[(sg*1.02,s0+i*1.6,-.24) for i in range(int((s1-s0)/1.6)) for sg in(-1,1)]; pin(cubes([(p,(.15,.15,.15)) for p in pts],plainmat('trb','#fff0b0',6,fog=False),None,'trb')); halo(w,[(TF@V3(p),.8) for p in pts],'#ffc860',.55,1.8,.2)
    it,it2=[],[]                                                                                           # painted legs down to the fields
    for i in range(-5,11):
        q=TK(0,i*8+3,-.7)
        for sg in(-1,1): it.append(((q.x+sg*1.5,q.y,(q.z-90)/2),(.30,.30,q.z+90)))
        for k in range(9): z=q.z-1.5-k*4.5; it2.append(((q.x,q.y,z),(3.0,.18,.22))); 
        it2.append(((q.x,q.y,q.z-.1),(3.4,.4,.35)))
    for a,c in((it,'#fff0dc'),(it2,'#17a8a4')): o=cubes(a,plainmat('leg'+c,c,.16),None,'leg'); o.visible_shadow=False; show(o,-1,T9)
    AR_=[archS(13,22,'tkA','sunh','tkB'),archS(13,22,'tkB','tkC','tkA'),archS(13,22,'tkD','tkC','tkB')]
    multi('arch',[(AR_[k%3],.25,TF@TR(0,s_,0)) for k,s_ in enumerate((-31,-20,-9,37,48,59,70))],w,0,False); multi('archb',[(archS(15,24,'tkB','tkA','tkC'),.25,TF@TR(0,26,0))],w,0,False)
    halo(w,[(TF@V3((x*.25,s_-.4,5.9)),1.3) for s_ in(-20,-9,26,37,48) for x in(-12,-4,4,12)],'#ffc860',.45,1.8,.2)
    for i in range(6):                                                                                      # strings of little flags along the track
        for sg in(-1,1): a,b=TK(sg*3.2,-20+i*11,4.6),TK(sg*3.2,-9+i*11,4.6); garland(w,a,b,.9,('#ff4f8a','#ffd23c','#17a8a4','#ffffff'),.17,20)
    # the ground, 90 m below
    Z=-92; G={k:[] for k in('#f4c414','#e8b20e','#58a83a','#3f8c34','#d8b060','#8a5a34','#2f9ab8','#b8d84a')}; ks=list(G)
    for i in range(-15,16):
        for j in range(-12,24):
            c=ks[6] if abs(i*12+9*sin(j*.5)-22)<7 else r.choices(ks,(9,6,6,5,3,2,0,3))[0]; G[c].append(((i*12,j*12,Z-(1.2 if c==ks[6] else r.random()*.6)),(11.2,11.2,2)))
    for c,q in G.items(): o=cubes(q,plainmat('fld'+c,c,.26),None,'fld'); o.visible_shadow=False; show(o,-1,T9)
    tr=[((r.uniform(-150,150),r.uniform(-60,250)),r.uniform(3,7)) for _ in range(330)]; 
    for c in('#2f7a34','#4a9a3a','#e8a02c'): o=cubes([((p[0],p[1],Z+1+h*.7),(h*.62,h*.62,h*1.3)) for i,(p,h) in enumerate(tr) if i%3==('#2f7a34','#4a9a3a','#e8a02c').index(c)],plainmat('ftr'+c,c,.12),None,'ftr'); o.visible_shadow=False; show(o,-1,T9)
    hs=[(r.uniform(-90,-14),r.uniform(60,150)) for _ in range(44)]; o=cubes([((x,y,Z+4),(7,7,6)) for x,y in hs],plainmat('fhs','#f0c8a0',.18),None,'fhs'); show(o,-1,T9); o=cubes([((x,y,Z+7.6),(8.4,8.4,1.4)) for x,y in hs],plainmat('fhr','#d8503c',.16),None,'fhr'); show(o,-1,T9); o=cubes([((x+q,y-3.7,Z+4),(1.4,.4,1.8)) for x,y in hs for q in(-2,2)],plainmat('fhw','#ffd870',4),None,'fhw'); show(o,-1,T9)
    # the big wheel and tents of the fair
    WZ=V3((40,118,Z+31)); e=empty('fw'); R=26; it={'#ffd23c':[],'#ff4f8a':[],'#17a8a4':[]}; B=[]
    for i in range(96): a=i/96*tau; [it[c].append(((q*cos(a),y,q*sin(a)),(1.5,.9,1.5))) for q,c in((R,'#ffd23c'),(R-3,'#ff4f8a')) for y in(-2,2)]; (B.append((R*1.03*cos(a),-3,R*1.03*sin(a))) if i%3==0 else None)
    for i in range(12):
        a=i/12*tau
        for k in range(1,17): it['#17a8a4'].append(((k*1.5*cos(a),0,k*1.5*sin(a)),(.9,3,.9))); (B.append((k*1.5*cos(a),-2.6,k*1.5*sin(a))) if k%4==0 else None)
        it[('#ffd23c','#ff4f8a')[i%2]].append(((R*cos(a),0,R*sin(a)),(5,5,4.4)))
    for c,q in it.items(): o=cubes(q,plainmat('fw'+c,c,.5),None,'fw'); o.parent=e; o.visible_shadow=False; show(o,-1,T9)
    o=cubes([(p,(1.3,1.3,1.3)) for p in B],plainmat('fwb','#fff0b0',7,fog=False),None,'fwb'); o.parent=e; show(o,-1,T9); anim(e,lambda t:(tuple(WZ),(0,t*24,0)),0,t1,True)
    o=cubes([((WZ.x+sg*12*(1-k/12),WZ.y,Z+k*2.6),(1.6,3,3.0)) for sg in(-1,1) for k in range(12)],plainmat('fwl','#fff0dc',.3),None,'fwl'); show(o,-1,T9); halo(w,[(WZ+V3((R*cos(i/12*tau),-4,R*sin(i/12*tau))),13) for i in range(12)],'#ffb050',.35,1.7,.2)
    TS=[]
    for c1,c2 in(('curt','white'),('teal_wool','sunh'),('scoC','scoB')):
        S={}
        for z in range(16):
            for a,b in cellround(8 if z<6 else 9.5*(1-(z-6)/10.5)): d=math.hypot(a,b); (S.__setitem__((a,b,z),c1 if int((math.atan2(b,a)+pi)/tau*12)%2 else c2) if d>(8 if z<6 else 9.5*(1-(z-6)/10.5))-1.6 else None)
        TS.append(S)
    multi('tent',[(TS[i%3],1.0,TR(x,y,Z+1)) for i,(x,y) in enumerate(((14,86),(-6,102),(62,92),(18,132),(78,124),(-26,122),(44,150),(-2,156)))],w,0,False)
    KS=[kiteS(a,b) for a,b in(('curt','sunh'),('teal_wool','white'),('scoC','sunh'),('purple_wool','scoB'),('sunh','curt'))]
    multi('kite',[(KS[i%5],r.uniform(.11,.22),TR(x,y,z)@RZ(r.uniform(-.5,.5))@RX(-.5)@RY(r.uniform(-.5,.5))) for i,(x,y,z) in enumerate(((-7,-6,13),(8,-10,16),(-11,-18,24),(12,-22,27),(-6,8,4),(9,14,1),(-14,22,-4),(13,30,-10),(-9,38,-16),(17,44,-14),(-20,2,12),(20,4,14)))],w,.1,False)
    puffs(w,[(-46,-70,58,2.2,1,1.5),(50,-84,72,2.6,2,-1),(-70,40,10,2.6,3,1),(74,60,-6,2.8,4,-1),(-60,120,-30,3,0,1),(70,150,-26,3,5,1),(-30,-120,96,3,2,1),(34,-130,60,2.4,4,1)],('puffa','puffb','blos1'),.12)
    # the sun behind the top of the track
    q=V3((PX+14,-190,118)); o=cubes([((q.x+a*3,q.y,q.z+b*3),(3,3,3)) for a,b in cellround(10)],plainmat('sunA','#ffe48a',3.4,fog=False),None,'sunA'); o.visible_shadow=False; show(o,-1,T9); halo(w,[(q+V3((0,4,0)),105)],'#ffb060',.75,1.5,.02,near_=20)
    fall(w,('#ff9a14','#ffc23c','#ff6a94'),520,(PX-6,PX+6,-6,34,-24,9),(.2,-.6,-.7),.15,.5,2.4,'petal',.6,71,1.4); orbs(w,('#ffe08a','#ff9ac8'),70,(PX-7,PX+7,-8,40,-28,8),.05,.6,.2,7,.5,72)
def train(t1,HB):
    """the heart car, with two wagons that carry words. Returns the empty that moves"""
    e=empty('train'); T9=t1-.5/FPS; rig(e,CARM,0,t1); kid(noshadow(solo(coachS('tkA','tkC','tkB'),.1,(0,-.05,0),.05,'car',-1,T9)),e)
    for k,(A,B,C) in enumerate((('tkB','tkA','tkC'),('tkD','tkC','tkA'),('tkA','tkB','tkC'),('tkC','tkD','tkB'))): kid(noshadow(solo(coachS(A,B,C,False),.1,(0,-.05-2.75*(k+1),0),.05,'wag',-1,T9)),e); o=cubes([((0,-1.38-2.75*k,.05),(.16,.5,.10))],plainmat('hook','#ffd23c',.3),None,'hook'); o.parent=e; show(o,-1,T9)
    h=empty('hrtA'); h.parent=e; h.location=(0,1.45,.80); h.rotation_euler=(0,0,pi); kid(noshadow(solo(heartcells(),.15,(0,-.075,-.075),.85,'hrtA',-1,T9)),h)
    for f in range(-1,int(t1*FPS)+2): q=HB(f/FPS); h.scale=(q,)*3; h.keyframe_insert('scale',frame=f)
    o=tag(MARK,.030,'#fff4d0',1.6); o.parent=e; o.location=(0,1.225,.16); o.rotation_euler=(0,0,pi); show(o,-1,T9); o=cubes([((0,1.20,.16),(1.0,.05,.32))],plainmat('plt','#8a1230',.12),None,'plt'); o.parent=e; show(o,-1,T9)
    SP_=lambda t:-13*t
    for k in range(3):
        for sg in(-1,1):
            for y in(.72,-.72): wheelo(e,(sg*.92,y-2.75*k,.06),90*sg,.035 if k else .046,-1,T9,(lambda t,sg=sg:SP_(t)*sg*-1))
    return e
def leverS():
    S={}; put3(S,0,1,0,1,0,14,'chrome'); put3(S,-1,2,-1,2,14,18,'hrt'); put3(S,-1,2,-1,2,16,16,'shine'); return S
# ---------------------------------------------------------------- B. round and round her house
SEAS=(('blos1','blos2','blos3','cherry_leaves'),('gmon','lime_leaves','gmud','hedge'),('gaut','gold_leaves','marid','maple_leaves'),('snowr','whpave','icest','packed_snow'))
def treeT(k,h,R,seed):
    r=random.Random(seed); S=chinar(['@0','@1','@2','@3'],h,R,r,'dkbark'); c=SEAS[k]; q={}
    for p,b in S.items():
        if b[0]=='@': 
            if k==3 and (p[0]*7+p[1]*13+p[2]*5)%10<3: continue
            q[p]=c[int(b[1])]
        else: q[p]=b
    return q
def scooterS():
    """0.05 m cells, front to -y"""
    S={}; two=lambda x,y,z:'scoB' if z>10 else 'scoC' if z==10 else 'scoA'
    ell(S,(-.5,9,8.5),(5.0,9.2,6.4),two); [S.pop(p) for p in list(S) if p[2]<4]
    put3(S,-4,3,-9,3,4,5,'scoA'); put3(S,-3,2,-9,3,6,6,'mahog')
    for z in range(4,21):
        hw=5-(z<8)-(z>18)
        for x in range(-hw,hw): S[(x,-10,z)]='scoC' if x in(-1,0) and 6<z<17 else 'scoB' if x in(-hw,hw-1) or z==20 else 'scoA'; S[(x,-11,z)]='scoA' if abs(x+.5)<hw-1 and z<18 else S[(x,-10,z)]
    ell(S,(-.5,-12.2,19.5),(2.6,2.0,2.6),'crmA'); [S.__setitem__((x,-15,z),'waxhot') for x in range(-2,2) for z in range(18,22) if not(x in(-2,1) and z in(18,21))]
    put3(S,-8,7,-10,-10,21,21,'crmA'); put3(S,-9,-7,-10,-9,21,22,'scoC'); put3(S,6,8,-10,-9,21,22,'scoC')
    for sg in(-9,8): put3(S,sg,sg,-10,-10,23,25,'crmA'); put3(S,sg-(sg<0),sg+(sg>0),-10,-10,26,28,'glsA'); [S.__setitem__((sg,-10,k),('scoC','mari','sunh')[k%3]) for k in range(14,21)]
    ell(S,(-.5,-13,5.6),(2.4,6.6,6.4),lambda x,y,z:'scoA' if z>6 else None); [S.pop(p) for p in list(S) if S[p] is None]
    put3(S,-1,0,-12,-11,4,9,'crmA'); put3(S,-4,3,2,15,15,16,'scoB'); put3(S,-4,3,2,15,17,17,'curt'); put3(S,-4,3,2,3,15,17,'gilt'); put3(S,-2,1,18,18,8,10,'redlamp')
    for i in range(-4,4): S[(i,-12,17-int(3.2*(1-((i+.5)/4)**2)))]='mari' if i%2 else 'marid'
    put3(S,-4,3,16,20,15,15,'crmA'); put3(S,-3,2,16,20,16,18,'baskd')
    for x in range(-3,3):
        for y in range(16,21): S[(x,y,19)]=('mari','scoC','hedge','white')[(x*3+y*5)%4]; (S.__setitem__((x,y,20),('mari','blos1')[(x+y)%2]) if (x+y)%3 else None)
    return S
def ringhouse(w,SW,r=random.Random(31)):
    """her round house in the middle of a small town. SW = four worlds, one for each season, that flip into each other"""
    M0=TR(PX,0,0); S={}
    for z in range(0,6):
        for a,b in cellround(8.9 if z==5 else 8.4):
            d=math.hypot(a,b); th=(math.atan2(b,a)/tau+1)%1
            if d<7.0 and z<5: continue
            k=int(th*96)%6; S[(a,b,z)]='giltcarv' if z==5 and d>8 else 'tilrose' if z==5 else 'mhcarv' if z==0 else ('warmwin' if k in(2,3) and z in(1,2,3) else 'gilt' if k in(1,4) and z<4 or (k in(2,3) and z==4) else 'wrose')
    for a,b in cellround(8.6):
        d=math.hypot(a,b); k=int((math.atan2(b,a)/tau+1)*64)
        if d>7.5: S[(a,b,6)]='mhjali' if k%4 else 'gilt'; (S.__setitem__((a,b,7),'gilt') if k%4==0 else None); None
    for z in range(6,21):
        for a,b in cellround(4.2):
            d=math.hypot(a,b); k=int((math.atan2(b,a)/tau+1)*24+.5)%6
            if d>2.6: S[(a,b,z)]='giltcarv' if z in(6,20) else 'timwin' if k in(0,1) and 8<=z<=15 else 'gilt' if k in(5,2) else 'wteal'
    for z in range(20,31):
        q=(z-20)/10; R_=10.4*(cos(q*pi/2)**.72)*(1+.10*sin(pi*min(1,q*1.6)))
        for a,b in cellround(R_):
            d=math.hypot(a,b); k=int((math.atan2(b,a)/tau+1)*20)%4
            if d>R_-1.8 or z>29: S[(a,b,z)]='gilt' if z==20 else ('tkB','tkC','tkA','scoB')[k] if z<23 else ('scoC','sunh','teal_wool','scoB')[k]
    for i in range(64): a=i/64*tau; x,y=int(round(10.2*cos(a))),int(round(10.2*sin(a))); S[(x,y,19)]='lampbox' if i%4==0 else 'mari' if i%2 else 'marid'; (S.__setitem__((x,y,18),'mari') if i%2 else None)
    for k in range(4): S[(0,0,31+k)]='gilt' if k<3 else 'shine'
    multiw('rhouse',[(S,.25,M0)],w,.03); halo(w,[(V3((PX+2.55*cos(i/16*tau),2.55*sin(i/16*tau),4.8)),.9) for i in range(16)],'#ffcf70',.5); 
    for a in(.6,2.7,4.8): lamp(w,(PX+1.9*cos(a),1.9*sin(a),4.1),'#ffc070',60,.3)
    # houses all round
    P_=[]
    for i in range(9):
        a=i/9*tau+.2; H={}; wd=(17,18,17)[i%3]; pal=[LANE[i%len(LANE)],PINKY,LANE[(i+2)%len(LANE)]][i%3]; haveli(H,lambda u,d,z,wd=wd:(u-wd//2,d,z),wd,2+(i%2),pal,random.Random(40+i),7,.6); P_.append((H,.42,M0@RZ(a)@TR(0,-17.6,0)))
    multiw('rtown',P_,w); LS_=bridgelamp(); lp=[]
    for i in range(10): a=i/10*tau+.31; lp.append((LS_,.24,M0@RZ(a)@TR(0,-8.9,0)))
    multiw('rlamp',lp,w); halo(w,[(M0@RZ(i/10*tau+.31)@V3((0,-8.9,3.1)),2.6) for i in range(10)],'#ffc060',.5)
    for i in range(9): a,b=i/9*tau+.2,(i+1)/9*tau+.2; lampstring(w,M0@RZ(a)@V3((0,-16.6,7.2)),M0@RZ(b)@V3((0,-16.6,7.2)),1.6,('#ffd070','#ff7aa8','#7ae0d0'),12,.20)
    # ground and trees of each season
    GR=(('gmud','lawn','rdsp','tilrose'),('gmon','shgrass','gswet','rdmo'),('gaut','litter','rdau','sandst'),('snowr','snowr','rdwi','icest')); far=('#4f9a44','#2f7a44','#b8743a','#e8f0fc')
    for k,W_ in enumerate(SW):
        g1,g2,rd,rb=GR[k]; Q={}
        for a in range(-60,60):
            for b in range(-60,60):
                d=math.hypot(a+.5,b+.5)*.5; th=(math.atan2(b,a)/tau+1)%1
                if d<2.0 or d>23: continue
                if d<=4.75: c=rb if (d<2.5 or d>4.35) else rd
                elif d<5.3: c='mhcarv' if k<3 else 'rdwi'
                else:
                    c=g1 if nz(a,b,.13,k)>-.05 else g2
                    if k==1 and nz(a,b,.10,11)>.24: c='gswet'
                    if int(th*9+.5)%3==0 and abs((th*9+.5)%1-.5)<.10 and d>5.3: c=rd
                Q[(a,b,-1)]=c
                if d>8.6 and c in(g1,g2) and r.random()<(.16,.12,.10,.04)[k] : Q[(a,b,0)]=r.choice(((('blos1','blos4','sunh','bougp'),('hedge','lily','gmon'),('gaut','bougl','pumpkin'),('snowr','icest'))[k]))
                if 8.0<=d<8.45 and int(th*200)%20>4: Q[(a,b,0)]=('hedge','hedge','gaut','snowr')[k]; (Q.__setitem__((a,b,1),r.choice((('blos1','bougp','mari','blos3'),('hedge','wist1','gmon','hedge'),('mari','marid','bougl','gaut'),('snowr','snowr','icest','waxr'))[k])) if r.random()<.55 else None)
        multiw('rgr%d'%k,[(Q,.5,TR(PX+.25,.25,.25))],W_); slabk(W_,-70,71,-70,70,-.56,far[k],.10)
        tp=[]
        for i in range(12): a=i/12*tau+.13+.12*sin(i*5); tp.append((treeT(k,7+i%3,8.2+(i%2)*1.2,60+i%4),.27,M0@RZ(a)@TR(0,-(11.9+.9*(i%3)),0)@RZ(i*1.7)))
        multiw('rtr%d'%k,tp,W_)
        if k==3: multiw('rsnow',[(snowmanS(),.085,M0@RZ(q)@TR(0,-6.6,0)) for q in(.35,2.5,4.4)],W_)
    B=(PX-13,PX+13,-13,13,-.1,8)
    fall(SW[0],('#ffb4cc','#ffffff','#ff8ab0'),900,B,(.5,.2,-.9),.15,.5,2.4,'petal',.5,81,1.2); fall(SW[2],('#ff8a2c','#ffc23c','#d8402c'),800,B,(.9,.3,-1.2),.17,.7,3.0,'petal',.5,82,1.2); fall(SW[3],('#ffffff','#e4f0ff'),1500,B,(.25,.1,-.9),.075,.4,1.0,'flake',.9,83,.9)
    orbs(SW[0],('#ffe08a','#ffb4d8'),50,B,.05,.7,.2,7,.5,84); orbs(SW[2],('#ffb040',),40,B,.05,.7,.2,7,.5,85)
# ---------------------------------------------------------------- C. the chess hall
def queenS(A,B,gem,seed=0):
    """a queen of the chess board in heavy silk and gold, 0.12 m cells, about 3.2 m tall, front to +y"""
    S={}; prof=[7.6,7.6,7.0,6.9,6.6,6.3,5.9,5.5,5.0,4.5,3.9,3.3,2.7,2.7,3.1,3.4,3.2,2.2,1.5,2.5,2.9,2.9,2.5]
    for z,R in enumerate(prof):
        for a,b in cellround(R):
            d=math.hypot(a,b); th=(math.atan2(b,a)/tau+1)%1
            if d<R-1.7 and z not in(1,22): continue
            c='gilt' if z in(0,1,3,12) else 'giltcarv' if z==2 else A if z<12 and int(th*16)%4 else B if z<12 else A if z<17 else 'gilt'
            if z in(5,8) and int(th*24)%3==0: c=gem
            S[(a,b,z)]=c
    for sg in(-1,1):                                                                                       # wide jewelled sleeves and a high collar
        for k in range(6): put3(S,sg*(4+k//2)-1,sg*(4+k//2)+1,-1,1,15-k,16-k,A if k<4 else 'gilt')
        put3(S,sg*5-1,sg*5+1,1,3,9,10,'gilt'); 
        for k in range(5): put3(S,sg*(3+k//2),sg*(3+k//2),-3,-1,17+k,18+k,'gilt' if k in(0,4) else B)
    for i in range(16):
        a=i/16*tau; x,y=int(round(3.4*cos(a))),int(round(3.4*sin(a))); h=3 if i%2 else 5
        for k in range(h): S[(x,y,23+k)]='gilt'
        S[(x,y,23+h)]=gem if i%2==0 else 'shine'; S[(x,y,22)]='gilt'
    ell(S,(-.5+.5,0,26),(2.2,2.2,3.4),A); put3(S,0,0,0,0,29,31,'gilt'); S[(0,0,32)]=gem; S[(-1,3,20)]=S[(1,3,20)]='mahog'; S[(0,4,16)]=gem; return S
def chesshall(w,topple):
    """green and gold hall with a board for a floor. topple = second when the queens fall. Returns nothing; the ring of queens stands 5.3 m from the middle"""
    r=random.Random(33); M0=TR(PX,0,0); Q={}
    for a in range(-34,34):
        for b in range(-46,30):
            u,v=(a+2)//5,(b+2)//5; q=max(abs(a+.5),abs(b+.5))
            e=(a+2)%5 in(0,) or (b+2)%5 in(0,)
            c='chei' if (u+v)%2 else 'cheg'
            if q>21: c='chbd' if q<23 else ('cheg' if (a//2+b//2)%2 else 'halld')
            Q[(a,b,-1)]=c
    multiw('board',[(Q,.25,TR(PX+.125,.125,.125))],w); slabk(w,-60,61,-60,60,-.56,'#0d3a30',.04)
    mandala(w,PX,0,1.25,.05,('#ffd86a','#c81e3c','#ffffff','#0f7a5c','#ffb03c'),.012,12,.25,'cmd')
    cl=(('qnB','qnA','hrt'),('qnC','crmA','sunh'),('qnD','qnA','cryt'),('qnA','qnB','curt'),('qnE','qnA','hrt'),('qnC','qnA','cryc'),('qnB','qnD','sunh'),('qnA','qnE','cryt')); QN=[]
    for i in range(8):
        a=i/8*tau+tau/16; p=V3((PX-5.2*sin(a),5.2*cos(a),0)); D_=V3((-sin(a),cos(a),0)); n0=len(bpy.data.objects); ob=noshadow(multiw('queen%d'%i,[(queenS(*cl[i],i),.12,TR(0,-.92,0)@RZ(pi))],w))
        for o in ob: o.visible_shadow=True; g=o.data.attributes['d'].data; g.foreach_set('value',np.array([.10+.004*(v%40) for v in range(len(g))],'f'))
        e=empty('qe'); kid(ob,e); base=p+D_*.92; e.rotation_mode='QUATERNION'; tc=topple+.022*((i*3)%8); rot=RZ(a)
        def fn(t,base=base,rot=rot,tc=tc):
            u=max(0,t-tc); k=0 if u<=0 else min(1,(u/.36)**2.1); q=90*k
            if u>.36: v=u-.36; q=90-9*abs(sin(v*13))*math.exp(-v*7)
            return TR(*base)@rot@RX(rad(-q))
        rig(e,fn,w.tin-.2,w.tout+.1); QN.append((base+D_*2.4,tc+.36))
    n1=set(bpy.data.objects)
    for k,(p,t) in enumerate(QN): burst(t,(p.x,p.y,.15),['#ffd86a','#fff4d0','#e8c8a0'],60,1.9,.07,.4,.7,1.6,900+k)
    for o in set(bpy.data.objects)-n1: show(o,topple,w.tout-.5/FPS)
    # walls, columns, curtains
    P=dict(wall='hallw',carve='giltcarv',trim='gilt',jal='halld',jalit='sandjalil',win='warmwin'); W1={}; palacewall(W1,-42,42,0,0,44,P,r,.75); 
    multiw('hwall',[(W1,.30,TR(PX,-14.5,0)),(W1,.30,M0@RZ(rad(-90))@TR(-2,-13.0,0)),(W1,.30,M0@RZ(rad(90))@TR(2,-13.0,0)),(W1,.30,M0@RZ(pi)@TR(0,-12.5,0))],w)
    CO={}
    for z in range(0,40):
        for a,b in cellround(3.4 if z<3 or z>36 else 2.4 if z not in(4,35) else 2.9): d=math.hypot(a,b); CO[(a,b,z)]='gilt' if z in(0,2,4,35,37,39) or (int((math.atan2(b,a)/tau+1)*6+z*.18)%6==0 and d>1.6) else 'mala'
    cp=[(i/12*tau+tau/24) for i in range(12)]; multiw('hcol',[(CO,.24,M0@RZ(a)@TR(0,-9.7,0)) for a in cp],w)
    D={}                                                                                                  # red cloth between the columns
    for x in range(-16,17):
        n=int(7+9*(abs(x)/16)**2.2); 
        for z in range(-n,1): D[(x,int(1.1*sin(x*1.1)),z)]='gilt' if z==-n else 'chbd' if z==-n+1 else 'curt'
    multiw('hdrape',[(D,.15,M0@RZ(tau*(i+1)/12+tau/24-tau/24)@TR(0,-9.5,9.3)) for i in range(12)],w)
    FL=[]; CH={}
    for x,y in((-9,-14),(9,-14),(0,-24)): chandelier(w,CH,x*2,y,24,6,'gilt',12,3,.3,FL)
    multiw('hchan',[(CH,.3,TR(PX,0,0))],w); halo(w,[((p[0]+PX,p[1],p[2]),.9) for p,_ in FL],'#ffd080',.55)
    for i in range(12): a=tau*(i+.5)/12+tau/24; halo(w,[(M0@RZ(a)@V3((0,-9.0,3.4)),2.2)],'#ffc060',.35) if i%3==0 else None
    lamp(w,(PX-3.2,3.4,4.2),'#ffd8a0',330,.8); lamp(w,(PX+3.6,-3.0,4.6),'#ffc890',260,.8); lamp(w,(PX,-9,5.5),'#ffb060',420,1)
    fall(w,('#ffd86a','#fff4d0'),420,(PX-9,PX+9,-11,8,.1,8),(.1,.1,-.45),.05,.4,2.6,'flake',1.6,86,1.0); orbs(w,('#ffe08a','#8af0c8'),60,(PX-9,PX+9,-11,7,.3,7),.05,.6,.2,8,.5,87)
# ---------------------------------------------------------------- D. the vault
def eyelights(P,t0,t1,c,blink=()):
    """only her eyes shine in the dark, in the same places as on her face"""
    H=P.J['head']; e=empty('eyl'); e.parent=H; e.location=(0,0,3*PXS)
    for sg in(-1,1):
        q=empty('eyl2'); q.parent=e; A=[((sg*2.0,-4.10,0),(2.0,.10,2.0))]; B=[((sg*1.5,-4.16,0),(1.0,.08,2.0))]; C_=[((sg*1.5-.2,-4.21,.5),(.46,.06,.46)),((sg*1.5+.24,-4.21,-.6),(.26,.06,.28))]
        for it,cc,em in((A,'#d8ecff',1.5),(B,c,2.9),(C_,'#ffffff',9)):
            o=cubes([(tuple(k*PXS for k in p),tuple(k*PXS for k in s_)) for p,s_ in it],plainmat('eyl'+cc+str(em),cc,em,fog=False),None,'eyl'); o.parent=q; o.visible_shadow=False; show(o,t0,t1)
    for f in range(int(t0*FPS)-1,int(t1*FPS)+2):
        t=f/FPS; k=1
        for b in blink: k*=min(1,max(.04,abs(t-b)/.07))
        e.scale=(1,1,k); e.keyframe_insert('scale',frame=f)
    return e
def pedS():
    S={}; put3(S,-5,4,-5,4,0,1,'vltg'); put3(S,-4,3,-4,3,2,13,'vltw'); put3(S,-5,4,-5,4,14,15,'gilt'); [put3(S,a,a,b,b,2,13,'gilt') for a in(-4,3) for b in(-4,3)]; return S
def vault(w):
    """museum of treasures with a round steel door. She stands in the middle, nothing in front of her"""
    r=random.Random(35); M0=TR(PX,0,0); Q={}
    for a in range(-24,24):
        for b in range(-24,22):
            d=math.hypot(a+.5,b+.5); Q[(a,b,-1)]='vltg' if 7.2<d<8.4 or (d<3.2 and d>2.2) else 'vltf' if (a//3+b//3)%2 else 'nightfl'
    multi('vfl',[(Q,.3,TR(PX+.15,.15,.15))],w); slabk(w,-40,41,-40,40,-.60,'#141a2c',.02)
    B={}                                                                                                   # back wall with the hole for the door
    for x in range(-34,34):
        for z in range(0,34):
            d=math.hypot(x+.5,z-13)
            if d<11.4: continue
            B[(x,0,z)]='stbo' if x%6==0 and z%6==0 else 'sted' if x%6==0 or z%6==0 else 'stel'
            if d<13.4: B[(x,1,z)]='safg' if d<12.6 else 'gilt'
            if z in(0,1,32,33): B[(x,1,z)]='gilt'
    multi('vwall',[(B,.2,TR(PX,-4.4,0)),],w)
    CE={(x,y,0):'gilt' if x%8==0 or y%8==0 else 'stbo' if x%8==4 and y%8==4 else 'sted' for x in range(-29,30) for y in range(-23,26)}; multi('vceil',[(CE,.2,TR(PX,0,6.6))],w); LP=[(PX+x,y) for x in(-3.2,-1.6,0,1.6,3.2) for y in(-3.2,-1.6,0)]
    halo(w,[((x,y,6.42),1.5) for x,y in LP],'#ffd890',.5); o=cubes([((x,y,6.52),(.34,.34,.10)) for x,y in LP],plainmat('ceil','#fff0c8',5),w,'ceil'); o.visible_shadow=False
    I={}                                                                                                   # the gold room behind the door
    for x in range(-14,14):
        for z in range(0,27):
            I[(x,-16,z)]='safg' if (x+z)%7 else 'warmwin'
        for y in range(-15,0): I[(x,y,0)]='vltg'
    for i in range(170): x,y=r.randint(-12,11),r.randint(-15,-3); h=int(7*(1-((x+.5)/13)**2)*(1+y/-20)*r.random())+1; [I.__setitem__((x,y,z),r.choice(('gold','coin','gilt','coind'))) for z in range(1,h+1)]
    for i in range(16): I[(r.randint(-11,10),r.randint(-13,-3),r.randint(3,7))]=r.choice(('hrt','cryt','cryc','cryv','shine'))
    multi('vgold',[(I,.2,TR(PX,-4.4,0))],w,.16)
    DR={}                                                                                                  # the round door, open to the side
    for a,b in cellround(11.2):
        d=math.hypot(a,b)
        for y in range(3): DR[(a,y,b)]='gilt' if d>10 else 'stbo' if 8<d<=10 and int((math.atan2(b,a)/tau+1)*16+.5)%2 else 'stel' if d>4 else 'safg'
        if d<3.3 and (abs(a)<1 or abs(b)<1 or d<1.2 or d>2.6): DR[(a,3,b)]=DR[(a,4,b)]='gilt'
    for i in range(12): a=i/12*tau; x,z=int(round(11.4*cos(a))),int(round(11.4*sin(a))); [DR.__setitem__((x,y,z),'crmA') for y in(0,1,2)]
    multi('vdoor',[(DR,.2,TR(PX+2.35,-4.0,2.6)@RZ(rad(-74))@TR(2.3,0,0))],w)
    o=tag(MARK,.055,'#ffd86a',1.0); setm(o,TR(PX-3.50,-4.12,2.95)@RZ(pi)); show(o,w.tin,99); o=cubes([((0,0,0),(1.55,.06,.60)),],plainmat('ipl','#3c2410',.05),None,'ipl'); setm(o,TR(PX-3.50,-4.17,2.95)); show(o,w.tin,99)
    for sg in(-1,1):                                                                                       # side walls: treasures in lit cases
        S={}
        for y in range(-24,24):
            for z in range(0,34): S[(0,y,z)]='gilt' if z in(0,16,33) or y%12==0 else 'vltw'
        multi('vside',[(S,.2,TR(PX+sg*5.6,0,0))],w)
    TR_=[bigheart(1,1,('cryc','cryv','shine')),tajS(),potS('gilt','curt',4),{p:c for p,c in tajS().items()}]
    pd=pedS(); it=[];
    for i,(x,y) in enumerate(((-3.8,-2.6),(3.8,-2.6),(-4.4,.4),(4.4,.4))): it.append((pd,.085,TR(PX+x,y,0))); it.append(((tajS(),potS('gilt','tkD',4),potS('tkA','gilt',4),tajS())[i],(.085,.075,.075,.085)[i],TR(PX+x,y,1.50)))
    it.append((pd,.085,TR(PX,-1.75,0))); multi('vped',it,w,.10)
    g=[]; 
    for x,y in((-3.8,-2.6),(3.8,-2.6),(-4.4,.4),(4.4,.4)): g+=[((PX+x+a*.42,y+b*.42,1.86),(.035,.035,1.0)) for a in(-1,1) for b in(-1,1)]+[((PX+x,y,2.36),(.88,.88,.04))]
    o=cubes(g,plainmat('case','#bfe8ff',.5),w,'case'); o.visible_shadow=False; halo(w,[((PX+x,y+.3,1.95),2.0) for x,y in((-3.8,-2.6),(3.8,-2.6),(-4.4,.4),(4.4,.4))]+[((PX,-3.2,1.6),5.5)],'#ffcf70',.35)
    o=cubes([((PX+a*.46,-1.75+b*.46,1.66+.0),(.04,.04,.62)) for a in(-1,1) for b in(-1,1)],plainmat('case','#bfe8ff',.5),w,'case'); o.visible_shadow=False
    # red light beams
    for i,(a,b) in enumerate((((-5.4,-3.6,.5),(5.4,-1.0,2.9)),((5.4,-3.8,.7),(-5.4,-.8,3.3)),((-5.4,-2.2,3.9),(5.4,-3.4,1.7)),((5.4,-2.4,4.4),(-5.4,-3.7,2.0)),((-5.4,1.2,.35),(5.4,2.0,.55)),((-5.4,-.6,5.0),(5.4,-1.8,4.2)))):
        rod(lambda t,a=a,i=i:V3(a)+V3((PX,.25*sin(t*3+i),.25*sin(t*4+i*2))),lambda t,b=b,i=i:V3(b)+V3((PX,.25*sin(t*3.4+i),.25*sin(t*3.7+i))),w.tin,99,.028,'#ff2038',7)
    # turning red lamps
    for k,(x,z) in enumerate(((-3.6,5.7),(3.6,5.7))):
        o=cubes([((PX+x,-3.75,z),(.42,.42,.42))],plainmat('sirn','#ff2030',9,fog=False),w,'sirn'); o.visible_shadow=False; e=empty('sir'); m=None
        for q in(0,180): spots(w,[((PX+x,-3.6,z),(PX+x-6,1.5,1.0+q/90),(PX+x+6,2.0,3.0-q/90),3.4,'#ff2838',.8)],.38)
        halo(w,[((PX+x,-3.4,z),3.4)],'#ff3040',.9,1.6,.5)
    lamp(w,(PX-2.2,2.6,3.6),'#ffe0b8',210,.7); lamp(w,(PX+2.4,2.2,3.4),'#ffd0a0',150,.7); lamp(w,(PX,-6.0,3.2),'#ffb040',420,.8); lamp(w,(PX+3.4,-2.6,4.6),'#ff3040',260,.5); lamp(w,(PX-3.4,-2.6,4.6),'#ff3040',260,.5)
    orbs(w,('#ffd070','#ff8a9a'),40,(PX-5,PX+5,-4,3,.4,5),.04,.5,.2,8,.45,88)
