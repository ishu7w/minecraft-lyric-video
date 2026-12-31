# ================= seventh set, made for Farak Taare: letters, an empty house, a house on rails, lone doors. Load after worlds13.py =================
CB_=lambda w,S,size=.5,**k: noshadow(emit(w,S,size,(0,0,0),near=nof,**k)) if k.pop('ns',False) else emit(w,S,size,(0,0,0),near=nof,**k)
def pages(w,items,em=.42,cols=('#fff0cf','#f4dcae'),amp=.22,seed=1,ink='#a08058'):
    """letters that hang and turn in the wind: [(place of the top edge, width, height, turn in degrees)]"""
    rr=random.Random(seed); g=NT('pages%s%d'%(w.name,seed)); ce=g.at('c','FLOAT_VECTOR'); r=g.sep(g.at('r','FLOAT_VECTOR')); ph=g.mul(r[0],tau); T=g.T
    a=g.mul(amp,g.add(g.sin(g.add(g.mul(T,1.9),ph)),g.mul(.4,g.sin(g.add(g.mul(T,4.3),g.mul(ph,2)))))); b=g.add(g.mul(r[1],1),g.mul(amp*1.6,g.sin(g.add(g.mul(T,1.2),g.mul(ph,1.7))))); G_=g.end(g.v('ADD',ce,g.rot(g.rot(g.P,'X',a),'Z',b)))
    for i,c in enumerate(cols):
        it=[]
        for (p,W_,H_,yw) in items[i::len(cols)]:
            q=[([(-W_/2,0,0),(W_/2,0,0),(W_/2,0,-H_),(-W_/2,0,-H_)],0)]; q.append(([(-.012,0,0),(.012,0,0),(.012,0,H_*.9),(-.012,0,H_*.9)],1))
            for k in range(4):
                z=-H_*(.2+.18*k); L=W_*(.36 if k<3 else .15)
                for y in (-.008,.008): q.append(([(-W_*.36,y,z),(L,y,z),(L,y,z-H_*.055),(-W_*.36,y,z-H_*.055)],1))
            it.append((p,(rr.random(),rad(yw),0),q))
        mod(fxmesh('pages',it,[plainmat('pg'+c+str(em),c,em),plainmat('pgi'+ink,ink,.05)],w),G_)
def pageword(text,sung,out,vs,loc,rot=(0,0,180),style='slab',front='inkb',pc='#fff2d2',em=.5,red=(),string=9,**k):
    """every letter of the word is written on its own hanging page"""
    st={a:k.pop(a) for a in ('gap','sway','wob','exit') if a in k}; fr=[('inkr' if i in red else front) for i in range(len(text))]
    w_=Word(text,vs,loc,rot,front=fr,back='inkb',em=.3,depth=0,style=style); m=plainmat('pagew'+pc+str(em),pc,em); m2=plainmat('pgi#a08058','#a08058',.05); m3=plainmat('pagex'+pc+str(em),'#'+''.join('%02x'%int(int(pc[j:j+2],16)*k_) for j,k_ in ((1,.93),(3,.86),(5,.74))),em); wd=[FS[style]['g'][c][0]*7/FS[style]['cap'] for c in text]
    for i,(x,obs) in enumerate(w_.L):
        dz=(.55 if i%2 else -.55)*vs; a=cubes([((0,vs*.75,-.3*vs+dz),((wd[i]+1.35)*vs,vs*.5,(10.8+(i%3)*.7)*vs))],m if i%2 else m3,None,'page'); b=cubes([((0,vs*.75,(5+string/2)*vs),(.25*vs,.25*vs,string*vs)),((0,vs*.3,5.2*vs),(1.2*vs,1.2*vs,1.2*vs))],m2,None,'pstr')
        for o in (a,b): o.parent=w_.e; o.visible_shadow=False; obs.append(o)
    w_.times(sung,out,k.pop('ent','flip'),**st); WW.append((text,sung,out,w_)); return w_
def houseS():
    """the little house that is his heart: glowing windows"""
    S={}
    for x in range(-4,5):
        for y in range(-3,4):
            S[(x,y,0)]='quay'
            for z in range(1,6):
                if abs(x)==4 or abs(y)==3: S[(x,y,z)]='walnd' if (abs(x)==4 and abs(y)==3) else 'hcream'
    for sg in (-3,3):
        for x in (-3,-2,2,3): 
            for z in (2,3,4): S[(x,sg,z)]='waxglow'
        for x in (-1,0,1): [S.__setitem__((x,sg,z),'dor2') for z in (1,2,3)]
    for sg in (-4,4): [S.__setitem__((sg,y,z),'waxglow') for y in (-1,0,1) for z in (2,3,4)]
    for k in range(5):
        for x in range(-5,6):
            for y in (-4+k,4-k): S[(x,y,6+k)]='roofc'
            for y in range(-3+k,4-k): (S.__setitem__((x,y,6+k),'hcream') if abs(x)==4 else None)
    for z in range(8,13): S[(3,1,z)]='brickh'
    return S
