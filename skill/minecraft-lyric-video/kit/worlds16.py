# ================= ninth set, made for Line Without a Hook: a galleon (wrecked or whole) in a storm, a captain's cabin, spring cliffs, a garden raft, a sunken clock, a giant wave. Load after worlds15.py =================
GLOWB.update({'sailc':.16,'sailb':.10,'sailx':.18,'boneb':.42,'boned':.25,'wavA':.10,'wavB':.13,'wavC':.18,'wavD':.32,'wavE':.5,'foam':.62,'corA':.32,'corB':.32,'corC':.34,'kelpb':.14,'clkd':.16,'clkn':.55,'capm':.14,'capb':.10,'lhwh':.14,'lhrd':.14,'runA':.06,'hulr':.05,'medA':.04,'medB':.06})
def seablocks(w,z,box_,cell,amp,cols,seed=1,k=.30,speed=1.35,h=3.0,skip=None,foam=True,calm=None,rough=.22,em=.05):
    """a sea of big blocks that rise and fall like waves, white foam on the crests. calm = (second, second, how much is left)"""
    rr=random.Random(seed); x0,x1,y0,y1=box_
    def grp(fo_):
        g=NT('sea%d%s%d'%(fo_,w.name,seed)); ce=g.at('c','FLOAT_VECTOR'); c=g.sep(ce); r=g.sep(g.at('r','FLOAT_VECTOR')); T=g.mul(g.T,speed)
        q=g.add(g.add(g.sin(g.add(g.mul(c[0],k),T)),g.mul(.8,g.sin(g.add(g.add(g.mul(c[1],k*.83),g.mul(c[0],k*.35)),g.mul(T,-1.25))))),g.add(g.mul(.45,g.sin(g.add(g.mul(g.add(c[0],c[1]),k*1.9),g.mul(T,1.9)))),g.mul(.5,g.m('SUBTRACT',r[0],.5))))
        a=amp if calm is None else g.mul(amp,g.add(calm[2],g.mul(1-calm[2],g.m('SUBTRACT',1,g.ramp(g.T,calm[0],calm[1]))))); dz=g.mul(q,a)
        if fo_: return g.end(g.v('ADD',g.v('ADD',ce,g.xyz(0,0,dz)),g.v('SCALE',g.P,g.ramp(g.mul(q,g.mul(a,1/amp)),.75,1.9))))
        return g.end(g.v('ADD',g.v('ADD',ce,g.xyz(0,0,dz)),g.P))
    it=[];fo=[]
    for i in range(int((x1-x0)/cell)):
        for j in range(int((y1-y0)/cell)):
            x,y=x0+(i+.5)*cell,y0+(j+.5)*cell
            if skip and skip(x,y): continue
            r_=(rr.random(),rr.random(),rr.random()); it.append(((x,y,z),r_,[([(p[0],p[1],p[2]-h/2) for p in q],int(r_[1]*len(cols))) for q,_ in boxq(cell*1.002,h)[1:]]))
            if foam: fo.append(((x,y,z+.06),r_,[([(p[0]+a*cell,p[1]+b*cell,p[2]) for p in q],0) for a,b,s_ in ((rr.uniform(-.2,.2),rr.uniform(-.2,.2),rr.uniform(.35,.8)),(rr.uniform(-.38,.38),rr.uniform(-.38,.38),.22)) for q,_ in boxq(cell*s_,.16)]))
    mod(fxmesh('sea',it,[plainmat('sea'+c,c,em,rough) for c in cols],w),grp(0))
    if foam: mod(fxmesh('seafoam',fo,[plainmat('seaf','#eaf8ff',.45)],w),grp(1))
def rockS(R,h,seed,cs=('rokA','rokB','rokA')):
    S={}
    for a in range(-R-1,R+2):
        for b in range(-R-1,R+2):
            d=math.hypot(a,b)/R; k=int(h*max(0,1-d**1.5)*(.72+.9*abs(noise.noise(V3((a*.23,b*.23,seed*3.7)))))+1.4*noise.noise(V3((a*.6,b*.6,seed))))
            for z in range(max(0,k-5),k): S[(a,b,z)]=cs[int((noise.noise(V3((a*.3,b*.3,z*.4+seed)))+1)*1.49)%3]
    return S
