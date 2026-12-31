# worlds19.py: a drive-in at dusk, a mirror lake under a heart tree, a golden ballroom, a wet boulevard with a limousine, a courthouse (American Wedding)
PX=.5
def pal2(S,x,y,z,h,lean,r,lf='palm_leaves'):
    """tall palm, bends to one side"""
    for k in range(h): px=x+int(round(lean*(k/h)**2)); S[(px,y,z+k)]='bark' if False else 'dkbark'; (S.__setitem__((px+1,y,z+k),'dkbark') if k<4 else None)
    tx=x+int(round(lean)); T_=z+h; n=11
    for i in range(n):
        a=i/n*tau+r.random()*.3; L=r.randint(8,11)
        for k in range(1,L):
            zz=T_+int(round(1.8*sin(k/L*pi*.9)*1.2-(k/L)**2*6)); 
            for w_ in((0,) if k>L-3 or k<2 else (-1,0,1)): S[(tx+int(round(cos(a)*k-sin(a)*w_*.9)),y+int(round(sin(a)*k+cos(a)*w_*.9)),zz-(abs(w_)))]=lf if (k+w_)%4 else 'lime_leaves'
    for a,b in((1,0),(-1,0),(0,1),(0,-1)): S[(tx+a,y+b,T_-1)]='mahog'
    return tx,T_
def bulbs(w,pts,c,s_=.12,hs=.9,k=.45,em=4):
    o=cubes([(tuple(p),(s_,)*3) for p in pts],plainmat('blb'+c,c,em,fog=False),w,'blb'); o.visible_shadow=False; halo(w,[(tuple(p),hs) for p in pts],c,k,1.8,.25)
def recol(S,m): return {p:m.get(b,b) for p,b in S.items()}
# ----------------------------------------------------------------- 1. the drive-in
def carfull(c='carred'):
    S=recol(carS(),{'carred':c})
    for x in(-8,6):
        for y in(6,25): S.update({(x+a,y+b,3+z):k for (a,b,z),k in wheelS().items()})
    return S
SC=V3((PX,-15,6.1)); SH=7.2; SW=SH*4/3
def picmat(nm,ex,k=1.0):
    m=bpy.data.materials.new(nm); nt=m.node_tree; nt.nodes.clear(); n=nt.nodes.new; o=n('ShaderNodeOutputMaterial'); e=n('ShaderNodeEmission'); nt.links.new(e.outputs[0],o.inputs[0]); e.inputs[1].default_value=k
    if os.path.exists(ex): i=n('ShaderNodeTexImage'); i.image=bpy.data.images.load(ex); i.extension='EXTEND'; nt.links.new(i.outputs[0],e.inputs[0])
    else: e.inputs[0].default_value=(.3,.12,.5,1)
    return m
def picplane(nm,ex,t0,t1):
    me=bpy.data.meshes.new(nm); me.from_pydata([(SW/2,0,-SH/2),(-SW/2,0,-SH/2),(-SW/2,0,SH/2),(SW/2,0,SH/2)],[],[(0,1,2,3)]); u=me.uv_layers.new(); u.data.foreach_set('uv',[0,0,1,0,1,1,0,1]); me.materials.append(picmat(nm,ex)); o=link(bpy.data.objects.new(nm,me)); o.location=SC; o.visible_shadow=False; show(o,t0,t1); return o