# ----------------------------------------------------------------- 1. the courtyard of unsent letters
def courtyard(w,yc,lit,gold=0,seed=5):
    """a round library of letters under an old tree. lit: a world that holds the flames (its end = the lamps go out)"""
    global NC
    r=random.Random(seed); NC=yc; Y=int(round(2*yc)); S={}; R0=29; FL_=[]
    for x in range(-33,36):
        for y in range(Y-33,Y+22):
            d=math.hypot(x-1,y-Y+2); an=math.atan2(y-Y+2,x-1)
            if d<31: S[(x,y,-1)]='gilt' if 7<d<8 or 20.2<d<21 else 'tilnight' if d<7 and int(d)%3==1 else 'courtb' if (int(d/2.2)+int((an+pi)/tau*24))%2 else 'court'
    H=30
    for x in range(-34,37):
        for y in range(Y-34,Y+16):                                          # the wall of pigeonholes, full of letters
            dx,dy=x-1,y-Y+2; d=math.hypot(dx,dy)
            if not(R0<=d<R0+2.2): continue
            u=int((math.atan2(dy,dx)+pi)*R0*1.0); inner=d<R0+1.05
            for z in range(H):
                fr=u%4==0 or z%4==0; pil=u%26 in(0,1,2)
                if inner:
                    if pil: S[(x,y,z)]='walnc' if z%6==0 else 'waln'
                    elif fr: S[(x,y,z)]='walnd' if z%4==0 else 'waln'
                    else: S[(x,y,z)]='gilt' if False else ('paper','paperb','paper','walnd','paperb','waxglow' if lit is None or gold else 'paper')[(u//4*7+z//4*5+(u//4)*(z//4))%6]
                else: S.setdefault((x,y,z),'walnd')
            for z in (H,H+1): S[(x,y,z)]='walnc' if z==H else 'gilt' if u%2 else 'walnc'
            if u%26==1: [S.__setitem__((x,y,z),'gilt' if z in(H+2,H+6) else 'waln') for z in range(H+2,H+7)]
            if not inner and u%13<7: S[(x,y,H+2)]=S[(x,y,H+3)]='sandjalil' if gold else 'giltjali'
    for a0 in (-.62,.55,-1.35,1.3):                                            # ladders on the wall
        for z in range(0,24):
            for q in (-1.2,1.2):
                an=-pi/2+a0+q/27; S[(int(1+27*cos(an)),int(Y-2+27*sin(an)),z)]='parqb'
            if z%3==1:
                for q in (-.6,0,.6): an=-pi/2+a0+q/27; S[(int(1+27*cos(an)),int(Y-2+27*sin(an)),z)]='parqb'
    lf=('lfa','lfa','lfb','lfb','lfc') if not gold else ('blos2','blos3','lfc','blos2','lemonb')
    oldtree(S,-21,Y-15,0,14,9,'walnd',lf,r,7); oldtree(S,22,Y-17,0,12,8,'walnd',lf,r,6)
    for x,y in ((-9,-7),(10,-9),(-13,2),(15,1),(-6,-14),(8,-17)):               # piles of letters, candles on them
        for a,b in cellround(1.6): 
            for z in range(r.randint(1,3)): S[(x+a,Y+y+b,z)]='paper' if (z+a)%2 else 'paperb'
        if lit: q=candle(S,x,Y+y,3,.6,3,r=r); FL_.append((tuple(v*.5 for v in q),.62))
    CB_(w,S)
    pot={**potS('courtb','gilt',4),**{(a,b,9+z):(('lfb','lfc','hedge') if not gold else ('blos3','hedge','lemonb'))[(a+z*2+b)%3] for z in range(7) for a,b in cellround(4.6-abs(z-2)*.8)}}
    for x,y in ((-4.6,-1.2),(5.4,-2.4),(-3.6,-5.5),(4.4,-6.2)): prop(w,pot,.12,(PX+x,yc+y,0))
    it=[]
    for i in range(230):                                                        # a thousand letters he never sent
        an=r.uniform(-pi*.95,-.05*pi); d=r.uniform(4.0,13.2); x,y=PX+d*cos(an),yc-1+d*sin(an)*.98; z=r.uniform(4.9,12.5) if d>6 else r.uniform(6.2,11)
        if y>yc-3.2 and abs(x-PX)<4: continue
        if y>yc-7.4 and abs(x-PX)<5.2 and z<6.4: continue
        it.append(((x,y,z),r.uniform(.34,.56),r.uniform(.5,.78),r.uniform(-34,34)))
    pages(w,it,.42 if not gold else .85,('#fff0cf','#f4dcae') if not gold else ('#ffeab0','#ffd98a','#ffe8c8'),.24,seed)
    for a,b,sg in (((-11,-4,9.4),(12,-6,9.0),1.6),((-9,-10,11),(11,-9.5,11.4),1.8),((-12,-7,7.6),(-1,-13,10),1.2),((12,-5,7.4),(2,-13,10),1.2)): lampstring(lit or w,(PX+a[0],yc+a[1],a[2]),(PX+b[0],yc+b[1],b[2]),sg,('#ffb848','#ff8a4a','#ffe08a'),16,.20,'#ffb050')
    if lit:
        for x,y,z in ((-2.7,-2.6,0),(3.4,-3.2,0),(-1.9,-4.6,0),(2.2,-5.2,0)):
            K={}; q=candle(K,0,0,0,2,9+int(3*x)%4,r=r); prop(w,K,.11,(PX+x,yc+y,z)); FL_.append(((PX+x,yc+y,z+(q[2]-.4)*.11),.34))
        flames(lit,FL_,seed)
    nm='blos' if gold else 'lf'; fall(w,('#ff9a4c','#ffc070') if not gold else ('#ff9ec4','#ffd0e4','#ffe08a'),150 if not gold else 340,(-9,10,yc-13,yc+2.4,0,13),(.35,.25,-.8),.15 if not gold else .17,.6,2.2,'petal' if not gold else 'flower',.4,140+seed,1.5)
    orbs(w,('#ffd070','#ffb050') if not gold else ('#ffe6a0','#ffc8e0'),26 if not gold else 46,(-9,10,yc-12,yc-1,.6,9),.05,.8,.15,7,.5,150+seed)
    stars(w,260,(0,yc,0),150,210,.75,6,2.6); return S
def fear(w,yc,t0,t1):
    """his own shadow, as high as the wall, with a mouth"""
    sc=14; zz=lambda t:lerp(-27,-12.2,1-(1-sm(t,t0,t0+.75))**2)
    P=giant(w,'shade',sc,lambda t:dict(pos=(PX,yc-13.2+1.4*sm(t,t0+.9,t1),zz(t)+.25*sin(t*5)),yaw=180+3*sin(t*2.3),head=(16+6*sm(t,4.2,4.6),0,4*sin(t*2.9)),body=(6,0,0),armL=(-128+5*sin(t*4),20,0),armR=(-128-5*sin(t*4.4),-20,0),elbL=(-52,0,0),elbR=(-52,0,0)),None,-9)
    for q in [P.root]+list(P.root.children_recursive):
        if q.type=='MESH': q.animation_data_clear(); show(q,t0,w.tout); q.visible_shadow=False
    J=P.J['head']
    def bit(it,c,k,a,b,nm='eye'):
        o=cubes(it,plainmat(nm+c,c,k,fog=False),None,'fear'); o.parent=J; o.visible_shadow=False; show(o,a,b); return o
    e=bit([((sg*2.1*PXS,-4.5*PXS,5.2*PXS),(2.3*PXS,.3*PXS,1.3*PXS)) for sg in (-1,1)]+[((sg*1.4*PXS,-4.5*PXS,4.3*PXS),(1.0*PXS,.3*PXS,.6*PXS)) for sg in (-1,1)],'#ff4a34',7,t0+.35,w.tout)
    for t,q in ((t0+.35,.02),(t0+.5,1),(t0+.95,1),(t0+1.0,.05),(t0+1.06,1)): e.scale=(1,1,q); e.location=(0,0,5*PXS*(1-q)); [e.keyframe_insert(p,frame=t*FPS) for p in('scale','location')]
    fw=World('fearl',t0+.05,w.tout,(0,0,0),(0,0,0),1,'cut','cut'); halo(fw,[((PX,yc-14.7,9.5),30)],'#a04cff',1.15,1.25,.10,t0=t0+.1,near_=2); halo(fw,[((PX,yc-14.6,3),24)],'#ff3a5a',.5,1.4,.12,t0=t0+.3,near_=2)
    tm=4.16; M=[bit([((0,-4.42*PXS,1.75*PXS),(7.0*PXS,.2*PXS,3.1*PXS))],'#0a0410',0,tm,w.tout,'maw'),bit([((x*PXS,-4.62*PXS,z*PXS),(.55*PXS,.3*PXS,h*PXS)) for x in np.arange(-3.0,3.2,1.0) for z,h in ((3.05,.55),(.45,.55))],'#fff0dc',.8,tm,w.tout,'tooth')]
    for o in M:
        for t,q in ((tm,.03),(tm+.12,1.12),(tm+.22,1)): o.scale=(1,1,q); o.location=(0,0,1.75*PXS*(1-q)); [o.keyframe_insert(p,frame=t*FPS) for p in('scale','location')]
    return P
# ----------------------------------------------------------------- 2. the empty house
def chairF():
    S={(x,y,5):'walnc' for x in range(-3,4) for y in range(-3,4)}; [S.__setitem__((x,y,z),'waln') for x in(-3,3) for y in(-3,3) for z in range(5)]; [S.__setitem__((x,3,z),'waln' if x in(-3,3) or z%4==0 else 'curt') for x in range(-3,4) for z in range(6,15)]; [S.__setitem__((x,y,6),'curt') for x in range(-2,3) for y in range(-2,3)]; return S
def clockF():
    S={}
    for z in range(34):
        q=4 if z<5 or z>23 else 3
        for x in range(-q,q+1):
            for y in range(-2,3):
                if abs(x)==q or abs(y)==2 or z in(0,33): S[(x,y,z)]='walnc' if z in(0,5,23,33) else 'waln'
    for x in range(-3,4):
        for z in range(25,32): S[(x,-3,z)]='ivory' if math.hypot(x,z-28)<3.6 else 'gilt'
    for z in range(28,31): S[(0,-4,z)]='inkb'
    S[(1,-4,28)]=S[(2,-4,28)]='inkb'; [S.__setitem__((0,-3,z),'gilt') for z in range(10,20)]; S[(1,-3,10)]=S[(-1,-3,10)]=S[(0,-3,9)]='gilt'; return S
def lampF():
    S={(a,b,0):'gilt' for a,b in cellround(2.5)}; [S.__setitem__((0,0,z),'gilt') for z in range(1,16)]
    for k in range(6): [S.__setitem__((a,b,15+k),'waxglow' if k in(0,1) else 'lemonb') for a,b in cellround(4.6-k*.5) if math.hypot(a,b)>3.0-k*.5]
    return S
def sofaF():
    S={}
    for x in range(-9,10):
        for y in range(-4,5):
            for z in range(1,5): S[(x,y,z)]='roofv' if z<4 else 'wviol'
            if y>2: [S.__setitem__((x,y,z),'roofv') for z in range(5,11)]
            if abs(x)>7: [S.__setitem__((x,y,z),'roofv') for z in range(5,8)]
    for x in (-8,8):
        for y in (-3,3): S[(x,y,0)]='gilt'
    return S
def bedF():
    S={}
    for x in range(-6,7):
        for y in range(-10,11):
            S[(x,y,2)]='waln'; S[(x,y,3)]=S[(x,y,4)]='sailw'
            if y<5: S[(x,y,5)]='coralb' if (x+y)%4 else 'lemonb'
            elif abs(x)<5 and y<9: S[(x,y,5)]='sailw'
        for z in range(0,12): S[(x,11,z)]='walnc' if z in(11,6) else 'waln'
    for x in (-6,6): S[(x,-10,0)]=S[(x,-10,1)]='waln'
    return S
def booksF(n=7,seed=1):
    r=random.Random(seed); S={}
    for k in range(n):
        c=r.choice(('dor1','dor2','dor3','dor4','dor5','trainr')); dx=r.randint(-1,1)
        for x in range(-3,4):
            for y in range(-2,3): S[(x+dx,y,k)]=c if x<3 else 'paper'
    return S
def trunkF():
    S={}
    for x in range(-6,7):
        for y in range(-4,5):
            for z in range(8): 
                if abs(x)==6 or abs(y)==4 or z in(0,7): S[(x,y,z)]='gilt' if x in(-3,3) else 'baskd' if z%4 else 'waln'
    return S
def portraitF():
    S={}
    for x in range(-7,8):
        for z in range(0,19): S[(x,0,z)]='gilt' if x in(-7,7) or z in(0,18) else 'walnc' if x in(-6,6) or z in(1,17) else 'hpink'; S[(x,1,z)]='walnd'
    return S
def ghostwalls(S,Y):
    pass
def hall(w,yc,t_wind,XW):
    """a house with nothing left: huge wallpapered hall, moon through the window, no roof. XW: the wall he hits (its face looks to -x)"""
    global NC
    r=random.Random(12); NC=yc; Y=int(round(2*yc)); S={}; H=27; X0,X1,YB_=-17,19,Y-19
    for x in range(X0-1,X1+2):
        for y in range(YB_-1,Y+20): S[(x,y,-1)]=('parqb' if (x+y)%2 else 'parq') if not(X0+1<x<X1-1 and (x in(X0+2,X1-2) or y==YB_+2)) else 'gilt'
    for x in range(-6,9):                                                       # a paler place where the carpet lay
        for y in range(Y-11,Y+5): S[(x,y,-1)]='hpink' if x in(-6,8) or y in(Y-11,Y+4) else 'cnB' if (abs(x-1)+abs(y-Y+3))%6==0 else 'burgflb' if (x+y)%7==0 and False else 'parqb'
    def wallb(P,L,win=None,torn=0):
        for u in range(L):
            top=H-(int(5*abs(nz(u,3,.13,7))+2*abs(nz(u,9,.5,2))) if torn else 0)
            for z in range(top):
                if win and win(u,z): continue
                b='walnc' if z in(0,5) else 'waln' if z<5 and u%5 else 'walnd' if z<5 else 'gilt' if z==H-4 else 'walnc' if z>H-4 else ('damask' if (u//6)%2 else 'damaskd')
                if 6<z<H-4 and nz(u*1.0,z*1.0,.17,5)>.34: b='hcream' if nz(u,z,.4,8)<.1 else 'brickh'
                S[P(u,-1,z)]=b
                if z in(0,5): S[P(u,0,z)]='walnc'
            if u%12==0:
                for z in range(H): S[P(u,0,z)]='walnc' if z%9==0 else 'waln'
    L=X1-X0+1; mid=1-X0
    def win(u,z): d=u-mid; return 1<=z<=12 and abs(d)<=4 and (z<8 or math.hypot(d,z-7.5)<=4.4)
    wallb(side(X0,YB_,'+y'),L,win,1); wallb(side(X0,YB_-1,'+x'),40,None,1)
    for u in range(-7,8):                                                       # window frame, broken bars, torn curtain
        for z in range(0,17):
            d=abs(u); inn=d<=4 and (z<8 or math.hypot(u,z-7.5)<=4.4)
            if not inn and (d<=5 and z<8 or math.hypot(u,z-7.5)<=5.7): S[(1+u,YB_+1,z)]='walnc' if (u+z)%3 else 'gilt'
            elif inn and (u in(-2,2) or z in(5,10)) and r.random()<.86: S[(1+u,YB_-1,z)]='walnd'
    for sg in (-1,1):
        for k in range(4):
            x=1+sg*(7+k)
            for z in range(3+r.randint(0,6),14): S[(x,YB_+1+(k%2),z)]='curt' if k%2 else 'curtd'
    for x in range(-9,12): S[(x,YB_+2,14)]='gilt'
    XC=int(XW*2)
    for y in range(Y-15,Y+9):                                                   # the wall he runs into: old bricks under torn paper
        for z in range(17-int(3*abs(nz(y,2,.3,4)))):
            for x in range(XC,XC+3): S[(x,y,z)]='brickh' if nz(y,z,.21,11)>-.10 or x>XC else 'damask' if (y//5)%2 else 'damaskd'
        for z in (0,1): S[(XC-1,y,z)]='walnc'
    for y in range(Y-15,Y+9,1):                                                 # stairs behind it, going nowhere
        for k in range(3): 
            z=17+(Y-y)//2
            if 17<z<25: S[(XC+3+k,y,z)]='waln'
    for i in range(70): x,y=r.randint(X0+1,X1-6),r.randint(YB_+2,Y+6); S[(x,y,0)]='paper' if False else S.get((x,y,0),None) or 'brickh' if r.random()<.10 and abs(x-1)>7 else S.pop((x,y,0),None) or 'court'; S.pop((x,y,0),None) if S.get((x,y,0))=='court' else None
    CB_(w,S)
    C_={}; chandelier(w,C_,-12,Y-9,19,3,'gilt',6,3); ch=noshadow(emit(w,C_,.5,(6,-(Y-9)*.5,-13),near=nof)); nodl=lambda t:(0,3*sin(t*1.7),2*sin(t*1.3))
    for o in ch: o.location=(PX-6.5,yc-4.5,13)
    nod(ch,w.tin,w.tout,nodl)
    cubes([((r.uniform(-8,9),r.uniform(yc-9,yc+3),.03),(r.uniform(.2,.5),r.uniform(.2,.5),.02)) for _ in range(46)],plainmat('pp','#e8dcc0',.12),w,'paperbits').visible_shadow=False
    # what is stolen: (thing, block size, place, turn, second it leaves)
    TH_=[(chairF(),.11,(-2.7,-2.0,0),200,7.20),(clockF(),.115,(-5.2,-7.9,0),180,7.42),(lampF(),.115,(2.6,-5.6,0),0,7.28),(sofaF(),.12,(-3.4,-6.0,0),160,7.36),(bedF(),.12,(3.2,-2.6,0),30,7.50),(booksF(8,2),.09,(-1.9,.5,0),20,7.16),(booksF(5,4),.09,(2.0,.3,0),-30,7.34),(trunkF(),.10,(-3.6,.2,0),24,7.55),(gramS(),.09,(1.6,-7.2,0),0,7.46),(chairF(),.11,(2.2,-7.4,0),150,7.24),(tablaS(),.09,(-1.2,-7.4,0),0,7.6)]
    for i,(Q,s_,p,rz,t0) in enumerate(TH_):
        o=noshadow(prop(w,Q,s_,p,rz,nm='stolen')); a0=math.atan2(p[1]+4,p[0]-PX); R_0=math.hypot(p[0]-PX,p[1]+4)
        for f in range(int(w.tin*FPS)-1,int(9.4*FPS),1):
            t=f/FPS; u=max(0,(t-t0)/1.15); wob=.05*abs(sin(t*19+i))*sm(t,t_wind-.35,t_wind); a=a0+4.6*u*u; R1=R_0*(1-.55*min(1,u))
            q=(PX+R1*cos(a),yc-4+R1*sin(a),wob+16*u*u) if u>0 else (p[0],p[1],wob)
            for o_ in o: o_.location=q; o_.rotation_euler=(u*2.6*(1 if i%2 else -1),u*2.0,rad(rz)+u*4); o_.keyframe_insert('location',frame=f); o_.keyframe_insert('rotation_euler',frame=f)
    P=noshadow(prop(w,portraitF(),.125,(-4.4,yc-9.0,2.4),180,nm='portrait')); fc=OUTFITS['girl']['khaali'].get('face') or FACE['girl']; hh=OUTFITS['girl']['khaali'].get('hair') or FACE['girl_hair']; k=.125*1.12
    cl={}
    for a in range(8):
        for b in range(8):
            c=hh(a,0,b) or fc(a,0,b)
            cl.setdefault(c,[]).append((((a-3.5)*k,-.02,(b+6.2)*k),(k*1.01,.08,k*1.01)))
        for b in range(0,5): cl.setdefault('#c83248',[]).append((((a-3.5)*k,-.02,(b+1.6)*k),(k*1.01,.08,k*1.01)))
    for c,it in cl.items(): o=cubes(it,plainmat('por'+c,c,.35),None,'face'); o.rotation_euler=(0,0,pi); showcut(o,w); o.visible_shadow=False; P.append(o)
    for f in range(int(w.tin*FPS)-1,int(8.9*FPS)):                               # her picture is the last thing that goes, right past him
        t=f/FPS; u=min(1.3,max(0,(t-7.62)/.8)); p=V3((-4.4,yc-9.0,2.4)).lerp(V3((-1.9,yc+1.2,3.4)),sm(min(u,1),0,1))+V3((0,0,26*max(0,u-.55)**2+.04*abs(sin(t*21))*(t>7.2)))
        for o in P: o.location=p; o.rotation_euler=(rad(-18*sin(u*3)),rad(20*sin(u*4)),pi+.5*u); o.keyframe_insert('location',frame=f); o.keyframe_insert('rotation_euler',frame=f)
    glowball(w,'hmoon',11,1.7,'#f0f4ff',1.7,(-9,yc-120,34),'y'); halo(w,[((-9,yc-117,34),66)],'#8ab0ff',.55,1.6,.05,near_=9); stars(w,320,(0,yc,0),150,210,.8,7,2.8)
    rays(w,None,[((PX-3,yc-12,9),(PX-.6,yc+1.5,-.2),3.4),((PX+1,yc-12,9.4),(PX+3,yc+.6,-.2),2.6)],'#b8ccff',.42,.42,w.tin-1.2)
    fall(w,('#f4e6c4','#fff4dc'),90,(-8,8,yc-9,yc+2,.1,13),(.9,.3,1.6),.24,.9,3.4,'petal',.35,160,1.6); orbs(w,('#c8d8ff',),30,(-7,7,yc-9,yc+1,.4,8),.035,.6,.12,6,.4,161)
    lamp(w,(PX-1,yc-6,5),'#a8c0ff',420,1.2); lamp(w,(PX+3.4,yc+1.8,3),'#ffd0a0',150,.8)
def crackwall(w,XW,y,z,hits,t1):
    """bright cracks that run through the wall at every hit"""
    r=random.Random(4); m=plainmat('crackglow','#ffdc8a',7,fog=False)
    for i,(t,n,L) in enumerate(hits):
        it=[]
        for j in range(n):
            a=j/n*tau+.5*i+r.uniform(-.2,.2); py,pz=y,z
            for k in range(L):
                a+=r.uniform(-.75,.75); py+=cos(a)*.13; pz+=sin(a)*.13; s_=.14*(1-k/L*.7)
                if .1<pz<7.5: it.append(((XW-.02,py,pz),(.05,s_,s_)))
                if r.random()<.16: b=a+r.choice((-1,1)); [it.append(((XW-.02,py+cos(b)*.12*q,pz+sin(b)*.12*q),(.05,.06,.06))) for q in range(1,5) if pz+sin(b)*.12*q>.1]
        o=cubes(it,m,None,'crack'); o.visible_shadow=False; show(o,t,t1)
        for u,q in ((0,.05),(.10,1)): o.scale=(1,q,q); o.location=(0,y*(1-q),z*(1-q)); [o.keyframe_insert(p,frame=(t+u)*FPS) for p in('scale','location')]
        burst(t,(XW-.3,y,z),['#ffdc8a','#c05a3c','#e8c8a0'],34+16*i,1.5+.5*i,.09,2.2,.7,.9,60+i)
# ----------------------------------------------------------------- 3. the house on rails
def homecar(wall='hcream',roof='roofc',door='dor2',trim='waln',seed=1,rear=True,sign=False):
    """a small house on railway wheels. Its back, with door and balcony, looks to +y. 0.25 m blocks, floor of the balcony at z=5"""
    r=random.Random(seed); S={}; B=lambda x,y,z,b:S.__setitem__((x,y,z),b); W_=8; L=26; H1=17; H2=30
    for x in range(-W_-1,W_+2):
        for y in range(-L-1,9 if rear else 1): B(x,y,4,'walnd' if x in(-W_-1,W_+1) else 'parqb'); B(x,y,3,'gilt' if (x in(-W_-1,W_+1) or y in(8,-L-1)) else 'trainb')
    for yy in (-4,-9,-18,-23):                                                   # wheels
        for sx in (-6,6):
            for a,b in cellround(2.4): B(sx,yy+a,1+b,'gilt' if math.hypot(a,b)<1 else 'trainr' if math.hypot(a,b)>1.8 else 'railm')
    for z in range(5,H2):
        for x in range(-W_,W_+1):
            for y in range(-L,1):
                e=abs(x)==W_ or y in(0,-L)
                if not e: continue
                c=abs(x)==W_ and y in(0,-L); b=trim if c or z in(5,H1,H2-1) or (abs(x)==W_ and y%9==0) else wall
                B(x,y,z,b)
    for x in (-6,-5,-4,4,5,6):                                                   # windows beside the door, and above
        for z in range(9,14): B(x,0,z,'waxglow' if (x+z)%5 else 'timwin')
        B(x,1,8,'terracotta'); B(x,1,9,r.choice(('coralb','hedge','lemonb')))
    for x in (-7,-3,3,7): [B(x,1,z,'shutb' if roof!='rooft' else 'shutr') for z in range(9,14)]
    for x in range(-2,3):
        for z in range(5,14): B(x,0,z,'waxglow' if z>10 else door); 
    for x in (-3,3): [B(x,1,z,trim) for z in range(5,15)]
    for x in range(-3,4): B(x,1,14,'walnc')
    for sx in (-W_,W_):
        for y0 in (-6,-15,-23):
            for y in range(y0,y0+4):
                for f in (9,21):
                    for z in range(f,f+5): B(sx,y,z,'waxglow' if (y+z)%4 else 'timwin')
                    q=sx+(1 if sx>0 else -1); B(q,y,f-1,'terracotta'); B(q,y,f,r.choice(('coralb','hedge','lemonb','hedge')))
    for z in range(20,27):
        for x in range(-3,4):
            if math.hypot(x,z-23)<3.5: B(x,0,z,'waxglow' if x and z!=23 else trim)
    for k in range(12):                                                          # steep roof with curling ends
        for y in range(-L-2,4):
            for sg in (-1,1): 
                x=sg*(W_+2-k)
                if sg*x>=0: B(x,y,H2+k-1,roof); B(x,y,H2+k,roof if k<10 else 'gilt')
        for x in range(-W_+k,W_-k+1): B(x,0,H2+k-1,wall if (x+k)%5 else trim); B(x,-L,H2+k-1,wall)
    for z in range(H2+4,H2+17): [B(4+a,-8+b,z,'brickh' if z<H2+15 else 'walnc') for a in range(3) for b in range(3)]
    if rear:
        for x in range(-W_-1,W_+2):                                              # balcony with a carved rail
            if abs(x)>1 or True:
                if x%2==0 and abs(x)>7: [B(x,8,z,'gilt') for z in range(5,9)]
                if abs(x)>6: B(x,8,9,trim)
        for y in range(1,9):
            for sx in (-W_-1,W_+1): B(sx,y,9,trim); (B(sx,y,7,'gilt'),B(sx,y,5,'gilt'),B(sx,y,6,'gilt'),B(sx,y,8,'gilt')) if y%2 else None
        for sx in (-W_-1,W_+1):
            for z in range(5,19): B(sx,8,z,trim)
            B(sx,8,18,'walnc')
        for y in range(1,11):                                                    # small roof over the balcony
            for x in range(-W_-2,W_+3): B(x,y,19-(y>4)-(y>8),roof if (y+x)%7 else 'gilt')
        for x in range(-W_-1,W_+2,3): B(x,10,16,'waxglow'); B(x,10,17-0,'gilt')
        if sign:
            for x in range(-9,10):
                for z in range(19,26): B(x,10,z,'gilt' if abs(x)==9 or z in(19,25) else 'walnd')
    return S
def engineS():
    S={}
    for y in range(-26,1):
        for x in range(-6,7):
            S[(x,y,3)]='trainb'
            for z in range(4,16):
                d=math.hypot(x,z-10)
                if y<-8 and 4.2<d<5.6: S[(x,y,z)]='gilt' if y in(-9,-17,-25) else 'trainr'
        if y>=-8:
            for x in range(-7,8):
                for z in range(4,20): 
                    if abs(x)==7 or y in(-8,0): S[(x,y,z)]='waxglow' if 11<z<17 and abs(x)!=7 and abs(x)<5 or (abs(x)==7 and 11<z<17 and -7<y<-1) else 'trainr' if z%8 else 'gilt'
                S[(x,y,20)]='trainb'
    for z in range(15,25): [S.__setitem__((a,-21+b,z),'trainb' if z<22 else 'gilt') for a,b in cellround(1.6 if z<22 else 2.7) if z<22 or math.hypot(a,b)>1.3]
    for yy in (-4,-12,-20):
        for sx in (-6,6): [S.__setitem__((sx,yy+a,1+b),'gilt' if math.hypot(a,b)>2.2 else 'trainr') for a,b in cellround(3.0)]
    for a,b in cellround(5.6): S[(a,-26,10+b)]='trainb'
    for a,b in cellround(1.8): S[(a,-27,14+b)]='waxglow'
    return S
CARS=(('hcream','roofc','dor2'),('hsky','roofv','dor3'),('hpink','rooft','dor1'),('hmint','roofo','dor4'),('hlem','roofc','dor5'))
def birdsS():                                                                    # a paper bird
    return {}
def paperbird(size=.5,c='#fff6e0',em=.9,shade='#e8d0a0'):
    vs=[(0,-1,0),(-.95,.75,.16),(-.12,.75,-.02),(0,.75,-.34),(.12,.75,-.02),(.95,.75,.16)]; me=bpy.data.meshes.new('bird'); me.from_pydata([tuple(q*size for q in v) for v in vs],[],[(0,1,2),(0,2,3),(0,3,4),(0,4,5)]); me.materials.append(plainmat('bird'+c,c,em)); me.materials.append(plainmat('birds'+shade,shade,em*.6)); me.polygons[1].material_index=me.polygons[2].material_index=1
    o=link(bpy.data.objects.new('bird',me)); o.visible_shadow=False; o.rotation_mode='QUATERNION'; return o
def flypath(o,P,t0,t1,k=3):
    """P(t): the nose (-y) points along the path"""
    pq=None
    for f in range(int(t0*FPS)-1,int(t1*FPS)+2):
        t=f/FPS; a=V3(P(t)); d=(V3(P(t+.04))-a); q=(-d if d.length>1e-4 else V3((0,1,0))).to_track_quat('Y','Z')@Matrix.Rotation(.35*sin(t*6),3,'Y').to_quaternion()
        if pq and pq.dot(q)<0: q.negate()
        pq=q.copy(); o.location=a; o.rotation_quaternion=q; o.keyframe_insert('location',frame=f); o.keyframe_insert('rotation_quaternion',frame=f)
    show(o,t0,t1)
def doorS(c='dor1',open_=0,big=0):
    """a door that stands alone on two steps, with a small roof and a lamp place. Looks to +y. 0.2 m blocks"""
    S={}; W_=4+big; H=14+big*2
    for x in range(-W_-3,W_+4):
        for y in range(-3,6): S[(x,y,0)]='quay'
        for y in range(-2,4): S[(x,y,1)]='quayb'
    for z in range(2,H+3):
        for y in (-1,0): S[(-W_-1,y,z)]=S[(W_+1,y,z)]='walnc' if z%6==2 else 'waln'
    for x in range(-W_-2,W_+3):
        for y in range(-2,2): S[(x,y,H+2)]='walnc'
    for k in range(4):
        for y in range(-3,4):
            for x in (-W_-3+k*2,-W_-2+k*2,W_+3-k*2,W_+2-k*2): S[(x,y,H+3+k)]='roofc' if c in('dor2','dor5') else 'rooft' if c in('dor1','dor3') else 'roofo'
    for x in range(-W_,W_+1):
        for z in range(2,H+2):
            if open_: S[(x,-1,z)]='waxglow'
            else: S[(x,-1,z)]=c if (x!=W_-1 or z!=8) else 'gilt'
    if open_:
        for q in range(2*W_+1): 
            for z in range(2,H+2): S[(-W_-0,1+q,z)]=c
    return S
def doorfield(w,yc,opened,avoid,n=34,seed=3,z=-.55):
    """many lone doors in the water, as far as you can see. Gives the places of their lamps"""
    r=random.Random(seed); K={}; P=[]; L=[]
    for i in range(400):
        if len(P)>=n: break
        a=r.uniform(0,tau); d=r.uniform(7,70)**1.0; x,y=PX+d*cos(a),yc+d*sin(a)
        if avoid(x,y) or any(math.hypot(x-p[0],y-p[1])<5.2 for p in P): continue
        P.append((x,y)); c='dor%d'%(1+i%5); k=(c,opened)
        if k not in K: K[k]=tomesh(facegen(doorS(c,opened),.2,(-.1,-.1,0),nof),'door',.2,(-.1,-.1,0)); [setattr(o,'hide_render',True) or setattr(o,'hide_viewport',True) for o in K[k]]
        rz=r.uniform(-35,35)+(180 if False else 0)
        for o in K[k]: q=link(bpy.data.objects.new('door',o.data)); q.location=(x,y,z); q.rotation_euler=(0,0,rad(rz)); q.visible_shadow=False; showcut(q,w)
        L.append(V3((x,y,z))+Matrix.Rotation(rad(rz),3,'Z')@V3((0,.5,3.65)))
    return P,L
def causeway(S,x0,x1,y0,y1,Y=0):
    for x in range(x0,x1+1):
        for y in range(y0,y1+1):
            for z in range(-4,0):
                if z==-1 or x in(x0,x1) or y in(y0,y1): S[(x,y,z)]='quayb' if x in(x0,x1) and z==-1 or (x+y*3)%11==0 else 'quay'
    for y in range(y0,y1+1):
        if y%2==0: [S.__setitem__((x,y,-1),'sleep') for x in range(-3,6)]
def lampS():
    S={(a,b,0):'walnd' for a in(-1,0,1) for b in(-1,0,1)}; [S.__setitem__((0,0,z),'walnd') for z in range(1,17)]; [S.__setitem__((x,0,16),'gilt') for x in range(1,5)]; S[(4,0,15)]='gilt'; return S
def doorsea(w,yc,yr,TRy,t_end,offs):
    """still water at sunset, rails on a stone causeway, his house leaving, lone doors everywhere. TRy(t): place of the balcony door. offs: seconds when the lamps go out, group by group"""
    global NC
    r=random.Random(8); NC=yr; S={}; causeway(S,-6,8,int(2*(yr-9)),int(2*(yr+95))); CB_(w,S); zw=-1.1
    for sx in (-.85,.85): cubes([((PX+sx,yr+43,.10),(.10,104,.16))],plainmat('rail','#d8dce8',.25,.3),w,'rail')
    water(w,zw,-200,200,int(yr)-190,int(yr)+210,'#16324a',1,.07,.12,10); probe(w,zw,PX,yr+6,75,75)
    P,L=doorfield(w,yr,0,lambda x,y:abs(x-PX)<5.4,38,3,zw+.05); G_=[[] for _ in offs]
    for i,p in enumerate(sorted(L,key=lambda q:-(q-V3((PX,yr,0))).length)): G_[i*len(offs)//len(L)].append(p)
    for i,(t,q) in enumerate(zip(offs,G_)):
        lw=World('lmp%d'%i,w.tin,t,(0,0,0),(0,0,0),1,'cut','cut'); cubes([(tuple(p),(.34,.34,.44)) for p in q],plainmat('dlamp','#ffd27a',6,fog=False),lw,'dlamp').visible_shadow=False; halo(lw,[(p,3.4) for p in q],'#ffb050',.7,1.8,.10); halo(lw,[(V3((p.x,p.y+.6,zw+.12)),2.2) for p in q],'#ffb050',.35,1.8,.10)
    dw=World('bdoor',13.0,w.tout,(0,0,0),(0,0,0),1,'cut','cut'); prop(dw,doorS('dor2',0,2),.24,(PX,yr-7.6,0)); BD=V3((PX,yr-7.0,4.55)); lw=World('lmpb',13.0,offs[-1]+.25,(0,0,0),(0,0,0),1,'cut','cut'); cubes([(tuple(BD),(.4,.4,.5))],plainmat('dlamp','#ffd27a',6,fog=False),lw,'dlamp').visible_shadow=False; halo(lw,[(BD,5.5)],'#ffb050',.8,1.7,.10)
    for i in range(12):
        for sx in (-1,1):
            y=yr-6+i*7
            if sx<0 or i%1==0: prop(w,lampS(),.22,(PX+sx*3.2,y,0),0 if sx<0 else 180); L2=(PX+sx*3.2-sx*.88,y,3.15); lw=World('lp%d%d'%(i,sx),w.tin,offs[min(len(offs)-1,1+i%len(offs))],(0,0,0),(0,0,0),1,'cut','cut'); cubes([(L2,(.32,.32,.4))],plainmat('dlamp','#ffd27a',6,fog=False),lw,'dlamp').visible_shadow=False; halo(lw,[(L2,3.0)],'#ffb050',.7,1.8,.1)
    y=0; cars=[]                                                                 # the train
    for i in range(4):
        q=homecar(*CARS[i],seed=i+1,rear=i==0,sign=i==0); cars+=[(o,y) for o in noshadow(prop(w,q,.25,(PX,0,0),180,nm='car'))]; y+=7.6
    cars+=[(o,y) for o in noshadow(prop(w,engineS(),.25,(PX,0,0),180,nm='engine'))]
    for f in range(int(w.tin*FPS)-2,int(t_end*FPS)+2):
        yy=TRy(f/FPS); b=.03*sin(f*1.3)
        for o,d in cars: o.location=(PX,yy+d,b); o.keyframe_insert('location',frame=f)
    for o,_ in cars: o.hide_render=True; o.keyframe_insert('hide_render',frame=t_end*FPS)
    dayw=World('day',w.tin,t_end,(0,0,0),(0,0,0),1,'cut','cut')
    glowball(dayw,'gsun',10,3.0,'#fff0b8',3.2,(PX+7,yr+170,22),'y',None,'#ffb050'); halo(dayw,[((PX+7,yr+165,22),130)],'#ff9a50',.75,1.6,.03,near_=9)
    for i in range(9):
        x,yy,z=(-60,52,-30,34,-84,88,8,-12,66)[i],yr+(150,160,175,140,130,120,178,120,90)[i],(34,42,58,60,24,22,76,44,30)[i]; puffs(dayw,[(x,yy,z,1.7,i,1.2),(x+9,yy+1,z-1.6,1.2,i+3,1.2),(x-9,yy+1,z-1.2,1.3,i+5,1.2)],('cnA','cnB','cnC'))
    for i in range(16):                                                          # storm clouds behind him
        x,yy,z=PX-66+i*9,yr-(40+(i*37)%46),17+(i*13)%15; puffs(w,[(x,yy,z,1.35,i,-.8),(x+6,yy+2,z-2,1.0,i+2,-.8)],('nuffc','nuffc','nuffb'))
    sw=World('stormc',t_end-.40,w.tout,(0,0,0),(0,0,0),1,'cut','cut')
    for i in range(16): x,yy,z=PX-66+i*9,yr+(46+(i*37)%50),19+(i*13)%17; puffs(sw,[(x,yy,z,1.45,i,.8),(x+6,yy+2,z-2,1.1,i+2,.8)],('nuffc','nuffc','nuffb'))
    return zw
def smokeword(text,sung,out,vs,loc,rot,**k): return word(text,sung,out,vs,loc,rot,ent='pop',front='cloudblock',back='cnC',em=.75,wob=.8,style='heavy',exit='spin',**k)
# ----------------------------------------------------------------- 4. the train above the clouds
def cloudtrain(w,yc):
    """night above the clouds: she stands on the balcony of the travelling house, paper birds everywhere. The balcony door is at yc, camera at +y looking -y"""
    global NC
    r=random.Random(21); NC=yc; zc=-1.25
    noshadow(prop(w,homecar(*CARS[0],seed=1),.25,(PX,yc-1.35,zc),0,nm='car')); x,y,a=PX,yc-1.35-3.7,0.0
    for i in range(1,8):                                                         # the train bends away
        a+=rad(9.5); x+=-3.8*sin(a)*1.0; y-=3.8*cos(a); S=homecar(*CARS[i%5],seed=i+1,rear=False) if i<7 else engineS()
        noshadow(prop(w,S,.25,(x-3.3*sin(-a)*-1*0,y+3.3*cos(a)*1.0,zc),-math.degrees(a)*1.0,nm='car')); x+=-3.8*sin(a); y-=3.8*cos(a)
    it=[]; a=0.0; x,y=PX,yc+60                                                    # rails of light
    for k in range(150):
        if y<yc-5: a+=rad(9.5)*.9/7.6
        for sx in (-.85,.85): it.append(((x+sx*cos(a),y+sx*sin(a),zc-.35),(.14,.95,.10)))
        if k%2==0: it.append(((x,y,zc-.45),(2.4,.22,.08)))
        x-=.9*sin(a); y-=.9*cos(a)
    cubes(it,plainmat('lrail','#ffe6a0',3.2),w,'lightrail').visible_shadow=False
    glowball(w,'cmoon',15,2.0,'#fff2d4',1.05,(PX+24,yc-150,44),'y'); halo(w,[((PX+24,yc-146,44),110)],'#8a9cff',.5,1.6,.04,near_=9); stars(w,560,(0,yc,0),170,240,.9,8,3.2); skypic(w,'neb_violet.png',(-70,yc-160,80),130,(0,yc,0),1.0); skypic(w,'galaxy.png',(-40,yc-165,96),70,(0,yc,0),1.3)
    aurora(w,[(-120,120,yc-140,10,50,'#50c8ff','#a070ff',2.0)],.6); tl=min(w.tout,DUR)-w.tin
    for i in range(64):                                                          # sea of clouds that streams past
        x=r.uniform(-75,76); y0=yc-r.uniform(-24,130); s_=r.uniform(.8,1.7); zz=zc-7.5-r.uniform(0,5)-s_*3
        if abs(x-PX)<9: zz-=2.5
        for o in puffobj(w,i,('cdA','cdB','cdC')):
            o.visible_shadow=False; showcut(o,w); o.scale=(s_,)*3
            for t in (w.tin-.1,w.tout+.1): o.location=(x,y0+9*(t-w.tin)-10,zz); o.keyframe_insert('location',frame=t*FPS)
    for x,y,z,n,sd in ((-24,-46,-3,9,1),(30,-62,2,11,2),(-44,-86,9,12,3),(17,-34,-8,7,4),(50,-100,14,12,5)):     # floating pieces of other villages
        S={}; isl(S,0,0,0,n,'lawn','quayb',.3,1,1,1.5,sd); o_=[]
        for q in range(3): 
            K=homecar(*CARS[(sd+q)%5],seed=sd+q,rear=False); K={(int(a/2),int(b/2),int(c/2)+0):v for (a,b,c),v in K.items() if c>4}; S.update({(a+(-6+q*6),b+2+(q%2)*3,c-1):v for (a,b,c),v in K.items()}) if n>8 or q==1 else None
        for o in noshadow(prop(w,S,.62,(PX+x,yc+y,z),r.uniform(-30,30),nm='isle')): pass
    butterflies(w,(('#fff6e0','#e8d0a0'),('#ffffff','#d8c8f0')),70,(-22,24,yc-46,yc+20,-4,16),.62,171,1.2,3.2)
    fall(w,('#fff2d2','#f8e0b0'),120,(-14,15,yc-24,yc+10,-5,13),(.4,5.5,-.2),.34,.8,2.6,'petal',.7,172,2.6); orbs(w,('#ffe6a0','#b8c8ff'),50,(-12,13,yc-20,yc+6,-3,11),.06,.7,.2,7,.5,173)
    namesign(w,(PX,yc-1.35+.42,zc+3.98),.042)
    lamp(w,(PX,yc+.9,2.5),'#ffc070',90,.8); lamp(w,(PX-7,yc+3,5),'#8aa4ff',500,1.5)
# ----------------------------------------------------------------- 5. home
def dawnhome(w,yc,t0):
    """the same water at dawn. All doors are open, and a house builds itself round the two from t0. Its door is at yc-5"""
    global NC
    r=random.Random(31); NC=yc; S={}; zw=-1.1; Y=int(round(2*yc))
    causeway(S,-6,8,Y-60,Y+40); CB_(w,S); water(w,zw,-200,200,int(yc)-210,int(yc)+120,'#3a6a8c',1,.08,.12,10); probe(w,zw,PX,yc-6,75,75)
    for sx in (-.85,.85): cubes([((PX+sx,yc-5,.10),(.10,48,.16))],plainmat('rail','#d8dce8',.25,.3),w,'rail')
    P,L=doorfield(w,yc,1,lambda x,y:abs(x-PX)<10 and y>yc-14,36,5,zw+.05); halo(w,[(p-V3((0,.2,1.9)),5.0) for p in L],'#ffc060',.75,1.7,.08)
    prop(w,doorS('dor2',1,2),.24,(PX,yc-5.2,0)); halo(w,[((PX,yc-4.7,1.9),8.5)],'#ffcf70',.9,1.6,.06)
    glowball(w,'dsun2',10,2.8,'#fff4c8',3.0,(PX-22,yc-175,26),'y',None,'#ffb080'); halo(w,[((PX-22,yc-170,26),120)],'#ffb0a0',.6,1.6,.03,near_=9)
    for i in range(10):
        x,yy,z=(-70,44,-20,78,-100,20,60,-48,100,0)[i],yc-(150,160,178,140,120,172,120,165,130,178)[i],(40,52,68,28,26,84,70,20,44,40)[i]; puffs(w,[(x,yy,z,1.8,i,1.4),(x+9,yy+1,z-1.6,1.3,i+3,1.4),(x-9,yy+1,z-1.2,1.4,i+5,1.4)],('cnA','cnB','cnC'))
    H_={}; B=lambda x,y,z,b:H_.__setitem__((x,y,z),b); X=1; F_=Y-9                     # half-metre house, front wall at yc-5
    for x in range(X-17,X+18):
        for y in range(F_-14,F_):
            for z in range(0,12):
                e=x in(X-17,X+17) or y in(F_-14,F_-1)
                if e and not(abs(x-X)<=4 and y==F_-1 and z<11): B(x,y,z,'waln' if x in(X-17,X+17,X-9,X+9) and y==F_-1 or z in(0,11) else 'hcream')
    for x0 in (X-15,X-8,X+5,X+12):
        for a in range(3):
            for z in range(3,8): B(x0+a,F_-1,z,'timwin' if (a+z)%4==0 else 'waxglow')
            B(x0+a,F_,2,'terracotta'); B(x0+a,F_,3,('coralb','hedge','lemonb')[a%3])
        for z in range(3,8): B(x0-1,F_,z,'shutb'); B(x0+3,F_,z,'shutb')
    for x in range(X-19,X+20):                                                       # porch over the two
        for y in range(F_,Y+5): 
            if y>=F_ and abs(x-X)<20: B(x,y,9+(1 if y<Y-4 else 0)+(1 if y<F_+2 else 0),'roofc' if (x+y)%9 else 'roofo')
        B(x,Y+5,9,'walnc'); B(x,Y+5,8,'gilt' if x%2 else 'waln')
    for x in (X-18,X-10,X+10,X+18):
        for z in range(0,9): B(x,Y+4,z,'walnc' if z in(0,8) else 'waln')
        for z in range(1,7): B(x+(1 if x<X else -1),Y+4,z,('blos2','blos3','hedge')[(z+x)%3]) if z%2 else None
    for x in range(X-16,X+17):
        if abs(x-X)>7: B(x,Y+4,2,'waln'); (B(x,Y+4,1,'gilt'),B(x,Y+4,0,'gilt')) if x%2 else None
    for x in range(X-14,X+15):                                                       # upper floor, big round window
        for y in range(F_-13,F_-1):
            for z in range(12,24):
                if x in(X-14,X+14) or y in(F_-13,F_-2):
                    d=math.hypot(x-X,z-17.5); B(x,y,z,'walnc' if y==F_-2 and 4.6<d<5.8 else 'waxglow' if y==F_-2 and d<=4.6 else 'waln' if x in(X-14,X+14) and y==F_-2 or z==23 else 'hcream')
        if abs(x-X) in (9,10,11): [B(x,F_-2,z,'waxglow') for z in range(15,20)]; B(x,F_-1,14,('coralb','hedge','lemonb')[x%3])
    for k in range(17):
        for y in range(F_-15,F_+1):
            for sg in (-1,1): x=X+sg*(16-k); B(x,y,23+k,'roofc'); B(x,y,24+k,'roofc' if k<15 else 'gilt')
        for x in range(X-15+k,X+16-k): B(x,F_-2,23+k,'hcream' if (x+k)%6 else 'waln')
    for z in range(30,46): [B(X+8+a,F_-8+b,z,'brickh' if z<44 else 'walnc') for a in range(3) for b in range(3)]
    for sg in (-1,1): oldtree(H_,X+sg*25,Y-12,-1,11,8,'walnd',('blos1','blos2','blos3'),r,4); [H_.__setitem__((X+sg*25+a,Y-12+b,-2),'lawn') for a,b in cellround(9)]; [H_.__setitem__((X+sg*25+a,Y-12+b,-3),'quay') for a,b in cellround(8)]
    grown(w,H_,.5,(0,0,0),t0,lambda c:.95*min(1,(c[2]/20)*.62+math.hypot(c[0]-PX,c[1]-yc+4)/34)+.03*sin(c[0]*7+c[1]*3),nm='home')
    hw=World('homelight',t0+.55,w.tout,(0,0,0),(0,0,0),1,'cut','cut'); halo(hw,[((PX+x,yc-4.1,2.7),5.2) for x in (-6.7,-3.2,3.2,6.7)]+[((PX,yc-5,8.9),12)],'#ffc868',.6,1.7,.06)
    lampstring(hw,(PX-9,yc+2.4,4.0),(PX+9,yc+2.4,4.0),.55,('#ffd070','#ff9a60','#ffe8a8'),18,.18,'#ffb050')
    fall(w,('#ff9ec4','#ffd0e4','#ffffff'),420,(-13,14,yc-14,yc+8,-.8,16),(.5,.3,-.9),.18,.7,2.4,'flower',.45,181,1.6); orbs(w,('#ffe6a0','#ffc8a0'),40,(-10,11,yc-10,yc+3,.2,9),.055,.8,.4,7,.5,182)
    butterflies(w,(('#fff6e0','#e8d0a0'),),26,(-16,17,yc-26,yc+2,3,16),.55,183,1.2,3)
    return (PX,yc-5.45,8.95)
