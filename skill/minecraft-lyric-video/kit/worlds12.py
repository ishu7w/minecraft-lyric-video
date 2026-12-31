# ================= sixth set, made for Rabba (part 1: ice and fire). Load after worlds11.py =================
ICE=PL('icest','icecarv','icejali','icejalil','icejalil','cryb','whitedome',('cryc','white','cryb'),'icecarv','icefl')
NIGHT=PL('nightst','nightcarv','nightjali','nightjalil','nightjalil','teald','darkdome',('rosegold','teald','rosegold'),'rosecarv')
BURG=PL('burgst','burgcarv','burgjali','burgjalil','burgjalil','mahog','brass',('waxr','waxb','waxr'),'brasscarv')
WHT=PL('whst','whcarv','whjali','whjalil','daywin','bluedoor','bluedome',('coralb','white','lemonb'),'whcarv')
WHC=PL('whst','whcarv','whjali','whjalil','daywin','bluedoor','cordome',('skyb','white','lemonb'),'whcarv')
nof=lambda q:False
def RW(i,tin,tout,enter,leave,z=0):
    """a world with its own start and end (may overlap its neighbours)"""
    w=World('w%d'%i,tin,tout,C(max(tin,0))+V3((0,0,z)),C(min(tout,DUR))+V3((0,0,z)),i+3,enter,leave); WD[i]=w; return w
def flames(w,items,seed=1,cols=('#ff7a1c','#ffb63a','#fff0b0'),hc='#ff8a30',hk=.55):
    """living candle flames: [(place of the wick, height)]"""
    rr=random.Random(seed); g=NT('flame%s%d'%(w.name,seed)); ce=g.at('c','FLOAT_VECTOR'); r=g.sep(g.at('r','FLOAT_VECTOR')); l=g.sep(g.P); T=g.T; ph=g.mul(r[0],20); fl=g.add(1,g.add(g.mul(.13,g.sin(g.add(g.mul(T,11),ph))),g.mul(.08,g.sin(g.add(g.mul(T,23),g.mul(ph,2)))))); h=g.mul(l[2],fl); sw=g.mul(g.mul(h,.16),g.sin(g.add(g.mul(T,5.2),ph))); sw2=g.mul(g.mul(h,.12),g.cos(g.add(g.mul(T,4.1),g.mul(ph,1.4)))); it=[]
    for p,s_ in items:
        q=[]; k=s_/7
        for z,(wo,wi) in enumerate(((1.6,.9),(2.6,1.7),(2.9,1.7),(2.3,1.2),(1.6,.6),(1.0,0),(.5,0))):
            for wd,m in ((wo,0 if z>0 else 1),(wi,1)):
                if wd: q+=[([(x*wd*k*(1.0 if m==0 else .92)+0,y*wd*k*(1.0 if m==0 else 1.04),(zz+z+.5)*k*(1.0)) for x,y,zz in b],m) for b,_ in boxq(1,1.02)]
        q+=[([(x*.9*k,y*2.95*k,(zz*1.6+1.6)*k) for x,y,zz in b],2) for b,_ in boxq(1,1)]; it.append((p,(rr.random(),0,0),q))
    o=mod(fxmesh('flame',it,[plainmat('fl0'+cols[0],cols[0],2.6,fog=False),plainmat('fl1'+cols[1],cols[1],3.4,fog=False),plainmat('fl2'+cols[2],cols[2],5,fog=False)],w),g.end(g.v('ADD',ce,g.v('SCALE',g.xyz(g.add(l[0],sw),g.add(l[1],sw2),h),g.life(w))))); h_=halo(w,[(V3(p)+V3((0,0,s_*.5)),s_*5.5) for p,s_ in items],hc,hk,2.0,.16); return o,h_
def candle(S,x,y,z,R,h,c='waxa',r=random,drip='waxb'):
    """block candle with wax that has run down. Gives the place of the wick in cells"""
    ed=[(a,b) for a,b in cellround(R+1.05) if math.hypot(a,b)>R]
    for k in range(h):
        for a,b in cellround(R):
            if math.hypot(a,b)>R-1.4 or k>h-3: S[(x+a,y+b,z+k)]='waxglow' if k==h-1 and math.hypot(a,b)<R-.8 else c
    for a,b in ed:
        L=int(h*r.uniform(.06,.55)) if r.random()<.62 else 0
        for k in range(L): S[(x+a,y+b,z+h-1-k)]=drip if k<L-1 or r.random()<.5 else c
        if r.random()<.5: S[(x+a,y+b,z)]=drip
    S[(x,y,z+h)]=S[(x,y,z+h+1)]='wick'; return (x+.5,y+.5,z+h+1.4)
def bigheart(m,sub=2,c=('cryc','cryc','shine')):
    """thick heart of small blocks: middle at 0"""
    S={}
    for (a,y,b),v in heartcells().items():
        q=c[0] if v=='hrt' else c[1] if v=='hrtd' else c[2]
        for i in range(sub):
            for j in range(sub):
                for k in range(sub): S[(a*sub+i,y*sub+j,b*sub+k)]=q
    return S
def beatheart(w,loc,size,c,t0,hc,rate=None,amp=.07,rz=180,hk=1):
    """a big heart that beats with the music, in light. Looks to +y with rz 180"""
    obs=noshadow(emit(w,bigheart(0,2,c),size,(0,-size,0),near=lambda q:True,nm='bheart'))
    for f in range(int(w.tin*FPS)-1,int((min(w.tout,DUR)+.6)*FPS)):
        t=f/FPS; b=(beat(t)%1.0); k=1+amp*(math.exp(-b*7)+.6*math.exp(-((b-.28)%1.0)*7))
        for o in obs: o.location=loc; o.rotation_euler=(0,0,rad(rz+4*sin(t*1.1))); o.scale=(k,)*3; [o.keyframe_insert(q,frame=f) for q in('location','rotation_euler','scale')]
    halo(w,[(V3(loc)+V3((0,-1.6,0)),size*46)],hc,.62*hk,1.6,.14,near_=3); halo(w,[(V3(loc)+V3((0,-1.8,0)),size*88)],hc,.26*hk,1.4,.1,near_=5); return obs
