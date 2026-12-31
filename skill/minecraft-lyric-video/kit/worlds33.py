# ================= made for For A Reason: golden rain tree with a swing (day and night), balloon sky, rain pond, mirror palace, museum with a hole in the wall, sunset farm with a tractor, haveli terrace that dresses up, snow village, Holi yard, giant record in a neon city, paper notebook world. Load after worlds32.py =================
SHINY|={'mflA','mflB','trcB','trcW','mshA','mshB','mshC','grvV','grvC','trlm','rimO'}
GLOWB.update({'amal_leaves':.16,'amalg_leaves':.06,'mshL':1.6,'mshA':.06,'mshB':.06,'mshC':.05,'pplP':.34,'pplA':.34,'pplM':.34,'inkE':.34,'inkH':.30,'ink_leaves':.34,'inkB':.16,'nblC':.9,'nblV':.9,'nblP':.9,'nblk':.35,'spl1':.14,'spl2':.14,'spl3':.14,'emwA':.04,'trcB':.05,'trcW':.08,'rimO':.08,'grvV':.10,'grvC':.12,'trlm':.05})
# ---- small things
def noteS(k=0):
    """a music note of blocks: 0 one note, 1 two notes joined"""
    S={}
    def hd(x): [S.__setitem__((x+a,y,z),1) for a,z in((0,0),(1,0),(0,1),(1,1),(2,1),(1,2),(2,2),(2,0)) for y in(0,1)]
    hd(0); [S.__setitem__((3,y,z),1) for z in range(1,10) for y in(0,1)]
    if k: hd(6); [S.__setitem__((9,y,z),1) for z in range(1,10) for y in(0,1)]; [S.__setitem__((x,y,z),1) for x in range(3,10) for z in(8,9) for y in(0,1)]
    else: [S.__setitem__((x,y,z),1) for x,z in((4,9),(5,8),(5,7),(4,8)) for y in(0,1)]
    return S
NOTS=[noteS(0),noteS(1)]
def note33(P,t0,t1,s_=.030,b='waxglow',em=1.7,k=0,ph=0.0,sz=None,spin_=0):
    """a glowing note that flies along P(t) and rocks"""
    S={q:b for q in NOTS[k]}; e=empty('note'); w_=(9 if k else 5)*s_/2; kid(noshadow(solo(S,s_,(-w_,-s_,-5*s_),em,'note',t0,t1)),e)
    anim(e,lambda t:(tuple(P(t)),(0,14*sin(t*5.2+ph),24*sin(t*3.1+ph)+spin_*t),(sz(t) if sz else 1)),t0,t1,True,bool(sz)); return e
def lensring(tc,cols,life=.34,R0=.05,R1=2.4,d=.6,th=.10,em=1.6,n=72,t0=0):
    """rings of blocks round the lens that open and fly out past the edges of the picture (we came through a hole)"""
    e=empty('lring')
    for i,c in enumerate(cols):
        q=1+.30*i; o=ns(cubes([((q*cos(a/n*tau),q*sin(a/n*tau),0),(th*1.2,th*1.2,th*.6)) for a in range(n)]+[((q*1.13*cos(a/n*tau),q*1.13*sin(a/n*tau),0),(th*1.2,th*1.2,th*.6)) for a in range(n)],plainmat('lring'+c,c,em,fog=False),None,'lring')); o.parent=e; show(o,tc,tc+life)
    lensob(e,lambda t:(lambda u:((0,0,d),50*u,d*max(.02,lerp(R0,R1,u**1.5))))(min(1,max(0,(t-tc)/life))),tc,tc+life); return e
def lifted(ws,t0,t1,cols,r_=.15,up_=.34):
    """every letter of the words hangs on its own small balloon"""
    it={}; cd=[]; k=0; B_=[(x,y,z) for x in range(-3,4) for y in range(-3,4) for z in range(-3,5) if x*x+y*y+(z*.85)**2<=10.5]
    for w_ in ws:
        M=TR(*w_.loc)@w_.rot.to_4x4(); h=3.6*w_.vs
        for x,_ in w_.L:
            p=M@V3((x,.03,h)); q=p+V3((0,0,up_+.10*(k%2))); c=cols[k%len(cols)]; it.setdefault(c,[]).extend([((q.x+a*r_/3,q.y+b*r_/3,q.z+d*r_/3),(r_/3*1.01,)*3) for a,b,d in B_]); cd.append(((p.x,p.y,(p.z+q.z)/2),(.010,.010,q.z-p.z))); k+=1
    for c,q in it.items(): show(ns(cubes(q,plainmat('lbal'+c,c,.62,.25),None,'lbal')),t0,t1)
    o=ns(cubes(cd,plainmat('lcrd','#fff4e8',.5),None,'lbal')); show(o,t0,t1)
def ropebits(L,x,cols,n=14,s_=.075,seed=1):
    r=random.Random(seed); out_={}
    for i in range(n): c=r.choice(cols); out_.setdefault(c,[]).append(((x+r.uniform(-.045,.045),r.uniform(-.05,.05),-L*(.12+.80*i/n)-r.uniform(0,.1)),(s_*r.uniform(.8,1.3),)*3))
    return out_
# ---- 1 and 12. the hill with the golden rain tree and the swing
SWZ,SWL=5.95,5.25                                                     # height of the branch, length of the ropes
def swing33(ang,t0,t1,cols=('#ff5a94','#ffe04a','#ffffff')):
    e=empty('swg'); e.location=(PX,0,SWZ); o=cubes([((0,0,-SWL),(1.42,.40,.07)),((0,0,-SWL-.05),(1.42,.10,.05))],plainmat('sweat','#a8622c',.12),None,'swg'); o.parent=e; show(o,t0,t1); o=cubes([((sg*.66,0,-SWL/2),(.040,.040,SWL)) for sg in(-1,1)],plainmat('srope','#ead2a0',.20),None,'swg'); o.parent=e; show(o,t0,t1)
    for sg in(-1,1):
        for c,q in ropebits(SWL,sg*.66,cols,30,.085,5+sg).items(): o=ns(cubes(q,plainmat('sfl'+c,c,.45),None,'swg')); o.parent=e; show(o,t0,t1)
    for f2 in range(int(max(t0,-.4)*60)-1,int(min(t1,DUR+.4)*60)+2): e.rotation_euler=(rad(ang(f2/60)),0,0); e.keyframe_insert('rotation_euler',index=0,frame=f2/2)
    return e
def rswing(w,night=False):
    r=random.Random(101); W=w.W; Q=lambda x,y:3.2*nz(x,y,.06,3)
    for x in range(-36,37):
        for y in range(-13,84):
            d=math.hypot(x,(y-2)*.85); h=int(round((0 if d<9 else -min(3.4,(d-9)*.24))+(max(0,y-30)*.17+Q(x,y) if y>24 else Q(x,y)*.35*(d>11))))
            for z in range(h-3,h): W[(x,y,z)]='lawnb' if z==h-1 else 'dirt'
            if abs(x)<=1 and -13<y<3: W[(x,y,h-1)]='lawn' if (x*7+y*3)%5 else 'path'
            k=r.random(); ln_=(x*2+y)%7<5
            if d<2.8 or (abs(x)<=2 and y<4): 
                if k<.30 and abs(x)>1: W[(x,y,h)]=r.choice(('dandelion','daisy','poppy'))
            elif d<6 and k<.62: W[(x,y,h)]=r.choice(('dandelion','daisy','mustard','dandelion','poppy','tall_grass'))
            elif d>=6 and ln_ and k<.86: W[(x,y,h)]='mustard'
    emit(w,None,1,(0,0,0),near=nof31); S={}
    def disc(cx,cy,z,q,b): [S.__setitem__((cell2(cx+a),cell2(cy+c),z),b(a,c) if callable(b) else b) for a,c in cellround(q)]
    bk=lambda a,c:'spruce_log' if (a*3+c*5)%4 else 'oak_log'
    for z in range(-1,17): u=z/16; disc(-7+1.2*sin(u*3),5-1.5*u,z,2.5-1.0*u+1.8*max(0,.22-u)*3,bk)
    for sg,q in((-1,3),(1,3),(1,-1)): [disc(-7+sg*(2+k*.8),5+q*.7*k*.4,1-(k>1),.9,bk) for k in range(4)]
    for k in range(27): disc(-7+k*.80,4-3.6*min(1,k/10),12.6+.9*sin(k/26*pi)*0+.0+(.3 if k>20 else 0)*0+(1 if k<3 else 0)*-0,1.15-.3*k/26,bk) if False else [S.__setitem__((cell2(-7+k*.80),cell2(4-3.9*min(1,k/9)+b),12+a),'spruce_log' if (k+a)%4 else 'oak_log') for a in(0,1) for b in(0,1)]
    for k in range(16): disc(-7-.5*k,5+.35*k,13+.35*k,1.1,bk); disc(-6+.25*k,5+.7*k,14+.45*k,1.1,bk)
    CR=[(-8,5,22,8),(2,2,20,7),(10,1,18,6),(-15,8,20,6),(-3,13,23,8),(8,10,21,7),(16,4,18,5),(-5,-4,21,6),(6,-5,20,5)]
    for cx,cy_,cz,R in CR: ball30(S,cx,cy_,cz,R,('amal_leaves','amal_leaves','amal_leaves','amalg_leaves'),r,.72)
    S={k:v for k,v in S.items() if not(v.endswith('leaves') and k[2]<14)}
    emit(w,S,.5,(PX-.25,-.25,0),near=nof31,nm='gtree'); YL=('#ffd21e','#ffe75a','#ffbe12') if not night else ('#ffc832','#ffe070','#ff9e2a')
    for i,y in enumerate((-2.6,-1.3,1.5,2.6,3.9,5.4)):
        xs=[PX+x for x in np.arange(-7.6,8.4,.62)+.21*(i%3) if not(abs(x)<1.05 and y<1.4) and not(y<0 and abs(x)<3.6)]; z1={q:6.9+.35*sin(q*3+i)+(.8 if abs(q-PX)>6 else 0) for q in xs}; strings(w,xs,y,lambda q,z1=z1,i=i:z1[q]-1.15-.95*abs(sin(q*5.1+i*2)),lambda q,z1=z1:z1[q],YL,.115,seed=11+i)
    FW={}                                                             # far little farm, round trees, a pond
    for cx,cy_ in((-22,66),(20,74)):
        for x in range(-7,8):
            for y in range(-4,5):
                for z in range(0,8):
                    if abs(x)==7 or abs(y)==4: FW[(cx+x,cy_+y,z+7)]='warmwin' if z in(3,4) and x%4 in(1,2) and abs(y)==4 else 'waln' if z>1 else 'clyA'
                for z in range(0,6-abs(y)+1): FW[(cx+x,cy_+y,15+z)]='roofc'
    for i in range(20): x,y,R=r.randint(-44,44),r.randint(56,110),r.randint(3,5); [FW.__setitem__((x,y,z),'oak_log') for z in range(4,14)]; ball30(FW,x,y,15,R,('hedge','lime_leaves','hedge'),r)
    emit(w,FW,.5,(PX-.25,0,0),near=nof31,nm='farm0'); fall(w,YL,240 if not night else 190,(PX-7,PX+7,-3.4,11,.2,8),(.35,-.1,-.85),.095,.6,3,'petal',.55 if not night else 1.1,1011,1.1)
    if not night:
        butterflies(w,(('#ffffff','#ffd86a'),('#ff8ac0','#ffffff'),('#6ac8ff','#ffffff')),14,(PX-4,PX+4,-1,7,.8,3.6),.24,21); orbs(w,('#fff0a0','#ffe060'),60,(PX-6,PX+6,-2,10,.3,6),.035,.6,.15,6,.45,1013,1.0,5,1.0)
        raybeam(w,[((PX-7,10,15),(PX-1.8,0,0),2.2),((PX+6,12,15),(PX+2.0,1,0),1.8),((PX-1,14,17),(PX+.2,3,0),1.6)],'#ffe99a',.15); puffs(w,[(PX-26,84,34,1.0,1,1.2),(PX+24,96,42,1.2,3,1.0),(PX+4,110,54,1.3,2,.8),(PX-44,96,50,1.2,4,.8)],em=.4)
        for i in range(8): flyer(lambda t,i=i:(PX-12+7*(t-w.tin)+1.4*(i%3),26+4*(i%4),13+.9*i+.4*sin(t*4+i)),-1,w.tout,.07,'white','ivory',3.6,i*.9,em=.4)
        for x,y,z,c,e_ in((PX-2.6,-2.6,2.6,'#fff0c0',120),(PX+2.8,-2.0,2.4,'#ffe8b0',110),(PX,4.5,4.5,'#ffe070',260)): lamp(w,(x,y,z),c,e_,1.2).data.specular_factor=0
    else:
        LP=[]; HL=[]
        for i,(x,y,z) in enumerate(((-2.4,1.2,3.3),(2.5,1.0,3.0),(-1.5,2.8,4.2),(1.4,3.0,3.8),(-3.6,3.2,2.7),(3.7,3.4,4.0),(-2.8,-1.2,4.4),(2.9,-1.3,4.3),(0,4.4,4.6),(5.2,2.6,3.4),(-5.4,4.2,3.8))): S2={}; put3(S2,-2,2,-2,2,0,0,'gilt'); put3(S2,-1,1,-1,1,1,4,'waxhot'); [put3(S2,a,a,b,b,1,4,'gilt') for a in(-2,2) for b in(-2,2)]; put3(S2,-2,2,-2,2,5,5,'gilt'); put3(S2,-1,1,-1,1,6,6,'giltcarv'); LP.append((S2,.062,TR(PX+x,y,z))); HL.append(((PX+x,y,z+.16),1.7)); on(ns(cubes([((PX+x,y,(z+.4+7)/2),(.016,.016,7-z-.4))],plainmat('lcord','#e8c890',.3),None,'lcd')),w)
        multiw('lamps12',LP,w,.5); halo(w,HL,'#ffb840',.62); orbs(w,('#ffe07a','#fff0b0','#a8ffb0'),130,(PX-6,PX+6,-2.4,9,.2,5),.034,.7,.10,6,.6,1014,1.0,5,.9); stars(w,1300,(PX,0,0),120,190,.62,86,3.2)
        halo(w,[((PX-40,150,70),120),((PX+44,160,40),100)],'#4a5cf0',.26,1.6,.05); halo(w,[((PX+6,150,96),90)],'#a05af0',.24,1.6,.05)
        for x,y,z,c,e_ in((PX-2.6,-2.6,2.6,'#ffe2b0',120),(PX+2.8,-2.0,2.4,'#ffd9a0',110),(PX,3.5,4.2,'#ffb850',340)): nospec(lamp(w,(x,y,z),c,e_,1.2))