def hullw(y): return 8.4 if -24<=y<=4 else 8.4*math.sqrt(max(0,1-((y-4)/19.0)**2)) if y>4 else 8.4-(-24-y)*.35
def _hx(y,k): return int(round(hullw(y)*max(0,1-(k/13.0)**2.4)))
def shipS(broken,r):
    """half-size blocks, deck top at z=0, bow to +y, middle between cells -1 and 0. (hull and all on it, the broken bow)"""
    S={};Q={}; ins=lambda a,y,k:0<=k<12 and -30<=y<23 and -_hx(y,k)<=a<_hx(y,k); YB=lambda a,k:int(0+3.2*noise.noise(V3((a*.45,k*.5,2.2)))-k*.25+(1 if abs(a+.5)<3 and k==0 else 0)) if broken else 99
    for y in range(-30,23):
        for k in range(12):
            X=_hx(y,k)
            for a in range(-X,X):
                sh_=k in(0,) or not all(ins(a+d,y+e,k+f) for d,e,f in ((1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1)))
                if not sh_ and not(k==6 and broken and -12<y): continue
                b='deck' if k==0 and abs(a+.5)<X-1 else 'hulr' if k in(1,2) else 'gilt' if k==3 and abs(a+.5)>X-1.6 else 'winlitA' if k==5 and y%5==0 and abs(a+.5)>X-1.6 and -28<y<14 else 'hulr' if k==9 else 'hulk'
                if broken and k>3 and b=='hulk' and noise.noise(V3((a*.2,y*.24,k*.33+5)))>.24: continue
                yb=YB(a,k)
                if y<=yb: S[(a,y,-1-k)]=b
                elif y>yb+3: Q[(a,y,-1-k)]=b
        X=_hx(y,0)
        if -13<=y and X>1:
            for a in(-X,X-1):
                D=S if y<=YB(a,0) else Q if y>YB(a,0)+3 else None
                if D is None or (broken and r.random()<.3): continue
                D[(a,y,1)]='hulr'
                if y%3==0: D[(a,y,0)]=D[(a,y,2)]='gilt' if y%6==0 else 'walnd'
    # stern castle: two floors, lit windows, big lanterns
    for y in range(-30,-13):
        X=_hx(y,0)
        for a in range(-X,X):
            for z in range(0,8):
                if y in(-30,-14) or a in(-X,X-1):
                    u=abs(a+.5); d=y==-14 and u<2 and z<5; wi=2<=z<=5 and ((y==-14 and 3<u<6) or (y!=-14 and y%4 in(1,2)))
                    S[(a,y,z)]='walnc' if d else 'winlitA' if wi else 'gilt' if z in(1,6) else 'hulk' if (a+y)%5 else 'hbwood'
            S[(a,y,7)]='deck'
            if y in(-14,-30) or a in(-X,X-1): S[(a,y,9)]='hulr'; (S.__setitem__((a,y,8),'gilt') if (a+y)%3==0 else None)
    for y in range(-30,-22):
        X=_hx(y,0)-1
        for a in range(-X,X):
            for z in range(8,13):
                if y in(-30,-23) or a in(-X,X-1): S[(a,y,z)]='winlitA' if 9<=z<=11 and (a if y in(-23,-30) else y)%3 else 'hbwood'
            S[(a,y,13)]='hulr'
    for a in(-5,-1,4):
        for z in range(10): S[(a,-14 if a+1 else -23,(10 if a+1 else 14)+z//3)]='gilt'
        S[(a,-14 if a+1 else -23,14 if a+1 else 18)]='lampbox'; S[(a,-14 if a+1 else -23,13 if a+1 else 17)]='lampbox'
    for i in range(20):                                                                                 # the ship's wheel on the upper deck
        t=i/20*tau; S[(int(round(-.5+2.4*cos(t))),-15,int(round(11.5+2.4*sin(t))))]='gilt' if i%2 else 'waln'
    def mast(y,h,b='spruce_log'):
        for z in range(0,h): [S.__setitem__((a,y+e,z),b if z%9 else 'gilt') for a in(-1,0) for e in((0,-1) if z<h*.6 else (0,))]
    def yard(y,z,L): [S.__setitem__((a,y+1,z),'waln') for a in range(-L,L)]
    def sail(y,z0,z1,L0,L1,seed,keep=99):
        for z in range(z0,z1):
            u=(z-z0)/(z1-z0); L=int(round(lerp(L0,L1,u))); 
            for a in range(-L,L):
                e=y+2+int(round(2.6*sin(pi*u)*(1-((a+.5)/L)**2*.7))); b='sailx' if not broken and (abs(a+.5)<1.2 or abs(abs(a+.5)-L*.62)<1) else 'sailc' if (a*3+z)%7 else 'sailb'
                if broken and z<z0+keep and noise.noise(V3((a*.23,z*.21,seed)))>.05 : continue
                if broken and u<.13 and noise.noise(V3((a*.5,1,seed)))+.25>u*3: continue
                S[(a,e,z)]=b
    mast(-10,40); yard(-10,21,12); yard(-10,34,8); sail(-10,5 if broken else 7,21,11,11,3,3); sail(-10,22,34,10,7,8,99)
    if not broken: mast(-23,30); yard(-23,26,7); sail(-23,17,26,7,6,1)
    for a in range(-2,2): S[(a,-10,31)]=S[(a,-11,31)]='walnd'
    for i in range(7): S[(0,-10-i,40-(i%3==2))]=S[(0,-10-i,41-(i%3==2))]='sailx'                         # flag
    r2=random.Random(5)                                                                                  # things on deck
    for (a,y) in ((-7,-9),(-6,-9),(-7,-8),(5,-10),(6,-10),(6,-6),(-7,-3)):
        for e in(0,1):
            for f in(0,1): [S.__setitem__((a+e*0,y+f*0,z),'barrel' if (a+y)%2 else 'spruce_planks') for z in range(1 if y>-8 else 2)]
    if not broken:
        for i in range(14): [S.__setitem__((a,21+i,-1+i//3+e),'waln' if e==0 else 'gilt') for a in(-1,0) for e in((0,1) if i%4==0 else (0,))]   # bowsprit
        for z in range(-6,0): S[(-1,23-abs(z+3)//2,z)]=S[(0,23-abs(z+3)//2,z)]='giltcarv'
    return S,Q
def rigging(w,broken=False,bow=True):
    """ropes from the mast top to the rails, rope ladders, lamps on strings"""
    it=[]
    def rope_(a,b,th=.05,sag=0):
        a,b=V3(a),V3(b); n=max(4,int((b-a).length/.45))
        for i in range(n): u=(i+.5)/n; p=a.lerp(b,u); it.append(((p.x,p.y,p.z-sag*4*u*(1-u)),(max(th,abs(b.x-a.x)/n*1.2),max(th,abs(b.y-a.y)/n*1.2),max(th,abs(b.z-a.z)/n*1.2))))
    top=(PX,-4.9,19.5)
    for sg in(-1,1):
        for j in range(4):
            if broken and (j+sg)%3==0: rope_((PX+sg*.4,-4.8,15),(PX+sg*(2.2+j*.4),-3.6+j*.3,3.2+j),.05,-.5); continue
            rope_((PX+sg*.3,-4.8,15.2),(PX+sg*4.1,-7.2+j*.8,.9))
        for k in range(9): u=k/10; rope_((PX+sg*lerp(4.1,.9,u),lerp(-7.2,-5.2,u),.9+14*u),(PX+sg*lerp(4.1,.9,u),lerp(-4.8,-4.9,u),.9+14*u),.04) if not broken or k%3 else None
        rope_((PX+sg*5.9,-4.4,10.6),(PX+sg*4.1,-9,1.2),.04,.6)
    if bow: rope_(top,(PX,16.5,2.4),.05,1.4)
    rope_(top,(PX,-14.6,9.2),.05,1.2); o=cubes(it,plainmat('rope','#c8a878',.12),w,'rigging'); o.visible_shadow=False
def lighthouse(w,x,y,z,R=5,h=34):
    """striped tower on a rock (half-size blocks, bottom at z). Gives the place of the lamp"""
    S={}
    for k in range(h):
        q=R*(1-.32*k/h)
        for a,b in cellround(q):
            if math.hypot(a,b)>q-1.5 or k==h-1: S[(a,b,k)]='winlitA' if b>q-1.6 and abs(a)<1 and k%8==4 else 'lhrd' if (k//6)%2 else 'lhwh'
    for a,b in cellround(R+1.2): S[(a,b,h)]='gilt' if math.hypot(a,b)>R else 'hulk'; (S.__setitem__((a,b,h+1),'gilt') if math.hypot(a,b)>R+.2 and (a+b)%2 else None)
    for k in range(h+1,h+7):
        for a,b in cellround(2.6): S[(a,b,k)]='lampbox' if math.hypot(a,b)<2.3 else 'brass'
    for i,q in enumerate((4.2,3.4,2.4,1.4,.5,.5)): [S.__setitem__((a,b,h+7+i),'lhrd' if i<4 else 'gilt') for a,b in cellround(q)]
    noshadow(multi('lhouse',[(S,.5,TR(x,y,z)),(rockS(16,13,4),.7,TR(x,y,z-6.6)),(rockS(9,8,6),.7,TR(x+9,y+3,z-7)),(rockS(8,9,9),.7,TR(x-9,y+4,z-7))],w)); L=V3((x,y,z+(h+4)*.5)); halo(w,[(tuple(L+V3((0,2.4,0))),15)],'#ffd070',.95,1.6,.10,near_=5); return L
def seabeam(w,L,per=5.2,len_=95,wd=11,col='#ffe0a0',k=.42):
    """the light of the lighthouse, two beams that go round and round"""
    m=halomat(col,k,1.3); g=NT('beam'+w.name); r=g.sep(g.at('r','FLOAT_VECTOR')); l=g.sep(g.P); a=g.add(g.mul(g.T,tau/per),g.mul(r[0],pi)); p=g.xyz(g.m('SUBTRACT',g.mul(l[1],g.cos(a)),g.mul(l[0],g.sin(a))),g.add(g.mul(l[1],g.sin(a)),g.mul(l[0],g.cos(a))),l[2])
    G_=g.end(g.v('ADD',g.at('c','FLOAT_VECTOR'),p)); it=[]
    for i in(0,1):
        for e in(0,1): v=lambda x,y:(x,y,0) if e else (0,y,x); it.append((tuple(L),(i,0,0),[([v(-wd,-len_),v(wd,-len_),v(wd*.6,len_),v(-wd*.6,len_)],0)]))
    o=mod(fxmesh('seabeam',it,[m],w,True),G_); return o
def stormsky(w,seed=3,cols=('#33476e','#23345a','#1a2648'),z=30,em=.16,n=26):
    """low heavy clouds in layers"""
    rr=random.Random(seed)
    for c in cols:
        it=[]
        for _ in range(n):
            x,y=PX+rr.uniform(-90,90),rr.uniform(-130,60); zz=z+rr.uniform(-4,12)
            for _ in range(5): it.append(((x+rr.uniform(-11,11),y+rr.uniform(-6,6),zz+rr.uniform(-1.4,1.4)),(rr.randint(3,8)*2,rr.randint(2,5)*2,rr.randint(1,2)*1.6)))
        o=cubes(it,plainmat('storm'+c,c,em,1),w,'storm'); o.visible_shadow=False
def stormrain(w,box_,n=1500,v=(-3.0,-1.0,-17),c='#a8c8f0',seed=9,calm=None): fall(w,(c,),n,box_,v,.055,.02,.2,'box',.5,seed,1.0)
def wreck(w):
    """broken galleon on the rocks at night. He sits on the broken edge at (PX,.2). Gives the lighthouse lamp"""
    r=random.Random(2); S,Q=shipS(True,r); M=TR(PX+.25,0,0); noshadow(multi('bow',[(Q,.5,TR(PX+1.0,6.2,-6.6)@RX(rad(-26))@RY(rad(13))@TR(-.25,-3.2,2.4))],w)); multi('ship',[(S,.5,M)],w); rigging(w,True,False)
    ZW=-4.7; seablocks(w,ZW,(PX-62,PX+62,-96,40),2.0,.52,('#123a66','#17477a','#0e2f58','#1b558c'),1,skip=lambda x,y:abs(x-PX)<3.2 and -13<y<-1)
    RK=[rockS(R,h,i) for i,(R,h) in enumerate(((9,16),(7,10),(11,13),(5,12)))]; P=[]
    for i,(x,y,k,s_) in enumerate(((-7.2,-4,0,.5),(3.5,-21,2,.5),(-6.4,-15,1,.55),(5.6,1.6,3,.5),(-5.2,5.5,3,.5),(8,8,0,.5),(-10,10,2,.55),(3.2,3.4,1,.42),(-14,-10,2,.7),(16,-20,0,.8),(-20,2,1,.7),(-1.6,2.8,1,.36),(13,-2,1,.6),(-26,-26,0,1.1),(28,-34,2,1.2),(1,13,2,.5))): P.append((RK[k],s_,TR(PX+x,y,ZW-1.6)@RZ(i*1.3)))
    multi('rocks',P,w); PL_={(a,0,0):'deck' for a in range(-5,6)}; PL_.update({(a,1,0):'deck' for a in range(-4,6)}); CR={(a,b,z):'spruce_planks' if (a+b+z)%2 else 'waln' for a in range(4) for b in range(4) for z in range(4) if a in(0,3) or b in(0,3) or z==3}; D=[]
    for i in range(26): x,y=r.uniform(-13,13),r.uniform(-9,16); D.append(((PL_,CR)[i%5==0],.3,TR(PX+x+(5 if x>0 else -5),y,ZW+.5)@RZ(r.random()*6)@RX(r.uniform(-.2,.2))))
    multi('debris',D,w); L=lighthouse(w,PX-11,-46,-1.2); seabeam(w,L); stormsky(w)
    lampstring(w,(PX-4.0,-6.8,3.6),(PX+4.0,-6.8,3.6),.7,('#ffc860','#ff9a4a','#ffe0a0'),11,.15,'#ffb050'); hl=[((PX-2.2,-6.6,2.0),3.4),((PX+2.3,-6.6,2.0),3.4),((PX,-6.6,1.6),3),((PX-2.2,-6.4,6.6),3.0),((PX+2.4,-6.4,6.6),3.0)]; halo(w,hl,'#ffb050',.5,1.8,.10)
    stormrain(w,(PX-9,PX+9,-12,6,-5,12)); splash(w,120,(PX-4,PX+4,-6,.2),.03); fall(w,('#e8f6ff','#a8d8f0'),200,(PX-7,PX+7,-3,5,-4.6,1.8),(-1.2,-.6,2.6),.08,.6,1,'box',.5,12,1.4)
    lamp(w,(PX-1.9,-2.4,2.6),'#ffb050',170,.5); lamp(w,(PX+2.6,-5.4,2.4),'#ff9a4a',140,.5); lamp(w,(PX,-3.6,6.6),'#ffe0b0',170,1); lamp(w,(PX+1.4,2.8,2.2),'#a8c8ff',70,1); lamp(w,(PX+12,-3,2.5),'#7aa0ff',900,1.5); lamp(w,(PX,-2.5,-2.2),'#ff9a40',160,.5)
    for t,a,b in ((2.62,(PX-26,-70,34),(PX-30,-74,-3)),(4.27,(PX+20,-80,34),(PX+14,-84,-3))): bolt(t,t+.16,a,b,'#cfe4ff',.5,int(t*7),12,.07,10); flashlamp((PX+8,6,16),'#bcd4ff',[(t-.02,0),(t,5200),(t+.07,800),(t+.10,4200),(t+.24,0)],2)
    return L
# ----------------------------------------------------------------- 2. the captain's cabin
def tableS():
    S={}
    for a,b in cellround(8.4):
        S[(a,b,14)]='capr' if math.hypot(a,b)<7.6 else 'gilt'
        if math.hypot(a,b)>7.5: [S.__setitem__((a,b,14-k),'capr' if k<3 else 'gilt') for k in range(1,4 if (a+b)%2 else 3)]
    for z in range(14): [S.__setitem__((a,b,z),'waln' if z%5 else 'gilt') for a,b in cellround(3.2 if z<2 else 1.4)]
    return S
def seatS():
    """chair that looks to -y (its back is on +y)"""
    S={(a,b,8):'curt' if abs(a)<4 and abs(b)<4 else 'waln' for a in range(-4,5) for b in range(-4,5)}
    for a in(-4,4):
        for b in(-4,4): [S.__setitem__((a,b,z),'waln') for z in range(8)]
        [S.__setitem__((a,4,z),'gilt' if z in(14,21) else 'waln') for z in range(9,22)]
    for a in range(-3,4): [S.__setitem__((a,4,z),'curt' if 11<z<19 else 'waln') for z in(10,12,13,14,15,16,17,18,20)]
    return S
def painting(w,loc,px=.075):
    """picture of a mountain lake with a sun. Looks to +y. Gives the place of the sun"""
    by={}; W_,H=34,30
    def col(x,z):
        if (x-9)**2+(z-22)**2<=11: return '#fff4c0'
        if (x-9)**2+(z-22)**2<=22: return '#ffe08a'
        h=12+6*abs(sin(x*.23+.6))+3*abs(sin(x*.61))
        if z<7: return '#7ad0f0' if (x+z*3)%7 else '#d8f6ff'
        if z<9: return '#6cc858' if x%3 else '#ff9ec4'
        if z<h: return '#ffffff' if z>h-2.4 and z>13 else '#7a9ad8' if x%4 else '#6a88c8'
        return ['#ffe0c8','#ffd0c8','#d8c8f0','#a8c4f8','#8ab4f8'][min(4,int((z-9)/4.6))]
    for x in range(W_):
        for z in range(H): by.setdefault(col(x,z),[]).append((((x-W_/2+.5)*px,0,(z-H/2+.5)*px),(px*1.01,px,px*1.01)))
    for (x,z) in ((22,9),(22,10),(22,11),(24,9),(24,10),(24,11)): by.setdefault('#2a3a6c' if x==22 else '#e8485c',[]).append((((x-W_/2+.5)*px,px,(z-H/2+.5)*px),(px,px,px)))
    for c,it in by.items(): o=cubes(it,plainmat('pt'+c,c,.55),w,'paint'); o.location=loc; o.visible_shadow=False
    F_={(a,0,b):'giltcarv' if (a+b)%2 else 'gilt' for a in range(-13,14) for b in range(-12,13) if abs(a)>11 or abs(b)>10}; prop(w,F_,.115,(loc[0],loc[1]+.02,loc[2]-.06),0,.1,'frame'); return V3(loc)+V3(((9.5-W_/2)*px,px/2,(22.5-H/2)*px))
def cabin(w):
    """captain's cabin at night: big window wall over the sea, books, maps, lamps, a table for two in the middle (PX,-1.2). Quarter-size blocks. Gives (candle flame, sun of the painting)"""
    r=random.Random(4); S={}; X0,X1,Y0,Z1=-14,18,-20,19
    for x in range(X0,X1):
        for y in range(Y0,20): S[(x,y,-1)]='parq' if not(-4<=x-2<=3 and 0) else 'parq'; (S.__setitem__((x,y,Z1),'hbwood' if (y%6) else 'hulk') if y<8 else None)
        for z in range(0,Z1):
            u=abs(x+.5-2); wi=7<u<14.5 and 4<=z<=15 and not(z==15 and (u>13.5 or u<8)); S[(x,Y0,z)]='gilt' if wi and (u in(7.5,13.5) or z in(4,)) else ('winB' if 0 else 'timwin') if False else ('nightjalil' if wi and (int(u)%3==0 or z%4==0) else None) if wi else 'hbcarv' if z<4 and x%2==0 else 'giltcarv' if z in(3,17) else 'capm' if u<7 and 0 else 'hbwood'
            if S[(x,Y0,z)] is None: del S[(x,Y0,z)]
    for y in range(Y0,20):
        for z in range(0,Z1):
            for x in(X0,X1-1):
                b='hbcarv' if z<4 else 'giltcarv' if z in(4,17) else 'hbwood'
                if x==X0 and 5<=z<=16 and y%9!=0: b='waln' if z%4==0 else None; (S.__setitem__((x-1,y,z),'capb') if b is None else None)
                if x==X1-1 and 6<=z<=15 and -15<y<-3: b='capm' if 7<=z<=14 and -14<y<-4 else 'gilt'
                if b: S[(x,y,z)]=b
    for y in range(Y0,20,6): [S.__setitem__((x,y,Z1-1-(abs(x-1.5)>13)),'waln') for x in range(X0,X1)]
    CB_(w,S,.25); prop(w,{(a,b,0):'capr' for a in range(-12,13) for b in range(-8,9)},.25,(PX,-1.0,0),nm='rug'); prop(w,tableS(),.055,(PX,-1.25,0),nm='tab'); prop(w,seatS(),.055,(PX-1.02,-1.42,0),128,nm='c1'); prop(w,seatS(),.055,(PX+1.02,-1.42,0),-128,nm='c2')
    PLT={(a,b,0):'shine' if math.hypot(a,b)<2.4 else 'gilt' for a,b in cellround(3.3)}; CUP={(a,b,z):'gilt' for z in range(5) for a,b in cellround(1.2 if z in(0,) or z>2 else .4)}; TT=.815
    multi('dish',[(PLT,.045,TR(PX-.27,-1.18,TT)),(PLT,.045,TR(PX+.27,-1.18,TT)),(CUP,.034,TR(PX-.30,-1.46,TT)),(CUP,.034,TR(PX+.30,-1.46,TT))],w)
    C1={}; wk=[]
    for a,b,h in ((0,0,9),(5,2,6),(-5,2,5)): wk.append(candle(C1,a,b,0,1.6,h,r=r))
    prop(w,C1,.030,(PX,-1.42,TT),nm='cand'); FL=[((PX+(q[0]-.5)*.03,-1.42+(q[1]-.5)*.03,TT+q[2]*.03+.02),.26 if i==0 else .2) for i,q in enumerate(wk)]; flames(w,FL,3,hk=.5)
    RSE={(0,0,z):'hedge' for z in range(9)}; RSE.update({(a,b,9+z):'thr' if (a+b+z)%3 else 'curtd' for z in range(4) for a,b in cellround(1.6 if z in(1,2) else 1)}); VS={(a,b,z):'bluedome' if z%3 else 'gilt' for z in range(6) for a,b in cellround(1.8 if 1<z<4 else 1.1)}
    multi('vase',[(VS,.03,TR(PX+.0,-1.02,TT)),(RSE,.026,TR(PX,-1.02,TT+.1))],w)
    fl=[]; CH={}; chandelier(w,CH,0,0,0,7,'brass',8,3,.09,fl); obs=prop(w,CH,.09,(0,0,0),nm='chand'); e=empty('chand'); kid(obs,e); [setattr(o,'location',(0,0,-1.1)) for o in obs]
    for f in range(int(w.tin*FPS)-1,int(w.tout*FPS)+2): t=f/FPS; e.location=(PX,-2.4,4.75); e.rotation_euler=(rad(7*sin(t*1.9)),rad(11*sin(t*1.5+.6)),0); e.keyframe_insert('location',frame=f); e.keyframe_insert('rotation_euler',frame=f)
    hh=flames(w,[((q[0],q[1],q[2]-1.1),.36) for q,_ in fl],9,hk=.45); hh=[o for o in bpy.data.objects if 0]
    GLB={}                                                                                                    # globe, trunk, map rolls, boxes
    for a in range(-6,7):
        for b in range(-6,7):
            for c in range(-6,7):
                if 25<a*a+b*b+c*c<=40: GLB[(a,b,c+14)]='land' if noise.noise(V3((a*.24,b*.24,c*.24+3)))>.04 else 'ocean'
    for z in range(8): [GLB.__setitem__((a,b,z),'gilt') for a,b in cellround(4.2 if z<1 else .8)]
    prop(w,GLB,.05,(PX+2.55,-3.4,0),nm='globe'); B,L_=sandook(18,11,8); prop(w,B,.065,(PX-2.5,-3.9,0),nm='trk'); prop(w,L_,.065,(PX-2.5,-3.9,.52),nm='trkl')
    HL=[(PX-2.6,-2.6,3.1),(PX+2.7,-2.2,3.2),(PX-2.9,.6,3.0),(PX+3.0,.8,3.0)]; LT={(a,b,z):'brass' if z in(0,6) or (abs(a)==2 and abs(b)==2) else 'lampbox' for a in range(-2,3) for b in range(-2,3) for z in range(7) if abs(a)==2 or abs(b)==2 or z in(0,6)}; LT.update({(0,0,z):'brass' for z in range(7,20)})
    multi('lant',[(LT,.05,TR(*p)) for p in HL],w); halo(w,[((p[0],p[1]+.1,p[2]+.15),1.5) for p in HL],'#ffb050',.55,1.8,.12)
    sun=painting(w,(PX,-4.68,2.95)); seablocks(w,-3.2,(PX-60,PX+60,-120,-6),3.0,1.2,('#17477a','#1c5590','#123a66'),4,k=.16); stormsky(w,5,('#4a5f94','#33476e','#23345a'),16,.22,18); fall(w,('#a8c8f0',),500,(PX-5,PX+5,-9,-5.3,0,6),(-2,0,-15),.05,.02,.2,'box',.5,6,1.0)
    lamp(w,(PX,-1.1,1.75),'#ffb860',36,.25,True); lamp(w,(PX-2.2,-2.0,2.9),'#ff9a4a',70,.4); lamp(w,(PX+2.3,-1.8,2.9),'#ffb050',70,.4); lamp(w,(PX,-3.9,1.2),'#7aa8ff',60,.6); lamp(w,(PX,-3.6,4.0),'#ffe0b0',55,.4)
    for t in (6.48,8.38): bolt(t,t+.14,(PX+7,-60,26),(PX+4,-64,-3),'#cfe4ff',.35,int(t*7),12,.07,10); bolt(t+.03,t+.16,(PX-9,-66,26),(PX-7,-62,-3),'#cfe4ff',.3,int(t*9),12,.07,10); flashlamp((PX,-7,3),'#bcd4ff',[(t-.02,0),(t,1500),(t+.07,200),(t+.10,1100),(t+.24,0)],1.5)
    return V3(FL[0][0])+V3((0,0,.10)),sun
# ----------------------------------------------------------------- 3. spring cliffs and the lake
def cliffwall(w,x0,x1,yf,h,seed,step=17):
    """1 m blocks: high layered rock wall that looks to +y, with grass ledges"""
    W={}
    for x in range(x0,x1):
        for z in range(-3,h+int(7*noise.noise(V3((x*.14,seed,0))))):
            f=yf(x)-int(3.2*(noise.noise(V3((x*.13,z*.11,seed)))+.6*noise.noise(V3((x*.3,z*.27,seed+4)))))-((z+int(3*noise.noise(V3((x*.1,3,seed)))))//step)*2
            b=('clfA','clfB','clfA','clfC','clfB','clfA','clfB')[((z+int(2.2*noise.noise(V3((x*.09,z*.05,seed+9)))))//3)%7]
            for k in range(3): W[(x,f-k,z)]=b
            W.setdefault((x,f,z),b)
    for (x,y,z) in list(W):
        if (x,y,z+1) not in W: W[(x,y,z)]='medB' if (x+y+z)%3 else 'medA'
    noshadow(emit(w,W,1,(0,0,0),near=nof,nm='cliff')); return W
def skyisle(r,n,kind):
    I={}; isl(I,0,0,0,n,'medB' if r.random()<.5 else 'medA',('clfA','clfB','clfC')[r.randint(0,2)],k=.2,deep=1.5,seed=r.random()*50); oldtree(I,0,0,0,int(n*1.1)+2,max(4,int(n*.95)),'dkbark',kind,r,4); return I
def valley(w,wf=8.5):
    """spring valley: rock walls 60 m high, a waterfall into a lake, sky islands, wisteria. Meadow round (PX,0), lake to -y. Gives the sun"""
    r=random.Random(21); W=w.W; sun=V3((PX-32,-150,62)); glowball(w,'vsun',13,.85,'#fff0b4',2.6,tuple(sun),'y',None,'#ffd070'); halo(w,[(tuple(sun+V3((0,1,0))),74)],'#ffe0a0',.7,1.5,.04,near_=9)
    shore=lambda x:-2.4+1.2*sin(x*.35)+1.6*nz(x,0,.21,4)
    for x in range(-22,24):
        for y in range(-9,24):
            if y>shore(x)-.2: h=0 if math.hypot(x,y)<9 else int(2.4*max(0,nz(x,y,.13,9)+.15)*min(1,(math.hypot(x,y)-9)/6)); [W.__setitem__((x,y,z),'medA' if (x*3+y*5)%7 else 'medB') if z==h-1 else W.__setitem__((x,y,z),'dirt') for z in range(h-3,h)]
            elif y>shore(x)-1.6: W[(x,y,-2)]='sand'
    fw=['tulip','poppy','daisy','cornflower','dandelion','lavender','tall_grass','tall_grass']
    for (x,y,z),b in list(W.items()):
        if b in('medA','medB') and r.random()<.42 and not(abs(x-.5)<2.6 and -3<y<4.5): W[(x,y,z+1)]=r.choice(fw)
    emit(w,near=nof); water(w,-.62,-60,60,-60,1,'#2a86b8',1,.05,.12,6); probe(w,-.62,PX,-14,26,18); cliffwall(w,4,34,lambda x:-15-int((x-4)*.22),64,2); cliffwall(w,-36,-9,lambda x:-21+int((x+36)*.05),44,7); cliffwall(w,-16,-11,lambda x:-10+(x+11),13,5,6)
    X=PX+wf; Yw=-13.6; wfall(w,X,Yw,62,63,3.4,5); wfall(w,X+4.6,Yw-1.4,46,47,1.6,6); wfall(w,PX-13.5,-17.2,42,43,1.8,8); smoke(w,[(X+q,Yw+1.4,-.4) for q in(-1.4,0,1.4)],'#eafaff')
    K=[('wist1','wist2','wist1'),('blos1','blos3','blos2'),('blos3','blos4','blos1'),('lime_leaves','lime_leaves','lime_leaves')]; IS=[skyisle(r,n,k) for n,k in ((9,K[0]),(7,K[1]),(11,K[2]),(6,K[3]))]; P=[]
    for i,(x,y,z,k,s_) in enumerate(((-7,-12,50,0,.5),(-12,-20,34,2,.55),(-5.5,-9,22,1,.45),(5.2,-8.5,38,3,.4),(-17,-32,54,1,.8),(-9,-17,12,3,.5),(3,-26,58,2,.6),(-24,-46,30,2,1.0),(-4,-40,44,0,.9),(4.6,-7.5,14,1,.4),(-3.8,-7,56,3,.35),(-6,-10,33,2,.38))): P.append((IS[k],s_,TR(PX+x,y,z)@RZ(i*2.1)))
    noshadow(multi('isles',P,w))
    for i,(x,y,z) in enumerate(((-7,-12,48),(-12,-20,32),(-9,-17,10.5))): wfall(w,PX+x+1.5,y+1.6,z,9,.7,20+i)
    T_=[]; r2=random.Random(6); A={};oldtree(A,0,0,0,13,10,'dkbark',('wist1','wist2','wist1'),r2,6,('wist1','wist2')); C_={};oldtree(C_,0,0,0,11,9,'dkbark',('blos1','blos3','blos2'),r2,6,('blos3','blos1')); G={};oldtree(G,0,0,0,14,9,'dkbark',('lime_leaves','lime_leaves'),r2,6,('lime_leaves',))
    for S_,x,y,s_ in ((A,-4.9,-1.7,.33),(C_,5.2,-1.4,.33),(G,-7.2,2.0,.36),(A,8.2,1.2,.36),(C_,-9.5,-7,.4),(G,8.4,-5.4,.34),(C_,-11,5,.4),(A,12,6,.4)): T_.append((S_,s_,TR(PX+x,y,-.05)@RZ(x)))
    multi('vtrees',T_,w); LP={(a,b,0):'lpad' if (a*2+b)%5 else 'shgrass' for a,b in cellround(4.4) if not(b>0 and abs(a)<b*.4)}; LF={}
    for q,h in ((3.0,0),(2.0,1),(1.0,2)): LF.update({(a,b,h+1):('lota','lotb','lotc')[h] for a,b in cellround(q) if math.hypot(a,b)>q-1.3})
    LF[(0,0,2)]='sunf'; Q=[]
    for i in range(60):
        x,y=r.uniform(-13,13),r.uniform(-15,-4.2)
        if abs(x)<2.8 and y>-9: continue
        Q.append((LP,.16,TR(PX+x,y,-.60)@RZ(r.random()*6))); (Q.append((LF,.13,TR(PX+x,y,-.56))) if r.random()<.5 else None)
    noshadow(multi('vpads',Q,w)); ST=rockS(6,5,11,('clfC','clfB','rokC')); multi('vrock',[(ST,.17,TR(PX+.95,-1.32,-.10)),(ST,.24,TR(PX-3.4,-2.5,-.5)),(ST,.3,TR(PX+3.6,-2.9,-.6)),(ST,.2,TR(PX+2.4,-2.6,-.6)),(ST,.16,TR(PX-2.2,-2.9,-.6))],w)
    MT={}
    for x in range(-44,45):
        for y in range(0,12):
            h=int(14*max(0,1-abs(y-5)/8)*(.45+.9*abs(noise.noise(V3((x*.085,y*.06,23.3)))+.42*noise.noise(V3((x*.26,y*.2,7))))))
            for z in range(max(0,h-3),h+1): MT[(x,y,z)]='snowm' if z>4+3*noise.noise(V3((x*.3,y*.3,1))) else 'rockm' if (x+z)%3 else 'rockn'
    emit(w,MT,3.4,(PX,-150,-6),near=nof,nm='vmt'); rr=random.Random(6)
    for i in range(26): puffs(w,[(PX+rr.uniform(-60,60),-34-rr.uniform(0,70),rr.uniform(8,76),rr.uniform(.5,1.2),i,.7)])
    fall(w,('#c8a8ff','#ffc0dc','#ffffff'),260,(PX-7,PX+8,-9,4,-.4,9),(.5,.2,-.8),.15,.6,2.2,'flower',.4,71,1.4); fall(w,('#ffc0dc','#e8d4ff'),260,(PX-9,PX+9,-9,3,9,64),(.4,.2,1.2),.2,.8,2.6,'petal',.4,72,1.6); butterflies(w,(('#ffffff','#a878ff'),('#ffe08a','#ff8a3a')),16,(PX-5,PX+6,-5,1.5,.6,4),.24,73,1.1,1.6)
    lamp(w,(PX+1.6,1.8,2.7),'#ffd8b8',70,.8); lamp(w,(PX,-3.6,2.2),'#ffb0d0',120,.8); return sun
# ----------------------------------------------------------------- 4. the garden raft
def slabS(W_,H,D=5):
    """a stone slab, its front looks to -y in its own axes; bottom at z=0"""
    S={}
    for a in range(-(W_//2),W_-W_//2):
        for b in range(D):
            for z in range(H):
                if a in(-(W_//2),W_-W_//2-1) or b in(0,D-1) or z in(0,H-1): S[(a,b-D//2,z)]='stnB' if (z in(0,) or (a*7+z*5+b*3)%9==0) else 'stnA'
    return S
def raft(w,R=20):
    """round wooden raft with a small home and garden on a quiet dusk sea. Quarter-size blocks; the middle (R<1.45 m) is left out. Gives the middle piece (parts for multi)"""
    r=random.Random(31); S={}; M_={}
    for a,b in cellround(R+.3):
        d=math.hypot(a,b); t='ratA' if (b//4)%2 else 'deck'; D=M_ if d<5.9 else S
        for z in(-1,-2,-3): D[(a,b,z)]=t if z==-1 else 'waln'
        if d>R-1.0: S[(a,b,0)]='sailb' if (int(math.atan2(b,a)*9))%2 else 'sailx'
        elif d>R-4.6 and b<9 and not(abs(a)<7 and b>0): S[(a,b,-1)]=S[(a,b,0)]='dirt' if d<R-4 or 0 else 'dirt'; S[(a,b,1)]='medA' if (a+b)%3 else 'medB'
    for i in range(14): t=i/14*tau; [S.__setitem__((int((R-2)*cos(t))+a,int((R-2)*sin(t))+b,z),'barrel') for a,b in cellround(1.6) for z in(-6,-5,-4)]
    CB_(w,{(x+2,y,z):b for (x,y,z),b in S.items()},.25); H={}                                                # little house at the back
    for a in range(-12,13):
        for b in range(0,14):
            for z in range(0,17):
                if a in(-12,12) or b in(0,13): u=abs(a); H[(a,b,z)]='dor2' if b==13 and u<3 and z<10 else 'gwin' if b==13 and 5<u<10 and 5<z<12 else 'winlitB' if a in(-12,12) and 4<b<10 and 5<z<12 else 'waln' if u==12 and b in(0,13) or z in(0,16) else 'hpink' if (z//2)%2 else 'hcream'
    for k in range(0,16):
        for a in range(-14+k,15-k):
            for b in range(-1,16):
                if abs(a)>=13-k or b in(-1,15) and 0: H[(a,b,17+k)]='rooft' if k%3 else 'tealg'
                elif b in(0,13): H[(a,b,17+k)]='hcream' if not(abs(a)<3 and 2<k<7) else 'winlitB'
    for z in range(24,36): [H.__setitem__((a,b,z),'brickh') for a in(6,7,8) for b in(5,6,7)]
    multi('home',[(H,.125,TR(PX-.2,-4.7,0))],w); PT=['tulip','poppy','daisy','cornflower','sunflower','lavender','dandelion']; G={}
    for i in range(150):
        t=r.random()*tau; d=r.uniform(3.95,4.75); x,y=d*cos(t),d*sin(t)
        if y<2.2 and not(abs(x)<1.7 and y>0): G[(int(round(x/.34)),int(round(y/.34)),0)]=r.choice(PT)
    multi('gflow',[(G,.34,TR(PX,0,.49))],w); r2=random.Random(9); T1_={};oldtree(T1_,0,0,0,10,8,'dkbark',('blos1','blos3','blos2'),r2,4,('blos3',)); T2_={};oldtree(T2_,0,0,0,9,7,'dkbark',('autD','lemonb','autD'),r2,4)
    multi('gtree',[(T1_,.23,TR(PX+3.4,-2.6,.4)),(T2_,.21,TR(PX-3.7,-1.9,.4))],w); PO=[(PX-3.4,1.9),(PX+3.4,1.9),(PX+2.6,-3.6),(PX-2.9,-3.6)]; PS={(0,0,z):'waln' if z%6 else 'gilt' for z in range(30)}; PS.update({(a,b,30+z):'lampbox' if z else 'gilt' for a in(-1,0,1) for b in(-1,0,1) for z in(0,1,2)}); multi('poles',[(PS,.11,TR(x,y,.2)) for x,y in PO],w); halo(w,[((x,y,3.8),1.8) for x,y in PO],'#ffb860',.55,1.8,.12)
    for i in(1,2,3): a,b=PO[i],PO[(i+1)%4]; lampstring(w,(a[0],a[1],3.5),(b[0],b[1],3.5),.75,('#ffd070','#ff8ab0','#ffe8b0'),10,.11,'#ffc070')
    TB={(a,b,6):'sailc' for a,b in cellround(4)}; TB.update({(0,0,z):'waln' for z in range(6)}); TB.update({(a,b,7+z):'dor5' for z in(0,1) for a,b in cellround(1)}); multi('gthing',[(TB,.09,TR(PX-2.5,.35,0)),(seatS(),.045,TR(PX-2.9,-.2,0)@RZ(2.4)),(potS('terracotta','white',4),.07,TR(PX+2.5,.5,0)),(potS('dor5','white',4),.06,TR(PX+2.9,1.1,0))],w)
    ZW=-1.35; seablocks(w,ZW,(PX-60,PX+60,-120,24),2.0,.20,('#5a6ac8','#6a7ad8','#7a86e0','#c888c8'),6,k=.22,speed=.9,skip=lambda x,y:math.hypot(x-PX,y)<3.6,em=.10); r3=random.Random(3); LN={(a,b,z):'paper' if abs(a)==3 or abs(b)==3 else 'lampbox' for a in range(-3,4) for b in range(-3,4) for z in range(7) if (abs(a)==3 or abs(b)==3) and z>1 or z==1}; LN.update({(a,b,0):'waln' for a in range(-4,5) for b in range(-4,5)}); P=[]; hl=[]
    for i in range(80):
        t=r3.random()*tau; d=r3.uniform(7.5,46); x,y=PX+d*cos(t),d*sin(t)
        if y<20: P.append((LN,.11,TR(x,y,ZW+.45)@RZ(r3.random()*3))); hl.append(((x,y,ZW+.95),2.6))
    noshadow(multi('float',P,w)); halo(w,hl,'#ffb060',.5,1.8,.12); BL=[boatS('coralb'),boatS('dor2')]; noshadow(multi('boats',[(BL[i%2],.22,TR(PX+x,y,ZW+.2)@RZ(q)) for i,(x,y,q) in enumerate(((-13,-19,.4),(15,-26,-.5),(-20,-44,.2),(9,-54,.8)))],w)); IS=[skyisle(r3,8,k) for k in (('blos1','blos3','blos2'),('autD','autB','autD'))]
    noshadow(multi('isl',[(IS[i%2],s_,TR(PX+x,y,ZW+z)) for i,(x,y,z,s_) in enumerate(((-20,-52,.4,.8),(24,-64,.6,1.0),(-40,-80,.5,1.4),(6,-92,.4,1.2)))],w)); m=V3((PX+13,-150,44)); glowball(w,'rmoon',15,1.0,'#ffe6d8',1.3,tuple(m),'y',None,'#ffb8c8'); halo(w,[(tuple(m+V3((0,1,0))),80)],'#ffc0d0',.5,1.6,.03,near_=9); stars(w,260,(PX,0,0),170,230,.8,9,2.2); rr=random.Random(4)
    for i in range(16): puffs(w,[(PX+rr.uniform(-80,80),-90-rr.uniform(0,40),rr.uniform(6,60),rr.uniform(.8,1.9),i,.5)],('cnA','cnA','cnB'))
    fall(w,('#ff9ec4','#ffd8e8','#ffe0a0'),220,(PX-6,PX+6,-6,4,-.6,8),(.4,.2,-.7),.14,.6,2.2,'petal',.45,81,1.4); orbs(w,('#ffe0a0','#ffb8d8'),70,(PX-6,PX+6,-7,4,-.6,6),.05,.7,.3,7,.5,82); lamp(w,(PX,-2.6,2.7),'#ffb070',120,.6); lamp(w,(PX-2.6,1.3,3.0),'#ffc080',80,.6); lamp(w,(PX+2.6,1.3,3.0),'#ffa8b8',80,.6); return {k:v for k,v in M_.items()},ZW
# ----------------------------------------------------------------- 5. the sunken clock
def clockruin(w,th,R=28):
    """sunken city with a giant clock as its floor. th(t): angle of the long hand in degrees. Quarter-size blocks"""
    r=random.Random(17); S={}
    for a,b in cellround(R+2.4):
        d=math.hypot(a,b); q=(math.degrees(math.atan2(b,a))%30); tk=min(q,30-q); S[(a,b,-1)]=('clkd' if (a%6==0 and b%6==0) or 12<d<13 else 'bluedome') if d<R-7 else 'giltcarv' if d<R-6 else 'clkn' if d<R-.8 else 'gilt'
        if R-6<=d<R-1 and tk*d*pi/180<1.35: S[(a,b,0)]='inkb'
        if R-.8<=d: S[(a,b,0)]='gilt' if d<R+1 or (a+b)%2 else 'giltcarv'
        if 9<d<10.2 and int(math.atan2(b,a)*12)%2: S[(a,b,-1)]='gilt'
        if d<5: S[(a,b,0)]='coinl' if d<3 else 'gilt'
        if d<2.4: S[(a,b,1)]=S[(a,b,2)]='coinl'
    CB_(w,{(x+2,y,z):b for (x,y,z),b in S.items()},.25); FT={}
    for x in range(-46,47):
        for y in range(-60,26):
            d=math.hypot(x,y)
            if d>15.2: h=int(-1+2.6*max(0,min(1,(d-15)/14))*(1+1.4*noise.noise(V3((x*.12,y*.12,3))))); [FT.__setitem__((x,y,z),'runA' if d<22 and (x+y)%4 and z==h else 'sand' if z==h else 'runB') for z in range(h-2,h+1)]
    noshadow(emit(w,FT,.5,(PX,0,-.2),near=nof,nm='sfl')); COL={}
    for z in range(30): [COL.__setitem__((a,b,z),'giltcarv' if z in(1,27) else 'runA' if (a+b)%2 or z in(0,28,29) else 'runB') for a,b in cellround(3.6 if z in(0,1,28,29) else 2.7)]
    CB2={k:v for k,v in COL.items() if k[2]<13+3*noise.noise(V3((k[0]*.5,k[1]*.5,1)))}; AR={}
    for a in range(-13,14):
        for z in range(0,17):
            d=math.hypot(a,z)
            if 10<=d<14: [AR.__setitem__((a,b,z+18),'runA' if (a+z)%3 else 'giltcarv') for b in(-1,0,1)]
            if abs(a)>=10 and z<1: [AR.__setitem__((a,b,k),'runA' if k%5 else 'runB') for b in(-2,-1,0,1,2) for k in range(18)]
    P=[]
    for i in range(12):
        t=i/12*tau+.26; x,y=9.8*cos(t),9.8*sin(t)
        if y>4.5: continue
        P.append(((COL,CB2)[i%3==1],.27,TR(PX+x,y,0)@RZ(i)))
    P+=[(AR,.34,TR(PX,-14,0)),(AR,.3,TR(PX-11,-15,0)@RZ(.5)),(AR,.3,TR(PX+11,-15,0)@RZ(-.5)),(CB2,.4,TR(PX-6,-21,0)),(COL,.45,TR(PX+7,-25,0)),(COL,.5,TR(PX-15,-30,0)),(AR,.6,TR(PX+2,-36,0))]; noshadow(multi('ruin',P,w)); C_=[]; CR=[]
    for c in('corA','corB','corC','kelpb'):
        for q in range(2):
            K={}
            if c=='kelpb':
                for k in range(26): K[(int(1.4*sin(k*.4+q)),0,k)]=c; (K.__setitem__((int(1.4*sin(k*.4+q))+(1 if k%4 else -1),0,k),c) if k%2 else None)
            else:
                def br(x,y,z,dx,dy,n,rr):
                    for k in range(n): x+=dx*.6;y+=dy*.6;z+=1; K[(int(x),int(y),int(z))]=c; K[(int(x)+1,int(y),int(z))]=c
                    if n>3: [br(x,y,z,dx+rr.uniform(-.9,.9),dy+rr.uniform(-.9,.9),n-2,rr) for _ in range(2)]
                    else: K[(int(x),int(y),int(z)+1)]='shine'
                br(0,0,0,0,0,7,random.Random(q*7+len(CR)))
            CR.append(K)
    for i in range(120):
        t=r.random()*tau; d=r.uniform(7.9,20); x,y=d*cos(t),d*sin(t)
        if y>6 or abs(x)<1.5 and y>0: continue
        k=r.randrange(8); C_.append((CR[k],r.uniform(.09,.16),TR(PX+x,y,-.1+.02*d)@RZ(r.random()*6)))
    multi('coral',C_,w,0,False); FI={}                                                                         # fish
    for a in range(-4,4): [FI.__setitem__((a,0,z),'f') for z in range(-2,3) if abs(z)<=2.3*math.sqrt(max(0,1-(a/4.3)**2))]
    for z in range(-2,3): FI[(4,0,z)]='f'; FI[(5,0,z)]='f' if abs(z)>0 else 'f'
    for i,(c,n) in enumerate((('corB',34),('corA',26),('sunc',30))):
        Fc={k:c if (k[0])%3 else 'shine' for k in FI}; Fc[(-3,0,1)]='inkb'; e=empty('school%d'%i); prt=[]
        for _ in range(n): t=r.random()*tau; d=r.uniform(4.6,8.5)+i; prt.append((Fc,r.uniform(.035,.06),RZ(t)@TR(d,0,r.uniform(-1.0,1.4))@RZ(-pi/2)))
        kid(noshadow(multi('fish',prt,w)),e)
        for f in range(int(w.tin*FPS)-1,int(w.tout*FPS)+2): t=f/FPS; e.location=(PX,-1,2.4+i*1.2+.3*sin(t*2+i)); e.rotation_euler=(0,0,rad((-1 if i%2 else 1)*0+rad(0)+(-(38+16*i)*(t-w.tin)-120*sm(t,w.tin+.6,w.tout)))); e.keyframe_insert('location',frame=f); e.keyframe_insert('rotation_euler',frame=f)
    HM={(a,b,0):'gilt' if abs(b)<2 else 'coinl' for a in range(-7,27) for b in range(-2,3) if abs(b)<=(2 if a<18 else max(0,(27-a)/3))}; HM.update({(a,b,1):'ember' for a in range(6,22) for b in(0,)}); HH={(a,b,0):'gilt' for a in range(-5,15) for b in range(-3,4) if abs(b)<=(2 if a<8 else max(0,(16-a)/2.4))}; EM=[]
    for S_,z,kf in ((HM,.42,1),(HH,.28,.083)):
        e=empty('hand'); kid(noshadow(multi('hand',[(S_,.23,Matrix.Identity(4))],w)),e)
        for f in range(int(w.tin*FPS)-1,int(w.tout*FPS)+2): e.location=(PX,0,z); e.rotation_euler=(0,0,rad(th(f/FPS)*kf+(0 if kf==1 else 70))); e.keyframe_insert('location',frame=f); e.keyframe_insert('rotation_euler',frame=f)
    rays(w,None,[((PX+x,-3+y,17),(PX+x*1.6+2,-3+y,-1),wd) for x,y,wd in ((-6,0,2.2),(-2,-4,1.6),(3,-2,2.6),(7,-6,2.0),(-10,-7,2.6),(0,-9,3))],'#b8f4ff',.9,.30,w.tin-1.2); fall(w,('#d8f8ff','#a8ecff'),260,(PX-8,PX+8,-10,5,0,12),(0,0,1.5),.10,.35,.6,'box',.8,61,1.4); orbs(w,('#8affe0','#ffe08a'),60,(PX-8,PX+8,-9,4,.2,8),.05,.7,.4,7,.5,62)
    halo(w,[((PX,0,.9),5.5)],'#ffd060',.45,1.7,.10,near_=2.2); lamp(w,(PX,0,2.6),'#ffd070',190,.8); lamp(w,(PX,-7,4),'#58e0ff',420,1); lamp(w,(PX+3,5,5),'#c8f0ff',260,1)
# ----------------------------------------------------------------- 6. the whole ship and the giant wave
def wavewall(t1,z0=-5,cell=.6,X=36):
    """a giant wave of blocks in front (+y) that bends over the ship. off_(t) -> (y, z) shift. At t1 it comes apart block by block"""
    S={}; Hx=lambda x:int(27*(.42+.62*math.exp(-((x-1)/19.0)**2))+2.2*noise.noise(V3((x*.16,2,1)))); fr=lambda u:15*(4*u*(1-u))*.62-7.5*max(0,u-.62)/.38+0*u
    for x in range(-X,X+1):
        H=Hx(x); py=None
        for z in range(0,H):
            u=z/H; y=int(round(fr(u)+1.6*noise.noise(V3((x*.12,z*.12,4))))); lo=y if py is None else min(y,py+1)
            for k in range(lo,max(y,lo)+3):
                q=(x*.22+z*.55+k*.5+2.4*noise.noise(V3((x*.09,z*.07,6)))); b='foam' if u>.90 or (u>.80 and (x*5+z*3)%4==0) else ('wavB','wavC','wavB','wavA','wavD','wavC','wavA','wavE')[int(q)%8] if u>.12 else 'wavA'
                S[(x,k,z)]=b
            py=y
        top=int(round(fr(1)))
        for k in range(top-2-(x*7)%4,top+4): S[(x,k,H)]='foam'; S[(x,k,H-1)]='foam' if k<top+1 else 'wavE'
        for c in range(1+(x*5)%6): S[(x,top-2-(x*7)%4-(c>2),H-2-c)]='foam' if c<4 else 'wavE'
        for k in range(12,26): S[(x,k,max(1,int(H*(1-(k-10)/17.0))))]='wavB' if (x+k)%3 else 'wavC'
    org=(PX,11.5,z0); g_=wavegroup('bigwave',-50,t1,'grow','grow',PX); obs=tomesh(facegen(S,cell,org,nof,0,lambda c:.02+.55*max(0,1-(c[2]-z0)/(27*cell))+.016*abs(c[0]-PX)+.12*((c[0]*12.98+c[1]*78.2+c[2]*37.7)%1.0)),'bigwave',cell,org); e=empty('wave')
    for o in obs: m=o.modifiers.new('W','NODES'); m.node_group=g_; o.parent=e; o.visible_shadow=False
    return obs,e,(lambda x,u:V3((PX+x,11.5+cell*(fr(u)+0),z0+cell*Hx(int(x/cell))*u)))
def lifering(w,loc,rz=0,s_=.045):
    """red and white ring with the name on it. Looks to -y"""
    S={}
    for a,b in cellround(12.4):
        d=math.hypot(a,b)
        if d>7.4: q=int((math.degrees(math.atan2(b,a))+22.5)//45)%2; [S.__setitem__((a,y,b),'white' if q else 'curt') for y in(0,1,2)]
    ob=prop(w,S,s_,loc,rz,nm='ring'); W_=wwidth(MARK); B={}
    for a in range(-(W_//2)-2,W_//2+4): [B.__setitem__((a,0,b),'waln' if b in(-1,9) or a in(-(W_//2)-2,W_//2+3) else 'sailc') for b in range(-1,10)]
    q=-(W_//2)+1
    for ch in MARK:
        g=F[ch]; [B.__setitem__((q+a,-1,7-b+1),'curt') for a in range(len(g[0])) for b in range(7) if g[b][a]=='1']; q+=len(g[0])+1
    return ob+prop(w,B,s_*.62,tuple(V3(loc)+Matrix.Rotation(rad(rz),3,'Z')@V3((0,-.10,-.13))),rz,nm='ringn')
def voyage(w,calm):
    """the ship whole again. Bow to +y. Gives the lighthouse lamp"""
    r=random.Random(2); S,_=shipS(False,r); multi('ship2',[(S,.5,TR(PX+.25,0,0))],w); rigging(w,False,False); ZW=-4.7; seablocks(w,ZW,(PX-62,PX+62,-90,90),2.0,.62,('#17477a','#1f5a94','#143f70','#2a6ea8'),11,calm=(calm,calm+1.6,.22),skip=lambda x,y:abs(x-PX)<3.2 and -13<y<8)
    L=lighthouse(w,PX-11,-46,-1.2); st=World('stw',w.tin,calm+.5,(0,0,0),(0,0,0),1,'cut','cut'); seabeam(st,L); stormsky(st,3,z=34); fall(st,('#a8c8f0',),1500,(PX-9,PX+9,-9,12,-5,13),(-3,-1,-17),.055,.02,.2,'box',.5,19,1.0); splash(st,110,(PX-4,PX+4,-6,6),.03)
    for z,s_ in ((3.8,1),(5.2,.8)): lampstring(w,(PX-4.0,-6.6,z),(PX+4.0,-6.6,z),.7,('#ffc860','#ff9a4a','#ffe0a0'),11,.15,'#ffb050')
    lampstring(w,(PX-4.0,-1.5,1.35),(PX-3.0,6.0,1.35),.25,('#ffd070','#ffb050'),9,.11,'#ffb860'); lampstring(w,(PX+4.0,-1.5,1.35),(PX+3.0,6.0,1.35),.25,('#ffd070','#ffb050'),9,.11,'#ffb860')
    lamp(w,(PX-1.9,-2.4,2.8),'#ffb050',170,.5); lamp(w,(PX+2.4,-4.4,2.4),'#ff9a4a',140,.5); lamp(w,(PX,-3.6,6.6),'#ffe0b0',170,1); lamp(w,(PX+1.4,2.8,2.4),'#ffd8b0',70,1); lamp(w,(PX-1.2,-2.2,2.0),'#ffd8b8',60,.8); return L
# ----------------------------------------------------------------- the red scarf
def scarf(fn,t0,t1,n=34,wd=.24,th=.05,cols=('#e02a3c','#ff6a5c'),w=None):
    """a knitted scarf made of small blocks. fn(t,s) -> place, s from 0 to 1"""
    A,B=plainmat('scA','#e02a3c',.30),plainmat('scB','#ff7a68',.42); O=[]
    for i in range(n): o=cubes([((0,0,0),(wd,1,th))]+([((q*wd,.62,0),(wd*.16,.5,th*.8)) for q in(-.4,-.13,.13,.4)] if i==n-1 else []),B if i%5==3 or i==n-1 else A,None,'scarf'); o.visible_shadow=False; o.rotation_mode='QUATERNION'; show(o,t0,t1); O.append(o)
    for f in range(int(t0*FPS)-1,int(t1*FPS)+2):
        t=f/FPS; P=[V3(fn(t,i/n)) for i in range(n+1)]
        for i,o in enumerate(O):
            d=P[i+1]-P[i]; L=max(.004,d.length); d/=L; x=d.cross(V3((0,0,1))); x=x.normalized() if x.length>.05 else V3((1,0,0)); tw=.55*sin(i*.35-t*3.2); y=x.cross(d); x2=x*cos(tw)+y*sin(tw); o.location=(P[i]+P[i+1])/2; o.scale=(1,L*1.12,1); q=Matrix((x2,d,x2.cross(d))).transposed().to_quaternion()
            o.rotation_quaternion=q; [o.keyframe_insert(k,frame=f) for k in('location','scale','rotation_quaternion')]
    return O
def wingS(sg):
    """one glider wing: root at (0,0,0), hangs down and out"""
    S={}
    for k in range(18):
        for a in range(0,int(3+7*sin(pi*min(1,(k+3)/21))**.8)): S[(sg*a,0,-k)]='cnC' if a==0 or k%6==5 else 'cdA' if (a+k)%3 else 'cnA'
    return S