def drivein(w):
    r=random.Random(4); S={}
    # the big screen: stepped frame, wings, base. cells .25, middle at x=0
    H0=int((SC.z-SH/2)/.25); H1=int((SC.z+SH/2)/.25)+1; W2=int(SW/2/.25)+1
    for x in range(-W2-4,W2+5):
        for z in range(0,H1+5):
            e=max(abs(x)-W2,z-H1,H0-1-z)
            for y in range(0,3): S[(x,y-3-(0 if e>0 else 1),z)]=('trainr' if e in(3,4) else 'ivory' if e==2 else 'gilt' if e==1 else 'mahog') if z>=H0-3 else ('dinb' if (x//3)%2 else 'ivory') if z>1 else 'crmA'
    for x in range(-W2-7,W2+8):                                                                                                 # crown over the screen: a fan
        zt=H1+5+int(9*math.sqrt(max(0,1-(x/11.5)**2))) if abs(x)<11.5 else H1+5
        for z in range(H1+5,zt+1): S[(x,-3,z)]=S[(x,-2,z)]=('trainr','gilt','ivory','gilt')[int((math.atan2(z-H1-3,x)+pi)*9)%4]
        if abs(x)>W2+4:
            for z in range(0,H1-2-3*(abs(x)-W2-5)): S[(x,-3,z)]=S[(x,-2,z)]='dinb' if (z//4)%2 else 'ivory'
    emit(w,S,.25,(PX-.125,SC.y+.18,0),near=nof,nm='scr'); x1=W2*.25+.38
    ys=SC.y+.55; za,zb=H0*.25-.12,H1*.25+.25
    for c,q in (('#ff4fa0',0),('#4fd8ff',.28)): neonbar(w,[(PX-x1-q,ys,za-q),(PX+x1+q,ys,za-q),(PX+x1+q,ys,zb+q),(PX-x1-q,ys,zb+q),(PX-x1-q,ys,za-q)],c,.11,5)
    halo(w,[((PX+sg*x1,ys+.1,za+i*(zb-za)/6),2.6) for sg in(-1,1) for i in range(7)]+[((PX-x1+i*2*x1/8,ys+.1,z),2.6) for i in range(9) for z in(za,zb)],'#ff6ab8',.34,1.6,.08); halo(w,[(tuple(SC+V3((0,.9,0))),15)],'#ffd8c0',.20,1.5,.12,near_=8)
    bulbs(w,[(PX+11.3*.25*cos(a),ys-.1,(H1+5)*.25+9.4*.25*sin(a)) for a in np.linspace(.05,pi-.05,17)],'#ffd070',.15,1.1)
    # the name: the name of the cinema, on a tall sign to the right of the screen
    s_=.17; n=wwidth(MARK); K={}; T_={}; q=0
    for a in range(-3,n+3):
        for b in range(-3,10): K[(a,0,b)]='gilt' if a in(-3,n+2) or b in(-3,9) else 'inkb'
    for a in(1,2,n-3,n-2): [K.__setitem__((a,0,b),'crmA') for b in range(-28,-3)]
    for ch in MARK:
        g=F[ch]
        for a in range(len(g[0])):
            for b in range(7):
                if g[6-b][a]=='1': T_[(n-1-q-a,0,b)]=1
        q+=len(g[0])+1
    x0=PX-7.5-n*s_/2; z0=6.0; yq=-12.0; emit(w,K,s_,(x0,yq,z0),near=nof,nm='isb'); o=cubes([((x0+(a+.5)*s_,yq+1.4*s_,z0+(b+.5)*s_),(s_*.98,s_*.8,s_*.98)) for a,_,b in T_],plainmat('neonW','#ffd24a',4.0,fog=False),w,'name'); o.visible_shadow=False; halo(w,[((x0+n*s_/2,yq+.8,z0+.7),6.0)],'#ffb040',.40,1.6,.05); SIGNS.append((MARK,w,x0,yq+.3,z0,n*s_))
    bulbs(w,[(x0+(a+.5)*s_,yq+1.5*s_,z0+b*s_) for a in range(-3,n+3,3) for b in(-2.6,9.4)],'#ff6a9a',.10,.7)
    # ground: asphalt with painted bays and a round plaza of colour under the car
    G_={}
    for x in range(-60,62):
        for y in range(-70,40):
            d=math.hypot(x,y-0); th=math.atan2(y,x); G_[(x,y,-1)]=('ppo','ppr','ppy','ppp')[int((th+pi)/tau*16)%4] if d<5 else 'ivory' if d<5.9 else 'lawn' if abs(x)>42 or y<-34 else 'roadc' if (x%14 in(0,) and -22<y%24-24<-8) else ('asphalt' if nz(x,y,.2,3)>-.2 else 'slatefloor')
            if (abs(x)>42 or y<-36) and r.random()<.10: G_[(x,y,0)]=r.choice(('blos1','bougp','mari','white','blos3'))
    emit(w,G_,.5,(PX-.25,0,0),near=nof,nm='lot'); slabg(w,-260,260,-300,120,-.55,'#5a8a5a',.03)
    for i,(x,y,c) in enumerate(((-6.6,-3.4,'ppb'),(-3.7,-4.6,'ppy'),(7.4,-3.2,'teald'),(4.4,-4.8,'ppv'),(10.6,-6.2,'ppo'),(-10.4,-1.2,'ppg'),(-4.6,3.4,'ppt'),(6.0,3.0,'ppb'))): prop(w,carfull(c),.12,(PX+x,y+2,.0),180+(3 if i%2 else -3),0,'car')
    prop(w,carfull(),.12,(PX,1.9,.0),180,0,'hero'); halo(w,[((PX+x,-1.95,.62),1.5) for x in(-.75,.75)],'#fff0c0',.6,1.7,.04); halo(w,[((PX+x,2.05,.6),1.2) for x in(-.75,.75)],'#ff3a4a',.6,1.7,.04)
    P=[];
    for i,(x,y,h,l) in enumerate(((-7.6,-9.5,30,5),(8.2,-10,34,-5),(-12,-6,26,4),(12.5,-5,30,-6),(-9.4,1.5,22,-3),(9.6,2.2,24,3),(-15,-14,36,5),(16,-15,38,-4),(-3.6,-21,40,-3),(4.8,-22,42,4),(-4.6,8.5,26,-3),(5.4,9.5,30,3),(-9,14,34,4),(10,15,32,-4))):
        V={}; tx,tz=pal2(V,0,0,0,h,l,r); emit(w,V,.25,(PX+x,y,0),near=nof,nm='palm'); P+=[(PX+x+(int(round(l*(k/h)**2))+.5+.8*cos(k*1.3))*.25,y+(.5+.8*sin(k*1.3))*.25,k*.25) for k in range(2,h-2)]
    bulbs(w,P[::1],'#ffc860',.07,.42,.40)
    for a,b,sg in(((-7.6,-9.4,6.6),(-9.3,1.5,5.0),1.0),((8.0,-9.8,7.4),(9.6,2.2,5.4),1.0),((-9.3,1.5,5.0),(-4.6,-13.8,3.0),.9),((9.6,2.2,5.4),(6.0,-13.8,3.0),.9)): lampstring(w,(PX+a[0],a[1],a[2]),(PX+b[0],b[1],b[2]),sg,('#ffd070','#ff8ab0','#8ae8ff'),20,.13,'#ffb060')
    # snack bar on the left with a striped awning
    K={}; X=22
    for x in range(X,X+22):
        for y in range(-22,-8):
            K[(x,y,12)]='ivory'; K[(x,y,13)]='trainr' if x in(X,X+21) or y in(-22,-9) else 'ivory'
            for z in range(0,12):
                if x in(X,X+21) or y in(-22,-9): K[(x,y,z)]='dinb' if z<4 else 'ivory' if x%7==0 or z in(4,11) else 'warmwin'
        for k in range(5): K[(x,-8+k,11-k//2)]='trainr' if (x//2)%2 else 'ivory'
    emit(w,K,.25,(PX,0,0),near=nof,nm='bar'); lamp(w,(PX+7.5,-1.0,2.0),'#ffc080',90,.6)
    K={}                                                                                                                       # projector house behind the cars
    for x in range(-12,13):
        for y in range(0,12):
            for z in range(0,26):
                if abs(x)==12 or y==0 or z==25: K[(x,y,z)]='gilt' if z in(25,16) or abs(x)==12 and y==0 else 'trainr' if z<4 else 'lampbox' if y==0 and abs(x)<3 and 18<z<23 else 'dinb' if (x+z)%8<4 else 'ivory'
    emit(w,K,.25,(PX,16.5,0),near=nof,nm='booth'); halo(w,[((PX,16.2,5.3),5.0)],'#fff0d0',.8,1.6,.10); neonbar(w,[(PX-3.1,16.3,6.6),(PX+3.1,16.3,6.6)],'#ff4fa0',.12,5)
    lampstring(w,(PX-4.6,8.4,6.0),(PX+5.4,9.4,6.6),1.1,('#ffd070','#ff8ab0','#8ae8ff'),22,.15,'#ffb060'); lampstring(w,(PX-9,13.8,7.4),(PX+10,14.8,7.0),1.6,('#ffd070','#ff8ab0'),26,.17,'#ffb060')
    q=0; T2_=[]
    for ch in MARK:                                                                                                          # the same name on the projector house, for the look back
        g=F[ch]; T2_+=[(q+a,b) for a in range(len(g[0])) for b in range(7) if g[6-b][a]=='1']; q+=len(g[0])+1
    s2=.25; X2=PX+.9; o=cubes([((X2+(a+.5)*s2,16.2,7.6+(b+.5)*s2),(s2*.98,)*3) for a,b in T2_],plainmat('neonW','#ffd24a',4.0,fog=False),w,'name2'); o.visible_shadow=False; halo(w,[((X2+q*s2/2,16.0,8.5),6.5)],'#ffb040',.40,1.6,.05); neonbar(w,[(X2-.4,16.3,7.2),(X2+q*s2+.2,16.3,7.2)],'#ff4fa0',.10,5); emit(w,{(a,0,b):'gilt' for a in(4,18) for b in range(0,5)},.25,(X2,16.4,6.3),near=nof,nm='post')
    # light: the picture on the screen throws colour over everything; the projector beam
    lamp(w,(PX,-9.5,5.5),'#ffc8b8',420,1.6); lamp(w,(PX-1.4,-4.0,3.2),'#ff9ad0',46,.8); lamp(w,(PX+2.6,1.4,3.0),'#7ad8ff',50,.8)
    rays(w,None,[((PX+.3,16,5.4),(PX+sg*2.4,-9.5,SC.z-.3+u),2.2) for sg,u in((-1,1.4),(0,0),(1,-1.2))],'#ffe8c8',.55,.30,w.tin-1.2)
    # sky: half a sun behind black hills, thin pink clouds
    glowball(w,'dsun',13,3.2,'#ffb05a',2.4,(PX+6,-190,16),'y',None,'#ff7a6a'); halo(w,[((PX+6,-186,18),260)],'#ff7a50',.55,1.5,.03,near_=20)
    M_={}; [mesa(M_,x,y,0,rx,ry,h,sd) for x,y,rx,ry,h,sd in((-44,-86,24,8,12,1),(40,-92,28,8,15,2),(0,-100,26,8,8,3))]; noshadow(emit(w,{k:('dkpath' if b!='mesa1' else 'mudp') for k,b in M_.items()},1.6,(0,0,-1),near=nof,nm='hill'))
    stars(w,420,(0,0,10),170,240,.8,41,3.2); shootstars(w,[(.9,(50,-150,110),(-20,-160,70),.6),(2.3,(-50,-150,120),(10,-160,80),.6)]); moonat(w,(PX-52,-170,84),7,2.0,1.6)
    puffs(w,[(PX-34,-150,40,2.6,1,1.4),(PX+30,-160,52,3.0,2,-1.2),(PX-6,-170,66,2.4,3,1.0),(PX+62,-140,30,2.2,4,-1.0),(PX-70,-150,28,2.4,5,1.0)],('blos1','bougp','wist2'),em=.25)
    fall(w,('#ffb0c8','#ffe0a0','#ff7aa0'),120,(PX-6,PX+6,-9,3,.4,6),(.05,-.1,.35),.06,.5,.8,'box',2.2,501,.8); fall(w,('#ff8ab8','#ffd0e0'),110,(PX-7,PX+7,-10,4,.4,7),(.25,.1,-.45),.11,.6,2.0,'petal',.5,502,1.0); orbs(w,('#ffd890','#ff9ac8','#9ae0ff'),90,(PX-10,PX+10,-13,4,.4,6),.08,.9,.2,9,.6,503)
# ----------------------------------------------------------------- 2. the lake under the heart tree
def hearttree(w,loc,c=.5):
    """a tree whose crown is a heart. Glowing from inside"""
    r=random.Random(5); S={}; T_={}
    def inh(x,z): x/=17.5; z=z/16.5; return (x*x+z*z-1)**3-x*x*z**3<0
    for x in range(-22,23):
        for z in range(-20,22):
            if not inh(x,z): continue
            e=not all(inh(x+a,z+b) for a,b in((2,0),(-2,0),(0,2),(0,-2))); D=1 if e else 4 if all(inh(x+a,z+b) for a,b in((5,0),(-5,0),(0,5),(0,-5))) else 3
            for y in range(-D,D+1):
                if abs(y)==D or e: 
                    if r.random()<.93: S[(x,y+r.choice((0,0,0,1)),z+38)]=('hrth','blos3','blos1','cherry_leaves','lipC','blos1')[int(abs(nz(x,z,.22,y+7))*11+r.random()*2)%6]
    for z in range(-1,30):
        q=3.4-z*.05+max(0,4-z)*.9
        for a,b in cellround(q): T_[(a+int(round(1.6*sin(z*.16))),b,z)]='dkbark' if (a+z)%5 else 'pinkcarv' if False else 'mahog'
    for sg in(-1,1):
        for k in range(16): [T_.__setitem__((sg*(2+k//1)+a,b,22+k),'dkbark') for a,b in cellround(1.6-k*.05)]
    org=(loc[0]-c/2,loc[1],loc[2]); emit(w,S,c,org,near=nof,em=.55,nm='hcrown'); emit(w,T_,c,org,near=nof,nm='htrunk')
    halo(w,[((loc[0]+x*c,loc[1]+3.2,loc[2]+z*c),10) for x,z in((-9,45),(9,45),(0,38),(0,28),(-5,34),(5,34))],'#ff7ab0',.30,1.5,.10,near_=2)
    L_=[]
    for i in range(26):
        x=r.uniform(-15,15); z=38+r.uniform(-9,-2)+abs(x)*.55; n=r.randint(4,12); y=loc[1]+r.uniform(.6,2.4)
        for k in range(n): L_.append((loc[0]+x*c,y,loc[2]+z*c-k*.55))
    bulbs(w,L_,'#ffd890',.13,.8,.42)
def dreamlake(w):
    r=random.Random(6); W_=cubes([((PX,-60,-.42),(420,460,.5))],plainmat('lakeM','#1c1a66',.03,rough=.045),w,'lakeM'); W_.visible_shadow=False
    S={}                                                                                                                       # a round stage like a water lily, small blocks
    for a in range(-24,25):
        for b in range(-24,25):
            d=math.hypot(a,b); th=math.atan2(b,a); R_=17+3.4*abs(cos(th*6))
            if d<R_: S[(a,b,-1)]='lota' if d>R_-1.6 else ('gilt' if abs(d-11)<.6 or d<1.6 else 'lotb' if (int((th+pi)/tau*24)+int(d//4))%2 else 'whitedome'); S[(a,b,-2)]='lotc' if d>R_-3 else 'white'
    emit(w,S,.1,(PX-.05,-.05,0),near=nof,nm='lily'); halo(w,[((PX+2.0*cos(a),2.0*sin(a),.02),1.5) for a in np.linspace(0,tau,13)[:-1]],'#ffb0e0',.40,1.6,.15)
    bulbs(w,[(PX+1.95*cos(a),1.95*sin(a),.06) for a in np.linspace(0,tau,25)[:-1]],'#ffe0a0',.07,.5)
    hearttree(w,(PX,-15,-.3),.36)
    K={}
    for x in range(-13,14):
        for y in range(-9,8):
            d=math.hypot(x/13,y/8)
            if d<1+.1*nz(x,y,.4,1): K[(x,y,0)]='lawn'; K[(x,y,-1)]='rock'; (K.__setitem__((x,y,1),r.choice(('blos1','blos3','wist1','white','lemonb'))) if r.random()<.3 else None)
    emit(w,K,.4,(PX-.2,-15,-.5),near=nof,nm='isle')
    for i,(x,y,z,sd,R_) in enumerate(((-15,-24,-1.0,1,12),(16,-26,-1.0,2,13),(-26,-46,-1,3,17),(28,-50,-1,4,18),(-11,8,-1.2,5,8),(12,9,-1.2,6,8))):   # shores with pavilions
        K={}; isl(K,0,0,0,R_,'lawn','rock',.2,1,1,.35,sd); [treeas(K,int(R_*.55*cos(a)),int(R_*.55*sin(a)),0,('cherry_leaves','lime_leaves','cherry_leaves')[j%3],'dkbark',6,r) for j,a in enumerate((.4,2.6,4.4))]
        if i<4: chhatri(K,0,0,1,4,7,MARB)
        for _ in range(40): a=r.random()*tau; d=r.random()*R_*.8; K[(int(cos(a)*d),int(sin(a)*d),1)]=r.choice(('blos1','blos3','wist1','lemonb'))
        emit(w,K,.42,(PX+x,y,z),near=nof,nm='shore'); (halo(w,[((PX+x,y,z+3.2),3.2)],'#ffc870',.6,1.6,.1) if i<4 else None)
    fl=[]
    for i in range(46):
        a=r.random()*tau; d=3.1+r.random()**.8*15; x,y=PX+cos(a)*d,sin(a)*d-3
        if y>2 and abs(x-PX)<3.2 or math.hypot(x-PX,y)<2.6: continue
        fl.append(((x,y,.0),r.uniform(.030,.060),r.choice(('pink','white','violet','rose','gold')),w.tin-1+.01*i,.9))
    blooms(w,fl,0,em=.8,center='#fff0a0'); halo(w,[((p[0],p[1],.25),s_*34) for p,s_,*_ in fl],'#ffb0e8',.34,1.6,.2)
    LN_={(a,b,z):'waxglow' if z in(1,2,3,4) else 'curt' for a in(-2,-1,0,1) for b in(-2,-1,0,1) for z in range(6) if not(z in(0,5) and (a in(-2,1) and b in(-2,1)))}; P=[]; H=[]                       # sky lanterns
    for i in range(64):
        a=r.random()*tau; d=5+r.random()*26; x,y,z=PX+cos(a)*d,-9+sin(a)*d,r.uniform(1.6,17); 
        if y>-1 and abs(x-PX)<4.5 and z<6: continue
        s_=r.uniform(.07,.13); P.append((LN_,s_,TR(x,y,z)@RZ(r.random()*6))); H.append(((x,y,z+s_*2.5),s_*17))
    obs=multi('slan',P,w,1.3,False); hq=halo(w,H,'#ffa850',.52,1.7,.12)
    for o in (obs or []): o.location=(0,0,0); o.keyframe_insert('location',frame=w.tin*FPS); o.location=(.2,.1,1.3); o.keyframe_insert('location',frame=(w.tout+1)*FPS)
    aurora(w,[(-100,100,-150,14,64,'#7affd8','#c080ff',6.0),(-90,110,-165,34,60,'#ff8ad0','#7a8aff',3.0)],.8); moonat(w,(PX,-170,58),15,2.4,1.5); stars(w,700,(0,0,-4),170,240,.9,51,4); shootstars(w,[(3.9,(60,-140,110),(-10,-160,66),.7),(5.3,(-60,-140,110),(0,-160,70),.6)])
    puffs(w,[(-46,-110,12,2.0,1,.8),(44,-116,16,2.2,2,-.8),(-20,-130,8,2.4,3,.6),(24,-128,9,2.2,4,-.5)],('nuffa','nuffb','nuffc'),em=.22)
    orbs(w,('#fff0a0','#ffb8e0','#a8f0ff'),260,(PX-9,PX+9,-14,4,.2,6),.06,.9,.25,9,.62,511,near_=1.6); fall(w,('#ff9ac8','#ffd8ec','#fff0d8'),420,(PX-8,PX+8,-14,4,0,9),(.3,.2,-.55),.12,.7,2.0,'petal',.9,512,1.0); fall(w,('#ff7ab8','#ffffff'),110,(PX-7,PX+7,-10,4,0,8),(.25,.2,-.5),.15,.6,2.0,'flower',.8,513,1.1)
    butterflies(w,(('#8ae0ff','#4a5ad8'),('#ffb0e8','#a84ac8')),24,(PX-5,PX+5,-7,1.0,.8,4),.22,514); lamp(w,(PX,-9,7),'#ff9ad0',500,1.6); lamp(w,(PX-2.2,1.8,2.4),'#ffd8f0',46,.8); lamp(w,(PX+2.4,1.2,1.2),'#a8c0ff',34,.8)
# ----------------------------------------------------------------- 3. the ballroom
BALLP=PL('ivory','giltcarv','giltjali','warmwin','warmwin','dor2','gilt',('curt','gilt','curt'),'gilt') if False else None
def ballroom(w):
    r=random.Random(7); S={}; X2,YB,YF,ZT=34,-58,30,46; c=.25
    for x in range(-X2,X2+1):                                                                                                  # floor: a great sun of marble and gold
        for y in range(YB,YF):
            d=math.hypot(x,y); th=math.atan2(y,x); k=int((th+pi)/tau*32)%2
            S[(x,y,-1)]='gilt' if abs(d-8)<.6 or abs(d-19)<.7 or abs(d-26)<.6 else ('lapis' if k else 'marble') if d<8 else ('marble' if k else 'hsky') if d<19 else ('lapis' if int(th*20)%2 else 'marble') if d<26 else 'marble' if (x//4+y//4)%2 else 'hsky'
    def bay(P,n,step):
        for i in range(n):
            u0=i*step
            for z in range(0,34):
                for q in range(-2,3): 
                    for dd in range(3 if abs(q)<2 else 2): P_=P(u0+q,dd,z); S[P_]='giltcarv' if z in(0,1,31,32,33) else 'gilt' if q==0 and z%6==3 and dd==2 else 'ivory'
            for u in range(u0+3,u0+step-2):
                m=(u-(u0+step/2))/((step-5)/2); top=20+int(7*math.sqrt(max(0,1-m*m)))
                for z in range(0,34):
                    e=z>top or z<2; S[P(u,0,z)]=('nightcarv' if z%6==3 and z>2 else 'nightst') if e and z<29 else 'giltcarv' if z>=29 else 'gilt' if z==top or abs(m)>.86 else 'mirror' if False else ('warmwin' if (z%5 and int(abs(u-u0))%4) else 'gilt')
                if abs(m)>.45:
                    for z in range(3,top-1): (S.__setitem__(P(u,1,z),'curt' if (u+z//9)%3 else 'curtd') if abs(m)>.60+.28*abs(z-9)/14 or z>top-5 else None)
            for u in range(u0-2,u0+step-2):
                for z in(34,35): S[P(u,2,z)]=S[P(u,1,z)]='gilt' if z==35 else 'giltcarv'
    L=lambda u,d,z:(-X2+d,YB+u+2,z); R_=lambda u,d,z:(X2-d,YB+u+2,z); bay(L,7,12); bay(R_,7,12)
    B=lambda u,d,z:(-X2+u,YB+d,z)
    for x in range(-X2,X2+1):                                                                                                  # back wall: one giant window, columns
        for z in range(0,ZT):
            m=x/15; top=30+int(12*math.sqrt(max(0,1-m*m))) if abs(m)<1 else 0
            if abs(x)<=15 and 17<z<=top: S[(x,YB,z)]='gilt' if z==top or abs(x)==15 or x%5==0 or z%6==0 else None
            else: S[(x,YB,z)]='giltcarv' if z in(16,44,45) else 'nightcarv' if z%6==3 else 'nightst'
    S={k:b for k,b in S.items() if b}
    for x in(-24,-18,18,24):
        for z in range(0,44):
            for a,b in cellround(2.3 if z in(0,1,42,43) else 1.6): S[(x+a,YB+4+b,z)]='gilt' if z in(0,1,42,43) else 'ivory' if (a+b)%2 else 'marble'
    for x in range(-X2,X2+1):                                                                                                  # ceiling: coffers
        for y in range(YB,YF):
            z=ZT+int(5*math.sqrt(max(0,1-(x/(X2+1))**2))); S[(x,y,z)]='giltcarv' if x%8==0 or y%8==0 else 'gilt' if (x%8 in(1,7) or y%8 in(1,7)) else 'nightcarv' if (x+y)%8==0 else 'nightst'
    for k in range(0,17):                                                                                                      # the stairs: wide at the foot, red carpet
        y=-15-2*k; hw=9+int((16-k)**1.35*.32)
        for yy in(y,y-1):
            for x in range(-hw,hw+1):
                for z in range(max(0,k-1),k+1): S[(x,yy,z)]=('curt' if abs(x)<5 else 'gilt' if abs(x)==5 else 'marble') if z==k else 'hsky'
            for sg in(-1,1):
                for z in range(k+1,k+6): S[(sg*(hw+1),yy,z)]='gilt' if z==k+5 else 'marble' if yy%2 else 'giltcarv' if False else S.get((sg*(hw+1),yy,z),'ivory')
    for x in range(-X2,X2+1):
        for y in range(YB,-47): S[(x,y,16)]='curt' if abs(x)<5 else 'marble'
        if abs(x)>10: [S.__setitem__((x,-47,z),'gilt' if z in(21,) else 'marble' if x%2 else 'ivory') for z in range(16,22) if z in(16,21) or x%2]
    emit(w,S,c,(PX-c/2,0,0),near=nof,nm='ball')
    fl=[]; C_={}
    for x,y,z,R,n in((0,-20,34,9,22),(-21,-32,36,7,16),(21,-32,36,7,16),(0,-46,38,7,16)): chandelier(w,C_,x,y,z,R,'gilt',n,4,.25,fl); chandelier(w,C_,x,y,z-5,R-3,'gilt',max(8,n//2),3,.25,fl)
    emit(w,C_,.25,(PX-.125,0,0),near=nof,nm='chan'); PTS=[(PX-.125+p[0],p[1],p[2]) for p,_ in fl]; bulbs(w,PTS,'#ffe0a0',.13,1.0,.60,5); halo(w,[((PX,-4.6,8.0),7.5),((PX-5.2,-7.6,8.6),6),((PX+5.2,-7.6,8.6),6),((PX,-11.1,9),6)],'#ffb850',.60,1.5,.05,near_=2)
    cry=[(PX-.125+p[0],p[1],p[2]-.45-.17*j) for p,_ in fl for j in range(3)]; o=cubes([(q,(.06,.06,.11)) for q in cry],plainmat('crst','#e8f4ff',1.4),w,'crst'); o.visible_shadow=False
    can=[]                                                                                                                     # candle stands up the stairs
    for k in(0,4,8,12,16):
        hw=9+int((16-k)**1.35*.32)
        for sg in(-1,1): x,y,z=PX+sg*(hw+1)*c,(-15-2*k)*c,(k+6)*c; can+=[(x,y,z+.55),(x-.18,y,z+.35),(x+.18,y,z+.35)]; prop(w,{**{(0,0,q):'gilt' for q in range(9)},**{(a,0,5):'gilt' for a in range(-3,4)}},.06,(x,y,z))
    bulbs(w,can,'#ffd080',.10,.9,.6)
    rr=random.Random(3); V={}                                                                                                   # rose urns by the stairs, near
    for sg in(-1,1):
        for x,y in((4.6,-1.4),(3.9,-3.2),(6.4,-2.2),(5.4,1.6)):
            cx,cy_=int(sg*x/.125),int(y/.125)
            for z,q in enumerate((3,3,2,2,3,4,5,5,5)): [V.__setitem__((cx+a,cy_+b,z),'gilt' if z in(4,8,0) else 'ivory') for a,b in cellround(q)]
            for _ in range(190): a,b,z=rr.gauss(0,2.8),rr.gauss(0,2.8),9+abs(rr.gauss(0,3.0)); V[(cx+int(a),cy_+int(b),int(z))]='hedge' if rr.random()<.25 else rr.choice(('lipA','lipB','lipC','white'))
    emit(w,V,.125,(PX,0,0),near=nof,nm='urns')
    moonat(w,(PX,-90,30),9,1.6,1.6); stars(w,240,(0,0,20),120,150,.6,61,3); slabg(w,-160,160,-220,-15,-6,'#24306a',.1)
    rays(w,None,[((PX+x,-14,10.5),(PX+x*.55+1.0,-1.5,.2),1.5) for x in(-3.0,-1.5,0,1.5,3.0)],'#cfe0ff',.7,.34,w.tin-.5)
    lamp(w,(PX,-5,6.2),'#ffcf8a',520,1.2); lamp(w,(PX-6,-9,6),'#ffb868',260,1.2); lamp(w,(PX+6,-9,6),'#ffb868',260,1.2); lamp(w,(PX,3.4,5.0),'#ffd8b0',160,1.2); lamp(w,(PX,-12,6),'#9ab8ff',200,1.2)
    fall(w,('#ffd86a','#fff0b8','#ffb84a'),420,(PX-6,PX+6,-9,4,0,8),(.1,.05,-.35),.045,.5,1.6,'box',3.0,521,.8); fall(w,('#ff3a58','#ff8a9a','#d81838'),260,(PX-6,PX+6,-8,4,0,8),(.2,.1,-.6),.12,.7,2.2,'petal',.45,522,1.0); orbs(w,('#ffe0a0','#ffc870'),130,(PX-7,PX+7,-11,3,.4,6),.06,.7,.2,9,.6,523,near_=1.4)
def gownS():
    """a red gown as big as a rose: rows of petals, gold hems. Blocks of 4 cm, middle 0, floor z=0"""
    S={}; H=20
    for z in range(0,H):
        u=1-z/H; tier=int(z//4); f=(z%4)/4; R0=4.2+15.5*u**1.25+(1-f)*1.6
        for a in range(-24,25):
            for b in range(-24,25):
                d=math.hypot(a,b); 
                if d>R0+2 or d<R0-3.2: continue
                th=math.atan2(b,a)+tier*.45; R_=R0+1.25*abs(sin(th*4))
                if R_-2.2<d<=R_: S[(a,b,z)]='gilt' if z%4==0 and d>R_-1.05 else ('lipA','lipB','curt','lipA','lipC')[int(abs(sin(th*4))*3+tier)%5]
    return S
# ----------------------------------------------------------------- 4. the boulevard
def limoS():
    """white limousine with a hole in the roof at 0,0. Blocks of 10 cm, front to +y"""
    S={}; Y0,Y1=-50,30
    fillb(S,-9,10,Y0,Y1,2,8,'limoW'); fillb(S,-9,10,Y0,Y1,3,4,'crmA'); fillb(S,-8,9,Y0+4,14,8,12,'limoK'); fillb(S,-8,9,Y0+3,13,12,13,'limoW')
    for y in range(Y0+4,14):
        if y%11==0: [S.__setitem__((x,y,z),'limoW') for x in(-8,8) for z in range(8,12)]
    for x in range(-7,8): S[(x,14,8)]=S[(x,14,9)]='limoK'; S.pop((x,13,12),None)
    for x in range(-5,6):
        for y in range(-6,5):
            for z in range(4,13): S.pop((x,y,z),None)
            S[(x,y,3)]='curt'
            if x in(-5,5) or y in(-6,4): S[(x,y,12)]='crmA'; [S.__setitem__((x,y,z),'leather') for z in range(4,12)]
    for x in range(-5,6): S[(x,Y1,4)]=S[(x,Y1,6)]='crmA'; S[(x,Y1,5)]='limoK'; S[(x,Y1,7)]='crmA'
    for x in(-8,-7,7,8): S[(x,Y1,5)]=S[(x,Y1,6)]='waxglow'; S[(x,Y0-1,5)]='redlamp'
    fillb(S,-9,10,Y1,Y1+1,2,4,'crmA'); S[(0,Y1-1,8)]=S[(0,Y1-1,9)]=S[(0,Y1-2,9)]='gilt'
    for sg in(-1,1):
        for y0 in(18,-40):
            for y in range(y0-5,y0+6):
                for z in range(0,7):
                    d=math.hypot(y-y0,z-2.6); x=9*sg
                    if d<4.6: S.pop((x,y,z),None)
                    if d<3.6: S[(x,y,z)]='vinyl' if d>2.2 else 'crmA' if (y+z)%2 else 'ivory'
    for sg,k in((-1,'curt'),):                                                                                       # two little flags
        for z in range(8,14): S[(sg*8,24,z)]='crmA'
        for q in range(1,5): [S.__setitem__((sg*8,24-q,z),('curt','white','curt')[z-11] if q>1 else 'starb') for z in(11,12,13)]
    return S
def roseB(R=4.6):
    S={}
    for a in range(-6,7):
        for b in range(-6,7):
            for z in range(-4,5):
                d=math.sqrt(a*a+b*b+(z*1.15)**2); th=math.atan2(b,a)
                if d<=R and not(z>1 and 1.8<d<2.7): S[(a,b,z)]='dinr' if int(d+th*1.3)%2 else 'curt' if d<3.4 else 'lipA'
    return S
def bouquetS():
    """red roses with leaves in short white paper, 1.6 cm blocks, the big one in front (to -y)"""
    S={}; r=random.Random(2)
    for a in range(-15,16):                                                                                                    # a round bush of leaves behind the roses
        for b in range(-6,9):
            for z in range(8,37):
                if (a/15)**2+(b/8)**2+((z-22)/13)**2<1 and r.random()<.9: S[(a,b,z)]='hedge' if r.random()<.7 else 'lime_leaves' if False else 'blgrass'
    for (cx,cy_,cz) in((0,-5,21),(10,-3,18),(-10,-3,18),(6,-3,29),(-6,-3,29),(14,1,26),(-14,1,26),(0,0,35),(10,2,34),(-10,2,34)):
        for a in range(-5,6):
            for b in range(-5,6):
                for c_ in range(-3,4):
                    d=math.sqrt(a*a+b*b+(c_*1.3)**2); q=int(math.hypot(a,b)*1.1+math.atan2(b,a)*.95+9)
                    if d<=4.7: S[(a+cx,-c_+cy_,b+cz)]='curt' if q%3==0 else 'dinr' if q%3==1 else 'ruinst' if False else 'red_wool'
    for z in range(-9,14):
        R=2.2+max(0,z+1)*.72
        for a,b in cellround(R):
            if math.hypot(a,b*1.5)>R-1.5 and abs(b)<R*.62+1: S[(a,b+1,z)]='white' if (a//3+z//5)%4 else 'paper'
    for z in(-1,0,1): [S.__setitem__((a,b+1,z),'curt') for a,b in cellround(3.4)]
    for sg in(-1,1):
        for k in range(1,6): S[(sg*(3+k),-2,int(2-abs(k-3)))]=S[(sg*(3+k),-2,int(-1+abs(k-3)*.5))]='curt'
    return S
def ringboxS():
    S={}
    for a in range(-6,7):
        for b in range(-5,6):
            S[(a,b,0)]='lapis'; [S.__setitem__((a,b,z),'lapis') for z in range(1,5) if abs(a)==6 or abs(b)==5]
            if abs(a)<6 and abs(b)<5: S[(a,b,3)]='white'
    for a in range(-6,7):
        for z in range(5,14): S[(a,6,z)]='lapis'; (S.__setitem__((a,5,z),'white') if abs(a)<6 and z<13 else None)
    for k in range(12): t_=k/12*tau; S[(int(round(2.4*cos(t_))),0,6+int(round(2.4*sin(t_))))]='gilt'
    return S
def diamond(size,nm='dia'):
    """a glowing diamond with a star of light: returns its objects"""
    it=[((a*size,b*size,z*size),(size*1.02,)*3) for z,R in((2,1.4),(1,2.2),(0,1.5),(-1,.8)) for a,b in cellround(R)]; o=cubes(it,plainmat('dia','#eaf8ff',3.2,fog=False),None,nm); st=[((0,-.0,0),(k*size,size*.32,size*.32)) for k in(13,)]+[((0,0,0),(size*.32,size*.32,13*size)),((0,0,0),(size*7,size*.4,size*.7)),((0,0,0),(size*.7,size*.4,size*7))]; p=cubes(st,plainmat('diast','#ffffff',4.0,fog=False),None,nm+'s')
    for q in(o,p): q.visible_shadow=False
    return [o,p]
def boulevard(w):
    r=random.Random(8); S={}
    for x in range(-22,23):
        for y in range(-150,40):
            S[(x,y,-1)]='wetline' if x in(0,) and y%8<4 else 'wetroad' if abs(x)<11 else 'ivory' if abs(x)==11 else ('dinr' if (x//2+y//2)%2 else 'dinw') if abs(x)<16 else 'mhl'
    emit(w,S,.5,(PX-.25,0,0),near=nof,nm='road'); slabg(w,-200,200,-300,60,-.6,'#14122a',.02)
    NEO=('#ff4fa0','#4fd8ff','#ffb83a','#a86aff','#5affb0','#ff5a4a'); WL=(('burgst','burgcarv','warmwin'),('nightst','nightcarv','warmwin'),('icest','icecarv','daywin'),('wrose','giltcarv','warmwin'),('teald','brasscarv','warmwin'),('timst','giltcarv','warmwin'))
    BL=[]; 
    for sg in(-1,1):
        for i in range(9):                                                                                                      # theatres: canopy with bulbs, tall blade with neon, lit windows
            y1=16-i*15; H=r.randint(30,54); wl,cv,wn=WL[(i*2+(sg>0))%6]; K={}; c1,c2=NEO[(i+(sg>0)*3)%6],NEO[(i+2+(sg>0))%6]; hd=14
            for y in range(y1-hd,y1):
                for z in range(0,H):
                    m=(y-y1)%5; k=cv if z in(8,9,H-1,H-2) or y in(y1-1,y1-hd) else ('warmwin' if z<7 else wl) if z<8 else wn if m in(1,2,3) and z%6 in(1,2,3) and r.random()<.8 else wl; K[(sg*16,y,z)]=k
                for q in range(1,5): K[(sg*(16-q),y,8)]='gilt'; K[(sg*(16-q),y,9)]='curt' if q==4 else 'ivory'
                for z in range(H,H+max(1,int(5-abs(y-(y1-hd/2))*.7))): K[(sg*16,y,z)]=cv
            for z in range(12,H-4): 
                for q in(1,2): K[(sg*(16-q),y1-2,z)]='inkb'
            emit(w,K,.5,(PX-.25,0,0),near=nof,nm='th%d%d'%(i,sg)); xe=PX+sg*5.95; yb=(y1-1.0)*.5
            neonbar(w,[(xe,y1*.5-.1,4.6),(xe,(y1-hd)*.5+.1,4.6)],c1,.10,4); neonbar(w,[(xe,y1*.5-.1,4.05),(xe,(y1-hd)*.5+.1,4.05)],c2,.08,4)
            xb=PX+sg*7.0; neonbar(w,[(xb-.55,yb,6.2),(xb+.55,yb,6.2),(xb+.55,yb,(H-4)*.5),(xb-.55,yb,(H-4)*.5),(xb-.55,yb,6.2)],c2,.10,4)
            for q in range(3): BL.append((xb,yb+.08,7.4+q*2.2*(H/44)))
            halo(w,[((xe,(y1-hd*(j+.5)/4)*.5,4.4),2.6) for j in range(4)],c1,.40,1.6,.1); halo(w,[((xb,yb+.1,8+j*3.2),3.6) for j in range(3)],c2,.34,1.6,.15)
            bulbs(w,[(xe-sg*.02,(y1-1-j)*.5+.1,4.32) for j in range(hd)],'#ffe0a0',.11,.55,.4)
            if i<5: lamp(w,(PX+sg*5.2,(y1-hd/2)*.5,3.0),c1 if i%2 else '#ffc080',70,.8)
    HS={(a,0,b):k for (a,_,b),k in ((p,k) for p,k in heartcells().items())}; multi('nh',[(starS(6,('sunh','sunf','sunc'),1) if i%2 else {(a,0,b):'lipB' for (a,_,b) in heartcells()},.11,TR(*p)@RZ(pi)) for i,p in enumerate(BL)],w,1.4,False); halo(w,[(p,1.9) for p in BL],'#ffb0c0',.35)
    D={}                                                                                                                       # skyline at the end of the street
    for i in range(34):
        x=r.randint(-46,46); y=r.randint(-86,-66); q=r.choice(('tower1','tower2')); h=r.randint(14,44) if abs(x)>5 else r.randint(26,52); hw=r.randint(2,4)
        for a in range(-hw,hw+1):
            for z in range(h): D[(x+a,y,z)]=q+'lit' if r.random()<.16 else q
    emit(w,D,1.5,(PX,0,-1),near=nof,nm='sky'); 
    for i in range(16):                                                                                                         # palms with lights on both pavements
        sg=1 if i%2 else -1; y=6-(i//2)*7.5; V={}; pal2(V,0,0,0,18+i%3*3,sg*-2,r); emit(w,V,.25,(PX+sg*5.35,y,0),near=nof,nm='pm%d'%i)
    bulbs(w,[(PX+sg*5.35+.12+.2*cos(k*1.4),6-j*7.5+.12+.2*sin(k*1.4),.4+k*.26) for sg in(-1,1) for j in range(5) for k in range(14)],'#ffd080',.06,.38,.42)
    prop(w,limoS(),.1,(PX,0,.02),0,0,'limo'); halo(w,[((PX+x*.1,3.2,.62),1.9) for x in(-7.5,7.5)],'#fff0c0',.75,1.8,.03); neonbar(w,[(PX-.9,2.9,.16),(PX-.9,-4.9,.16)],'#ff4fd0',.06,5); neonbar(w,[(PX+.9,2.9,.16),(PX+.9,-4.9,.16)],'#ff4fd0',.06,5); halo(w,[((PX+sg*1.0,2.4-j*1.4,.12),1.6) for sg in(-1,1) for j in range(6)],'#ff4fd0',.5,1.6,.08)
    spots(w,[((PX+x,-70,0),(PX+x-26,-90,90),(PX+x+26,-90,90),16,cl,p) for x,cl,p in((-26,'#ffe8c0',3.1),(24,'#c0d8ff',2.7),(-8,'#ffc0e0',3.6),(10,'#fff0d0',3.3))],.5)
    fa=[]
    for i in range(26):                                                                                                         # flash bulbs of the photographers
        t_=w.tin+.1+i*(w.tout-w.tin-.35)/26; sg=1 if i%2 else -1; p=(PX+sg*r.uniform(3.2,4.9),r.uniform(-5,.5),r.uniform(1.0,1.9)); o=cubes([(p,(.5,.05,.07)),(p,(.07,.05,.5)),(p,(.16,.06,.16))],plainmat('flsh','#ffffff',7,fog=False),None,'flsh'); o.visible_shadow=False; show(o,t_,t_+.07)
    stars(w,300,(0,0,0),170,240,.8,71,3.2); moonat(w,(PX-24,-170,96),8,2.3,1.5); lamp(w,(PX,3.6,3.6),'#ffd8c0',110,1.0); lamp(w,(PX-3,1.0,3.0),'#ff7ac0',90,.8); lamp(w,(PX+3,1.0,3.0),'#6ad0ff',90,.8)
    fall(w,('#ffd86a','#ff6a9a','#7ae0ff','#ffffff'),360,(PX-7,PX+7,-14,6,0,10),(.1,.1,-.8),.075,.6,3.0,'petal',.9,531,1.0); fall(w,('#ff4a68','#ff9ab0'),150,(PX-6,PX+6,-10,5,0,8),(.2,.1,-.6),.12,.6,2.2,'petal',.5,532,1.0); orbs(w,('#ffd890','#ff8ac8','#8ae0ff'),110,(PX-6,PX+6,-16,3,.4,7),.07,.8,.2,9,.55,533)
# ----------------------------------------------------------------- 5. the courthouse
def fanS(R=9):
    """half a rosette of red, white and blue cloth"""
    return {(a,0,-b):('starb' if (a+b)%3==0 else 'lapis') if math.hypot(a,b)<R*.36 else 'white' if math.hypot(a,b)<R*.62 else 'curt' if math.hypot(a,b)<R*.94 else 'white' for a in range(-R,R+1) for b in range(0,R+1) if math.hypot(a,b)<=R+.2}
def flagS(W_=22,H=13):
    return {(a,int(round(1.2*sin(a*.5))),b):('starb' if a<9 and b>5 else 'curt' if b%2==0 else 'white') for a in range(W_) for b in range(H)}
CYF=-6.0; CZA=26
def courthouse(w):
    """the marble front stands at y=-6, the couple on top of the steps at y=0. Cells of .25"""
    r=random.Random(9); S={}; YF=int(CYF/.25); A_,B_2,C_2='cthA','cthB','cthC'
    for x in range(-46,47):                                                                                                    # the terrace and the steps down to the camera
        for y in range(YF-14,9): S[(x,y,-1)]=('gilt' if abs(x)==7 else 'curt' if abs(x)<7 else ('marble' if (x//4+y//4)%2 else 'marbleb'))
        for k in range(1,20):
            for q in(0,1,2): S[(x,9+(k-1)*3+q,-1-k)]=('curt' if abs(x)<7 else 'gilt' if abs(x)==7 else A_ if q else B_2)
    def col(x,y,h,R_=3.0):
        for z in range(h):
            q=R_+1 if z<2 or z>=h-2 else R_+.4 if z in(2,h-3) else R_
            for a,b in cellround(q):
                e=math.hypot(a,b)>q-1.1
                if e: S[(x+a,y+b,z)]=('gilt' if z in(2,h-3) else 'cthA') if z<3 or z>=h-3 else (A_ if int((math.atan2(b,a)+pi)*2.6)%2 else B_2)
    for i in range(6): col(-25+i*10,YF,CZA)
    for x in range(-31,32):
        for z in range(0,CZA): S[(x,YF-12,z)]=(A_ if (z//4+x//6)%2 else B_2) if not(abs(x)<6 and z<20) else None
        for z in range(CZA,CZA+9):
            for d in range(-13,4): 
                if d in(3,2,-13) or z in(CZA,CZA+8): S[(x,YF+d,z)]='gilt' if z in(CZA+1,CZA+7) and d==3 else 'cthC' if z in range(CZA+2,CZA+7) and d==3 else A_
        zt=CZA+9+int((31-abs(x))*.42)
        for z in range(CZA+9,zt+1):
            for d in(3,2,1): S[(x,YF+d-(1 if CZA+10<z<zt-1 and d==3 else 0),z)]='gilt' if z>=zt-1 and d==3 else A_ if z>=zt-2 or z==CZA+9 else 'cthC'
            S[(x,YF-12,z)]=A_
    S={k:b for k,b in S.items() if b}
    SCL=["000000010000000","000000111000000","011111111111110","001000010000100","011100010001110","010100010001010","111110010011111","011100010001110","000000010000000","000001111100000"]        # the scales of justice in gold
    for j,row in enumerate(SCL):
        for i,v in enumerate(row):
            if v=='1': S[(i-7,YF+3,CZA+11+(9-j))]='gilt'
    for x in range(-5,6):                                                                                                       # open doors, light inside
        for z in range(0,20): 
            top=15+int(4.5*math.sqrt(max(0,1-(x/5.6)**2)))
            if z<=top: S[(x,YF-14,z)]='waxglow'
            else: S[(x,YF-12,z)]=A_
        for z in range(top+1,20): S[(x,YF-12,z)]='gilt' if z==top+1 else A_
    for sg in(-1,1):
        for q in range(1,6):
            for z in range(0,17): S[(sg*6,YF-12+q,z)]='gilt' if z%5==0 or q in(1,5) else 'mahog'
        for z in range(21): S[(sg*6,YF-11,z)]='gilt'
        for i in range(3):                                                                                                      # wings with tall windows
            X=sg*(38+i*12)
            for x in range(X-6,X+6):
                for z in range(0,30): m=(x-X); S[(x,YF-6,z)]='gilt' if z in(14,29) else 'warmwin' if abs(m)<3 and z%15 in(3,4,5,6,7,8,9,10,11) else A_ if (abs(m)<4 or z in(0,1,28)) else B_2
                S[(x,YF-5,30)]=S[(x,YF-5,31)]=A_ if x%3 else 'gilt'
            col(X-6,YF-4,28,1.6)
    for a,b in cellround(16):                                                                                                   # drum and dome
        d=math.hypot(a,b)
        if d>14.4:
            for z in range(CZA+20,CZA+36): S[(a,YF-26+b,z)]='warmwin' if int((math.atan2(b,a)+pi)*5)%3==1 and CZA+23<z<CZA+32 else 'gilt' if z in(CZA+20,CZA+35) else A_ if int((math.atan2(b,a)+pi)*5)%3 else B_2
    dome(S,0,YF-26,CZA+36,17,'cthA','gilt','gilt'); emit(w,S,.25,(PX-.125,0,0),near=nof,nm='court')
    FN=fanS(9); P=[(FN,.13,TR(PX-5.0+i*2.5,CYF+.95,CZA*.25-.02)) for i in range(5)]+[(FN,.17,TR(PX+sg*(9.6+i*3),CYF-.9,7.6)) for sg in(-1,1) for i in range(3)]; multi('fans',P,w,.12,False)
    fl=flagS(); 
    for sg,x,y in((-1,-3.0,-2.6),(1,3.0,-2.6),(-1,-5.2,1.0),(1,5.2,1.0)):                                                       # flags on gold poles
        prop(w,{**{(0,0,z):'gilt' for z in range(0,52)},**{(a,b,z):'cthA' for z in range(-2,3) for a,b in cellround(2.5)},(0,0,52):'gilt',(0,0,53):'gilt'},.09,(PX+x,y,.18)); o=prop(w,{(a*(1 if sg>0 else -1),b,z):k for (a,b,z),k in fl.items()},.09,(PX+x,y,.09*52-1.2+.18),0,.12)
    V={}; pts=[]                                                                                                               # garlands of white flowers and little lights between the columns, lions, rose beds along the steps
    for sg in(-1,1):
        for j in range(5):
            cx=int(sg*(2.55+.0*j)/.125); cy_=int((-3.6+j*1.75)/.125) ; zz=0 if cy_*.125<2.0 else -int((cy_*.125-2.0)/.75*2)-2
            if j==4: continue
            for z,q in enumerate((3,3,2,2,3,4,5,5)): [V.__setitem__((cx+a,cy_+b,z+zz),'gilt' if z in(0,4,7) else 'cthA') for a,b in cellround(q)]
            for _ in range(210): a,b,z=r.gauss(0,2.9),r.gauss(0,2.9),8+abs(r.gauss(0,3.2)); V[(cx+int(a),cy_+int(b),int(z)+zz)]='hedge' if r.random()<.22 else r.choice(('white','white','blos1','lipC','blos3'))
            pts+=[(PX+cx*.125+r.uniform(-.4,.4),cy_*.125+.35,zz*.125+r.uniform(1.0,1.5)) for _ in range(4)]
    emit(w,V,.125,(PX,0,0),near=nof,nm='beds'); bulbs(w,pts,'#ffe8b0',.05,.4)
    for i in range(5): lampstring(w,(PX-6.2+i*2.5,CYF+.8,5.6),(PX-3.7+i*2.5,CYF+.8,5.6),.7,('#fff0c0','#ffd070'),12,.09,'#ffc870')
    T_={}; 
    for x,y,lf in((-58,-10,'cherry_leaves'),(58,-12,'cherry_leaves'),(-50,-44,'lime_leaves'),(52,-46,'lime_leaves'),(-40,14,'cherry_leaves'),(42,16,'cherry_leaves')): treeas(T_,x//2,y//2,-1,lf,'dkbark',9,r)
    emit(w,T_,.5,(PX,0,0),near=nof,nm='trees'); slabg(w,-240,240,-260,80,-5.4,'#7ab86a',.06)
    halo(w,[((PX,CYF-3.0,2.6),7.5)],'#ffd080',.75,1.5,.05); rays(w,None,[((PX+x*.4,CYF-3.0,3.4),(PX+x*2.2,1.5,.4),1.2) for x in(-1.6,-.8,0,.8,1.6)],'#ffdc98',.9,.34,w.tin-1.2)
    glowball(w,'csun',12,3.0,'#ffe09a',2.6,(PX+34,-190,52),'y',None,'#ffb070'); halo(w,[((PX+34,-186,52),240)],'#ffb060',.50,1.5,.03,near_=20)
    puffs(w,[(-44,-140,36,2.4,1,1.0),(30,-150,60,2.8,2,-1.0),(-14,-160,70,2.6,3,.8),(70,-130,30,2.2,4,-.8),(-74,-130,54,2.4,5,.7)],('white','blos1','wist2'),em=.26)
    lamp(w,(PX,-3.2,3.6),'#ffd090',150,1.0); lamp(w,(PX,CYF+2.6,5.6),'#ffd8a0',260,1.2); lamp(w,(PX-3,2.4,3.0),'#ffe8d8',60,.8); lamp(w,(PX+3,2.4,2.0),'#ffd0e0',50,.8)
    fall(w,('#ffffff','#ffd0dc','#ff8aa8'),560,(PX-8,PX+8,-6,10,-3,9),(.3,.2,-.75),.12,.7,2.3,'petal',.6,541,1.0); fall(w,('#e8283c','#ffffff','#3a5ad8','#ffd24a'),420,(PX-8,PX+8,-6,10,-3,9),(.15,.1,-.9),.07,.7,3.2,'petal',.7,542,1.0); orbs(w,('#fff0c0','#ffd890'),110,(PX-6,PX+6,-5,6,.1,5),.05,.7,.2,9,.55,543,near_=1.4)