BEAD=V3((1.30,.70,3.02)); BDS=.050                                    # the big blue eye bead (from the middle of the picture), size of its cells
def bead33(R=13):
    S={}
    for a,c in cellround(R):
        d=math.hypot(a,c)
        if d<R*.235: continue                                         # the pupil is a real hole
        for y in range(-1,2):
            if y and d>R-1.4: continue
            S[(a,y,c)]='nzA' if d>R*.70 else 'nzB' if d>R*.46 else 'nzC'
    [S.__setitem__((a,0,R+k),'gilt') for k in(1,2) for a in(-1,0,1)]; return S
def rbeads(w,t1,t0=-1):
    p=V3((PX,0,0))+BEAD; e=empty('bead'); e.location=p; kid(noshadow(solo(bead33(),BDS,(-BDS/2,-BDS/2,-BDS/2),.34,'bead',t0,t1)),e); on(ns(cubes([((p.x,p.y,p.z+.68+(6.6-p.z)/2-.3),(.022,.022,6.6-p.z-.6))],plainmat('bcord','#e8c070',.4),None,'bcord')),w)
    o=ns(cubes([((p.x,p.y+.10,p.z),(.36,.02,.36))],plainmat('pupA','#060a20',.02,fog=False),None,'pup')); show(o,t0,t1); 
    if t0<0: q_=empty('pupq'); q_.location=(p.x,p.y+.07,p.z); o=ns(cubes([((a*.03,0,c*.03),(.0302,.02,.0302)) for a,c in cellround(5)],plainmat('pupB','#ff86bc',1.7,fog=False),None,'pup')); o.parent=q_; show(o,1.7,t1); anim(q_,lambda t:((p.x,p.y+.07,p.z),(0,0,0),max(.01,sm(t,1.75,t1-.02)*1.25)),1.7,t1,False,True)
    for i,(x,y,z,s_) in enumerate(((-1.75,.9,3.55,.036),(2.35,1.5,3.75,.034),(-2.5,1.8,4.1,.044),(.2,2.4,4.35,.034),(2.0,-.7,4.25,.034),(-1.5,-.7,4.4,.032),(-.75,3.2,3.9,.034))):
        q=empty('bd'); kid(noshadow(solo(NZ[0],s_,(-s_/2,-s_/2,-s_/2),.3,'bd',t0,t1)),q); anim(q,lambda t,x=x,y=y,z=z,i=i:((PX+x+.05*sin(t*2+i),y,z),(0,7*sin(t*2.1+i),30*sin(t*1.6+i))),t0,t1,True); on(ns(cubes([((PX+x,y,z+6*s_+(6.6-z-6*s_)/2),(.014,.014,6.6-z-6*s_))],plainmat('bcord','#e8c070',.4),None,'bcord')),w)
# ---- 2. the balloon sky
BCOL33=('#ff4a86','#ffd23a','#4ac8ff','#ff8a3a','#b06aff','#ffffff','#5ae0a0','#ff6ab8')
def rballoon(w):
    r=random.Random(202); BL=balonS()+[airballoon('blos2','ivory','gldP'),airballoon('lpsA','lemonb','gldP')]; P=[]
    for i,(x,y,z,s_) in enumerate(((-4.4,6.5,.4,.155),(4.8,8.0,3.8,.17),(-6.5,14,7.6,.22),(6.6,17,-3.0,.24),(-11,24,-2,.32),(12,28,10,.36),(-3.0,31,13,.33),(4.0,38,2,.36),(-20,42,12,.5),(22,46,-2,.5),(0,58,24,.55),(-13,52,-10,.5),(30,66,22,.7),(-34,70,26,.75),(2.8,26,-9,.3))): P.append((BL[(i*3+1)%len(BL)],s_,TR(PX+x,y,z)@RZ(r.uniform(0,1))))
    multiw('bals',P,w,.16); puffs(w,[(PX-7,12,-3.6,.42,1,.5),(PX+7,11,-3.2,.40,2,-.4),(PX+.5,17,-6,.62,3,.4),(PX-17,26,-6,.9,4,.6),(PX+17,28,-5,.95,5,-.5),(PX,44,-10,1.4,0,.5),(PX-32,60,4,1.5,1,.8),(PX+32,66,8,1.6,2,-.6),(PX-8,82,34,1.5,3,.5),(PX+20,96,44,1.8,4,.5),(PX-3.6,5.0,-2.7,.24,5,.2),(PX+4.0,4.2,-2.9,.24,0,-.2)],('cldP','puffa','cldV'),em=.40)
    for cx,cy_,cz,R in((-13,34,4,5),(15,40,16,6)):                    # two gardens in the air
        S={}; isle30(S,0,0,0,R,r,'lawnb'); cherryT(S,0,0,1,5,r,3,'cherry_leaves','cherry_log'); [S.__setitem__((a,b,1),'tulip') for a,b in cellround(R-1) if r.random()<.4 and (a,b)!=(0,0)]; emit(w,S,1,(PX+cx,cy_,cz),near=nof31,nm='isl%d'%cx)
    orbs(w,('#ffffff','#ffd0e4','#ffe9a0'),110,(PX-6,PX+6,-2,12,-3,9),.045,.6,.25,6,.5,1021,1.0,5,1.0); fall(w,('#ff8ab8','#ffffff','#ffd86a'),190,(PX-6,PX+6,-1,10,-3,9),(.5,.1,.5),.09,.6,3,'petal',.5,1022,1.2)
    for i in range(12): flyer(lambda t,i=i:(PX+9-6.5*(t-w.tin)-1.0*(i%4),12+1.5*(i%5),1.5+.8*i+.5*sin(t*4+i)),w.tin,w.tout,.055,'white','ivory',3.8,i*.7,em=.5)
    halo(w,[((PX+16,120,26),130)],'#fff0c0',.55,1.6,.03)
    for x,y,z,c,e_ in((PX-2.6,-2.8,3,'#ffe6ea',150),(PX+2.8,-2.2,2.6,'#fff0d8',130)): lamp(w,(x,y,z),c,e_,1.2).data.specular_factor=0
BUN=[(-.34,.0,.10,0),(.30,.05,.16,1),(0,-.20,.36,2),(-.52,.16,.50,3),(.50,.14,.56,4),(.02,.22,.66,5),(-.26,-.10,.80,6),(.28,-.06,.92,7),(-.04,.10,1.18,0),(-.66,-.06,.90,1),(.70,-.02,1.02,2),(.0,-.26,.94,3),(-.38,.18,1.30,4),(.40,.16,1.36,5)]
def bunch33(P,t0,pop):
    """the bunch of balloons they hang on; pop(i) = second when balloon i bursts"""
    B=[(x,y,z) for x in range(-4,5) for y in range(-4,5) for z in range(-4,6) if x*x+y*y+(z*.84)**2<=17]; e=empty('bun'); q=.062
    for i,(x,y,z,c) in enumerate(BUN):
        o=ns(cubes([((x+a*q,y+b*q,z+d*q),(q*1.01,)*3) for a,b,d in B],plainmat('bun'+BCOL33[c],BCOL33[c],.42,.18),None,'bun')); o.parent=e; show(o,t0,pop(i)); L=ns(cubes([((x*(1-u/2),y*(1-u/2),z-.2-u*.5*(z+1.0)),(.012,.012,.5*(z+1.0)/8*1.1)) for u in[(k+.5)/4 for k in range(8)]],plainmat('bstr','#fff4e8',.6),None,'bun')); L.parent=e; show(L,t0,pop(i))
        burst(pop(i),tuple(V3(P(pop(i)))+V3((x,y,z))),[BCOL33[c],'#ffffff'],46,1.5,.045,2.4,.5,1.0,2100+i)
    anim(e,lambda t:(tuple(P(t)),(4*sin(t*3),5*sin(t*2.4),8*sin(t*1.7))),t0,max(pop(i) for i in range(len(BUN))),True); return e