def chandelier(w,S,x,y,z,R,c,n=8,k=3,s_=.5,fl=None):
    """ring of lights on chains (cells of size s_). fl collects candle flames"""
    for a,b in cellround(R+.5):
        d=math.hypot(a,b)
        if d>R-.7: S[(x+a,y+b,z)]=c
        if d<1.3: [S.__setitem__((x+a,y+b,z+q),c) for q in range(-2,k*2+1)]
    for i in range(n):
        an=i/n*tau; px,py=int(round(R*cos(an))),int(round(R*sin(an))); S[(x+px,y+py,z+1)]=S[(x+px,y+py,z-1)]=c
        for q in range(1,k*2): S[(x+int(round(px*(1-q/(k*2)))),y+int(round(py*(1-q/(k*2)))),z+1+q)]=c
        if fl is None: S[(x+px,y+py,z+1)]=S[(x+px,y+py,z+2)]='lampbox'
        else: S[(x+px,y+py,z+1)]=S[(x+px,y+py,z+2)]='waxa'; fl.append((((x+px+.5)*s_,(y+py+.5)*s_,(z+3)*s_),.75))
def chalet(S,P,W,fl,r,depth=11,lit=.85,k=0):
    """timber house with a steep snowy roof, balconies, lit windows, icicles. 0.5 m blocks, gable to the street"""
    F=7; H=F*fl; B=lambda u,d,z,b:S.__setitem__(P(u,d,z),b); w1=('timst','wcream','wrose','wteal','wmust')[k%5]; sh_=('shutr','shutg','shutb')[k%3]
    for z in range(H):
        for u in range(W): B(u,-1,z,'stone_bricks' if z<F-1 else 'beam' if z%F==F-1 or u in(0,W-1) else 'timx' if u%7==3 and z%F in(2,3) else w1)
        for d in range(-depth,-1): B(0,d,z,'stone_bricks' if z<F-1 else w1); B(W-1,d,z,'stone_bricks' if z<F-1 else w1)
    for f in range(fl):
        z0=f*F
        for u in range(2,W-3,5):
            if f==0 and u==2+5*((W-5)//10):
                for q in range(3):
                    for z in range(0,5): B(u+q,-1,z,'mahog' if z<4 or q==1 else 'beam')
                B(u+1,0,5,'lampbox'); [B(u+q,0,0,'stone_bricks') for q in range(3)]; [B(u+q,d,6,'snowr') for q in range(-1,4) for d in(0,1)]; continue
            on=r.random()<lit
            for q in range(3):
                for z in (2,3,4): B(u+q,-1,z0+z,'timwin' if on else 'daywin')
                B(u+q,0,z0+1,'beam'); B(u+q,0,z0+2,('pinew','hedge','curt')[(q+u)%3]) if f else None; B(u+q,0,z0+5,'snowr')
            B(u-1,0,z0+3,sh_); B(u-1,0,z0+4,sh_); B(u+3,0,z0+3,sh_); B(u+3,0,z0+4,sh_)
        if f==fl-1 and fl>1:
            for u in range(1,W-1): [B(u,d,z0,'beam') for d in(0,1,2)]; B(u,2,z0+1,'beam' if u%2 else 'snowr'); B(u,2,z0+2,'beam')
    n=W//2+1
    for j in range(n+1):                                                       # steep gable
        a,b=j-2,W+1-j
        for d in range(-depth-1,4):
            for u in {a,b}:
                if a<=b: B(u,d,H+j,'beam'); B(u,d,H+j+1,'snowr'); (B(u,d,H+j+2,'snowr') if (d+j)%5 else None)
        for u in range(max(a+1,0),min(b,W)): B(u,-1,H+j,'timx' if abs(u-W/2+.5)<1 and j==3 else 'timwin' if abs(u-W/2+.5)<2 and j in(4,5,6) else 'beam' if j%4==0 else w1)
    for u in range(-2,W+2): 
        j=min(u+2,W+1-u)
        if u%2==0: [B(u,3,H+j-1-q,'icejali' if q==0 else 'cryb') for q in range(1+(u%4==0))]
    cx=W-4
    for z in range(H+2,H+n+3): [B(cx+a,-6+b,z,'bricks') for a in(0,1) for b in(0,1)]
    [B(cx+a,-6+b,H+n+3,'snowr') for a in(0,1) for b in(0,1)]; return P(cx,-6,H+n+4)
def fpine(S,x,y,z,h,R,r,lights=None):
    """tall frosted pine, half-size blocks"""
    for k in range(3): S[(x,y,z+k)]=S[(x+1,y,z+k)]='mahog'
    for k in range(h):
        q=R*(1-k/h)**.85*(1.0 if k%4<2 else .72)+.4
        for a,b in cellround(q):
            d=math.hypot(a,b)
            if d>q-1.6 or k%4==0: S[(x+a,y+b,z+3+k)]='pinew' if (k%4==0 and d>q-1.3) or k>h-3 else 'pineb'
            if lights and d>q-1.0 and k%4==1 and r.random()<.16: S[(x+a,y+b,z+3+k)]=r.choice(lights)
def starS(R=9,c=('sunh','sunf','sunc'),th=2):
    """fat five-pointed star facing y"""
    S={}; V=[((R if i%2==0 else R*.52)*sin(i*pi/5),(R if i%2==0 else R*.52)*cos(i*pi/5)) for i in range(10)]
    def ins(px,pz):
        c_=False
        for i in range(10):
            (x1,y1),(x2,y2)=V[i],V[i-1]
            if (y1>pz)!=(y2>pz) and px<(x2-x1)*(pz-y1)/(y2-y1)+x1: c_=not c_
        return c_
    for a in range(-R,R+1):
        for b in range(-R,R+1):
            if ins(a+.01,b+.01):
                e=not all(ins(a+.01+u,b+.01+v) for u,v in((1.1,0),(-1.1,0),(0,1.1),(0,-1.1)))
                for y in range(-th+(1 if e else 0),th+1-(1 if e else 0)): S[(a,y,b)]=c[2] if e else c[1] if (a+b)%5==0 else c[0]
    return S
def penguinS():
    S={}
    for z in range(1,12):
        q=3.6 if z<8 else 2.9
        for a,b in cellround(q): S[(a,b,z)]='pengw' if b>1 and abs(a)<3-(z>7) and z<11 else 'peng'
    for sg in (-1,1): S[(sg*1,3,9)]='shadow'; S[(sg*2,3,9)]='pengw'; [S.__setitem__((sg*2+a,b,0),'beak') for a in(0,sg) for b in(1,2,3)]; [S.__setitem__((sg*(4+k//2),0,7-k),'peng') for k in range(4)]
    S[(0,4,8)]=S[(0,3,8)]='beak'; S[(0,5,8)]='beak'; [S.__setitem__((a,b,7),'cryc') for a,b in cellround(3.9) if math.hypot(a,b)>2.8]; S[(2,4,6)]=S[(2,4,5)]='cryc'; return S
def snowmanS():
    S={}
    for z0,R in ((3.4,4.6),(9.4,3.3),(14,2.4)):
        for a in range(-5,6):
            for b in range(-5,6):
                for k in range(-5,6):
                    if a*a+b*b+k*k<=R*R: S[(a,b,int(z0+k+.5))]='snowr'
    for sg in (-1,1): S[(sg,2,15)]='shadow'; [S.__setitem__((sg*(4+k),1,10+k//2),'beam') for k in range(4)]
    S[(0,3,14)]=S[(0,4,14)]='beak'; [S.__setitem__((0,3+(z<7),z),'shadow') for z in(5,7,9)]; [S.__setitem__((a,b,12),'waxr') for a,b in cellround(2.8)]; [S.__setitem__((a,b,17),'navy_wool') for a,b in cellround(2.6)]; [S.__setitem__((a,b,z),'navy_wool') for a,b in cellround(1.7) for z in(18,19,20)]; return S
def cabinS():
    S={}; fillb(S,-6,6,-4,4,0,1,'beam'); fillb(S,-6,6,-4,4,1,4,'coralb'); fillb(S,-6,6,-4,4,4,8,'timwin'); fillb(S,-6,6,-4,4,8,10,'coralb'); fillb(S,-6,6,-4,4,10,11,'snowr'); fillb(S,-5,5,-3,3,11,12,'snowr')
    for a in (-6,-2,1,5): [S.__setitem__((a,b,z),'beam') for b in(-4,3) for z in range(4,8)]
    fillb(S,0,1,0,1,12,17,'metal'); fillb(S,-3,4,0,1,17,18,'metal'); return S
def smoke(w,items,c='#c8d4f0'):
    for i,p in enumerate(items): fall(w,(c,),12,(p[0]-.3,p[0]+.5,p[1]-.3,p[1]+.3,p[2],p[2]+6),(.0,0,1.1),.7,.5,.6,'orb',.18,900+i,1.5)
# ----------------------------------------------------------------- 1. winter town at blue hour
def snowtown(w,yc,hw):
    """hw: (y of the house with the heart window)"""
    global NC
    r=w.r; W=w.W; NC=yc; Y0=int(yc); YY=2*Y0; S={}; Q={}; ch=[]
    for x in range(-62,64):
        for y in range(Y0-118,Y0+26):
            d=max(0,abs(x-.5)-24); m=max(0,Y0-62-y); h=int(max(0,(d*.42+3*nz(x,y,.09))) if d else 0)+int(m*.62*(.55+.9*(nz(x,y,.045,4)+.5))+(3*nz(x,y,.2,2) if m else 0))
            h=max(0,h); lo=max(0,h-6)
            for z in range(lo-1,h): W[(x,y,z)]='snowr' if z>=h-1-(h>8) and (h<14 or nz(x,y,.3,9)>-.18) else 'rock' if (z//3)%2 else 'rockb'
            if h==0: W[(x,y,-1)]='snowr'
    emit(w,near=nof)
    def fl(x,y):
        d=abs(x-1); c=math.hypot(x-1,(y-YY-4)*1.0)
        if c<4: return 'tilnight'
        if c<9: return 'blpaveb' if int((math.atan2(y-YY-4,x-1)+pi)/tau*16)%2 else 'blpave'
        if c<10.4: return 'mhcarv'
        if d>13+2.2*nz(x,y,.12,7): return 'snowr'
        return 'cobwet' if (x//2+y//2)%4 else 'blpave'
    paving(w,-13,14,Y0-52,Y0+18,fl)
    k=0
    for sd in (-1,1):
        for y in range(YY-100,YY+26,19):
            if sd<0 and abs(y+8-2*hw)<9: k+=1; continue
            wd=r.choice((15,17)); ch.append(chalet(S,side(-24-(k%2)*2 if sd<0 else 26+(k%3),y,'+x' if sd<0 else '-x'),wd,r.choice((2,3,3)),r,11,.88,k)); k+=1
    ch.append(chalet(S,side(-26,int(2*hw)-8,'+x'),17,2,r,11,1,1))              # house with the heart window
    tower(S,1,YY-104,0,8,52,PL('stone_bricks','mhcarv','shutb','timwin','timwin','bluedoor','darkdome',('curt','white','curt'),'gilt')); 
    for sg in (-1,1): fpine(S,1+sg*22,YY-88,0,34,10,r); fpine(S,1+sg*13,YY-70,0,24,7,r); 
    fpine(S,1,YY-46,0,46,13,r,('lampbox','lampbox_pink','cryc','gilt','lampbox'))
    for i in range(16): a=r.choice((-1,1)); fpine(S,1+a*r.randint(56,84),YY-r.randint(-20,120),2*max(0,int((abs(a*70)/2-24)*.42))-2,r.randint(18,32),r.randint(6,9),r)
    emit(w,S,.5,(0,0,0),near=nof,nm='town')
    st=noshadow(emit(w,starS(7),.24,(-.12,)*3,near=lambda q:True,nm='topstar')); drift(w,st,(.75,Y0-22.75,26.4),lambda t:(0,0,0,0,0,40*t),1); halo(w,[(V3((.75,Y0-22.4,26.4)),9)],'#ffd070',.8,1.7); halo(w,[(V3((.75,Y0-20,10)),24)],'#ffa050',.22,1.6,.08)
    HP=[]
    for x,y in ((-15,8),(19,-2),(-17,-26),(21,-34),(-15,-60),(19,-70)): HP+=curvelamp(Q,x,Y0*4+y,0,19)
    emit(w,Q,.25,(0,0,0),near=nof,nm='lamps'); LP=[V3(p)*.25 for p in HP]; halo(w,[(p,3.4) for p in LP],'#ffb050',.75); halo(w,[(V3((p.x,p.y,.05)),3) for p in LP],'#ff9a40',.22)
    for p in LP[::2]: lamp(w,(p.x+.7,p.y+.6,p.z),'#ffb050',260,.5)
    for i,(y,z) in enumerate(((5,8.6),(-1,9.4),(-8,9.0),(-15,10),(-23,9.6),(-32,10.2))): lampstring(w,(-10.5,Y0+y,z),(11.5,Y0+y-2,z+.4),2.0,('#ffc050','#ff8a5a','#fff0b0'),13,.24,'#ffb050',.35+.28*i)
    for i,(x,y,rz,kd) in enumerate(((-6.2,1.0,72,'tea'),(7.4,-1.6,-70,'flower'),(-6.8,-6.5,80,'flower'),(7.6,-9.5,-80,'tea'))): prop(w,{q:('snowr' if v=='white' else v) for q,v in cartS(kd).items()},.12,(x,Y0+y,0),rz)
    prop(w,snowmanS(),.11,(4.4,Y0+3.6,0),-24); prop(w,snowmanS(),.09,(-4.6,Y0-3.2,0),30)
    for x,y in ((-3.4,3.6),(5.4,-4.0),(-5.4,-10.4)): prop(w,{**potS('beam','snowr',4),**{(a,b,9+z):'pinew' if (a+z)%2 else 'pineb' for z in range(12) for a,b in cellround(max(.3,4-z*.36))}},.12,(x,Y0+y,0))
    cw=plainmat('wire','#2a2030'); 
    for j,(xa,za,xb,zb) in enumerate(((-9,17,-16,44),(9.5,21,18,47))):          # cable cars
        a,b=V3((xa,Y0+22,za)),V3((xb,Y0-96,zb)); d=(b-a); n=60; cubes([(tuple(a.lerp(b,(i+.5)/n)),(.12,d.length/n*1.0,.12+abs(d.z)/n)) for i in range(n)],cw,w,'cable').visible_shadow=False
        for q in range(4):
            o=prop(w,cabinS(),.20,(0,0,-50),0,nm='cabin'); u0=q/4+.06*j
            for f in range(int(w.tin*FPS)-1,int(w.tout*FPS)+3,2):
                u=(u0+(.020 if j else -.020)*(f/FPS))%1; p=a.lerp(b,u); 
                for o_ in o: o_.location=(p.x,p.y,p.z-3.5); o_.rotation_euler=(0,rad(3*sin(f/FPS*1.6+q)),0); [o_.keyframe_insert(g_,frame=f) for g_ in('location','rotation_euler')]
    smoke(w,[(p[0]*.5,p[1]*.5,p[2]*.5) for p in ch[:9]])
    crowd(0,[('a',-4.6,Y0+.4,60,0),('c',6.0,Y0-1.0,-50,1),('d',-3.0,Y0-7,150,2),('b',4.2,Y0-8,-160,3),('c',-1.6,Y0-13,10,4),('a',3.2,Y0-15,200,5)])
    fall(w,('#ffffff','#e8f4ff'),900,(-16,17,Y0-34,Y0+16,0,24),(.35,.1,-1.5),.12,.6,1.4,'flake',.75,11,1.2); orbs(w,('#ffd080','#fff0c0'),70,(-9,10,Y0-24,Y0+7,1,9),.05,.7,.12,8,.45,12)
    stars(w,300,(0,Y0,10),190,240,.8,6,2.2); aurora(w,[(-90,95,Y0-140,38,46,'#50f0c8','#7a8aff',4.0)],.5); skypic(w,'neb_violet.png',(50,Y0-180,96),110,(0,Y0,0),.5)
    puffs(w,[(-30,Y0-60,36,.9,1,1.0),(28,Y0-70,40,1.1,2,-1),(-46,Y0-84,30,1.3,3,1.2),(50,Y0-90,30,1.3,4,-.8),(4,Y0-100,60,1.1,5,1)],('nuffa','nuffb','nuffc'))
# ----------------------------------------------------------------- 2. ice palace with the crystal heart (floor at z0)
def icehall(w,yc,z0,he):
    r=w.r; YY=int(round(yc*2)); Z=int(z0*2); S={}; 
    def fl(x,y):
        d=math.hypot(x-1,y-YY+20); c=math.hypot(x-1,y-YY)
        if c<4: return 'tilice'
        if 9.4<d<11 or c<5.2: return 'cryc'
        if d<9.4: return 'icefl' if int((math.atan2(y-YY+20,x-1)+pi)/tau*14)%2 else 'iceflb'
        return 'icefl' if (x//2+y//2)%2 else 'iceflb'
    for x in range(-24,27):
        for y in range(YY-64,YY+4): S[(x,y,Z-1)]=fl(x,y); S[(x,y,Z-2)]='icecarv' if y==YY+3 else 'iceflb'
    for x in range(-24,27): 
        for k in range(3,14+int(4*abs(sin(x*1.7)))): S[(x,YY+3-(k-3)//4,Z-k)]='cryb' if (x+k)%5 else 'icecarv'
    for sd in (-1,1):
        P=side(-17 if sd<0 else 19,YY-62,'+x' if sd<0 else '-x',Z); arcade(S,P,7,ICE,13,9); P2=side(-17 if sd<0 else 19,YY-62,'+x' if sd<0 else '-x',Z+17); arcade(S,P2,7,ICE,11,9)
        for y in range(YY-62,YY+2):
            x=(-22 if sd<0 else 24)
            for z in range(0,36): S[(x,y,Z+z)]='icejalil' if z%12 in(4,5,6,7) and y%6 in(1,2,3) else 'icest'
        for i,y in enumerate(range(YY-58,YY-2,14)): crystals(S,1+sd*13,y,Z+7,5,r,('crym','cryb')) if i%2 else None
    for x in range(-22,25):                                                    # back wall: a rose window of ice
        for z in range(0,58):
            d=math.hypot(x-1,z-26); a=math.atan2(z-26,x-1)
            if d<17: b='cryc' if abs(sin(a*6))<.10 or 15.4<d or 7.4<d<8.6 or d<2.2 else ('icejalil','cryb','crym')[int((a+pi)/tau*12)%3]
            else: b='icecarv' if d<18.6 or (x%8==0) else 'icest'
            if z<54-abs(x-1)*.9: S[(x,YY-64,Z+z)]=b
    for y in range(YY-56,YY+2,14):                                             # ribs with icicles
        for i in range(90):
            a=i/89*pi; px,pz=int(round(1+18*cos(a))),int(round(33+15*sin(a))); S[(px,y,Z+pz)]=S[(px,y+1,Z+pz)]='icecarv'
            if i%5==0 and 10<i<80: [S.__setitem__((px,y,Z+pz-1-q),'cryb' if q<3 else 'shine' if q>5 else 'crym') for q in range(3+(i*7)%6)]
    for k,R in enumerate((9,7.4,6)): [S.__setitem__((1+a,YY-20+b,Z+k),'icecarv' if math.hypot(a,b)>R-1.3 else 'icefl') for a,b in cellround(R)]
    for y in (YY-10,YY-34): chandelier(w,S,1,y,Z+38,7,'icecarv',10,4)
    emit(w,S,.5,(0,0,0),near=nof,nm='hall'); y0=YY*.5
    beatheart(w,he,.36,('cryc','cryc','shine'),w.tin,'#ff7a6a')
    fl_=[((PX+sx*x,y0+y,z0+z),s_,c,T[1]+d,1.0) for sx in(-1,1) for x,y,z,s_,c,d in ((3.0,-2.0,1.0,.12,'blue',.10),(4.6,-5,1.4,.17,'white',.18),(3.4,-8.4,1.1,.13,'mint',.24),(5.6,-11,1.8,.2,'pink',.3))]; blooms(w,fl_,40); 
    lp=[]; [lp.append((V3((.75+3.5*cos(i/10*tau),y*.5+.25+3.5*sin(i/10*tau),z0+20)),2.6)) for y in(YY-10,YY-34) for i in range(10)]; halo(w,lp,'#ffc090',.6)
    lamp(w,(he[0],he[1]+3.4,he[2]),'#ff8a78',900,1); lamp(w,(PX-5,y0-3,z0+7),'#9af0ff',500,1); lamp(w,(PX+5,y0-13,z0+9),'#9af0ff',700,1)
    fall(w,('#ffffff','#d8f8ff','#ffd0c8'),260,(-8,9,y0-24,y0+7,z0,z0+13),(.1,.1,-.6),.10,.5,1.6,'flake',.9,21,1.0); orbs(w,('#aef4ff','#ffb0a0'),90,(-7,8,y0-20,y0+4,z0+.5,z0+11),.055,.8,.25,8,.5,22)
    puffs(w,[(r.uniform(-34,34),y0+r.uniform(-60,26),z0-r.uniform(9,16),r.uniform(.6,1.2),i,r.uniform(-1,1)) for i in range(16)])
# ----------------------------------------------------------------- 3. the ice slide. pr(q): height at share q of the way, L metres long
def slide(w,ya,L,pr,qe,sl):
    r=w.r; S={}; Y4=int(ya*4); n=int(L*qe*4)
    for j in range(-3,n):
        q=max(0,j/(L*4)); z=int(round(pr(q)*4))
        for a in range(-13,14):
            zz=z-1+int((a/13)**2*7); e=abs(a)>=12
            for k in range(3+(abs(a)>8)*2): S[(2+a,Y4+j,zz-k)]='cryc' if e and k<2 else 'icecarv' if e else ('icefl' if (j//5)%2 else 'iceflb') if k==0 else 'cryb'
            if e and j%10==0: [S.__setitem__((2+a,Y4+j,zz+1+k),'lampbox' if k>1 else 'icecarv') for k in range(4)]
    emit(w,S,.25,(0,0,0),near=nof,nm='chute')
    G={}; lp=[]
    for q in (.36,.56,.76):                                                    # rings to fly through
        y=int((ya+q*L)*4); z=pr(q)*4+4
        for i in range(150):
            a=i/150*tau
            for R in (19,20,21): px,pz=int(round(2+R*cos(a))),int(round(z+R*sin(a))); [G.__setitem__((px,y+b,pz),'icecarv' if R<21 else 'cryb') for b in(0,1)]
            if i%10==0: px,pz=int(round(2+18*cos(a))),int(round(z+18*sin(a))); G[(px,y,pz)]=G[(px,y+1,pz)]='lampbox'; lp.append((V3((px*.25,y*.25+.2,pz*.25)),1.4))
    emit(w,G,.25,(0,0,0),near=nof,nm='rings'); halo(w,lp,'#ffb890',.7)
    H={}
    for x,y,R,h,z in ((-30,10,5,70,-16),(33,4,5,78,-18),(-40,44,6,60,-18),(42,38,6,66,-18),(-26,60,4,46,-18),(28,66,4,50,-18),(-58,20,7,80,-18),(62,16,7,84,-18)): tower(H,x,int(ya*2)+y,z,R,h,ICE)
    for x,y in ((-14,14),(16,20),(-17,32),(18,38)): crystals(H,x,int(ya*2)+y,6,16,r,('crym','cryb'))
    emit(w,H,.5,(0,0,0),near=nof,nm='spires')
    for i,(x,dq,s_,kd) in enumerate(((-2.1,.07,.09,'p'),(2.2,.10,.09,'p'),(1.9,-.10,.10,'p'),(-2.0,-.16,.11,'p'),(2.3,.01,.08,'s'),(-2.2,-.05,.08,'s'))):       # friends that slip and slide past
        o=noshadow(prop(w,penguinS() if kd=='p' else snowmanS(),s_,(0,0,-40),0,nm='slider'))
        for f in range(int(w.tin*FPS)-1,int((w.tout+.45)*FPS)):
            t=f/FPS; q=min(1.03,max(-.02,sl(t)*(1.28 if dq<0 else .92)+dq*(1 if dq>0 else 1.4))); u=max(0,(q-qe)/max(.01,1-qe)); y=ya+q*L; z=pr(min(q,1))+(x/3.25)**2*1.6*(q<qe); sp=t*(300 if i%2 else -240)
            for o_ in o: o_.location=(PX+x*(1+.5*u),y,z); o_.rotation_euler=(rad(-74 if kd=='p' and i%2 else 8*sin(t*9)),rad(14*sin(t*8+i)),rad((sp if kd=='s' else 24*sin(t*7+i))+(0 if i%3 else 180))); [o_.keyframe_insert(g_,frame=f) for g_ in('location','rotation_euler')]
    puffs(w,[(r.choice((-1,1))*r.uniform(8,34),ya+r.uniform(-10,40),r.uniform(-14,-4),r.uniform(.5,1.1),i,r.uniform(-1,1)) for i in range(20)])
    fall(w,('#ffffff','#c8f4ff'),420,(-7,8,ya-2,ya+30,0,18),(.2,-7,-1.0),.10,.4,2,'flake',1.0,31,1.0); orbs(w,('#ffb0a0','#aef4ff'),70,(-7,8,ya,ya+26,1,15),.06,.6,.2,8,.5,32)
# ----------------------------------------------------------------- 4. frozen lake: the heart stands, the ice gives light
def lake(w,yc,he):
    global NC
    r=w.r; W=w.W; NC=yc; Y0=int(yc); YY=2*Y0; S={}
    for x in range(-60,62):
        for y in range(Y0-96,Y0+34):
            d=math.hypot((x-.5)*1.15,(y-Y0+12)*.8)+5*nz(x,y,.07,3); W[(x,y,-1)]='lakeice' if d<33 else 'snowr'
            if d>35: 
                h=int((d-35)*.22+2*nz(x,y,.12,6)); [W.__setitem__((x,y,z),'snowr') for z in range(max(0,h-2),max(0,h))]
    emit(w,near=nof)
    hx_,hy_=he[0],he[1]; it=[]; rr=random.Random(5)
    for i in range(17):                                                        # lines of light run to the heart and stop at its ring
        a=i/17*tau+rr.uniform(-.1,.1); R=30; p=V3((hx_+R*cos(a),hy_+R*sin(a),0)); 
        while (p-V3((hx_,hy_,0))).length>4.6:
            d=(V3((hx_,hy_,0))-p).normalized(); an=math.atan2(d.y,d.x)+rr.uniform(-.75,.75); L=rr.uniform(.7,1.8); n=int(L/.16); 
            for k in range(n): q=p+V3((cos(an),sin(an),0))*(k*.16); it.append(((q.x,q.y,.022),(.13,.13,.02)))
            if rr.random()<.45:
                bn=an+rr.choice((-1,1))*.9; [it.append(((p.x+cos(bn)*k*.16,p.y+sin(bn)*k*.16,.022),(.09,.09,.02))) for k in range(int(rr.uniform(4,12)))]
            p=p+V3((cos(an),sin(an),0))*L
    cubes(it,plainmat('crackl','#8affe0',2.6),w,'crack',lambda q:max(0,T[3]-w.tin)+.02+.024*math.hypot(q[0]-PX,q[1]-Y0-2)).visible_shadow=False
    for k,R in enumerate((8.4,7.0,5.6)): [S.__setitem__((int(hx_*2)+a,int(hy_*2)+b,k),'snowr' if math.hypot(a,b)>R-1.4 else 'icefl') for a,b in cellround(R)]
    for i in range(12): a=i/12*tau; x,y=int(hx_*2+7.6*cos(a)),int(hy_*2+7.6*sin(a)); S[(x,y,1)]='icecarv'; S[(x,y,2)]='lampbox'
    for i in range(34):
        a=rr.uniform(0,tau); d=rr.uniform(37,58); x,y=.5+d*cos(a)*.9,Y0-12+d*sin(a)*1.2
        if y>Y0+6: continue
        fpine(S,int(2*x),int(2*y),2*max(0,int((d-35)*.2)),rr.randint(20,40),rr.randint(6,11),rr,('lampbox',) if i%4==0 else None)
    for x,y,R,h in ((-30,-92,6,58),(-14,-104,5,76),(4,-112,8,92),(24,-102,5,72),(40,-90,6,56)): tower(S,x,YY+y,0,R,h,ICE)
    for sd in (-1,1): crystals(S,1+sd*17,YY-14,12,14,rr,('crym','cryb')); crystals(S,1+sd*24,YY-34,14,16,rr,('cryb','cryv'))
    emit(w,S,.5,(0,0,0),near=nof,nm='shore'); beatheart(w,he,.40,('cryc','cryc','shine'),w.tin,'#ff6a5a',None,.05); lamp(w,(he[0],he[1]+3,he[2]),'#ff7a68',900,1); lamp(w,(PX+5,Y0+1,5),'#8affe0',300,1)
    aurora(w,[(-80,84,Y0-104,16,64,'#50ffc8','#a070ff',3.0),(-110,90,Y0-118,34,66,'#70f0ff','#ff80d8',6.0),(-60,110,Y0-90,30,40,'#a0ffb0','#60a0ff',9.0)],1.15); stars(w,420,(0,Y0,0),180,240,.85,8,3)
    fall(w,('#ffffff','#b8fff0','#ffc0b8'),420,(-10,11,Y0-22,Y0+12,0,14),(.3,.2,-.8),.11,.6,1.6,'flake',.9,41,1.1); orbs(w,('#8affe0','#ffb0a0'),110,(-11,12,Y0-24,Y0+7,.4,8),.06,.8,.3,8,.55,42)
    for i,(x,y,p) in enumerate(((-4.6,-4,0),(5.2,-3,2),(-6.8,-9,4))):
        o=prop(w,penguinS(),.10,(0,0,-30),0,nm='skater')
        for f in range(int(w.tin*FPS)-1,int(w.tout*FPS)+2): t=f/FPS; a=t*1.9+p; [setattr(o_,'location',(PX+x+1.5*cos(a),Y0+y+1.5*sin(a),0)) or setattr(o_,'rotation_euler',(rad(8),0,a)) or [o_.keyframe_insert(g_,frame=f) for g_ in('location','rotation_euler')] for o_ in o]
# ----------------------------------------------------------------- 5. palace of candles
def candlehall(w,yc,fp):
    """fp: place of the flame the camera comes out of"""
    global NC
    r=w.r; W=w.W; NC=yc; Y0=int(yc); YY=2*Y0; S={}; F_=[]; Q={}; F2=[]
    def fl(x,y):
        d=math.hypot(x-1,y-YY+1); a=(math.atan2(y-YY+1,x-1)+pi)/tau
        if d<3.2: return 'tilburg'
        if d<9: return 'burgflb' if abs(sin(a*pi*8))*9>d else 'burgfl'
        if d<10.3: return 'brasscarv'
        if abs(x-1)<3: return 'tilburg' if abs(x-1)<2 else 'burgflb'
        return 'burgfl' if (x//2+y//2)%2 else 'burgflb' if (x//2)%4==0 and (y//2)%4==0 else 'waxr'
    paving(w,-16,17,Y0-46,Y0+14,fl)
    for sd in (-1,1):
        for tier in (0,1): arcade(S,side(-30 if sd<0 else 32,YY-88,'+x' if sd<0 else '-x',tier*17),13,BURG,12,9)
        for y in range(YY-88,YY+28):
            for z in range(0,52): 
                if z%17<13 or z>34: S[(-36 if sd<0 else 38,y,z)]='burgjalil' if z%17 in(5,6,7,8) and y%9 in(3,4,5) else 'burgcarv' if y%9==0 else 'burgst'
    for x in range(-36,39):
        for z in range(0,64-int(abs(x-1)*.5)):
            d=math.hypot(x-1,z-30); a=math.atan2(z-30,x-1); S[(x,YY-90,z)]='brasscarv' if 17<d<18.6 or 9<d<10 else 'burgjalil' if d<17 and abs(sin(a*7))>.3 else 'brass' if d<17 else 'burgcarv' if x%9==0 or z%17==0 else 'burgst'
    for x,y,R,h,c in ((-15,-4,3,17,'waxa'),(18,-10,3,23,'waxa'),(-17,-20,4,30,'waxb'),(19,-30,4,36,'waxa'),(-13,-34,3,20,'waxa'),(14,-46,3,26,'waxb'),(-19,-50,5,44,'waxa'),(21,-60,5,48,'waxb'),(-10,-62,4,30,'waxa'),(11,-68,4,36,'waxa'),(-21,8,3,22,'waxb'),(23,6,3,26,'waxa'),(1,-74,8,40,'waxa')):
        q=candle(S,x,YY+y,0,R,h,c,r); F_.append((tuple(k*.5 for k in q),.9+R*.45)); [S.__setitem__((x+a,YY+y+b,0),'brasscarv') for a,b in cellround(R+1.7) if math.hypot(a,b)>R]
    for x,y,z in ((1,-18,34),(-11,-38,40),(13,-52,42)): chandelier(w,S,x,YY+y,z,7,'brass',10,4,.5,F_)
    emit(w,S,.5,(0,0,0),near=nof,nm='palace')
    for i in range(74):                                                        # hundreds of small candles on the floor
        a=r.random()*tau; d=r.uniform(3.4,8.6); x,y=PX+d*cos(a),yc-1.5+d*sin(a)*1.15
        if (abs(x-PX)<2.4 and y>yc-1.5) or y>yc+3.2 and abs(x-PX)<4: continue
        q=candle(Q,int(x/.11),int(y/.11),0,r.choice((1,1.5,2)),r.randint(4,13),r.choice(('waxa','waxb','waxa','waxr')),r); F2.append((tuple(k*.11 for k in q),.30))
    bx,by=int(fp[0]/.11),int(fp[1]/.11); zt=int(fp[2]/.11)-3                    # the tall stand behind them
    for k in range(zt-9): [Q.__setitem__((bx+a,by+b,k),'brasscarv' if k%6==0 else 'brass') for a,b in cellround(1 if k%6 else 2)]
    [Q.__setitem__((bx+a,by+b,zt-9),'brass') for a,b in cellround(4)]; [Q.__setitem__((bx+a,by+b,0),'brass') for a,b in cellround(5)]; candle(Q,bx,by,zt-8,2,8,'waxa',r)
    emit(w,Q,.11,(0,0,0),near=nof,nm='small'); flames(w,F_,51); flames(w,F2+[(((bx+.5)*.11,(by+.5)*.11,(zt+1.2)*.11),.62)],52,hk=.38)
    for x,y,z,e in ((-7,-3,9.5,700),(9,-6,12,800),(.5,-9,17,900),(-8,-22,12,900),(9,-26,14,900)): lamp(w,(x,Y0+y+1.5,z),'#ffa850',e,1)
    fall(w,('#d8203c','#ff5a6a','#ffd070'),340,(-10,11,Y0-22,Y0+9,0,14),(.1,.15,-.8),.16,.6,2.2,'petal',.45,53,4.2); fall(w,('#ffb040','#ffe08a'),260,(-11,12,Y0-24,Y0+8,0,18),(.1,.1,1.3),.05,.5,2,'box',4,54,1.0); orbs(w,('#ffc060',),70,(-9,10,Y0-18,Y0+5,.4,9),.05,.7,.4,8,.5,55)
    for sd in (-1,1): garland(w,(PX+sd*7.5,Y0-1.5,8.6),(PX+sd*9,Y0-10,11),2.2,('#ff9a2c','#ffd060','#d8203c'),.2); garland(w,(PX+sd*9,Y0-10,11),(PX+sd*9.4,Y0-24,14),3,('#ff9a2c','#ffd060','#d8203c'),.24)
# ----------------------------------------------------------------- 6. canyon of melting wax, the golden heart stays whole
def pour(w,x,y,z,h,wd,seed):
    rr=random.Random(seed); cubes([((x+rr.uniform(-wd/2,wd/2),y+rr.uniform(-.2,.2),z-h*k_/2),(rr.uniform(.2,.5),.2,h*k_)) for _ in range(int(wd*5)) for k_ in(rr.uniform(.75,1.0),)],plainmat('pour','#ffb648',1.0,.3),w,'pour').visible_shadow=False
    fall(w,('#ffe49a','#ffc860','#ff9a34'),int(26*wd),(x-wd/2,x+wd/2,y,y+.5,z-h,z+.3),(0,0,-3.2),.24,.08,1,'box',1.6,seed)
def waxwave(w,yc,t0,t1,R=46):
    """a ring of hot wax that rolls outwards over the floor"""
    g=NT('wwave'+w.name); r=g.sep(g.at('r','FLOAT_VECTOR')); l=g.sep(g.P); u=g.ramp(g.T,t0,t1); rad_=g.add(1.5,g.mul(g.m('POWER',u,1.5),R)); a=g.mul(r[0],tau); k=g.add(.25,g.mul(g.m('POWER',u,.6),.9)); rr_=g.add(rad_,g.mul(g.mul(l[0],1.0),k)); G_=g.end(g.v('ADD',(PX,yc,0),g.xyz(g.add(g.mul(rr_,g.cos(a)),g.mul(g.mul(l[1],g.mul(rad_,-1.0)),g.sin(a))),g.add(g.mul(rr_,g.sin(a)),g.mul(g.mul(l[1],rad_),g.cos(a))),g.mul(l[2],k)))); it=[]; n=96
    for i in range(n):
        for j,(x,z,m) in enumerate(((-1.6,.5,0),(-1.0,1.4,0),(-.3,2.2,0),(.5,2.7,1),(1.3,2.6,2),(1.8,2.0,2),(.2,1.0,0),(1.0,1.2,1))): it.append(((0,0,0),(i/n,0,0),[([(px*1.02+x,py*tau/n*1.04,pz*1.02+z+.25*sin(i*2.1+j)) for px,py,pz in q],m) for q,_ in boxq(1,1)]))
    o=mod(fxmesh('waxwave',it,[plainmat('ww0','#ffcf74',.8,.3),plainmat('ww1','#ffb040',1.4,.3),plainmat('ww2','#fff0b8',2.2,.3)],None),G_); show(o,t0,t1); return o
def waxcanyon(w,yc,he):
    global NC
    r=w.r; W=w.W; NC=yc; Y0=int(yc); YY=2*Y0; S={}; F_=[]
    CL=('waxr','waxb','waxa','waxb','burgst','waxa','waxb')
    for x in range(-44,46):
        for y in range(Y0-84,Y0+22):
            e=11+3.6*nz(x*.2,y,.10,3)*2+max(0,(Y0-44-y)*.1); d=abs(x-.5)-e
            if d<0: W[(x,y,-1)]='waxhot' if nz(x,y+x*.4,.22,8)>-.12 else 'waxglow'; continue
            h=int(min(30,5+d*2.6+5*nz(x,y,.13,5))); h=max(2,h-(h%3)+(1 if (x+y)%2 else 0))
            for z in range(max(-1,h-9),h): W[(x,y,z)]=CL[(z//2+int(2*nz(x,y,.06,2)+2))%7]
    emit(w,near=nof)
    for a,b in cellround(9.5):                                                 # round island for the two
        d=math.hypot(a,b); 
        for z in (-1,0): S[(1+a,YY+b,z)]='brasscarv' if d>8.2 else 'tilburg' if d<3.2 or (z==0 and int(d)==6) else 'burgfl' if int((math.atan2(b,a)+pi)/tau*16)%2 else 'burgflb'
    S={k:v for k,v in S.items() if k[2]<0}
    hx_,hy_=int(he[0]*2),int(he[1]*2)
    for k,R in enumerate((10,8,6.5)): [S.__setitem__((hx_+a,hy_+b,k-1),'brasscarv' if math.hypot(a,b)>R-1.3 else 'burgflb') for a,b in cellround(R)]
    for x,y,z,R in ((-30,-30,20,5),(34,-40,24,5),(-26,-70,22,6),(30,-80,28,6)): chhatri(S,x,YY+y,z,R-1,8,BURG); isl(S,x,YY+y,z,R+3,'burgflb','waxr',.2,1,1,1.2,2)
    emit(w,S,.5,(0,0,.02),near=nof,nm='dais'); emit(w,{},.5) if False else None
    beatheart(w,he,.40,('gilt','brasscarv','shine'),w.tin,'#ffa030',None,.06,180,.5); lamp(w,(he[0],he[1]+4,he[2]+1),'#ffb040',420,1); lamp(w,(PX-5,yc+1,4),'#ffa040',400,1); lamp(w,(PX,yc-26,12),'#ff7a30',900,2)
    flames(w,[((he[0]+4.6*cos(a),he[1]+4.6*sin(a),1.0),r.uniform(1.2,2.2)) for a in np.linspace(0,tau,15)[:-1]],61)
    t0=w.tin+.35
    for i,(x,y,R,h,s_) in enumerate(((-6.4,-3.4,4,24,.30),(7.4,-4.2,4,28,.30),(-7.6,-9.5,5,34,.34),(8.6,-11,5,36,.36),(-6.8,3.0,3,18,.26),(8.4,2.4,3,20,.26),(-9,-17,5,40,.4),(10,-19,5,42,.42),(-5,-21,4,30,.4),(6.6,-24,4,34,.4))):       # these melt down
        V={}; q=candle(V,0,0,0,R,h,('waxa','waxb','waxr')[i%3] if i%5!=4 else 'waxa',r); [V.__setitem__((a,b,0),'waxb') for a,b in cellround(R+2)]; o=prop(w,V,s_,(PX+x,yc+y,-.2),r.randint(0,80),nm='melt'); fo_,fh=flames(w,[((PX+x,yc+y,q[2]*s_-.2),.9+R*.22)],70+i)
        for f in range(int(w.tin*FPS)-1,int((w.tout+.1)*FPS)+2):
            t=f/FPS; u=sm(t,t0+i*.05,w.tout-.25); k=1-.70*u
            for o_ in o: o_.scale=(1+.45*u,1+.45*u,k); o_.keyframe_insert('scale',frame=f)
            for o_ in (fo_,fh): o_.location=(0,0,-(q[2]*s_)*(1-k)); o_.keyframe_insert('location',frame=f)
    for i,(x,y,z,h,wd) in enumerate(((-15,-14,13,14,2.2),(16.5,-19,15,16,2.6),(-14.5,-32,16,17,3),(17,-40,18,19,3),(.5,-66,26,27,7))): pour(w,x,Y0+y,z,h,wd,80+i)
    it=[]; hl=[]; 
    for i in range(46):                                                        # little lamps float on the river
        x,y=r.uniform(-9,10),Y0+r.uniform(-40,9)
        if math.hypot(x-PX,y-yc)<5.6 or math.hypot(x-he[0],y-he[1])<6: continue
        it.append((x,y))
    o1=cubes([((x,y,.12),(.62,.62,.2)) for x,y in it]+[((x+a,y+b,.2),(.2,.2,.3)) for x,y in it for a,b in((.34,0),(-.34,0),(0,.34),(0,-.34))],plainmat('lotus','#ff5a7a',.4),w,'lotus'); o1.visible_shadow=False; f1,h1=flames(w,[((x,y,.2),.55) for x,y in it],95,hk=.5)
    for o_ in (o1,f1,h1): drift(w,[o_],(0,0,0),lambda t:(0,1.1*(t-w.tin),.03*sin(t*3)),2)
    fall(w,('#ffb040','#ffe08a','#ff7a2c'),420,(-13,14,Y0-34,Y0+9,0,20),(.2,.2,1.9),.07,.6,2,'box',4,62,1.0); fall(w,('#d8203c','#ff5a6a','#ffd070'),160,(-9,10,Y0-20,Y0+8,0,12),(.2,.2,-.8),.16,.6,2.2,'petal',.5,63,4.5)
    puffs(w,[(r.uniform(-40,40),Y0-r.uniform(40,86),r.uniform(24,44),r.uniform(.9,1.6),i,r.uniform(-1,1)) for i in range(12)],('waxb','waxr','burgst'))
