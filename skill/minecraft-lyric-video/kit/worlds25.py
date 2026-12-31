# ================= worlds25.py: sets for "M" (Turkish): bazaar of lamps, wish tree, clay room that turns to tiles, night Bosphorus, tulips, tea glass, Cappadocia, cistern, balloons, clouds at night, star floor =================
MZ=('mzA','mzB','mzC','mzD','mzE','mzF'); MZC=('#ff6a50','#5a9cff','#8af070','#d08aff','#ffb040','#5af0e0')
SHINY|={'semA','semB','semD','izA','izB','izC','izD','izE','izF','izG','izK','nzA','nzB','nzC','nzD','teaA','teaB','stpo','trsA','scrA'}
GLOWB.update({**{k:1.15 for k in MZ},'bzB':.22,'bzA':.08,'bzvA':.16,'bzvB':.16,'klA':.14,'klB':.14,'klC':.14,'nzA':.16,'nzB':.22,'nzC':.24,'nzD':.02,'izA':.10,'izB':.12,'izC':.14,'izD':.10,'izE':.10,'izF':.12,'izG':.08,'izK':.12,'mosA':.10,'mosB':.95,'ldA':.10,'teaA':.22,'teaB':.34,'sugr':.14,'lokA':.14,'lokB':.14,'lokC':.14,'bakA':.14,'bakB':.10,'lemA':.22,'lemB':.18,'lemC':.20,'tlR':.16,'tlY':.18,'tlP':.18,'tlW':.18,'tlV':.18,'tlO':.18,'tlT':.34,'tlU':.34,'semA':.10,'semB':.12,'semC':.40,'semD':.14,'semW':.16,'tufA':.06,'tufB':.06,'cisB':.05,'clyW':.05,'clyV':.05})
def cell2(x): return int(round(x))
def plate(loc,n,r,t0,t1,c,par=None,s_=.16):
    """even colour on the front of a round thing, for a hidden change"""
    o=cubes([((0,0,0),(s_ if abs(n[0])<.5 else .02,s_ if abs(n[1])<.5 else .02,s_ if abs(n[2])<.5 else .02))],glowmat('plt'+c,c,1.0),None,'plt'); o.visible_shadow=False; show(o,t0,t1); o.location=V3(loc)+V3(n)*r
    if par: o.parent=par
    return o
def hdome(S,cx,cy,z,R,b,fin='gilt',sq=1.0):
    """low round Ottoman dome"""
    for k in range(int(R*sq)+1):
        for a,c in cellround(R+1):
            d=math.sqrt(a*a+c*c+(k/sq)**2)
            if R-1.4<d<=R+.35: S[(cx+a,cy+c,z+k)]=b
    for k in range(3): S[(cx,cy,z+int(R*sq)+1+k)]=fin
# ---------------------------------------------------------------- lamps
def lampM(g,R=5,ch=14,kind=0):
    """mosaic lamp, middle of the glass at 0"""
    S={}
    if kind==0: ell(S,(0,0,0),(R+.2,R+.2,R),g)
    elif kind==1: lathe([1.2,2.2,3.2,4.2,4.8,5.0,4.8,4.2,3.4,2.6,2.2,2.6,3.2],lambda z,d,th:'bzB' if z in(10,) else g,S,z0=-R-1)
    else:
        for a in range(-4,5):
            for b in range(-4,5):
                for z in range(-5,6):
                    q=max(abs(a),abs(b)); e=5.4-abs(z)*.62
                    if q<=e and (q>e-1.2 or abs(z)==5): S[(a,b,z)]='bzB' if abs(a)==abs(b) and q>e-1 else g
    for z,q,b in((R,2.3,'bzB'),(R+1,1.7,'bzA'),(R+2,1.0,'gldP'),(-R,1.7,'bzB'),(-R-1,.9,'gldP'),(-R-2,.3,'gldP')): [S.__setitem__((a,c,z+(2 if kind==1 and z>0 else 0)-(1 if kind==1 and z<0 else 0)),b) for a,c in cellround(q)]
    for z in range(R+3,R+3+ch): S[(0,0,z)]='bzA' if z%2 else 'gldP'
    return S