# ---- 3. the pond in the rain
def rpond(w):
    r=random.Random(303); S={}
    for y in range(-9,34):
        for x in range(-4,5): S[(x,y,-1)]='dkbark' if abs(x)==4 else ('spruce_planks' if (y+x//3)%3 else 'beam')
        if y%7==0:
            for sg in(-1,1): put3(S,sg*4,sg*4,y,y,-4,1,'spruce_log'); S[(sg*4,y,2)]='gilt'
    for a,b in cellround(8):                                          # a small round pavilion at the end
        d=math.hypot(a,b); S[(a,b+38,-1)]='nightfl' if d<7 else 'whcarv'
        if d>6.6 and int((math.atan2(b,a)/tau+1.01)*8*6)%6==0: [S.__setitem__((a,b+38,z),'whcarv' if z%5 else 'gilt') for z in range(0,10)]
    onion32(S,0,38,11,8,'lkhA' if False else 'nightst','gilt','gilt',10)
    for sg in(-1,1):                                                  # lamp posts
        for y in(3,11,20): put3(S,sg*4,sg*4,y,y,0,6,'inkb'); S[(sg*4,y,7)]='gilt'; put3(S,sg*4-sg,sg*4-sg,y,y,7,7,'gilt')
    emit(w,S,.5,(PX-.25,-.25,0),near=nof31,nm='jetty'); PL=[(sg*1.5+PX,y*.5,3.28) for sg in(-1,1) for y in(3,11,20)]; bulbs(w,[(x,y,z) for x,y,z in PL],'#ffc65a',.26,2.6,.62,5); T_=[]
    for x,y,z in PL[:2]+PL[3:5]: nospec(lamp(w,(x,y-.3,z-.3),'#ffc060',70,.4))
    W=w.W
    for x in range(-46,47):                                           # the far bank with houses, willows
        for y in range(26,64):
            d=max(0,34-y if abs(x)<16 else 0); 
            if abs(x)<13 and y<33: continue
            h=int(max(0,min(5,(y-36)*.12+2*nz(x,y,.1,4)))); W[(x,y,h-1)]='dkgrass'; W[(x,y,h-2)]='dirt'; W[(x,y,h-3)]='dirt'
            if r.random()<.2: W[(x,y,h)]=r.choice(('tall_grass','cornflower','tall_grass'))
    for x in range(-46,47):
        for y in range(-10,26):
            if abs(x)>10+2*sin(y*.4): h=0 if abs(x)<14 else 1; W[(x,y,h-1)]='dkgrass'; W[(x,y,h-2)]='dirt'; W[(x,y,h-3)]='dirt'; (W.__setitem__((x,y,h),r.choice(('tall_grass','cornflower','tall_grass'))) if r.random()<.3 else None)
    for x,y,h in((-13,6,7),(13,9,8),(-14,17,8),(15,20,9),(-17,28,9),(17,33,9),(-8,40,9),(9,42,8)):
        for z in range(h): W[(x,y,z)]='dkbark'; 
        for a,b in cellround(4.2):
            d=math.hypot(a,b)
            for z in range(h+1-int(d*.4),h+2-int(d*.5)+1): W[(x+a,y+b,z)]='dark_leaves'
            if d>2.6 and r.random()<.75: [W.__setitem__((x+a,y+b,h-int(d*.4)-k),'dark_leaves') for k in range(r.randint(2,5))]
    emit(w,None,1,(0,0,-.15),near=nof31); H={}
    for i,(x0,y0,a,b,h) in enumerate(((-44,84,16,12,16),(-22,92,14,12,22),(-4,96,16,12,17),(16,90,14,12,24),(34,86,16,12,18))):
        for x in range(a):
            for y in range(b):
                for z in range(h):
                    if x in(0,a-1) or y in(0,b-1): H[(x0+x,y0+y,z+2)]='warmwin' if y==0 and z%6 in(2,3,4) and x%4 in(1,2) and r.random()<.85 else 'timst' if z%6==0 or x%4==0 and y==0 else ('nightst','icest','quay')[i%3]
        for k in range(8): [H.__setitem__((x0+x,y0+y,h+2+k),'roofo' if False else 'nightcarv') for x in range(-1,a+1) for y in range(k,b-k) if k==0 or y in(k,b-k-1)]
    emit(w,H,.5,(PX-.25,0,0),near=nof31,nm='houses2')
    water(w,-.32,-46,47,-14,60,'#0a1838',1,.05,.22,2,None,.55); rework(probe(w,-.32,PX,9,16,20),w.tin,w.tout+.3); rings(w,420,(PX-9,PX+9,-6,22),-.29,'#9cc8ff',.42,1.5,31,1.6); rings(w,90,(PX-2,PX+2,-3,10),.03,'#bcd8ff',.16,1.2,32,1.9)
    P=[]; PAD={(a,b,0):'lpad' for a,b in cellround(4) if not(a>1 and abs(b)<2)}; LOT={(a,b,1+int(math.hypot(a,b)<2.2)+int(math.hypot(a,b)<1.2)):('lota','lotb','lotc')[int(math.hypot(a,b))%3] for a,b in cellround(3)}; HL=[]
    for i in range(64):
        sg=-1 if i%2 else 1; x,y=sg*r.uniform(2.9,9),r.uniform(-4,24); P.append((PAD,.13,TR(PX+x,y,-.30)@RZ(r.uniform(0,6))))
        if i%3==0: P.append((LOT,.11,TR(PX+x,y,-.24)@RZ(r.uniform(0,6)))); (HL.append(((PX+x,y,.05),1.5)) if i%6==0 else None)
    multiw('pads',P,w,.10); halo(w,HL,'#ff9ad0',.30); diyas(w,[(PX+sg*r.uniform(2.5,7),r.uniform(-2,18),-.28) for sg in(-1,1)*11],.045,.20,33)
    halo(w,[((PX+18,150,56),90)],'#6a8aff',.40,1.6,.04); puffs(w,[(PX-30,110,46,1.8,1,1.6),(PX+26,120,54,2.0,3,1.4),(PX-4,130,70,2.2,2,1.2)],('nuffa','nuffb','nuffc'))
    for x,y,z,c,e_ in((PX-2.4,-2.8,2.6,'#ffe0b0',95),(PX+2.6,-2.2,2.2,'#b8d0ff',85),(PX,3.4,3.2,'#6a98ff',150)): nospec(lamp(w,(x,y,z),c,e_,1.2))
def rain33(w,tf,t1,tb,n=1500,v=11.5):
    """rain that stops in the air at tf; every drop becomes a small mirror; from t1 on the mirrors fly out to the walls and are gone at tb"""
    r=random.Random(304); D=[]
    while len(D)<n:
        x,y,z=r.uniform(-6,6),r.uniform(-4.2,12),r.uniform(.1,6.5)
        if abs(x)<1.0 and -.9<y<.9 and z<2.7: continue
        D.append((PX+x,y,z))
    cp=[campose(w.tin+k*.05)[0] for k in range(int((tb-w.tin)*20)+1)]; D=[d for d in D if min((V3(d)-V3(c)).length for c in cp)>.75]
    m=plainmat('rdrop','#cfe2ff',1.1,.2); a=w.tin; hold=lambda t:v*(tf-t) if t<tf else 0
    for part in range(3):
        q=[d for i,d in enumerate(D) if i%3==part]; H_=8.0; o=ns(cubes([((x,y,z+H_*k),(.016,.016,.30)) for x,y,z in q for k in(-1,0,1)],m,None,'rn')); show(o,a,tf)
        for f2 in range(int(a*60)-1,int(tf*60)+2): t=f2/60; o.location=(0,0,(hold(t)+part*.37)%H_-part*.37*(1 if t>=tf-.001 else 1)*0); o.keyframe_insert('location',index=2,frame=f2/2)
    for i,(c,em) in enumerate((('#eaf2ff',.55),('#ffd890',1.5),('#ffb8dc',1.0))):
        q=[d for k,d in enumerate(D) if k%3==i]; it=[((x-PX,y,z-1.2),(r.uniform(.05,.10),.014,r.uniform(.05,.12))) for x,y,z in q]; e=ns(cubes(it,metal('rmir'+c,c,.08,em),None,'rmir')); show(e,tf,tb)
        for f2 in range(int(tf*60)-1,int(tb*60)+2):
            t=f2/60; u=min(1,max(0,(t-t1)/(tb-t1))); k=(1+2.6*u**1.6); e.location=(PX,0,1.2); e.scale=(k,k,k); e.rotation_euler=(0,0,rad((i-1)*26*u)); [e.keyframe_insert(p,frame=f2/2) for p in('location','scale','rotation_euler')]
# ---- 4. the mirror palace
SHH=26                                                                # its height in .25 m cells
ALC=((-2.75,6.35,0),(2.75,6.35,0),(-4.85,2.2,90),(4.85,2.2,-90),(-4.85,4.6,90),(4.85,4.6,-90))       # niches with his picture in the mirror: place, turned
def rsheesh(w):
    r=random.Random(404); S={}; X=17; Y0,Y1=-14,26
    def wallb(u,z): k=(u%8,z%8); return 'gilt' if z in(0,1,17,18,25) or u%8==0 and z<18 else 'mshA' if (u//2+z//2)%2 else 'mshB'
    for x in range(-X,X+1):
        for z in range(0,SHH):
            c_=archop(x,z,5,17); s1=any(archop(x-q,z,3,13) for q in(-11,11)); ed=(archop(x,z,6.2,18.6) and not c_) or any(archop(x-q,z,4.2,14.4) for q in(-11,11)) and not s1
            if c_ or s1: continue
            S[(x,Y1,z)]='giltcarv' if ed else wallb(x+16,z)
            if ed: S[(x,Y1-1,z)]='gilt'
        for z in range(0,SHH): S[(x,Y1+5,z)]='mshL' if archop(x,z,3,15) and (x+z)%3==0 else 'rosecarv'
    for sg in(-1,1):
        for y in range(Y0,Y1+1):
            for z in range(0,SHH):
                op=archop(y-9,z,3,13) or archop(y-18.5,z,3,13); ed=not op and (archop(y-9,z,4.2,14.4) or archop(y-18.5,z,4.2,14.4))
                if not op: S[(sg*X,y,z)]='giltcarv' if ed else wallb(y+20,z); (S.__setitem__((sg*(X-1),y,z),'gilt') if ed else None)
                else: S[(sg*(X+5),y,z)]='rosecarv'
    for x in range(-X-4,X+5):                                         # polished floor with a star, coffered ceiling with small mirrors
        for y in range(Y0,Y1+5):
            d=math.hypot(x,y-0); th=math.atan2(y,x); k=abs(((th/tau*8)%1)-.5)*2; S[(x,y,-1)]='gilt' if abs(d-(5+3.4*k))<.6 else 'mshB' if d<5+3.4*k else 'mshC' if (x//2+y//2)%2 else 'mflA'
            q=max(abs(x)%7,abs(y+3)%7); S[(x,y,SHH+(0 if q in(0,) else 1))]='gilt' if q==0 else 'mshL' if (abs(x)%7,abs(y+3)%7)==(3,3) else 'mshB' if q%2 else 'mshA'
    for sg in(-1,1):                                                  # slender pillars that carry the ceiling
        for y in(6,14,22):
            for z in range(0,SHH): [S.__setitem__((sg*13+a,y+b,z),'gilt' if z in(1,2,6,19,24) else 'mshL' if (a+b+z)%7==0 else 'mshA') for a,b in cellround(1.0 if 2<z<20 else 1.6 if z<24 else 2.2)]
    emit(w,S,.25,(PX-.125,-.125,0),near=nof31,nm='shee'); C_={}; FL=[]
    for cx,cy_,cz,R in((0,21,19,4),(-12,9,20,3),(12,9,20,3)):
        for k,(q,dz) in enumerate(((R,0),(R*.66,2),(R*.33,4))):
            for i in range(int(q*5)): a=i/int(q*5)*tau; C_[(cell2(cx+q*cos(a)),cell2(cy_+q*sin(a)),cz+dz)]='gilt'
            for i in range(int(q*2)+2): a=i/(int(q*2)+2)*tau; x,y=cell2(cx+q*cos(a)),cell2(cy_+q*sin(a)); C_[(x,y,cz+dz+1)]='ivory'; FL.append(((PX+x*.25,y*.25,(cz+dz+2)*.25),.20)); C_[(x,y,cz+dz-1)]='shine'
        for z in range(cz,SHH): C_[(cx,cy_,z)]='gilt'
    emit(w,C_,.25,(PX-.125,-.125,0),near=nof31,nm='chand'); flames(w,FL,404,hk=.5)
    diyas(w,[(PX+sg*x,y,0) for sg in(-1,1) for x,y in((3.9,-1.6),(3.9,-.2),(3.9,1.2),(3.9,3.4),(3.6,5.6),(2.2,5.9),(1.5,5.9))],.050,.22,405)
    orbs(w,('#fff2d0','#ffd890','#ffc8e0'),110,(PX-3.8,PX+3.8,-2,6,.3,6),.028,.5,.10,6,.6,1041,1.0,5,1.2); raybeam(w,[((PX-2.2,7.4,6.2),(PX-.7,-.4,0),1.0),((PX+2.0,7.4,6.2),(PX+.8,.2,0),.9)],'#ffe2c0',.12)
    rework(wet(w,.004,-4,5,-4,7,.26,.86,'#fff0f4',.03),w.tin,w.tout); rework(probe(w,.004,.5,1.5,5,6),w.tin,w.tout)
    for x,y,z,c,e_ in((PX-2.4,-2.6,2.7,'#ffeede',95),(PX+2.5,-2.2,2.4,'#ffe2ee',85),(PX,3.6,4.2,'#ffd79a',200),(PX-3,3.5,2.4,'#ffc0d8',70),(PX+3,3.5,2.4,'#ffc0d8',70)): nospec(lamp(w,(x,y,z),c,e_,1.1))
def lightwave(w,t0,t1,src,speed=8.5):
    """light that leaves his heart and runs through all the small mirrors"""
    r=random.Random(405); G_=[[] for _ in range(12)]
    for x in range(-15,16,2):
        for z in range(2,25,2): G_[0].append((PX+x*.25,6.36,z*.25,(.15,.02,.15)))
    for sg in(-1,1):
        for y in range(-12,25,2):
            for z in range(2,25,2): G_[0].append((PX+sg*4.10,y*.25,z*.25,(.02,.15,.15)))
    for x in range(-15,16,2):
        for y in range(-10,25,2): G_[0].append((PX+x*.25,y*.25,6.48,(.15,.15,.02)))
    A=[q for q in G_[0] if r.random()<.62]; G_=[[] for _ in range(12)]
    for q in A: d=(V3(q[:3])-V3(src)).length; G_[min(11,int(d/.75))].append((q[:3],q[3]))
    for i,it in enumerate(G_):
        if not it: continue
        c=('#fff4d8','#ffd27a','#ffb0d0')[i%3]; m=plainmat('lw33_%d'%i,c,.02,.2); o=ns(cubes(it,m,None,'lwv')); show(o,t0-.05,t1); a=t0+(i+.5)*.75/speed; emkey(m,[(t0-.05,.05),(a-.06,.05),(a,7.5),(a+.16,3.0),(a+.6,.9),(t1,1.1)])
# ---- 5. the museum: its wall has a hole with a gold frame, the palace is seen through it
MUY=-3.62                                                             # the wall of the museum
PCOL=dict(Y='#ffd21e',y='#fff08a',G='#4a9a3a',g='#7ac04a',B='#58b8f0',b='#a8dcff',P='#ff7ab0',p='#ffc8dc',W='#ffffff',N='#142a5a',n='#24468a',O='#ff8a2a',R='#e02a3a',K='#20141a',L='#ffcf6a',V='#8a4af0',C='#30d0f0',S='#c08a5a')
def pic33(k,W_=16,H_=20):
    """small pixel paintings of the other worlds of the film: tree, balloons, rain, farm, snow, city"""
    r=random.Random(500+k); A={}
    for x in range(W_):
        for z in range(H_):
            u,v=x-W_/2+.5,z
            if k==0: c='G' if v<5 else 'Y' if (u*u/40+(v-13)**2/20)<1 else 'S' if abs(u)<1 else 'b'; c='y' if c=='Y' and r.random()<.3 else 'Y' if v<5 and r.random()<.4 else c
            elif k==1: c='p'; c='R' if (u+3)**2+(v-13)**2<9 else 'Y' if (u-4)**2+(v-9)**2<7 else 'C' if (u)**2+(v-16.5)**2<5 else 'W' if v<4+(x%5<3) else c; c='S' if (abs(u+3)<1 and v in(8,9)) or (abs(u-4)<1 and v in(5,)) else c
            elif k==2: c='N' if v>6 else 'n'; c='L' if (x,z) in((3,9),(4,9),(11,8),(12,8),(3,3),(11,4)) else 'b' if (x*3+z*5)%11==0 and v>6 else 'Y' if abs(u)<3 and v==12 else 'K' if abs(u)<1 and 4<v<12 else c
            elif k==3: c='O' if v>9 else 'Y' if (x+z)%3 else 'S'; c='W' if (u-3)**2+(v-13)**2<8 else 'B' if abs(u+3)<3 and 5<v<9 else 'K' if (u+5)**2+(v-5)**2<3 or (u+1)**2+(v-5)**2<3 else c
            elif k==4: c='W' if v<6+int(2*sin(x*.7)) else 'B'; c='G' if abs(u+3)<(14-v)*.4 and 5<v<14 else 'W' if (u-4)**2+(v-7)**2<6 else c
            else: c='K' if v>4 else 'V'; c=('V','C','P')[x//3%3] if v<4+((x//3)*5)%9+3 and x%3 and v>4 else c
            A[(x-W_//2,z)]=c
    return A
def hang33(w,k,M,s_=.10):
    """a painting in a gold frame, M: middle of its foot, faces -y"""
    A=pic33(k); G_={}
    for (x,z),c in A.items(): G_.setdefault(c,[]).append((x+.5,z+.5))
    for c,q in G_.items(): o=on(ns(cubes([((x*s_,0,z*s_),(s_*1.01,.03,s_*1.01)) for x,z in q],plainmat('pic'+c,PCOL[c],.42),None,'pic')),w); o.matrix_world=M
    F_=[]; W_,H_=16,20
    for x in range(-W_//2-2,W_//2+2):
        for z in range(-2,H_+2):
            if x<-W_//2 or x>=W_//2 or z<0 or z>=H_: F_.append((((x+.5)*s_,-.03,(z+.5)*s_),(s_,.10 if (x in(-W_//2-2,W_//2+1) or z in(-2,H_+1)) else .15,s_)))
    o=on(cubes(F_,metal('pframe','#e0ae48',.28,.12),None,'pfr'),w); o.matrix_world=M
def rmuseum(w):
    r=random.Random(505); S={}; X=26; D=54; H=30
    for x in range(-X,X+1):
        for z in range(0,H):
            hole=abs(x)<=6 and 2<=z<=18
            if hole: continue
            ed=abs(x)<=8 and z<=20
            S[(x,0,z)]='giltcarv' if ed else 'emwB' if z<4 else 'gilt' if z in(4,27) else 'emwA'
            if ed and (abs(x)==8 or z in(0,20) or abs(x)==7 and z==1): S[(x,-1,z)]='gilt'
            if ed and (abs(x)==7 or z in(1,19)): S[(x,-1,z)]='giltcarv'
        for y in range(-D,1): S[(x,y,-1)]='mflB' if ((x+40)//3+(y+90)//3)%2 else 'mflA'; q=(abs(x)%8==0 or y%8==0); S[(x,y,H)]='emwB' if q else 'whtt' if abs(x)<16 and False else 'waln' if (abs(x)%8 in(1,7) or y%8 in(1,7)) else 'icest'
    for sg in(-1,1):
        for y in range(-D,1):
            for z in range(0,H): S[(sg*X,y,z)]='emwB' if z<4 else 'gilt' if z in(4,27) else 'emwA'
        for y in(-6,-20,-34,-48):
            for z in range(0,H-2): [S.__setitem__((sg*(X-1)+a,y+b,z),'gilt' if z in(2,24,25) else 'marble') for a,b in cellround(1.2 if 1<z<24 else 2)]
    emit(w,S,.25,(PX-.125,MUY-.125,0),near=nof31,nm='mus')
    for k,x,z in((0,-4.35,2.0),(1,4.35,2.0)): hang33(w,k,TR(PX+x,MUY-.16,z),.10)
    for i,(k,y) in enumerate(((2,-7.1),(5,-10.6),(3,-7.1),(4,-10.6))): sg=-1 if i<2 else 1; hang33(w,k,TR(PX+sg*6.2,y,1.8)@RZ(-sg*pi/2),.115)
    P=[]; BU={}; put3(BU,-4,3,-2,1,0,3,'marble'); put3(BU,-2,1,-2,1,4,5,'marble'); put3(BU,-3,2,-3,2,6,11,'marble'); [BU.__setitem__((x,-4,8),'marbleb') for x in(-2,1)]; put3(BU,-3,2,-3,2,12,12,'gilt'); PE={}; [PE.__setitem__((a,b,z),'gilt' if z in(0,9) else 'mflB') for z in range(10) for a,b in cellround(3.4 if z in(0,9) else 2.6)]
    for x,y in((-2.95,-4.4),(2.95,-4.4),(-5.0,-8.8),(5.0,-8.8)): P+=[(PE,.11,TR(PX+x,y,0)),(BU,.085,TR(PX+x,y,1.10))]
    for sg in(-1,1):                                                  # brass posts with a red rope
        for y in(-6.2,-7.9,-9.6): Q={}; [Q.__setitem__((a,b,0),'gilt') for a,b in cellround(2.4)]; put3(Q,0,0,0,0,1,15,'gilt'); [Q.__setitem__((a,b,16),'gilt') for a,b in cellround(1)]; P.append((Q,.058,TR(PX+sg*2.75,y,0)))
        on(ns(cubes([((PX+sg*2.75,-6.2-1.7*j-1.7*u,.86-.95*u*(1-u)),(.07,.12,.07)) for j in(0,1) for u in[k/16 for k in range(17)]],plainmat('mrope','#d01c34',.25),None,'mrp')),w)
    ST={}
    for z in range(0,4): [ST.__setitem__((a,b,z),'gilt' if z in(0,3) and math.hypot(a,b)>8.6 else 'mflA' if z==3 else 'marble') for a,b in cellround(9.6 if z in(0,3) else 9)]
    P.append((ST,.125,TR(PX,-5.45,0))); multiw('mthings',P,w,.05); fall(w,('#ffe08a','#ffffff'),70,(PX-5,PX+5,-12,-4,.5,7),(.05,.02,-.10),.022,.3,1,'box',1.0,1051,1.4)
    raybeam(w,[((PX-1.2,-5.6,7.4),(PX,-5.4,.4),1.5),((PX+1.2,-5.8,7.4),(PX+.1,-5.4,.4),1.3),((PX-4.4,-4.4,7.4),(PX-4.35,-3.8,2.6),1.0),((PX+4.4,-4.4,7.4),(PX+4.35,-3.8,2.6),1.0)],'#fff0c8',.16)
    rework(wet(w,.004,-6,7,-17,-3,.24,.84,'#f0fff6',.03),w.tin,w.tout); rework(probe(w,.004,.5,-9,6.5,6.5),w.tin,w.tout)
    for x,y,z,c,e_ in((PX-2.6,-8.6,3.2,'#fff0d8',150),(PX+2.7,-8.2,3.0,'#ffeec8',140),(PX,-6.2,6.2,'#fff4dc',210),(PX-4.4,-5.4,5.6,'#ffe6b0',90),(PX+4.4,-5.4,5.6,'#ffe6b0',90),(PX,-11,5.5,'#d8ffe8',130)): nospec(lamp(w,(x,y,z),c,e_,1.1))
def loupe33(par,t0,t1,s_=.030,R=10):
    """a big magnifying glass: gold ring, handle, glass that shines a little. The middle of the glass is at the empty"""
    S={}; [S.__setitem__((a,y,c),'gilt') for a,c in cellround(R+1.4) for y in(-1,0,1) if math.hypot(a,c)>R-.2]; put3(S,-1,1,-1,1,-R-5,-R-2,'gilt'); put3(S,-1,1,-1,1,-R-17,-R-6,'mahog'); put3(S,-2,2,-1,1,-R-18,-R-18,'gilt')
    kid(noshadow(solo(S,s_,(-s_/2,-s_/2,-s_/2),.22,'loup',t0,t1)),par); m,nt,mx=NTm('lglass%d'%int(t0*100)); em=[n for n in nt.nodes if n.type=='EMISSION'][0]; em.inputs[0].default_value=(*lin('#fff0c0')[:3],1); em.inputs[1].default_value=1.0; mx.inputs[0].default_value=.16
    vs=[(0,0,0)]+[(R*s_*cos(i/40*tau),0,R*s_*sin(i/40*tau)) for i in range(40)]; me=bpy.data.meshes.new('lg'); me.from_pydata(vs,[],[(0,i+1,(i+1)%40+1) for i in range(40)]); me.materials.append(m); o=ns(link(bpy.data.objects.new('lg',me))); o.parent=par; show(o,t0,t1); return m,mx
# ---- 6. the farm at sunset
def rfarm(w):
    r=random.Random(606); W=w.W
    for x in range(-44,46):
        for y in range(-12,96):
            X=abs(x); h=int(max(0,min(9,(y-52)*.16+2.6*nz(x,y,.06,7)))) if y>52 else 0
            if X<=1 and y<60: W[(x,y,-1)]='path' if (x*5+y*3)%7 else 'dirt'; continue
            if -9<=x<=-6 and y<62: W[(x,y,-2)]='mud'; continue                  # water channel
            for z in range(max(-1,h-2),h) if h else range(-1,0): W[(x,y,z)]='dirt' if h==0 and X<14 else 'dkgrass'
            if X in(2,3,4) and y<-1 and r.random()<.5: W[(x,y,0)]=r.choice(('poppy','daisy','dandelion','tall_grass'))
            if x in(-5,-10,3) and y<60: W[(x,y,-1)]='lawnb'; (W.__setitem__((x,y,0),r.choice(('poppy','daisy','tall_grass'))) if r.random()<.45 else None)
            elif y<56 and r.random()<.93 and not(3<=x<=6 and -3<y<4) and not(X<5 and y<-1) and X>2: W[(x,y,h)]='wheat'
            elif h and r.random()<.12: W[(x,y,h)]='tall_grass'
    emit(w,None,1,(0,0,0),near=nof31); water(w,-.22,-9,-5,-12,62,'#3a5a8a',1,.04,.10,1,None,.85); rework(probe(w,-.22,-6.4,16,2.4,22),w.tin,w.tout); S={}
    for i,(x,y,R) in enumerate(((-26,40,6),(-20,58,7),(24,46,6),(34,66,8),(-40,74,8),(12,84,7),(-8,92,7),(46,90,8),(-56,60,8),(58,64,8))): [S.__setitem__((x,y,z),'oak_log') for z in range(0,9)]; ball30(S,x,y,11,R,('hedge','lime_leaves','dark_leaves'),r)
    for x in range(26):                                               # farmhouse and silo
        for y in range(14):
            for z in range(12):
                if x in(0,25) or y in(0,13): S[(12+x,60+y,z)]='warmwin' if y==0 and z in(3,4,5) and x%5 in(1,2) else 'clyA' if z>1 else 'bricks'
    for k in range(8): [S.__setitem__((12+x,60+y,12+k),'roofc') for x in range(-1,27) for y in(k,13-k)]
    for a,b in cellround(4): [S.__setitem__((44+a,62+b,z),'metal' if z%4 else 'iron') for z in range(20) if math.hypot(a,b)>2.6]
    onion32(S,44,62,20,4,'metal','iron','gilt',4); emit(w,S,.5,(PX-.25,0,0),near=nof31,nm='farm'); P=[]
    BA={(x,a,b+5):('hay' if math.hypot(a,b)<4.6 else 'thatch') for x in range(-4,5) for a,b in cellround(5)}; CU={}; put3(CU,-5,5,-3,3,0,5,'hay')
    for x,y,s_,a in((4.6,2.6,.13,.5),(5.4,5.4,.13,-.2),(4.2,9.0,.13,.3),(-3.9,8.0,.12,.9),(-4.2,14,.12,.2),(6.5,17,.13,.4)): P.append((BA,s_,TR(PX+x,y,0)@RZ(a)))
    for x,y,z,a in((3.9,.3,0,.15),(3.8,.5,.60,.35),(4.6,.6,0,-.2)): P.append((CU,.10,TR(PX+x,y,z)@RZ(a)))
    multiw('bales',P,w,.10); GO={k:('white' if v=='wool' else v) for k,v in sheep31('wool','sheepf').items()}; multiw('goats',[(GO,.060,TR(PX-3.4,3.6,0)@RZ(.5)),(GO,.052,TR(PX+3.3,6.6,0)@RZ(-.8))],w,.06)
    for i in range(11): flyer(lambda t,i=i:(PX-14+8.5*(t-w.tin)+1.2*(i%4),34+2.4*i,8.5+.8*i+.5*sin(t*3.6+i)),w.tin,w.tout,.085,'white','ivory',3.2,i*.8,em=.35)
    fall(w,('#ffd070','#ffe9b0','#ff9a40'),260,(PX-7,PX+7,-2,14,.1,5),(1.1,-.3,.25),.050,.6,3,'box',1.1,1061,1.2); orbs(w,('#ffd890','#ffb050'),90,(PX-6,PX+6,-2,14,.2,4),.036,.6,.12,6,.55,1062,1.0,5,1.0)
    puffs(w,[(PX-40,130,34,1.9,1,1.2),(PX+38,140,46,2.0,3,-1.0),(PX-6,150,62,2.1,2,.8)],('klB','cldP','coralb'),em=.55)
    for x,y,z,c,e_ in((PX-2.6,-2.8,2.4,'#ffd8a8',150),(PX+2.9,-2.4,2.2,'#ffc890',130)): nospec(lamp(w,(x,y,z),c,e_,1.2))
def wheel33(R,wd,s_,lug=True):
    """tractor wheel, axis along x"""
    S={}; n=int(R/s_)
    for a,b in cellround(n+.4):
        d=math.hypot(a,b); th=math.atan2(b,a)
        for x in range(-wd,wd+1):
            if d>n*.62: 
                if d>n-1.0 and lug and int((th/tau+1)*18+(x>0)*.5)%1==0 and int(((th/tau+1)*18+(.5 if x>0 else 0))*2)%2: continue
                S[(x,a,b)]='tyre'
            elif abs(x)<wd: S[(x,a,b)]='rimO' if d>n*.50 or int((th/tau+1)*8)%2==0 or d<n*.18 else 'trcW' if abs(x)==0 else S.get((x,a,b))
    return {k:v for k,v in S.items() if v}
def tractor33(P,t0,t1,s_=.080):
    """a blue tractor, front to -y, wheels on z=0. P(t) = place of the middle between the big wheels. The seat is at (0,.10,.98)"""
    e=empty('trac'); S={}
    put3(S,-4,3,-24,-4,8,15,'trcB'); put3(S,-4,3,-24,-4,13,13,'trcW'); put3(S,-4,3,-24,-4,16,16,'trcB'); put3(S,-3,2,-25,-25,8,15,'trcG'); [put3(S,a,a+1,-26,-26,13,14,'waxhot') for a in(-4,2)]; put3(S,-4,3,-25,-25,16,16,'trcB'); put3(S,-5,4,-26,-25,6,7,'iron'); put3(S,-3,2,-24,8,5,7,'iron'); put3(S,-5,4,-3,-1,8,14,'trcB'); put3(S,-4,3,-4,6,6,7,'ironc')
    put3(S,-1,0,-6,-6,17,24,'inkb'); put3(S,-1,0,-7,-5,24,24,'metal')                              # chimney
    for sg in(-1,1):                                                                              # mudguards over the big wheels, posts of the roof
        c=8 if sg>0 else -9
        for k in range(-9,10): z=int(9+9.4*sqrt33(1-(k/11)**2)); put3(S,min(c,c-3*sg),max(c,c-3*sg),k,k,z,z,'trcB'); S[(c,k,z+1)]='trcW'
        for y in(-3,8): put3(S,sg*7-(sg<0),sg*7-(sg<0),y,y,14,33,'metal')
    put3(S,-9,8,-6,10,34,34,'trcB'); put3(S,-9,8,-7,-7,34,35,'gilt'); put3(S,-9,8,11,11,34,34,'gilt'); put3(S,-3,2,3,6,9,11,'inkb'); put3(S,-3,2,6,7,11,17,'inkb'); [S.__setitem__((a,-1,17+int(b*.0)),'inkb') for a in range(-2,2) for b in(0,)]
    for k in range(16): a=k/16*tau; S[(cell2(2.6*cos(a)-.5),-1-int(.5+.5*sin(a)),17+cell2(1.4*sin(a)))]='inkb'
    kid(solo(S,s_,(0,-s_/2,0),.05,'trac',t0,t1),e); FR=[]                                          # tassels and flowers on the front, as drivers do
    for i in range(18): u=i/17; FR.append(((lerp(-.72,.72,u),-.62,2.66-.16*sin(u*pi)-.05*(i%2)),(.085,.05,.10)))
    for j,c in enumerate(('#ff8a1a','#ffd23a','#e8204a')): o=ns(cubes(FR[j::3],plainmat('trf'+c,c,.5),None,'trf')); o.parent=e; show(o,t0,t1)
    WH=[]
    for x,y,R,wd,q in((-.86,.10,.86,3,.062),(.86,.10,.86,3,.062),(-.60,-1.62,.44,2,.052),(.60,-1.62,.44,2,.052)): h=empty('twh'); h.parent=e; h.location=(x,y,R); kid(solo(wheel33(R,wd,q),q,(-q/2,-q/2,-q/2),.05,'twh',t0,t1),h); WH.append((h,R))
    y0=P(t0)[1]
    for f2 in range(int(t0*60)-1,int(t1*60)+2):
        t=f2/60; p=P(t); e.location=(p[0],p[1],p[2]+.012*sin(t*60)); e.keyframe_insert('location',frame=f2/2)
        for h,R in WH: h.rotation_euler=((p[1]-y0)/R*-1,0,0); h.keyframe_insert('rotation_euler',index=0,frame=f2/2)
    return e
sqrt33=lambda v:math.sqrt(max(0,v))
# ---- 7. the terrace of the haveli
TBC=12.45                                                             # the drum on which it all dresses up
def rterrace(w):
    r=random.Random(707); S={}
    for x in range(-15,16):
        for y in range(-16,13): d=max(abs(x),abs(y-1)); S[(x,y,-1)]='trlm' if (x//2+y//2)%4==0 and d<11 else 'clyA' if (x+y)%2 else 'clyB'
        for z in range(0,3): S[(x,13,z)]='clyC' if z==2 else 'sandcarv' if x%4 else 'clyR'
        if x%4 in(0,1): S[(x,13,3)]='clyC'
        if x%4==0: S[(x,13,4)]='clyR'
    for sg in(-1,1):
        for y in range(-16,13): [S.__setitem__((sg*15,y,z),'clyC' if z==2 else 'sandcarv') for z in range(3)]; (S.__setitem__((sg*15,y,3),'clyC') if y%4 in(0,1) else None)
    for x in range(-8,9):                                             # the arch behind them
        for z in range(0,17):
            if archop(x,z,5,12): continue
            e_=archop(x,z,6.2,13.8); put3(S,x,x,6,7,z,z,'clyR' if e_ else 'sandcarv' if z in(14,15) else 'clyC' if abs(x)==8 or z==16 else 'clyA')
    for x in(-8,8): onion32(S,x,6,18,2,'clyC','clyR','clyR')
    onion32(S,0,6,18,5,'clyC','clyR','clyR')
    emit(w,S,.5,(PX-.25,-.25,0),near=nof31,nm='terr'); H={}                # the old town below and behind
    for i in range(46):
        a,b,h=r.randint(9,16),r.randint(8,14),r.randint(6,24); x,y=r.randint(-62,48),18+int(i*2.0)+r.randint(0,4); base=-20; wl=r.choice(('clyA','clyB','clyC','ochr','lkhA'))
        for u in range(a):
            for v in range(b):
                top=base+h+int(y*.12)
                H[(x+u,y+v,top)]=wl
                for z in range(base,top):
                    if v==0 or u in(0,a-1): H[(x+u,y+v,z)]='warmwin' if v==0 and z%6 in(2,3) and u%4 in(1,2) and r.random()<.7 else wl
                if (u in(0,a-1) or v in(0,b-1)) and (u+v)%2: H[(x+u,y+v,top+1)]=wl
        if i%7==3: onion32(H,x+a//2,y+b//2,base+h+int(y*.12)+2,3,'waln','gilt')
    for x,y,h,R in((-26,60,22,4),(24,70,26,4),(0,96,18,8)): [H.__setitem__((x+a,y+b,z),'clyR' if z%8==0 else 'lkhA') for a,b in cellround(R-1) for z in range(-20,h)]; onion32(H,x,y,h+1,R,'waln' if R>5 else 'clyC','gilt')
    emit(w,H,.5,(PX-.25,0,-1.0),near=nof31,nm='oldt'); [flyer(lambda t,i=i:(PX+13-5*(t-w.tin)-1.2*(i%4),20+2*i,8+.8*i+.4*sin(t*4+i)),w.tin,w.tout,.07,'puffc','ivory',3.6,i*.8,em=.25) for i in range(8)]
    rework(wet(w,.004,-7,8,-8,6,.14,.72,'#ffeedd',.05),w.tin,w.tout+.1); rework(probe(w,.004,.5,-.5,6,6),w.tin,w.tout+.1); orbs(w,('#ffd890','#ffb878'),60,(PX-5,PX+5,-1,8,.3,5),.030,.5,.12,6,.5,1071,1.0,5,1.0)
    for x,y,z,c,e_ in((PX-2.4,-2.7,2.6,'#ffe0c0',105),(PX+2.6,-2.3,2.4,'#ffd8b8',95),(PX,2.6,3.6,'#ffb080',90)): nospec(lamp(w,(x,y,z),c,e_,1.1))
def rdecor(w,t0,t1):
    """everything that appears on the big drum: garlands, flower curtains, fairy lights, lamps, rangoli, cloth, lanterns in the sky"""
    r=random.Random(708); D={}; WD_=World('dec33',t0,t1,V3((PX,0,1)),V3((PX,0,0)),71,'grow','grow'); WD_.q=.22; q=WD_
    MR=('#ff8a14','#ffc21a','#ff5a1a'); PK=('#ff3a8a','#ffb0d0','#ffffff')
    for i in range(33):                                               # thick garland along the arch
        a=i/32; x=lerp(-3.05,3.05,a); z=min(6.6,(12-7.2*(abs(x)/2.6)**2.2)*.5 if abs(x)<2.62 else 0)
    strings(q,[PX+x for x in(-3.55,-3.2,-2.85,2.85,3.2,3.55)],2.62,lambda x:.4,lambda x:6.9,MR,.17,seed=72); strings(q,[PX+x for x in np.arange(-2.5,2.6,.36)],2.62,lambda x:4.6+1.0*abs(x-PX)**.5*.0-.55*(1-abs(abs(x-PX)-1.3)/1.3)+.5*(abs(x-PX)<.5),lambda x:6.75-.0*abs(x),MR+PK,.13,seed=73)
    strings(q,[PX+x for x in np.arange(-7.2,7.3,.42)],6.25,lambda x:.65+.35*abs(sin(x*4)),lambda x:1.75,MR,.13,seed=74)
    for a,b,sg in(((PX-4,2.7,7.6),(PX-7.2,-3,5.4),.7),((PX+4,2.7,7.6),(PX+7.2,-3,5.4),.7),((PX-4,2.7,8.4),(PX+4,2.7,8.4),.8),((PX-7.2,6.3,4.6),(PX,3.6,9.6),1.0),((PX+7.2,6.3,4.6),(PX,3.6,9.6),1.0),((PX-4,2.7,7.0),(PX-1.2,-5,6.6),.5),((PX+4,2.7,7.0),(PX+1.2,-5,6.6),.5)): garland(q,a,b,sg,('#ffd070','#ffb040','#ff6a9a'),.10,34,'#ffc060')
    diyas(q,[(PX+x,6.4,1.5+(.5 if int(x*2)%4 in(0,1) else 0)) for x in np.arange(-7,7.1,1.0)]+[(PX+sg*(2.0+.55*k),-1.5+1.05*k,0) for sg in(-1,1) for k in range(1,5)],.055,.24,75); mandala(q,PX,.3,2.15,.055,('#ff2f7a','#ffc21a','#ffffff','#8a3af0','#ff7a1a'),.012,12,.5,'rang33')
    for i,(x,c) in enumerate(((-2.55,'#e01a6a'),(2.55,'#e01a6a'))):    # cloth at both sides of the arch
        sg=-1 if x<0 else 1; on(ns(cubes([((PX+x-sg*.9*(1-u)**1.7*.9+sg*.5*u,2.45,6.2*(1-u)+.15),(.62-.30*sin(u*pi),.08,.22)) for u in[k/32 for k in range(33)]],plainmat('drp'+c,c,.45),None,'drape')),q)
    LN=[]; HL=[]                                                      # paper lanterns that rise into the sky
    for i in range(46): LN.append(((r.uniform(-17,17),r.uniform(12,46),r.uniform(4,26)),(.44,.44,.62)))
    o=ns(cubes([((PX+p[0],p[1],p[2]),s_) for p,s_ in LN],plainmat('sklan','#ffb850',2.6,fog=False),None,'skl')); show(o,t0+.12,t1+.25); anim(o,lambda t:((.25*(t-t0),0,.9*(t-t0)-1.6*max(0,1-(t-t0)/.5)**2),),t0,t1+.3); halo(q,[((PX+p[0],p[1],p[2]+.6),3.2) for p,_ in LN[::2]],'#ff9a30',.42)
    for i,(t,x,y,z,c) in enumerate(((TBC+.02,-6,24,15,('#ffd24a','#fff0c0')),(TBC+.10,7,26,18,('#ff5a94','#ffd0e4')),(TBC+.34,0,30,23,('#ffb030','#fff4d0')),(TBC+.62,-9,30,20,('#8a6aff','#d8c8ff')),(TBC+.72,9,28,14,('#ffd24a','#ffffff')))): burst(t,(PX+x,y,z),list(c),190,6.2,.17,1.8,1.0,3.0,7100+i)
    for x,y,z,c,e_ in((PX-3,-1.6,3,'#ff9ac0',90),(PX+3,-1.6,3,'#ffb860',90),(PX,1.6,4.6,'#ffb850',170)): nospec(lamp(q,(x,y,z),c,e_,1.1))
    return q
# ---- 8. the snow village
def rsnow(w):
    r=random.Random(808); W=w.W
    for x in range(-40,41):
        for y in range(-15,80):
            d=math.hypot(x+9,(y-9)*.8); lake=d<7.4; h=int(round(max(0,(abs(x)-9)*.10 if y<30 else 0)+max(0,(y-30)*.20)+1.6*nz(x,y,.09,4)*(abs(x)>8 or y>24)))
            if lake: W[(x,y,-1)]='lakeice'; continue
            for z in range(min(-1,h-3),h) if h>0 else range(-1,0): W[(x,y,z)]='snow'
    emit(w,None,1,(0,0,0),near=nof31); S={}
    for k,(cx,cy_,fl) in enumerate(((3,18,2),(-14,30,2),(16,38,3),(-32,44,3))): 
        try: chalet(S,lambda u,d,z,cx=cx,cy_=cy_:(cx+u,cy_-d,z),14,fl,r,11,.9,k)
        except Exception as x_: print('CHALET',x_)
    for x,y,h in((-9,8,13),(11,6,15),(-16,14,16),(20,20,17),(-24,22,18),(-3,40,17),(30,30,18),(-12,52,18),(8,56,20),(26,60,20),(-34,64,20),(40,52,20),(-6,14,10),(14,12,12)): fir(S,x,y,0,h,r)
    emit(w,S,.5,(PX-.25,0,0),near=nof31,nm='vill'); P=[(snowmanS(),.105,TR(PX+2.25,2.4,0)@RZ(pi+.35)),(penguinS(),.055,TR(PX-2.6,1.8,0)@RZ(pi-.5)),(penguinS(),.048,TR(PX-3.1,2.5,0)@RZ(pi-.9))]; SB={(a,b,c):'snowr' for a in range(-3,4) for b in range(-3,4) for c in range(0,7) if a*a+b*b+(c-3)**2<=11}
    for x,y,z in((-1.5,1.0,0),(-1.85,1.15,0),(-1.62,1.3,0),(-1.66,1.12,.17),(1.5,-.7,0),(1.78,-.6,0)): P.append((SB,.040,TR(PX+x,y,z)))
    multiw('snowp',P,w,.10); rework(probe(w,.02,-8.5,9,8,9),w.tin,w.tout); wt=wet(w,.012,-17,-1,2,17,.30,.90,'#e0f2ff',.03); wt.animation_data_clear(); show(wt,w.tin+.3,w.tout)
    WR_=[(-7,8.5,9.0),(7,8.5,9.4)]; garland(w,(PX-5.5,9,5.6),(PX+6,9,5.4),1.2,('#ff5a5a','#ffd24a','#5ad0ff','#7ae08a'),.15,26,'#ffe0a0'); fall(w,('#ffffff','#e4f2ff'),620,(PX-8,PX+8,-2,16,0,8),(-.7,-.3,-1.7),.060,.5,2,'box',.8,1081,1.1); orbs(w,('#ffffff','#bfe6ff'),50,(PX-5,PX+5,-1,9,.3,5),.03,.5,.1,6,.5,1082,1.0,5,1.0)
    PK_=[]                                                            # white mountains
    for cx,cy_,R,H_ in((-34,100,30,34),(8,116,34,46),(52,104,30,36)):
        for a in range(-R,R+1,2):
            for b in range(-R,R+1,2):
                h=H_*(1-math.hypot(a,b)/R)+5*nz(a+cx,b,.12,8)
                if h>0: PK_.append(((PX+cx+a,cy_+b,h/2),(2,2,h)))
    on(ns(cubes(PK_,plainmat('mtn33','#dcecff',.10),None,'mtn')),w)
    for x,y,z,c,e_ in((PX-2.6,-2.8,2.8,'#ffffff',110),(PX+2.8,-2.4,2.6,'#e8f2ff',100),(PX+2.2,7.2,2.6,'#ffb860',120)): nospec(lamp(w,(x,y,z),c,e_,1.2))
# ---- 9. the Holi yard
HOLC=('#ff2f8a','#ffc21a','#28b8e8','#8a3af0','#2fd07a','#ff7a1a')
def rholi(w,hits):
    """hits: (second, x, y, z, radius) where colour hits the white walls"""
    r=random.Random(909); S={}; X=11; Y=12
    def wal(u,z): return 'waln' if z in(0,1,13) else 'whcarv' if z in(12,14) else 'whtt' if (u+z)%9==0 else 'white'
    for x in range(-X,X+1):
        for z in range(0,16):
            op=any(archop(x-q,z,2.4,9) for q in(-7,0,7)); ed=not op and any(archop(x-q,z,3.4,10.4) for q in(-7,0,7))
            if not op: S[(x,Y,z)]='gilt' if ed else wal(x,z)
            S[(x,Y+4,z)]='curt' if op and False else 'pinkcarv'
    for sg in(-1,1):
        for y in range(-13,Y+1):
            for z in range(0,16):
                op=archop(y-3,z,2.4,9) or archop(y+5,z,2.4,9); ed=not op and (archop(y-3,z,3.4,10.4) or archop(y+5,z,3.4,10.4))
                if not op: S[(sg*X,y,z)]='gilt' if ed else wal(y,z)
                S[(sg*(X+4),y,z)]='pinkcarv'
    for x in range(-X-4,X+5):
        for y in range(-14,Y+5): S[(x,y,-1)]='mflA' if (x+y)%2 else 'whpave'
        for y in(Y,): (S.__setitem__((x,Y,16),'waln') if x%2 else None)
    for x in(-X,X): onion32(S,x,Y,17,3,'waln','gilt')
    onion32(S,0,Y+2,17,5,'waln','gilt'); emit(w,S,.5,(PX-.25,-.25,0),near=nof31,nm='holi')
    for i,(t,x,y,z,R) in enumerate(hits):                             # splashes stay on the walls
        G_={}; bk=y>5
        for a in range(-14,15):
            for b in range(-14,15):
                d=math.hypot(a,b); th=math.atan2(b,a); lim=9.0*(.62+.38*abs(sin(th*3.5+i*1.7)))+(2.5*sin(th*11+i))
                if d<lim or (b<0 and abs(a+int(2.5*sin(b*1.1+i)))<1.0 and d<14): q=(a,b); G_.setdefault((i+(d>lim*.55)*2+(r.random()<.10))%6,[]).append(q)
        for c,q in G_.items():
            k=R/9; it=[(((PX+x+a*k) if bk else PX+x,(y if bk else y+a*k),max(.05,z+b*k)),((k*1.02,.05+.02*(c%3),k*1.02) if bk else (.05+.02*(c%3),k*1.02,k*1.02))) for a,b in q]; o=ns(cubes(it,plainmat('hsp'+HOLC[c],HOLC[c],.42),None,'hsp')); show(o,t,w.tout)
    P=[]                                                              # brass bowls with heaps of colour
    for i,(x,y) in enumerate(((-2.6,1.8),(2.7,1.6),(-3.3,.6),(3.4,.5),(-1.7,3.2),(1.8,3.3),(-3.9,2.9),(4.0,3.0))): Q={}; [Q.__setitem__((a,b,z),'gilt' if z<4 else ('drm',)[0] if False else 'spl3') for z,q in enumerate((3,4,4.8,5.2)) for a,b in cellround(q)]; HP={(a,b,z+4):'waln' for z,q in enumerate((4.4,3.4,2.2,1)) for a,b in cellround(q)}; P.append((Q,.060,TR(PX+x,y,0))); c=HOLC[i%6]; on(cubes([((PX+x+a*.06,y+b*.06,(z+.5)*.06),(.061,)*3) for a,b,z in HP],plainmat('hpw'+c,c,.30),None,'hpw'),w)
    multiw('bowls',P,w,.10)
    for i,(ya,za,yb,zb) in enumerate(((3.0,7.4,4.6,7.0),(5.0,8.0,3.2,8.2),(-3.4,7.2,-2.6,7.6))): garland(w,(PX-5.4,ya,za),(PX+5.4,yb,zb),1.1,HOLC,.20,30)
    fall(w,HOLC,330,(PX-5,PX+5,-1.5,6,0,8),(.2,.05,-1.0),.070,.5,3,'petal',.6,1091,1.3); rework(wet(w,.004,-5,6,-6,6,.16,.76,'#fff4fa',.05),w.tin,w.tout); rework(probe(w,.004,.5,0,5.5,6),w.tin,w.tout)
    for x,y,z,c,e_ in((PX-2.6,-2.8,3,'#ffffff',120),(PX+2.8,-2.4,2.8,'#fff0f6',110),(PX,3,4.6,'#ffe6f0',120)): nospec(lamp(w,(x,y,z),c,e_,1.2))
def ring33(R0,R1,cols,z,t0,t1,n=None,em=.9,grow_=.25,rot=None,th=.02,nm='ring33'):
    """a flat ring of small blocks on the ground, made of rings of colours; it opens from the middle"""
    e=empty(nm); e.location=(PX,0,0); G_={}; s_=.10; m_=int(R1/s_)+1
    for a in range(-m_,m_+1):
        for b in range(-m_,m_+1):
            d=math.hypot(a,b)*s_
            if R0<=d<=R1: th_=math.atan2(b,a)/tau; G_.setdefault(cols(d,th_) if callable(cols) else cols[int((d-R0)/(R1-R0)*len(cols)*.999)],[]).append(((a*s_,b*s_,z),(s_*1.01,s_*1.01,th)))
    for c,it in G_.items(): o=ns(cubes(it,plainmat('rg33'+c+str(em),c,em,.4),None,nm)); o.parent=e; show(o,t0,t1)
    for f2 in range(int(t0*60)-1,int(t1*60)+2):
        t=f2/60; k=max(.02,1-(1-min(1,max(0,(t-t0)/max(grow_,.001))))**3) if grow_ else 1; e.scale=(k,k,1); e.rotation_euler=(0,0,rad(rot(t)) if rot else 0); e.keyframe_insert('scale',frame=f2/2); e.keyframe_insert('rotation_euler',index=2,frame=f2/2)
    return e
# ---- 10. the giant record in the neon city
RECR=5.6                                                              # radius of the record in metres
def rneon(w,spin_):
    r=random.Random(1010); a,b=w.tin,w.tout; S={}
    for x in range(-15,16):                                           # the player under it
        for y in range(-14,18): 
            if max(abs(x)/15,abs(y-2)/16)<=1: S[(x,y,-2)]='limoK' if (x%6 and y%6) else 'nightfl'; S[(x,y,-3)]='gilt' if abs(x)==15 or y in(-14,17) else 'obsid'
    for x in range(-15,16):
        for z in range(-7,-3): S[(x,-14,z)]='limoK'; S[(x,17,z)]='limoK'
    emit(w,S,.5,(PX-.25,-.25,.38),near=nof31,nm='deck'); neonbar(w,[(PX-7.6,-7.2,-.55),(PX-7.6,8.7,-.55),(PX+7.6,8.7,-.55),(PX+7.6,-7.2,-.55),(PX-7.6,-7.2,-.55)],'#c04aff',.10,4)
    e=empty('rec33'); s_=.14; m_=int(RECR/s_)+1; D={}                 # the record: grooves, shining sector, label
    for x in range(-m_,m_+1):
        for y in range(-m_,m_+1):
            d=math.hypot(x,y)*s_
            if d>RECR: continue
            th=(math.atan2(y,x)/tau)%1; k=int(d/s_)
            D[(x,y,0)]=('gilt' if d<.16 else 'curt' if d<1.55 and (int(th*16)%2) else 'mari' if d<1.55 else 'gilt' if d<1.75 else ('grvC' if k%5==0 else 'grvV' if k%2 else 'vinylb') if (th*2)%1<.14 else 'neoV' if k%9==0 else ('vinyl' if k%2 else 'grvV'))
    kid(solo(D,s_,(-s_/2,-s_/2,-s_),.0,'rec33',a,b),e); 
    for q,c,t_ in((RECR+.06,'#ff4ad0',.09),(3.6,'#30d8ff',.045),(1.78,'#ffd24a',.05)): o=ns(cubes([((q*cos(i/140*tau),q*sin(i/140*tau),.02),(t_*2.2,t_*2.2,.05)) for i in range(140)],plainmat('rgl'+c,c,3.6,fog=False),None,'rgl')); o.parent=e; show(o,a,b)
    anim(e,lambda t:((PX,0,0),(0,0,spin_(t))),a,b,True)
    T_=[((PX+6.2,6.2,1.0),(PX+6.0,3.0,1.15),(PX+4.9,.6,1.05),(PX+3.5,-1.4,.75))][0]; pts=[V3(T_[0]).lerp(V3(T_[1]),u) for u in(0,.5)]+[V3(T_[1]).lerp(V3(T_[2]),u) for u in(0,.5)]+[V3(T_[2]).lerp(V3(T_[3]),u) for u in(0,.5,1)]      # tone arm
    vs,fs,mi=tube33(pts,.13); on(ns(meshob('arm33',vs,fs,[metal('armg','#ffd890',.16,.16)],None,True)),w); Q={}; put3(Q,-3,3,-4,4,0,4,'gilt'); put3(Q,-2,2,-7,-5,0,3,'curt'); multiw('head33',[(Q,.10,TR(PX+3.4,-1.6,.12)@RZ(.55)),({(x,y,z):'gilt' if z in(0,7) else 'limoK' for x,y in cellround(5) for z in range(8)},.13,TR(PX+6.2,6.2,-.1))],w,.10)
    n=26                                                              # towers that dance to the song
    for i in range(n):
        th=rad(188+(i+.5)/n*-196); q=8.4+1.7*(i%2); x,y=q*cos(th),q*sin(th)+.6; c=('#ff3fa8','#a45cff','#2fd8ff','#5a7aff')[i%4]; o=ns(cubes([((0,0,(k+.5)*.50),(1.02,1.02,.40)) for k in range(16)],plainmat('eq33'+c,c,1.9),None,'eq33')); cp=ns(cubes([((0,0,0),(1.06,1.06,.10))],plainmat('eqw33','#ffd9f6',2.4),None,'eqc')); o.location=(PX+x,y,-.4); cp.location=(PX+x,y,0); show(o,a,b); show(cp,a,b); pk_=0; bi=int(abs(i-n/2+.5)*1.8)
        for f in range(int(a*FPS)-1,int(b*FPS)+2): v=.16+.95*EQ[min(819,max(0,f))][min(23,bi)]**1.2; pk_=v*8+.06; g_=min(1,max(.02,sm(f/FPS,a-.05,a+.22))); o.scale[2]=v*g_; o.keyframe_insert('scale',index=2,frame=f); cp.location[2]=pk_*g_-.34; cp.keyframe_insert('location',index=2,frame=f)
    TW_=[]
    for i in range(40): x=-46+i*2.4+r.uniform(-1,1); y=22+r.uniform(0,34); TW_.append((x,y,-8,r.randint(4,7),r.randint(3,5),r.uniform(16,38) if abs(x)>5 else r.uniform(9,15),r.choice(('twA','twB','twC','twD')),('#ff3fa8','#2fd8ff','#a45cff',None,None)[i%5]))
    towers(w,TW_,1.0,33); stars(w,700,(PX,0,20),120,180,.6,87,3); halo(w,[((PX-24,120,30),100),((PX+30,120,24),90)],'#c03aff',.36,1.6,.05); halo(w,[((PX+4,120,10),120)],'#ff4aa8',.34,1.6,.05); spots(w,[((PX+x,14,-1),(PX+x*2.2,20,26),(PX+x*1.2,20,26),.5,c,s_) for x,c,s_ in((-7,'#ff3fa8',1.5),(-3,'#2fd8ff',1.2),(3,'#ffd23c',1.3),(7,'#a45cff',1.6))],.5)
    orbs(w,('#ffffff','#ff9ad8','#8af0ff','#ffe08a'),120,(PX-6,PX+6,-3,8,.2,7),.032,.8,.2,6,.55,1101,1.4,5,1.2); rework(wet(w,.030,-6,7,-6,6,.18,.80,'#f0e8ff',.05),a,b); rework(probe(w,.030,.5,0,6,6),a,b)
    for x,y,z,c,e_ in((PX-2.6,-2.6,2.8,'#ffc0e8',100),(PX+2.7,-2.2,2.6,'#b8e8ff',95),(PX,2.6,3.4,'#b080ff',130)): nospec(lamp(w,(x,y,z),c,e_,1.1))
def tube33(pts,r_,n=8):
    vs,fs=[],[]
    for i,p in enumerate(pts):
        d=(pts[min(i+1,len(pts)-1)]-pts[max(i-1,0)]).normalized(); a_=d.cross(V3((.02,.03,1))).normalized(); b_=d.cross(a_); vs+=[tuple(p+a_*r_*cos(q/n*tau)+b_*r_*sin(q/n*tau)) for q in range(n)]
    for i in range(len(pts)-1): fs+=[(i*n+q,i*n+(q+1)%n,(i+1)*n+(q+1)%n,(i+1)*n+q) for q in range(n)]
    return vs,fs,None
# ---- 11. his notebook: a world of paper and ink
def rpaper(w):
    r=random.Random(1111); S={}
    for x in range(-22,23):
        for y in range(-22,60): S[(x,y,-1)]='pplP'
    emit(w,S,.5,(PX-.25,-.25,0),near=nof31,nm='page'); LN=[((PX+1.2,y*.62-8,.006),(22,.035,.012)) for y in range(0,60)]; on(ns(cubes(LN,plainmat('pline','#6f9fe6',.35),None,'pln')),w); on(ns(cubes([((PX-3.35,9,.008),(.05,40,.014)),((PX-3.52,9,.008),(.03,40,.014))],plainmat('pmar','#ee5a5a',.4),None,'pln')),w)
    for k in range(14):                                               # the wire that holds the pages
        y=-8+k*2.0; on(ns(cubes([((PX-5.2+.85*cos(a),y,.85*sin(a)-.05),(.13,.10,.13)) for a in[q/14*pi*1.0 for q in range(15)]],metal('spir','#c8ccd8',.2,.12),None,'spir')),w)
    E_=ns; IK=plainmat('pink33','#1d2440',.05); PP=[plainmat('pap%d'%i,c,.42) for i,c in enumerate(('#8fe0c4','#ffd98a','#ffa8c4','#ffffff','#ffe3e3'))]
    def cut(fn,x0,x1,y,mat,hi,st=.12,th=.05):                          # a sheet of paper cut along fn(x), with an ink edge
        it=[]; ed=[]
        for i in range(int((x1-x0)/st)): x=x0+(i+.5)*st; h=fn(x); it.append(((PX+x,y,h/2),(st*1.02,th,h))); ed.append(((PX+x,y-.012,h),(st*1.02,th*1.3,.07)))
        on(cubes(it,mat,None,'cut'),w); on(ns(cubes(ed,IK,None,'cut')),w)
    for i,(y,b,am,f_) in enumerate(((22,5.4,2.2,.20),(16.5,3.6,1.6,.30),(11.5,2.0,1.0,.42))): cut(lambda x,b=b,am=am,f_=f_,i=i:b+am*sin(x*f_+i*2)+.35*sin(x*1.7+i),-15,15,y,PP[(2,1,0)[i]],0)
    H={}                                                              # small houses and trees drawn with a pen, standing up
    for cx,cy_,a,h in((-9,17,6,7),(7,18,7,9),(13,13,5,6),(-14,13,5,8)):
        for x in range(a):
            for z in range(h): H[(cx+x,cy_,z)]='inkB' if z in(3,4) and x%3==1 else 'inkE' if (x+z)%2 else 'inkH'
        for k in range(a//2+2): [H.__setitem__((cx+x,cy_,h+k),'inkH') for x in range(-1+k,a+1-k)]
    for cx,cy_,R in((-5,20,3),(4,21,4),(16,19,3),(-18,18,4),(10,9,2),(-10,9,2)): [H.__setitem__((cx,cy_,z),'inkD') for z in range(0,R+3)]; [H.__setitem__((cx+x,cy_+(1 if y else 0),R+4+z),('cherry_leaves','amal_leaves','lime_leaves')[(cx+cy_)%3]) for x in range(-R,R+1) for z in range(-R,R+1) for y in(0,1) if x*x+z*z<=R*R+1]
    emit(w,H,.5,(PX-.25,0,0),near=nof31,nm='inkt'); it=[]                                                         # a drawn sun, clouds on strings, stars
    for i in range(60): a=i/60*tau; it.append(((PX+3.6+1.9*cos(a),21.6,11.2+1.9*sin(a)),(.24,.05,.24)))
    for i in range(12): a=i/12*tau; it+=[((PX+3.6+q*cos(a),21.6,11.2+q*sin(a)),(.20,.05,.20)) for q in(2.5,2.75,3.0)]
    on(ns(cubes(it,plainmat('dsun','#f08a2a',.7),None,'dsun')),w)
    for x,y,z,s_ in((-5,14,8.4,.30),(-1.5,18,10.6,.34),(8.5,15,8.0,.28),(-10,19,11.6,.36)):
        C2=[(a*s_,b*s_) for a in range(-6,7) for b in range(-2,4) if (a/6)**2+((b)/2.4)**2<1 or (a-1)**2+(b-1.5)**2<7]; on(ns(cubes([((PX+x+a,y,z+b),(s_*1.02,.05,s_*1.02)) for a,b in C2],PP[3],None,'pcl')),w); on(ns(cubes([((PX+x,y,z+4+.8),(.02,.02,8))],IK,None,'pcl')),w)
    P=[]; IN={}; [IN.__setitem__((a,b,z),'glsA' if False else 'inkD' if z<9 else 'gilt') for z in range(0,11) for a,b in cellround(6 if z<8 else 4 if z<9 else 4.6)]; P.append((IN,.20,TR(PX+4.8,6.4,0))); RB={}; put3(RB,-5,5,-3,3,0,4,'waln'); put3(RB,-5,0,-3,3,0,4,'wrose'); P.append((RB,.14,TR(PX-2.6,7.4,0)@RZ(.5))); multiw('desk33',P,w,.10)
    for i in range(9): bp=(PX+r.uniform(-6,6),r.uniform(5,14),r.uniform(3,7)); q=empty('pbird'); B2={(0,y,0):'pplP' for y in range(-4,5)}; B2.update({(sg*k,y,k//2):'pplP' for sg in(-1,1) for k in range(1,6) for y in range(-2+k//2,3)}); kid(noshadow(solo(B2,.055,(-.0275,-.0275,0),.2,'pbird',w.tin,w.tout)),q); anim(q,lambda t,bp=bp,i=i:((bp[0]+1.6*sin(t*1.8+i),bp[1]+1.2*cos(t*1.4+i),bp[2]+.4*sin(t*2.6+i)),(8*sin(t*3+i),12*sin(t*2+i),40*sin(t*1.8+i)+90)),w.tin,w.tout,True)
    fall(w,('#1d2440','#6f9fe6','#ee5a5a'),110,(PX-5,PX+5,-1,9,.2,6),(.2,.05,.35),.040,.5,2,'box',.5,1111,1.2)
    for x,y,z,c,e_ in((PX-2.6,-2.8,3,'#fff6e6',95),(PX+2.8,-2.4,2.8,'#fffaf0',85)): nospec(lamp(w,(x,y,z),c,e_,1.2))
def pen33(P,t0,t1,s_=.075,tilt=-12,turn=0,side=54):
    """a giant fountain pen; P(t) = where the nib touches"""
    S={}
    for z in range(0,62):
        R=.4+z*.22 if z<8 else 2.6 if z<12 else 3.4 if z<58 else 2.8
        for a,b in cellround(R): S[(a,b,z)]='gldP' if z<8 else 'gilt' if z in(8,9,10,11,34,35,57) else 'inkD' if z<34 else 'curt'
    [S.__setitem__((0,-3 if z>3 else -1,z),'inkb') for z in range(1,7)]
    e=empty('pen33'); kid(solo(S,s_,(-s_/2,-s_/2,0),.10,'pen33',t0,t1),e); anim(e,lambda t:(tuple(P(t)),(-tilt+3*sin(t*21),side+3*sin(t*17),turn)),t0,t1,True); return e