LMP=[lampM(g,5,14,k) for g in MZ for k in(0,1,2)]
def lamps(w,items,nm='lamps',hal=.34,hs=11):
    """items: (place, block size, which of the 18 lamps)"""
    multiw(nm,[(LMP[k%18],s_,TR(*p)) for p,s_,k in items],w)
    for c in range(6):
        q=[(p,s_*hs) for p,s_,k in items if (k%18)//3==c]
        if q: halo(w,q,MZC[c],hal,1.8,.10)
LCB=lampM('nzA',5,14,0)
def loopframe(w,L0,s_):
    """the lamp that is the first and the last picture"""
    return multiw('loopl',[(LMP[12],s_,TR(*L0))],w)
def sackS(c,d='bask'):
    S=lathe([4.2,4.8,5,4.9,4.6],d); [S.__setitem__((a,b,5+k),c) for k in range(4) for a,b in cellround(4.4-k*1.15)]; return S
def kilimS(W_,H_,a,b,c='gilt'):
    """hanging or lying carpet W_ x H_ cells in the x-z plane, fringe at both ends"""
    S={}
    for x in range(W_):
        for z in range(H_):
            m=min(x,W_-1-x,z,H_-1-z); S[(x-W_//2,0,z)]=c if m==0 else b if m<3 else a
        for z in(-1,H_): 
            if x%2: S[(x-W_//2,0,z)]='ivory'
    return S
def signS(W_=34,H_=11):
    S={}; put3(S,-W_//2,W_//2,0,1,0,H_-1,'walnd')
    for x in range(-W_//2,W_//2+1):
        for z in range(H_):
            if x in(-W_//2,W_//2) or z in(0,H_-1): S[(x,-1,z)]=S[(x,2,z)]='gldP'
    return S
def carsi(w,L0,ls):
    r=random.Random(3); S={}; X=17; Y0,Y1=-184,30
    for b in range(Y0,Y1):
        bay=b%16; rib=bay in(0,1,14,15)
        for sg in(-1,1):
            for c in range(0,24):
                u=abs(bay-7.5); ar=14+int(4*(1-(u/6)**1.8)) if u<6 else 0
                if rib or c>=ar: S[(sg*(X+(0 if rib else 1)),b,c)]='bzvB' if c in(22,23) or (rib and c in(2,12)) else 'bzB' if rib and bay in(0,15) and c==20 else 'bzst' if rib or c>20 else 'bzvA'
                elif c<ar: 
                    d=5; S[(sg*(X+d),b,c)]='walnd' if c%5 else 'waln'
                    if u in(5.5,): [S.__setitem__((sg*(X+q),b,c),'waln') for q in range(1,d)]
                    if c in(5,10): [S.__setitem__((sg*(X+q),b,c),'waln') for q in(3,4)]
                    if c in(6,11) and r.random()<.72: S[(sg*(X+4),b,c)]=r.choice(('sdA','sdB','sdC','sdD','klA','klB','gldP','scrA','izB','izF')); 
                    if c in(7,12) and r.random()<.4: S[(sg*(X+4),b,c)]=r.choice(('sdE','sdF','klC','gldP'))
                    if c<3: [S.__setitem__((sg*(X+q),b,c),('klA','klB','klC')[(b//16)%3] if c<2 else 'waln') for q in range(1,3)]
        for a in range(-X-1,X+2):
            h=24+int(math.sqrt(max(0,(X+1.2)**2-a*a))*.72)
            for q in(0,1): S[(a,b,h+q)]='bzvB' if rib else ('daywin' if 5<=bay<=10 and 3<abs(a)<8 and (b//16)%2==0 else 'bzvA')
            if rib and bay in(1,14): S[(a,b,h-1)]='bzB' if a%3==0 else 'bzst'
    emit(w,S,.25,(PX,0,0),near=nof,nm='vault')
    paving(w,-6,7,-46,8,lambda x,y:(lambda a,b:'bzvB' if abs(a) in(4,) else 'klA' if abs(a)<4 and (a+b)%4==0 else 'klB' if abs(a)<4 and (a-b)%4==0 else 'bzst' if abs(a)<4 else 'bzfl' if (a+b)%2 else 'bzfm')(x-1,y))
    it=[]
    for i in range(330):
        y=r.uniform(-44,2.6); x=r.choice((-1,1))*r.uniform(.2,3.9)**1.0; z=r.uniform(2.7,6.8)-abs(x)*.10
        if y>-3.0 and abs(x)<1.7 and z<4.2: continue
        if y>-9 and abs(x)<.9 and z<3.6: continue
        it.append(((PX+x,y,z),r.choice((.032,.038,.044,.052)),r.randrange(18)))
    for sg in(-1,1):
        for y in(1.4,.6,-.4,-1.4,-2.6,-3.8): 
            for z in(1.9,2.9): it.append(((PX+sg*(3.0+r.uniform(-.25,.4)),y+r.uniform(-.2,.2),z+r.uniform(-.3,.3)),.046,r.randrange(18)))
    lamps(w,it); loopframe(w,L0,ls)
    sk=[(sackS(c),.055,TR(PX+sg*(3.35+.5*(i%2)),1.6-1.15*i,0)) for sg in(-1,1) for i,c in enumerate(('npD','lpsA','cheg','mudy','sdE','lpsD','gldQ','klC','lpsC','npD'))]; multiw('sacks',sk,w,.10)
    kl=[(kilimS(17,30,k,b_),.075,TR(PX+sg*4.05,y,1.15)@RZ(pi/2)) for sg in(-1,1) for y,k,b_ in((-4.0,'klA','klB'),(-8.0,'klC','klA'),(-12,'klB','klC'),(-16,'klA','klC'),(0,'klB','klA'))]; multiw('kilims',kl,w,.12)
    multiw('sign',[(signS(),.05,TR(PX-.12,-2.2,2.72))],w,.12); o=tag(MARK,.062,'#ffd45a',2.2); o.location=(PX-.12,-2.2+.13,2.99); o.rotation_euler=(0,0,pi); show(o,w.tin,SP(w)[1]); halo(w,[((PX-.12,-2.0,3.0),2.2)],'#ffb040',.25)
    for sg in(-1,1): cubes([((PX-.12+sg*.7,-2.2,4.4),(.03,.03,2.3))],plainmat('sgch','#c89040',.3),w,'sgch')
    glowball(w,'gate',7,.5,'#ffe8c0',2.2,(PX,-47,3.4),'y',None,'#ffc070'); halo(w,[((PX,-44,3.6),16)],'#ffc880',.5,1.5,.05,near_=10)
    for x,y,z,e,c in((-2.4,2.6,2.7,210,'#ffd0a0'),(2.6,2.2,3.0,190,'#ffb080'),(0,-4,4.2,260,'#ff9a70'),(-2,-10,4,260,'#8ab0ff'),(2,-17,4,300,'#ffb060'),(-1.5,-27,4,320,'#ff8ac0')): lamp(w,(PX+x,y,z),c,e,.8)
    orbs(w,('#ffd070','#ff9a6a','#8ac8ff'),90,(PX-3.6,PX+3.6,-16,2,.4,5),.05,.7,.12,7,.5,801); rays(w,(PX,-6,8.2),[((PX+q,-3-5*k,8.0),(PX+q*.4,-3-5*k,0)) for k in range(4) for q in(-1.2,1.2)],'#ffdca0',.10,.5,None) if False else None
# ---------------------------------------------------------------- blue beads
def nazarS(R=6,th=1):
    S={}
    for a,c in cellround(R):
        d=math.hypot(a,c)
        for y in range(-th,th+1):
            if y and d>R-1.2: continue
            S[(a,y,c)]='nzA' if d>R*.70 else 'nzB' if d>R*.46 else 'nzC' if d>R*.24 else 'nzD'
    return S
NZ=[nazarS(6),nazarS(4,0),nazarS(9,1)]
def cubehouse(S,x,y,z,W_,D,H,r,dm=False):
    for a in range(W_):
        for b in range(D):
            for c in range(H):
                if a in(0,W_-1) or b in(0,D-1) or c==H-1: S[(x+a,y-b,z+c)]='whst'
    S[(x+W_//2,y,z)]=S[(x+W_//2,y,z+1)]='bluedoor'
    for a in range(1,W_-1,2):
        if a!=W_//2 and H>3: S[(x+a,y,z+2)]='izK'
        if H>5: S[(x+a,y,z+4)]='izK'
    if dm: hdome(S,x+W_//2,y-D//2,z+H,min(W_,D)/2-.4,'izK','gilt')
    else: [S.__setitem__((x+a,y,z+H),'whst') for a in range(0,W_,2)]
    if r.random()<.7:
        for q in range(H+1): 
            for a in range(1+q//2): S[(x+a,y+1,z+H-q)]=r.choice(('bougp','bougp','bougl','spruce_leaves'))
def nazaragac(w,B0,bs):
    r=random.Random(8); S={}
    for a in range(-46,47):
        for b in range(-60,30):
            d=math.hypot(a,b); 
            if d<22: k=(math.atan2(b,a)/tau*8)%1; q=abs(k-.5)*2; S[(a,b,-1)]='pbB' if d<2.2 or 19<d<=22 or (3<d<18 and d<8+9*q and d>5+7*q) or 11.5<d<12.6 else 'pbA'
            elif b>-40-abs(a)*.2: S[(a,b,-1)]='grass_top' if nz(a,b,.12,2)>-.12 else 'dkgrass' if False else 'lawn'
            if 22<=d<23.4 and b<4 and abs(a)>5: 
                for c in range(3): S[(a,b,c)]='whst' if c<2 else 'izK' if (a+b)%2 else 'whst'
    # the old tree, above and behind them
    tx,ty=9,-13
    for c in range(0,30):
        R_=3.6-.055*c+(2.2*math.exp(-c/2.5)); ox=tx-c*.30+1.3*sin(c*.28); oy=ty+c*.12
        for a,b in cellround(R_): S[(cell2(ox+a),cell2(oy+b),c)]='dkbark' if (a+b+c)%4 else 'walnd'
    BR=[(-26,2,33),(-20,-14,38),(-6,8,34),(0,-20,40),(12,6,35),(18,-12,37),(-12,-4,42),(6,-6,43),(-30,-8,34),(22,2,32)]
    for x,y,z in BR:
        n=26; x0,y0,z0=tx-6.5,ty+3,26
        for i in range(n+1): u=i/n; px_,py_,pz_=lerp(x0,x,u),lerp(y0,y,u),lerp(z0,z,u)+3*sin(u*pi); [S.__setitem__((cell2(px_+a),cell2(py_+b),cell2(pz_)),'dkbark') for a,b in cellround(1.7-1.1*u)]
        ballS(S,x,y,z+2,7.2,('olive','grey_leaves','lime_leaves','olive'),r,.62,.3)
    emit(w,S,.25,(PX,0,0),near=nof,nm='terrace')
    # beads on threads, ribbons
    it=[]; th=[]; rb=[]
    def ok(x,y,z): return not(y>-.9 and abs(x)<1.05 and z<3.1) and not(y>1.6 and abs(x)<1.3)
    for i in range(330):
        x,y=r.uniform(-6.4,5.4),r.uniform(-6.5,1.9); z=r.uniform(1.7,6.4)
        if not ok(x,y,z): continue
        k=r.choice((0,0,1,1,2)); s_=(.028,.030,.026)[k]*r.uniform(.8,1.3); it.append((NZ[k],s_,TR(PX+x,y,z)@RZ(r.uniform(-.5,.5)))); th.append(((PX+x,y,(z+8.2)/2),(.012,.012,8.2-z)))
        if r.random()<.4: rb.append(((PX+x+.02,y,z+.35),(.05,.012,.34)))
    for sg in(-1,1):
        for j,z in enumerate((1.15,1.62,2.1,2.6)): x,y=sg*(1.02+.22*(j%2)),.45-.3*(j%2); it.append((NZ[0],.024,TR(PX+x,y,z))); th.append(((PX+x,y,z+2.6),(.012,.012,5.0)))
    multiw('beads',it,w); cubes(th,plainmat('thw','#fff6e8',.4),w,'thr').visible_shadow=False; cubes(rb,plainmat('rbn','#e8283c',.35),w,'rbn').visible_shadow=False
    multiw('bead0',[(NZ[2],bs,TR(*B0))],w); cubes([((B0[0],B0[1],B0[2]+3),(.014,.014,5.6))],plainmat('thw','#fff6e8',.4),w,'thr0').visible_shadow=False
    halo(w,[(tuple(q[2].translation),q[1]*20) for q in it[::3]],'#6ab8ff',.16,2)
    # white village down to the sea
    V={}
    for i in range(46):
        x=r.randint(-60,56); y=-62-r.randint(0,70); z=-18-(-y-62)//5*1+r.randint(-1,2)
        if abs(x)<7 and y>-80: continue
        cubehouse(V,x,y,z,r.randint(6,10),r.randint(5,8),r.randint(4,8),r,i%6==0)
    for a in range(-90,90):
        for b in range(-150,-40): 
            if nz(a,b,.1,4)>-.3: V[(a,b,-18-(-b-62)//5 if b<-62 else -18+int((b+62)*.75))]='shgrass' if nz(a,b,.2,8)>0 else 'lawn' if nz(a,b,.2,8)>-.2 else 'sandst'
    emit(w,V,.25,(PX,0,0),near=nof,nm='village')
    seablocks(w,-9.6,(PX-70,PX+70,-150,-36),2.0,.12,('#2aa8e0','#38b8ec','#1c90d0','#50c8f4'),31,.3,1.2,1.0,None,True)
    puffs(w,[(PX+x,y,z,s_,i%6,.5) for i,(x,y,z,s_) in enumerate(((-26,-110,16,1.3),(24,-120,20,1.5),(4,-130,12,1.2),(-50,-130,24,1.6),(52,-128,14,1.4)))],('puffa','puffa','puffb'),.12)
    for x,y,z,e,c in((-2.2,3.2,2.9,150,'#ffffff'),(2.4,2.8,2.6,110,'#fff0d8')): lamp(w,(PX+x,y,z),c,e,.8)
    fall(w,('#ff7ab0','#ffb8d4','#ffffff'),240,(PX-6,PX+6,-9,3,0,8),(.7,.3,-.8),.13,.8,2.6,'flower',.4,803,1.2); butterflies(w,(('#5ac0ff','#ffffff'),('#ffd64a','#ff8a2c')),8,(PX-3,PX+3,-4,1,1,3),.22,804,1.2,2.2); orbs(w,('#ffffff','#a8dcff'),50,(PX-5,PX+5,-6,2,.5,5),.05,.8,.2,6,.4,805)
# ---------------------------------------------------------------- clay room / tile room
def vaseS(kind,b,k=1.0):
    """pots. b(z, d, turns) -> block"""
    P_=dict(vase=[3,3.6,4.6,5.6,6.4,6.8,6.8,6.4,5.6,4.4,3.2,2.6,2.4,2.8,3.6],jug=[3,4,5,5.8,6.2,6.2,5.6,4.6,3.4,2.6,2.4,2.6,3.2],bowl=[2.6,3,4.4,5.8,6.8,7.4],tall=[2.6,3,3.4,4,4.6,5,5.2,5.2,5,4.6,4,3.4,2.8,2.4,2.2,2.2,2.6,3.2],plate=[1.8,3,6,8.4])[kind]
    return lathe([q*k for q in P_],b)
def odaS(clay):
    P=dict(w='clyW',v='clyV',n='clyA',s='waln',f='clyF',b='walnd',t='clyC') if clay else dict(w='izA',v='izD',n='izB',s='izC',f='izG',b='izK',t='gldP')
    S={}; X=14; H=19; B=-13
    def arch(u,c,hw,h): return abs(u)<=hw and c<=h-(abs(u)/hw)**2.2*hw*.8
    for a in range(-X,X+1):
        for c in range(0,H):
            big=arch(a,c-2,5.4,12); sd=arch(abs(a)-10.5,c-2,2.6,8)
            if big or sd: S[(a,B-4,c)]=P['n'] if (a+c)%2 or not clay else P['w']; [S.__setitem__((a,B-q,1),P['s']) for q in range(0,5)]
            else: S[(a,B,c)]=P['v'] if c in(0,1,H-2) or arch(a,c-2,6.6,13.2) or arch(abs(a)-10.5,c-2,3.6,9.2) else P['w']
            if (big or sd) and c in(6,10): [S.__setitem__((a,B-q,c),P['s']) for q in range(1,5)]
        for c in(H,): S[(a,B,c)]=P['t']
    for b in range(B,24):
        for sg in(-1,1):
            for c in range(0,H+1):
                k=(b-B)%9; op=k in(2,3,4,5,6) and 3<=c<=11-abs(k-4) 
                if op: S[(sg*(X+3),b,c)]=P['n'];  S[(sg*(X+1),b,3)]=S[(sg*(X+2),b,3)]=P['s']; S[(sg*(X+1),b,7)]=S[(sg*(X+2),b,7)]=P['s']
                else: S[(sg*X,b,c)]=P['v'] if c in(0,1,H-2) or k in(0,8) else P['t'] if c==H else P['w']
    for a in range(-X,X+1):
        for b in range(B,24):
            if clay: 
                S[(a,b,H+3)]='clyW'
                if b%6==0: S[(a,b,H+1)]=S[(a,b,H+2)]='walnd'
                S[(a,b,-1)]='clyF'
            else:
                d=math.hypot(a,b); e=math.sqrt(a*a+(b*1.0)**2); h=H+1+int(math.sqrt(max(0,15.5**2-e*e))*.62) if e<15.5 else H+1; S[(a,b,h)]=S[(a,b,h+1)]='izE' if int(e)%5 else 'gldP'
                q=(math.atan2(b,a)/tau*8)%1; q=abs(q-.5)*2; S[(a,b,-1)]='izK' if d<2 or 9.5<d<10.6 else 'izB' if d<4+5*q else 'izC' if (a+b)%4==0 else 'izG' if (a+b)%2 else 'izD'
    return S
def potpalette(clay,i):
    if clay: c=('clyA','clyB','clyC')[i%3]; return lambda z,d,th:'clyR' if z%3 else c
    a,b,c=(('izA','izB','gldP'),('izK','izD','izG'),('izF','izC','gldP'),('izG','izA','izK'),('izC','izE','izG'),('izB','izG','lpsB'))[i%6]; return lambda z,d,th:c if z in(1,11) else b if z in(3,9) else a
def oda(w,clay):
    r=random.Random(5); emit(w,odaS(clay),.25,(PX,0,0),near=nof,nm='oda' if clay else 'odb'); K=('vase','jug','bowl','tall'); PT={(k,i):vaseS(k,potpalette(clay,i)) for k in K for i in range(6)}; it=[]
    for a0,xs in((0,(-1.05,-.52,0,.52,1.05)),(1,(-2.95,-2.45)),(1,(2.45,2.95))):
        for z in(.5,1.75,2.75):
            for x in xs:
                if a0==0 and z==1.75 and clay is False: continue
                k=r.choice(K); it.append((PT[(k,r.randrange(6))],r.uniform(.026,.036),TR(PX+x+r.uniform(-.06,.06),-3.75,z)))
    for sg in(-1,1):
        for b in range(-1,5): 
            for z in(1.0,2.0): it.append((PT[(r.choice(K),r.randrange(6))],r.uniform(.028,.036),TR(PX+sg*3.95,-3.25+2.25*b+1.0+r.uniform(-.3,.3),z)))
    for x,y in((-2.6,-2.2),(-2.0,-2.6),(2.5,-2.3),(1.9,-2.7),(-2.9,-.9),(2.95,-1.0),(-2.9,.6),(2.9,.8)): it.append((PT[(r.choice(('vase','tall','jug')),r.randrange(6))],r.uniform(.050,.066),TR(PX+x,y,0)))
    multiw('pots',it,w)
    T_={}; tp,bd,tr=('waln','walnd','clyV') if clay else ('izG','izK','gldP'); put3(T_,-9,9,2,8,5,6,tp); put3(T_,-9,9,8,9,0,5,bd); [T_.__setitem__((a,9,z),tr) for a in range(-9,10) for z in(0,6)]; [T_.__setitem__((a,9,z),tr) for a in(-9,9) for z in range(7)]
    emit(w,T_,.125,(PX-.0625,0,0),near=nof,nm='table')
    if clay:
        KI={}; hdome(KI,0,0,4,8,'clyB','walnd'); [KI.__setitem__((a,b,z),'clyV' if z==3 else 'clyB') for a,b in cellround(8.4) if math.hypot(a,b)>7 for z in range(4)]; [KI.pop((a,b,z),None) for a in range(-3,4) for b in range(5,10) for z in range(0,6-abs(a)//2)]; [KI.__setitem__((a,4,z),'ember') for a in range(-4,5) for z in range(0,6)]
        multiw('kiln',[(KI,.125,TR(PX+2.35,-1.5,0)@RZ(rad(-24)))],w); halo(w,[((PX+2.1,-.5,.5),2.6)],'#ff7a2c',.6); flames(w,[((PX+2.05+.2*k,-.75,.12),.34) for k in(-1,0,1)],3)
        for x,y,z,e,c in((-2.2,3.3,2.8,170,'#ffdcb0'),(2.6,2.6,2.4,150,'#ffa060'),(1.8,-.4,.9,130,'#ff7a30'),(0,-2.2,3.8,170,'#ffd8a0')): lamp(w,(PX+x,y,z),c,e,.7)
        orbs(w,('#ffcf90','#ffb060'),70,(PX-3,PX+3,-3,2.5,.3,4),.035,.6,.1,5,.4,806)
    else:
        lamps(w,[((PX+x,y,z),.034,k) for x,y,z,k in((-1.9,-1.6,3.5,3),(1.9,-1.6,3.5,15),(-2.6,.4,3.2,12),(2.6,.4,3.2,5),(-.9,-2.4,3.9,16),(.9,-2.4,3.9,4),(-2.2,-2.7,3.0,1),(2.2,-2.7,3.0,13))],'odl',.28,10)
        for x,y,z,e,c in((-2.2,3.3,2.8,190,'#ffffff'),(2.6,2.6,2.6,150,'#fff0d0'),(0,-2.2,4.0,230,'#e8f8ff'),(0,-3.4,2.1,60,'#ffd890')): lamp(w,(PX+x,y,z),c,e,.7)
        fall(w,('#e83a2c','#2ab8d0','#ffffff','#ffd24a'),170,(PX-3,PX+3,-3.4,2.6,0,5),(.1,.1,-.6),.10,.6,2.4,'flower',.4,807,1.2); orbs(w,('#ffffff','#8ae8ff','#ffe08a'),60,(PX-3,PX+3,-3,2.4,.4,4),.045,.7,.15,6,.45,808)
def jarS():
    S={}
    for z,R in enumerate((3.4,4.2,4.6,4.6,4.6,4.6,4.6,4.2,3.4)):
        for a,b in cellround(R):
            if math.hypot(a,b)>R-1.0 or z==0: S[(a,b,z)]='glass'
    for z in(9,10): [S.__setitem__((a,b,z),'gldP') for a,b in cellround(3.4)]
    return S
# ---------------------------------------------------------------- night Bosphorus
def yaliS(c,r,W_=13,H=13,D=8,roof='roofc'):
    S={}
    for a in range(W_):
        for z in range(H):
            for b in range(D):
                if a in(0,W_-1) or b in(0,D-1): S[(a-W_//2,-b,z)]=c
            fl=z%5
            if 1<=fl<=3 and a%3==1: S[(a-W_//2,0,z)]='mosB' if r.random()<.75 else 'win'+'A' if False else 'mosB' if r.random()<.5 else 'daywin' if False else 'nightst'
            if fl==4: S[(a-W_//2,1,z)]='whst'
    for a in range(4,W_-4): 
        for z in range(5,H-1): S[(a-W_//2,1,z)]=c; S[(a-W_//2,2,z)]='mosB' if a%2 and z%5 in(1,2,3) else 'whst'
    for k in range(6): 
        for a in range(-1+k,W_+1-k):
            for b in range(-1+k//2,D+1-k//2): 
                if a in(-1+k,W_-k) or b in(-1+k//2,D-k//2) or k==5: S[(a-W_//2,-b,H+k)]=roof
    return S
def camiS(R=11,h=10,mh=36):
    """Ottoman mosque with four minarets, 0.5 m blocks"""
    S={}; X=R+3
    for a in range(-X,X+1):
        for b in range(-X,X+1):
            for z in range(h):
                if abs(a)==X or abs(b)==X: S[(a,b,z)]='mosB' if z%4 in(1,2) and (a if abs(b)==X else b)%3==1 else 'mosA'
            S[(a,b,h)]='ldA' if max(abs(a),abs(b))>R else 'mosA'
    for dx,dy in((0,R),(0,-R),(R,0),(-R,0)): hdome(S,dx,dy,h-1,R*.55,'ldA')
    for sx_ in(-1,1):
        for sy in(-1,1): hdome(S,sx_*(R-1),sy*(R-1),h,3.6,'ldA')
    for z in range(h,h+5):
        for a,b in cellround(R*.92):
            if math.hypot(a,b)>R*.92-1.4: S[(a,b,z)]='mosB' if z in(h+2,h+3) and int((math.atan2(b,a)/tau+1)*24)%2 else 'mosA'
    hdome(S,0,0,h+5,R*.95,'ldA','gldP',.86)
    for sx_ in(-1,1):
        for sy in(-1,1):
            x,y=sx_*(X+2),sy*(X+2)
            for z in range(mh):
                q=1.5 if z<h else 2.6 if z%11==10 else 1.0; [S.__setitem__((x+a,y+b,z),'lampbox' if z%11==10 and math.hypot(a,b)>1.8 else 'mosA') for a,b in cellround(q)]
            for k in range(7): [S.__setitem__((x+a,y+b,mh+k),'ldA') for a,b in cellround(1.5-k*.22)]
            S[(x,y,mh+7)]=S[(x,y,mh+8)]='gldP'
    return S
def kizkulesi():
    """tower on its own small island, 0.25 m blocks"""
    S={}; r=random.Random(2)
    for a,b in cellround(15):
        d=math.hypot(a,b)
        for z in range(-6,int(2-(d/15)**2*5)+1): S[(a,b,z)]='rokA' if r.random()<.6 else 'rokB'
    for a in range(-12,8):
        for b in range(-6,7):
            for z in range(3,10):
                if a in(-12,7) or b in(-6,6): S[(a,b,z)]='mosB' if z in(5,6) and (a+b)%3==0 else 'whst'
    for k in range(5): [S.__setitem__((a,b,10+k),'roofc') for a in range(-13+k,9-k) for b in range(-7+k,8-k)]
    for z in range(3,34):
        for a in range(-4,5):
            for b in range(-4,5):
                if max(abs(a),abs(b))==4: S[(a+1,b,z)]='whcarv' if z in(16,24,33) else 'mosB' if z in(19,20,28,29) and (a if abs(b)==4 else b) in(-2,0,2) else 'whst'
    [S.__setitem__((a+1,b,24),'walnd') for a in range(-6,7) for b in range(-6,7)]; [S.__setitem__((a+1,b,25),'gldP') for a in range(-6,7) for b in range(-6,7) if max(abs(a),abs(b))==6 and (a+b)%2]
    for z in range(34,39): [S.__setitem__((a+1,b,z),'lampbox' if (a+b)%2 else 'whst') for a,b in cellround(3) if math.hypot(a,b)>2]
    hdome(S,1,0,39,4,'ldA','gldP',1.2); [S.__setitem__((1,0,z),'gldP') for z in range(45,52)]; [S.__setitem__((1+k,0,50-q),'curt') for k in range(1,6) for q in range(3)]
    return S
def hullS():
    """painted rowing boat around the bed, 7 cm blocks"""
    S={}
    for y in range(-37,12):
        u=(y+13)/25; hw=17.5*math.sqrt(max(0,1-abs(u)**2.6))
        for z in range(-6,5):
            q=int(hw*(1-.10*max(0,-z)/6)-(1 if z<-3 else 0)); 
            for sg in(-1,1):
                for k in(0,1): 
                    if q-k>=0: S[(sg*(q-k),y,z)]=('dor5','dor5','sailw','curt','dor5','gldP')[max(0,min(5,(z+6)//2))]
            if z==-6 or abs(u)>.93: [S.__setitem__((a,y,z),'dor5') for a in range(-q,q+1)]
    return S
def sailS(nx=46,nz_=34):
    S={}; Q=('qlA','qlB','qlC','qlD','qlE','qlF')
    for a in range(nx):
        for z in range(nz_):
            m=min(a,nx-1-a,z,nz_-1-z); y=-int(3.2*sin(pi*a/(nx-1))*sin(pi*z/(nz_-1))); S[(a-nx//2,y,z)]=Q[(a//4*2+z//4*3)%6] if m<4 else 'sailw' if (a//6+z//6)%2 else 'ivory'
            S[(a-nx//2,y-1,z)]='ivory'
    return S
def bogaz(w,BT,t0,t1):
    r=random.Random(12); cs=('#122a78','#18388c','#0e2064','#2448a4','#1a3080')
    seablocks(w,-.55,(PX-44,PX+44,-76,10),.8,.16,cs,41,.55,1.3,1.4,lambda x,y:abs(x-PX)<1.0 and -2.2<y<.3,False)
    emit(w,kizkulesi(),.25,(PX-7.2,-20,-.3),near=nof,nm='kule'); C_={}; [C_.__setitem__(k,v) for k,v in camiS().items()]; multiw('cami',[(C_,.5,TR(PX+21,-58,5)),(C_,.38,TR(PX-30,-66,4)),(C_,.30,TR(PX+4,-78,3))],w)
    Yc=[('wrose','roofc'),('wcream','roofc'),('wteal','rooft'),('yalA','roofc'),('wmust','roofo'),('wblue','roofc'),('whst','rooft')]; YL=[yaliS(c,random.Random(i),13 if i%2 else 11,13 if i%3 else 10,8,q) for i,(c,q) in enumerate(Yc)]; it=[]
    for i in range(18): it.append((YL[i%7],.42,TR(PX+(-1 if i%2 else 1)*(17+r.uniform(0,3)+(i//2)*.9),-14-(i//2)*6.2,-.2)@RZ((1 if i%2 else -1)*rad(-58))))
    for i in range(15): it.append((YL[(i*3)%7],.40,TR(PX-34+i*5.0,-70-r.uniform(0,4),.2)))
    for i in range(22): it.append((YL[(i*5)%7],.34,TR(PX+(-1 if i%2 else 1)*r.uniform(24,38),-r.uniform(24,66),r.uniform(3.5,6.5))@RZ((1 if i%2 else -1)*rad(-40))))
    multiw('yali',it,w); H_={}
    for a in range(-90,91):
        for b in range(-190,-20):
            x,y=a*.5,b*.5; q=max(0,(abs(x)-17-(-y)*.02))/20; h=int(12*min(1,q)**.7+2*nz(x,y,.12,3)) if q>0 else (int(5+3*nz(x,y,.1,4)) if y<-72 else 0)
            if h>0: H_[(a,b,h-1)]='gmon' if nz(a,b,.2,3)>0 else 'gmud'; H_[(a,b,h-2)]='gmon'
    emit(w,H_,.5,(PX,0,-.6),near=nof,nm='hills')
    cy=[((PX+sg*r.uniform(19,38),-r.uniform(18,66),r.uniform(3,7)),r.uniform(2.4,4.4)) for sg in(-1,1) for _ in range(26)]; cubes([((p[0],p[1],p[2]+h*k/5),(h*.30*(1-k/6.5),h*.30*(1-k/6.5),h/5)) for p,h in cy for k in range(6)],plainmat('cypr','#1c4a48',.05),w,'cypr')
    BR={}
    for sg in(-1,1):
        for z in range(0,46): [BR.__setitem__((sg*34+a,b,z),'curt' if z%9==0 else 'sadc' if False else 'whst') for a in(-1,0,1) for b in(-2,2)]
    [BR.__setitem__((a,b,20),'mosA') for a in range(-80,81) for b in(-1,0,1)]; emit(w,BR,.5,(PX,-74,-.5),near=nof,nm='bridge')
    pts=[((PX+a*.5,-73.4,10.2+ (abs((a+34)%68-34)/34)**2*12),.42) for a in range(-80,81,2)]; o=cubes([(p,(.26,.26,.26)) for p,_ in pts],plainmat('brl','#ff9ac8',5,fog=False),w,'brl'); o.visible_shadow=False; halo(w,[(p,1.6) for p,_ in pts[::2]],'#ff8ac0',.4)
    gl=[((PX+7*(.25+r.random()*.75)+(r.random()-.5)*(3-y*.10)-6.0*(y+60)/60*.9,y,-.10),(r.uniform(.3,1.3),.10,.03)) for y in [r.uniform(-60,-3) for _ in range(210)]]; o=cubes(gl,plainmat('glit','#ffe6a8',3.2,fog=False),w,'glit'); o.visible_shadow=False
    CR=crescentS(); multiw('ay',[(CR,.34,TR(PX+7,-88,30)@RY(rad(-24)))],w,.95); halo(w,[((PX+7,-84,30),44)],'#ffe0a0',.36,1.5,.05,near_=20); stars(w,760,(PX,0,0),60,110,.46,51,4.5)
    shootstars(w,[((PX-24,-80,40),(PX-4,-80,30),10.55,.5),((PX+26,-82,44),(PX+6,-82,36),11.2,.5)]) if False else None
    BO=boatS('curt'); [w.wave(o) for o in ()]; multiw('kayik',[(BO,.09,TR(PX+5.6,-13,-.35)@RZ(.5)),(BO,.09,TR(PX-10,-32,-.3)@RZ(-.4)),(BO,.10,TR(PX+11,-28,-.3)@RZ(1.0))],w,.12); halo(w,[((PX+5.6,-13,1.0),1.8),((PX-10,-32,1.0),1.8),((PX+11,-28,1),1.8)],'#ffc060',.5)
    whale(w,lambda t:(PX+15-3.4*(t-t0)*1.7,-36,15.5+.9*sin(t*1.2),180,6*sin(t*1.3)),.50)
    kid(solo(hullS(),.07,(-.035,-.035,0),.10,'hull',*BTS(t0,t1)),BT); sl=solo(sailS(),.072,(-.036,-.036,0),.16,'sail',*BTS(t0,t1)); kid(sl,BT); [setattr(o,'location',(0,-2.42,2.02)) for o in sl]
    MS={}; [MS.__setitem__((a,0,z),'mahog') for a in(0,1) for z in range(0,70)]; [MS.__setitem__((x,0,z),'mahog') for x in range(-25,26) for z in(28,63)]; [MS.__setitem__((a,0,70+z),'gldP') for a in(0,1) for z in range(3)]; q=solo(MS,.072,(-.036,-.036,0),.06,'mast',*BTS(t0,t1)); kid(q,BT); [setattr(o,'location',(0,-2.62,0)) for o in q]
    for x,y,z,e,c in((-2.2,3.6,3.4,250,'#cfdcff'),(2.8,2.8,2.6,170,'#ffd0a0'),(0,.9,5.0,90,'#ffe0b0'),(-7,-14,7,320,'#ffd8a0')): lamp(w,(PX+x,y,z),c,e,.8)
    orbs(w,('#ffe08a','#8ac8ff','#ffffff'),70,(PX-5,PX+5,-9,3,.2,6),.05,1.0,.25,7,.5,811)
def BTS(t0,t1): return (t0+.5/FPS,t1+.45)
# ---------------------------------------------------------------- tulips
def tulS(c,h=6,op=0):
    S={(0,0,z):'tlS' for z in range(h)}; [S.__setitem__(k,'tlS') for k in((1,0,1),(2,0,2),(2,0,3),(-1,0,0),(-2,0,1),(-2,0,2),(0,1,1),(0,2,2))]
    for a,b in cellround(1.5): S[(a,b,h)]=c
    for k in(1,2,3):
        for a,b in cellround(2.3): 
            if math.hypot(a,b)>1.2 or k==1: S[(a,b,h+k)]=c
    for a,b in((2,0),(-2,0),(0,2),(0,-2),(1,1),(-1,-1),(1,-1),(-1,1)): S[(a,b,h+4)]=c
    if op: [S.__setitem__((a*(1 if abs(a)<2 else 1),b,h+5),c) for a,b in((3,0),(-3,0),(0,3),(0,-3))]; S[(0,0,h+2)]='tlU'
    return S
TLC=('tlR','tlY','tlP','tlW','tlV','tlO'); TLH={'tlR':'#e02838','tlY':'#ffd040','tlP':'#ff8ab8','tlW':'#fff4e4','tlV':'#8a48d0','tlO':'#ff8a30'}
def koskS():
    """white and rose wooden pavilion, 0.25 m blocks"""
    S={}; r=random.Random(3)
    for fl,(W_,D,z0,H) in enumerate(((22,14,2,11),(16,10,14,9))):
        for a in range(-W_//2,W_//2+1):
            for b in range(-D//2,D//2+1):
                for z in range(z0,z0+H):
                    if abs(a)==W_//2 or abs(b)==D//2: S[(a,b,z)]='rosecarv' if z in(z0,z0+H-1) else 'warmwin' if (a if abs(b)==D//2 else b)%4 in(1,2) and z0+2<z<z0+H-3 else 'whst'
                S[(a,b,z0+H)]='whcarv'
        for k in range(5): [S.__setitem__((a,b,z0+H+1+k),'roofo') for a in range(-W_//2-2+k,W_//2+3-k) for b in range(-D//2-2+k,D//2+3-k) if fl or max(abs(a)-8,abs(b)-5)>=0]
    [S.__setitem__((a,b,z),'whcarv') for a in range(-14,15) for b in range(-10,11) for z in(0,1)]; hdome(S,0,0,28,4,'rosedome'); return S
def laleler(w,t0,open_):
    r=random.Random(9); TU=[tulS(c) for c in TLC]; TO=[tulS(c,6,1) for c in TLC]; it=[]; far={c:[] for c in TLC}; fs=[]
    band=lambda x:TLC[int((x+60)//1.15)%6]
    for i in range(-17,18):
        for j in range(-26,13):
            x,y=i*.19+r.uniform(-.04,.04),j*.19+r.uniform(-.04,.04)
            q=y+.80
            if (abs(x)<.98 and -1.05<q<1.25) or (-3.0<q<-1.68 and abs(x)<2.78): continue
            c='tlR' if -3.5<q<-1.2 and abs(x)<3.1 else band(x); it.append(((TO if r.random()<.35 else TU)[TLC.index(c)],r.uniform(.028,.036),TR(PX+x,y,-.02)@RZ(r.uniform(0,6))))
    multiw('lale',it,w)
    for j in range(-185,30):
        y=j*.34; hw=6+.62*max(0,-y); n=int(hw/.34)
        for i in range(-n,n+1):
            x=i*.34+r.uniform(-.06,.06)
            if abs(x)<3.35 and -5.0<y<2.45: continue
            z=.55*math.sin(x*.06)*sm(-y,8,30)+sm(-y,20,60)*3.5*(1+nz(x,y,.03,2)); far[band(x)].append(((PX+x,y,z+.24),(.19,.19,.22)))
    for c,q in far.items(): cubes(q,plainmat('lalf'+c,TLH[c],.16),w,'lalf').visible_shadow=False
    vs=[((PX+a*1.0,b*1.0,(.55*math.sin(a*.06)*sm(-b,8,30)+sm(-b,20,60)*3.5*(1+nz(a,b,.03,2)))-.25),(1.0,1.0,.5)) for a in range(-46,47) for b in range(-72,12)]; cubes(vs,plainmat('lalg','#3f9a3c',.05),w,'lalg')
    PA={}; [PA.__setitem__((a,b,-1),'lawn' if (a+b)%2 else 'lawnb') for a in range(-8,9) for b in range(-9,11)]; emit(w,PA,.125,(PX,-.75,.02),near=nof,nm='lawnp')
    multiw('kosk',[(koskS(),.25,TR(PX-7,-30,2.2)@RZ(.3))],w); B_L={}
    for x,y,h in((-52,-60,13),(50,-70,15),(30,-110,14),(-70,-120,15),(74,-40,14),(-30,-150,13)): blossom(B_L,x,y,8,h,9,('blos1','blos2','blos3','blos2'),r)
    emit(w,B_L,.25,(PX,0,0),near=nof,nm='erguvan')
    glowball(w,'gunes',9,.9,'#fff0b0',2.4,(PX+9,-84,12),'y',None,'#ffb070'); halo(w,[((PX+9,-80,12),60)],'#ffc080',.42,1.4,.05,near_=20)
    puffs(w,[(PX+x,y,z,s_,i%6,.6) for i,(x,y,z,s_) in enumerate(((-26,-96,24,1.4),(28,-100,28,1.3),(0,-110,34,1.5),(-56,-100,18,1.4),(58,-90,20,1.4)))],('puffa','blos4','blos2'),.12)
    for x,y,z,e,c in((-2.4,3.0,3.4,170,'#fff0dc'),(2.6,1.6,3.0,140,'#ffd0b0')): lamp(w,(PX+x,y,z),c,e,.9)
    fall(w,('#ff6a5a','#ffd84a','#ffb0d0','#ffffff'),360,(PX-5,PX+5,-9,3,0,6),(.9,.4,-.5),.12,.9,2.8,'flower',.42,815,1.0); butterflies(w,(('#ffd64a','#ff8a2c'),('#ffffff','#ffb0d0'),('#8ac8ff','#ffffff')),14,(PX-4,PX+4,-5,1,.5,2.6),.24,816,1.2,2.0); orbs(w,('#fff0a0','#ffc0d0'),70,(PX-5,PX+5,-7,2,.2,3),.045,.9,.25,6,.45,817)
# ---------------------------------------------------------------- tea glass
def lemonS(R=16):
    S={}
    for a,b in cellround(R):
        d=math.hypot(a,b); th=(math.atan2(b,a)/tau*9)%1
        for z in(0,1,2): S[(a,b,z)]='lemB' if d>R-1.5 else 'lemC' if d>R-3.2 or d<1.6 or abs(th-.5)>.5-.55/max(d*.7,1) else 'lemA'
    return S
def spoonS(L=30):
    S={(0,0,-k):'stpo' for k in range(L)}; [S.__setitem__((a,b,-k),'gldP') for k in(0,1,2) for a,b in((1,0),(-1,0),(0,1),(0,-1))]
    for a in range(-4,5):
        for c in range(-6,7):
            if (a/4.3)**2+(c/6.4)**2<=1: S[(a,0,-L-5+c)]='stpo'; S[(a,-1,-L-5+c)]='stpo' if (a/3)**2+(c/5)**2<=1 else 'trsA' if False else 'stpo'
    return S
def glassS(R=17,z0=-26,top=4,tea=True):
    """tulip shaped tea glass, 0.25 m blocks; rim at z=top"""
    S={}
    for z in range(z0,top+1):
        u=(z-z0)/(top-z0); q=R*(.62+.30*abs(cos(pi*min(1,u*1.18)))**1.3+.10*u**4) if u<.86 else R*(.94+.06*(u-.86)/.14)
        for a,b in cellround(q):
            d=math.hypot(a,b)
            if d>q-1.0: S[(a,b,z)]='gldP' if z>=top-0 or z==z0+1 else 'glass' if (z>-1 or not tea) else 'teaA'
            elif z==z0: S[(a,b,z)]='sugr'
    return S
def demlikS():
    """double teapot, 0.5 m blocks"""
    S={}; lathe([9,11,12,12.5,12.5,12,11,9,7.5],lambda z,d,th:'gldP' if z in(0,8) else 'stpo',S); lathe([7,8.5,9.5,10,9.6,8.4,6.6,4.6,2.4],lambda z,d,th:'gldP' if z in(0,6) else 'stpo',S,z0=9)
    for z in range(3): [S.__setitem__((a,b,18+z),'curt') for a,b in cellround(1.6)]
    for z0,q in((1,13),(10,11)):
        for k in range(8): S[(-q-(3 if 1<k<6 else 1),0,z0+k)]=S[(-q-(3 if 1<k<6 else 1),1,z0+k)]='walnd'
        for k in range(9): [S.__setitem__((q-1+k//1,b,z0+2+k),'stpo') for b in(-1,0,1)]
    return S
def heartS(R=6,c=('puffa','puffb')):
    return {(x,y,z):c[(x+z)%2] for x in range(-R-1,R+2) for y in(-1,0,1) for z in range(-R-1,R+2) if heart2(x/(R*.86),(z)/(R*.86)) and (abs(y)<1 or heart2(x/(R*.62),z/(R*.62)))}
def cay(w,LM,t0,t1):
    r=random.Random(14); tc=('#c82a0c','#d83c10','#b82008','#e85418','#c83010')
    seablocks(w,-.12,(PX-4.5,PX+4.5,-4.5,4.5),.25,.035,tc,61,1.1,1.5,.5,lambda x,y:math.hypot(x-PX,y)>4.15,False,None,.10,.30); emit(w,glassS(),.25,(PX,0,0),near=nof,nm='bardak')
    D_={}
    for a,b in cellround(56): 
        d=math.hypot(a,b); D_[(a,b,-15)]='trsA' if d<50 else 'stpo'
        if d>53: D_[(a,b,-14)]=D_[(a,b,-13)]='stpo'
        if d<17: D_[(a,b,-14)]='scrA' if d<16 else 'gldP'
        if 14.5<d<17: D_[(a,b,-13)]='scrA' if d<16 else 'gldP'
    emit(w,D_,.5,(PX,0,0),near=nof,nm='tepsi')
    dq=lathe([5,8,11,13],'scrA'); LK={}
    for i,(x,y,z) in enumerate([(x,y,z) for z in range(3) for x in range(-2+z,3-z) for y in range(-2+z,3-z)]): put3(LK,x*5-2,x*5+1,y*5-2,y*5+1,4+z*5,7+z*5,('lokA','lokB','lokC')[(x+2*y+z)%3])
    BK={}; [put3(BK,x*6-2,x*6+2,y*6-2,y*6+2,4,8,'bakA') for x in range(-1,2) for y in range(-1,2)]; [put3(BK,x*6-1,x*6+1,y*6-1,y*6+1,9,9,'bakB') for x in range(-1,2) for y in range(-1,2)]; SG={}; [put3(SG,x,x+5,y,y+5,z,z+5,'sugr') for x,y,z in((-10,-4,4),(-3,-7,4),(3,-2,4),(-5,1,4),(-4,-4,10),(1,-3,10),(-2,-2,16))]
    G2=glassS(17,-26,4,True); [G2.__setitem__((a,b,-1),'teaB') for a,b in cellround(15.5)]
    multiw('masa',[(demlikS(),.52,TR(PX+11,-22,-7)@RZ(.35)),(dq,.42,TR(PX-9.5,-11,-7)),(LK,.42,TR(PX-9.5,-11,-6.8)),(dq,.42,TR(PX+10.5,-7.5,-7)),(BK,.42,TR(PX+10.5,-7.5,-6.8)),(SG,.36,TR(PX-2.5,-17,-8.6)),(G2,.22,TR(PX-12.5,-24,-1.3))],w)
    WN={}
    for a in range(-46,47):
        for z in range(-16,42):
            fr=a%23 in(0,1) or z%19 in(0,1); 
            if fr: WN[(a,0,z)]=WN[(a,1,z)]='waln'
            elif abs(a)>=0 and nz(a,z,.09,5)>.25 and z>10: WN[(a,-2,z)]='puffb'
        for q in range(0,4): WN[(a,q,-16)]='walnc'
    for sg in(-1,1):
        for z in range(-16,42): [WN.__setitem__((sg*(38+k)+(1 if z%6<3 else 0),2+(k%3==0),z),'damask' if False else 'burgst' if k%4 else 'curt') for k in range(0,12)]
    emit(w,WN,.5,(PX,-37,0),near=nof,nm='pencere')
    puffs(w,[(PX+x,y,z,s_,i%6,.25) for i,(x,y,z,s_) in enumerate(((6,-14,9,.42),(9,-17,13,.55),(12,-21,17,.7),(-10,-22,8,.4),(-8,-23,12,.5)))],('puffa','puffa','puffb'),.25)
    kid(solo(lemonS(),.085,(-.0425,-.0425,-.10),.18,'limon',*BTS(t0,t1)),LM); HS_=heartS()
    for i,(x,y,s_,t_) in enumerate(((-1.5,-2.2,.075,14.9),(1.4,-2.9,.095,15.3),(-.5,-3.3,.115,15.7),(1.9,-1.6,.06,16.0),(-2.1,-3.0,.09,15.1))):
        e=empty('buhar'); kid(noshadow(solo(HS_,s_,(-s_/2,)*3,.32,'buhar',t0+.5/FPS,t1+.4)),e); anim(e,lambda t,x=x,y=y,i=i,t_=t_:((PX+x+.2*sin(t*1.6+i),y,.3+1.25*max(0,t-t_+.4)),(0,10*sin(t*2+i),20*sin(t*1.4+i)),.05+.95*sm(t,t_,t_+.5)*(1-sm(t,t1,t1+.35))),t0,t1+.4,True,True)
    for x,y,z,e,c in((-2.4,3.6,3.4,230,'#fff0dc'),(2.8,2.8,3.0,190,'#ffc890'),(0,-3,4,200,'#ffd0a0'),(5,-12,6,420,'#ffe0b0'),(-9,-8,2,300,'#ffe8c8')): lamp(w,(PX+x,y,z),c,e,.8)
    orbs(w,('#ffd08a','#ffffff','#ff9a6a'),80,(PX-4,PX+4,-5,3,.2,5),.045,.8,.35,6,.45,819); fall(w,('#ffffff','#ffd86a'),60,(PX-4,PX+4,-4,3,0,5),(.1,0,-.35),.07,.6,2,'flower',.4,820,1.2)
# ---------------------------------------------------------------- Cappadocia
def periS(h,R,seed,cap=True,win=True):
    """fairy chimney, 0.5 m blocks"""
    S={}; r=random.Random(seed)
    for z in range(h):
        q=R*(1-.62*(z/h)**.8)+.9*nz(seed*3,z,.25,seed)
        for a,b in cellround(q+1):
            d=math.hypot(a,b)+.9*nz(a+seed*9,b+z*.4,.35,2)
            if q-1.9<d<=q: S[(a,b,z)]='tufA' if (z//3)%2 else 'tufB'
    if cap:
        q=R*.62
        for k in range(5): [S.__setitem__((a,b,h+k),'tufC') for a,b in cellround(q*(1.0,1.25,1.15,.8,.4)[k])]
    if win:
        for z in range(3,h-3,5):
            q=R*(1-.62*(z/h)**.8)+.9*nz(seed*3,z,.25,seed); x=r.randint(-2,2)
            for a in(x,x+1):
                for c in(0,1,2):
                    ys=[b for (aa,b,cc) in S if aa==a and cc==z+c]
                    if ys: S[(a,max(ys),z+c)]='mosB' if c<2 else 'tufD'
    return S
STYLES['quick']=((0,0,0),.12)
def grownq(w,S,size,org,t0,fn,t1,em=0,nm='grownq'):
    """like grown(), but every block is there almost at once: a carpet that rolls out"""
    g=wavegroup(nm+str(round(t0*100)),t0,t1,'quick','cut',PX); obs=tomesh(facegen(S,size,org,lambda q:False,em,fn),nm,size,org)
    for o in obs: o.modifiers.new('W','NODES').node_group=g; show(o,t0,t1); o.visible_shadow=False
    return obs
def halikS(nx=31,ny=88):
    S={}
    for a in range(nx):
        for b in range(ny):
            m=min(a,nx-1-a); n=min(b,ny-1-b); q=min(m,n); k=abs(a-nx//2); d=(k+abs((b%22)-11))
            S[(a-nx//2,-b,0)]='gldP' if q==0 else 'klB' if q in(1,2,3) else 'gldP' if q==4 else ('klC' if d<4 else 'sdC' if d<6 else 'klA' if d>12 else 'lpsA')
    return S
def kapadokya(w,t0,tu,YE):
    """couple's ledge at y 0, the other one at y=YE; the carpet is the bridge"""
    r=random.Random(21); S={}
    for a in range(-26,27):
        for b in range(-1,26):
            e=-1+int(1.6*nz(a,0,.3,5)); 
            if b<e: continue
            S[(a,b,-1)]='tufA' if nz(a,b,.25,2)>-.1 else 'tufD'
            if b<e+2: [S.__setitem__((a,b+(k//5),-1-k),'tufA' if (k//3)%2 else 'tufB') for k in range(1,34)]
    y0=int(YE*2)
    for a in range(-40,41):
        for b in range(y0-40,y0+2):
            e=y0+1+int(1.6*nz(a,3,.3,8))
            if b>e: continue
            h=0 if abs(a)<8 else int(3*abs(nz(a,b,.12,6))+(abs(a)-8)*.10); S[(a,b,-1+h)]='tufA' if nz(a,b,.25,4)>-.1 else 'tufD'; S[(a,b,-2+h)]='tufB'
            if b>e-2: [S.__setitem__((a,b-(k//5),-1-k),'mosB' if k in(9,10,19,20) and a%6 in(2,3) else 'tufA' if (k//3)%2 else 'tufB') for k in range(1,34)]
    emit(w,S,.5,(PX,0,0),near=nof,nm='kaya'); PR=[periS(26,7,1),periS(20,6,2),periS(32,8,3),periS(16,5,4),periS(23,7,5,False)]; it=[]
    for i,(x,y,z,k,s_) in enumerate(((-7.5,YE-3,0,1,.34),(7.2,YE-2.5,0,0,.32),(-12,YE-8,0,2,.45),(12.5,YE-9,0,1,.5),(4.6,YE-9,0,3,.4),(-4.4,YE-11,0,0,.42),(-9.5,3,-13,2,.5),(10,2,-14,0,.5),(-7,-4,-15,1,.5),(7.6,-4.5,-15,2,.42),(-13,-6,-15,0,.5),(14,-6,-15,3,.6),(-3.8,-4.4,-15.5,3,.4),(3.9,-3.6,-15.5,4,.4))): it.append((PR[k],s_,TR(PX+x,y,z)@RZ(i*.4-.9)))
    for i in range(46): it.append((PR[i%5],r.uniform(.4,.8),TR(PX+r.uniform(-60,60),YE-r.uniform(14,80),r.uniform(-3,1))@RZ(r.uniform(-.5,.5))))
    multiw('peri',it,w); slabk(w,-120,120,-200,60,-16,'#e8a070',.05); slabk(w,-90,90,-200,YE-20,-1.2,'#f0b080',.05)
    MS={}; [MS.__setitem__((a,b,z),'mesa2' if (z//2)%2 else 'tufA') for a in range(-60,61) for b in(0,1) for z in range(0,int(9+4*nz(a,0,.08,3)))]; emit(w,MS,1.6,(PX,-112,-2),near=nof,nm='mesa')
    bl=[airballoon(*c) for c in(('klA','ivory'),('klB','lemonb'),('klC','ivory'),('coralb','ivory'))]; multiw('uzbal',[(bl[i%4],r.uniform(.16,.30),TR(PX+x,y,z)) for i,(x,y,z) in enumerate(((-12,-44,13),(9,-50,18),(-22,-64,22),(20,-60,11),(2,-74,26),(-6,-80,14),(30,-80,24),(-34,-84,16),(14,-90,32),(-16,-96,34)))],w,.12)
    glowball(w,'gunk',9,1.0,'#ffe0a0',2.6,(PX-12,-104,13),'y',None,'#ff9a50'); halo(w,[((PX-12,-100,13),64)],'#ffa860',.46,1.4,.05,near_=20)
    for x,y,z,e,c in((-2.4,3.4,3.6,210,'#ffe8c8'),(2.6,2.6,2.6,160,'#ffb880'),(-2.0,YE+3.4,3.2,220,'#fff0d8'),(2.2,YE+2.6,2.8,170,'#ffb080')): lamp(w,(PX+x,y,z),c,e,.8)
    fall(w,('#ffd070','#ff8a5a','#fff0d0'),180,(PX-6,PX+6,YE-4,3,-1,7),(1.2,.3,-.3),.09,.7,2.6,'flower',.4,823,1.4); orbs(w,('#ffe0a0','#ffb070'),70,(PX-6,PX+6,YE-3,3,.2,5),.05,.9,.3,6,.45,824)
    HL=halikS(); fnc=lambda q:.0+(tu-t0)*max(0,-q[1])/8.8; grownq(w,HL,.1,(PX-.05,-.05,.02),t0,fnc,SP(w)[1],.16,'hali')
# ---------------------------------------------------------------- cistern
def sutunS(h=26,k=0):
    """column with a carved capital, 0.2 m blocks"""
    S={}
    for z in range(h):
        q=3.0 if z in(0,1) else 2.4 if z==2 else 1.9-.012*z; [S.__setitem__((a,b,z),'cisD' if z<3 else 'cisB' if k and z%7 in(3,) else 'cisA') for a,b in cellround(q) if math.hypot(a,b)>q-1.6]
    for j in range(5): q=2.2+j*.62; [S.__setitem__((a,b,h+j),'cisB') for a in range(-int(q),int(q)+1) for b in range(-int(q),int(q)+1)]
    return S
def sarnic(w,Y0):
    r=random.Random(31); xs=[-14.8,-11.1,-7.4,-3.1,3.1,7.4,11.1,14.8]; ys=[6-3.7*i for i in range(17)]
    SU=[sutunS(26,0),sutunS(26,1)]; multiw('sutun',[(SU[(i+j)%2],.2,TR(PX+x,y,-.55)) for i,x in enumerate(xs) for j,y in enumerate(ys)],w)
    V={}; Z=5.65
    for x0,x1 in zip(xs,xs[1:]):                                        # brick arches from column to column, both ways
        n=int((x1-x0)/.2)
        for y in ys:
            for i in range(n+1): u=i/n*2-1; z=Z+1.5*math.sqrt(max(0,1-u*u)); [V.__setitem__((round((x0+(x1-x0)*i/n)/.2),round(y/.2)+q,round(z/.2)+k),'cisC') for q in(-1,0,1) for k in(0,1)]
    for x in xs:
        for y0,y1 in zip(ys[1:],ys):
            n=int((y1-y0)/.2)
            for i in range(n+1): u=i/n*2-1; z=Z+1.2*math.sqrt(max(0,1-u*u)); [V.__setitem__((round(x/.2)+q,round((y0+(y1-y0)*i/n)/.2),round(z/.2)+k),'cisC') for q in(-1,0,1) for k in(0,1)]
    emit(w,V,.2,(PX,0,0),near=nof,nm='kemer'); T_={}
    for a in range(-34,35):
        for b in range(-112,16): T_[(a,b,0)]='cisC'
    emit(w,T_,.5,(PX,0,7.4),near=nof,nm='tavan')
    WK={}
    for a in range(-3,4):
        for b in range(-116,32): WK[(a,b,-1)]='cisD' if abs(a)==3 else 'mosA' if (a+b)%2 else 'cisB'
    for b in range(-116,32,8):
        for sg in(-1,1): [WK.__setitem__((sg*4,b,z),'walnd') for z in range(-3,4)]; WK[(sg*4,b,4)]='lampbox'
    for b in range(-116,32): 
        for sg in(-1,1): WK[(sg*4,b,2)]='gldQ'
    emit(w,WK,.25,(PX,0,0),near=nof,nm='yol')
    slabk(w,-80,80,-90,30,-.62,'#062028',.02); seablocks(w,-.46,(PX-16,PX+16,-56,8),.8,.025,('#0c3c48','#0a3440','#104a56','#0e4450'),71,.9,1.6,.3,lambda x,y:abs(x-PX)<.8,False,None,.06,.05)
    hl=[((PX+x,y,-.1),2.2) for x in xs for y in ys if abs(x)<12]; halo(w,hl,'#ff8a3c',.42,1.7,.08); o=cubes([((p[0]+.42*sg,p[1]+.2,-.34),(.14,.14,.10)) for p,_ in hl for sg in(-1,1)],plainmat('cisl','#ff9a44',7),w,'cisl'); o.visible_shadow=False
    halo(w,[((PX+sg*1.0,b*.25,1.1),.9) for b in range(-116,32,8) for sg in(-1,1)],'#ffb860',.5)
    for x in(-3,3): 
        for y in(1,-6.5,-14,-22): lamp(w,(PX+x,y,.5),'#ff8a40',190,.6)
    [lamp(w,(PX+sg*5.2,y,.2),'#28c8d8',240,.6) for sg,y in((-1,-3.5),(1,-9),(-1,-15),(1,-1))]
    pt=[((PX+r.choice((-1,1))*r.uniform(1.3,7),r.uniform(-20,5),-.27),(.10,.07,.02)) for _ in range(240)]; cubes(pt,plainmat('petw','#e8304a',.6),w,'petw').visible_shadow=False
    fall(w,('#e8304a','#ff6a7a','#ffd070'),150,(PX-4,PX+4,-16,3,-.3,5),(.1,.6,-.5),.11,.6,2.6,'flower',.5,827,1.2); orbs(w,('#ffb060','#6ae0d8'),60,(PX-5,PX+5,-18,2,.2,4),.04,.8,.1,6,.4,828)
    fall(w,('#bfe8f0',),120,(PX-8,PX+8,-20,3,-.4,7),(0,0,-6.0),.035,.02,.1,'box',.8,829,1.2)
# ---------------------------------------------------------------- balloons
BLN=None
def balonS():
    global BLN
    if BLN is None: BLN=[airballoon(a,b,c) for a,b,c in(('klA','ivory','gldP'),('klB','lemonb','gldP'),('klC','ivory','gldP'),('sdC','npD','gldP'),('coralb','ivory','teald'),('sdF','sdE','gldP'),('teald','lemonb','gldP'),('blos2','lpsA','gldP'))]
    return BLN
def balonlar(w,t0,t1):
    r=random.Random(44); BL=balonS(); BS_=basketS(); G_L=[[] for _ in range(4)]; HL=[]
    near=((-4.4,-7,.6,.20,0),(4.6,-8.5,3.6,.22,1),(-5.4,-13,7.6,.26,3),(5.4,-15,-2.8,.27,2),(-7.6,-9,-3.2,.23,6),(7.4,-6.5,8.4,.24,5),(-1.0,-19,11.5,.30,4),(1.6,-16,-7.5,.27,7))
    al=list(near)+[(r.uniform(-34,34),-r.uniform(20,86),r.uniform(-14,40),r.uniform(.24,.42),r.randrange(8)) for _ in range(74)]
    for i,(x,y,z,s_,k) in enumerate(al): G_L[i%4].append((BL[k],s_,TR(PX+x,y,z)@RZ(r.uniform(0,6)))); G_L[i%4].append((BS_,s_*.17,TR(PX+x,y,z-s_*19.5))); HL.append(((PX+x,y,z-s_*13.5),s_*9))
    for g,L in enumerate(G_L):
        obs=multiw('balon%d'%g,L,w,.18)
        for o in obs: anim(o,lambda t,g=g:((.35*sin(t*.8+g*1.6),0,.5*sin(t*.7+g*2.1)+.12*(t-t0)),),t0-.1,min(t1,DUR),step=2)
    halo(w,HL,'#ffb050',.50,1.6,.2,near_=2)
    seablocks(w,-30,(PX-110,PX+110,-170,40),3.4,.9,('#ffc8d8','#f8b4d0','#ffdce0','#e8a8d4','#ffd0c0'),81,.10,.7,3,None,True,None,.8,.22)
    puffs(w,[(PX+x,y,z,s_,i%6,.8) for i,(x,y,z,s_) in enumerate(((-22,-60,-16,1.7),(24,-64,-12,1.6),(0,-84,-18,2.0),(-44,-90,-8,2.0),(46,-90,-10,2.0),(14,-40,-22,1.3),(-14,-38,-24,1.3),(-30,-100,30,1.8),(34,-104,36,1.7)))],('puffa','blos4','blos2'),.16)
    glowball(w,'gunb',9,1.3,'#ffd8a0',2.4,(PX+16,-120,0),'y',None,'#ff8a70'); halo(w,[((PX+16,-114,0),80)],'#ff9a80',.48,1.4,.05,near_=20); stars(w,200,(PX,0,0),80,120,.45,61,2.4)
    for x,y,z,e,c in((-2.4,3.4,3.6,230,'#ffe0e4'),(2.6,2.6,1.6,180,'#ffb0a0'),(0,-2.4,4,150,'#c8b0ff')): lamp(w,(PX+x,y,z),c,e,.8)
    orbs(w,('#ffd0a0','#ffffff','#ffa0c0'),110,(PX-7,PX+7,-12,3,-4,8),.055,1.0,.4,6,.45,831); fall(w,('#e8304a','#ff7a8a','#ffd070'),110,(PX-6,PX+6,-10,3,-5,8),(.8,.2,.7),.12,.8,2.6,'flower',.5,832,1.4)
# ---------------------------------------------------------------- above the clouds at night
def kuleS():
    """round stone tower with a cone roof, 0.5 m blocks"""
    S={}
    for z in range(40):
        q=7 if z not in(26,27) else 8.4; [S.__setitem__((a,b,z),'gldP' if z==27 and (a+b)%2 and math.hypot(a,b)>7 else 'mosB' if z%8 in(4,5) and int((math.atan2(b,a)/tau+1)*16)%2 else 'mosA') for a,b in cellround(q) if math.hypot(a,b)>q-1.5]
    for k in range(20): q=8*(1-k/20); [S.__setitem__((a,b,40+k),'ldA' if k%5 else 'nightcarv') for a,b in cellround(q) if math.hypot(a,b)>q-1.6]
    for k in range(5): S[(0,0,60+k)]='gldP'
    return S
def bulutgece(w,t0,t1):
    r=random.Random(55); C_=camiS(); multiw('ustcami',[(C_,.42,TR(PX-10.5,-30,-14.5)@RZ(.35)),(C_,.55,TR(PX+17,-54,-17)@RZ(-.3)),(kuleS(),.32,TR(PX+7.4,-21,-15.5)),(C_,.5,TR(PX-27,-66,-15))],w)
    seablocks(w,-2.6,(PX-70,PX+70,-110,8),1.7,.42,('#6a74c8','#5a64b8','#8088dc','#4c56a4','#747ed0'),91,.16,.8,2.6,None,True,None,.9,.16)
    puffs(w,[(PX+x,y,z,s_,i%6,.5) for i,(x,y,z,s_) in enumerate(((0,-1.6,-1.15,.17),(-1.6,-.6,-1.3,.12),(1.6,-.7,-1.3,.12),(-6,-7,-2.0,.45),(6,-9,-2.2,.5),(0,-15,-2.4,.6),(-15,-18,-2.4,.8),(14,-24,-2.6,.9),(-4,-40,-3,1.2),(26,-40,-2,1.2),(-30,-46,-2,1.3)))],('skyb','puffc','nightst'),.13)
    CR=crescentS(); multiw('hilal',[(CR,.40,TR(PX-8,-96,27)@RY(rad(-28)))],w,1.05); halo(w,[((PX-8,-92,27),52)],'#ffe4b0',.40,1.5,.05,near_=20)
    stars(w,1100,(PX,0,0),60,115,.46,71,5); stars(w,120,(PX,0,0),60,110,.85,72,5)
    mw=[]
    for _ in range(900): u=r.uniform(-1,1); q=r.gauss(0,.10); mw.append(((PX+62*u+q*30,-104+abs(u)*18,24+36*u*.55+q*60+10),(r.uniform(.12,.34),)*3))
    for k,c in enumerate(('#b8c8ff','#ffd0f0','#fff4d8')): o=cubes(mw[k::3],plainmat('mw'+c,c,3.4,fog=False),w,'mw'); o.visible_shadow=False
    aurora(w,[((PX-30,-90,18),(PX+34,-96,24),16,'#5a7aff'),((PX-20,-98,30),(PX+40,-90,34),14,'#b86aff')],.45) if False else None
    for x,y,z,e,c in((-2.4,3.4,3.4,210,'#c8d8ff'),(2.6,2.6,2.4,140,'#a8b0ff'),(0,-2.6,4,170,'#dce4ff')): lamp(w,(PX+x,y,z),c,e,.8)
    orbs(w,('#ffffff','#a8c0ff','#ffe0a0'),120,(PX-6,PX+6,-9,3,-1,7),.05,.9,.3,8,.5,835)
# ---------------------------------------------------------------- star floor
def semahane(w,L0,ls,wl):
    """wl: world of the lamps, that fall out of the sky as stars"""
    r=random.Random(66); S={}; R=38
    for a,b in cellround(R):
        d=math.hypot(a,b); th=math.atan2(b,a)/tau; k8=(th*8)%1; q8=abs(k8-.5)*2; k16=(th*16)%1; q16=abs(k16-.5)*2; e1=7+7.5*q8; e2=17+8*q16
        S[(a,b,-1)]='semC' if d<1.6 or abs(d-e1)<.75 or abs(d-e2)<.8 or abs(d-28.5)<.6 or abs(d-R)<1 else 'semB' if d<e1 else 'semD' if d<e2 and (int(d)+int(th*32))%5==0 else 'semA' if d<e2 else 'semB' if d<28 and (int(d)+int(th*64))%4==0 else 'semA' if d<28 else ('semB' if int(th*48)%2 else 'semD')
        if d>R-3: S[(a,b,-2)]=S[(a,b,-3)]='semW'
    for i in range(16):
        t_=i/16*tau; cx,cy_=(R-1.5)*cos(t_),(R-1.5)*sin(t_)
        for z in range(0,24): q=2.0 if z in(0,1,22,23) else 1.2; [S.__setitem__((cell2(cx+a),cell2(cy_+b),z),'gldP' if z in(1,22) else 'semW' if q>1.5 else 'whst') for a,b in cellround(q)]
        for j in range(0,25):
            u=j/24; t2=t_+u*tau/16; z=24+int(7*math.sqrt(max(0,1-(2*u-1)**2))); [S.__setitem__((cell2((R-1.5+q)*cos(t2)),cell2((R-1.5+q)*sin(t2)),z+k),'semW' if k else 'gldP') for q in(-.6,.5) for k in(0,1,2)]
            for z2 in range(z+2,33): S[(cell2((R-1.5)*cos(t2)),cell2((R-1.5)*sin(t2)),z2)]='whcarv' if z2>30 else 'semW'
            S[(cell2((R-1.5)*cos(t2)),cell2((R-1.5)*sin(t2)),33)]='gldP'
    emit(w,S,.25,(PX-.125,-.125,0),near=nof,nm='sema')
    it=[]
    for ring_,(Rr,z,n) in enumerate(((2.9,4.0,16),(4.3,5.0,24),(5.7,3.9,28),(7.0,5.8,34),(3.6,6.6,20),(5.2,7.6,28),(2.2,8.4,14),(6.6,9.0,34),(4.4,10.2,26),(8.0,4.6,36))):
        RG={}; 
        for i in range(n):
            t_=(i+.5*(ring_%2))/n*tau; x,y=Rr*cos(t_),Rr*sin(t_)
            if y>1.2 and abs(x)<2.4 and z<5.5: continue
            it.append(((PX+x,y,z+.35*sin(i*2.4)+r.uniform(-.2,.2)),r.choice((.036,.042,.050)),(i*5+ring_*7)%18))
        RI=[((PX+Rr*cos(j/72*tau),Rr*sin(j/72*tau),z+1.35),(.07,.07,.07)) for j in range(72)]; cubes(RI,plainmat('ringg','#ffc850',.7),wl,'ringg').visible_shadow=False
    lamps(wl,it,'seml',.30,10); loopframe(wl,L0,ls)
    seablocks(w,-3.4,(PX-70,PX+70,-90,40),2.0,.40,('#5a5cb8','#4c4ea8','#7072d0','#3e4094','#8a7ad8'),97,.16,.8,2.6,lambda x,y:math.hypot(x-PX,y)<8,True,None,.9,.16)
    puffs(w,[(PX+13*cos(k/9*tau+.2),13*sin(k/9*tau+.2),-1.6+.3*sin(k*2),.62,k%6,.2) for k in range(9)],('skyb','puffc','nightst'),.14); stars(w,900,(PX,0,0),60,110,.46,73,5); CR=crescentS(); multiw('hilal2',[(CR,.40,TR(PX-8,-90,30)@RY(rad(-28)))],w,1.05); halo(w,[((PX-8,-86,30),52)],'#ffe4b0',.36,1.5,.05,near_=20)
    for x,y,z,e,c in((-2.2,3.2,3.2,240,'#ffe0b8'),(2.4,2.6,2.6,180,'#ffb0c0'),(0,-3.4,4.2,260,'#a8b8ff'),(-4.5,-3,3,240,'#ff9a60'),(4.5,-3,3,240,'#6ab0ff'),(0,0,7,260,'#ffd8a0')): lamp(w,(PX+x,y,z),c,e,1.0)
    fall(w,('#ff4a60','#ff8a9a','#ffd86a','#ffffff'),360,(PX-5,PX+5,-6,4,0,8),(.2,.1,-.7),.13,.8,2.6,'flower',.5,841,1.1); orbs(w,('#ffd070','#ff8ac0','#8ad0ff'),90,(PX-6,PX+6,-8,-1.6,.2,6),.05,.9,.22,7,.5,842)
