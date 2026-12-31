# ================= detailed sets for Chaar Kadam: buildings from half-size blocks (0.5 m), props from small blocks. Load after worlds9.py and fx.py =================
def PL(wall,carve,jal,jalit,win,door,dome,cloth,trim='gilt',wall2=None): return dict(wall=wall,carve=carve,jal=jal,jalit=jalit,win=win,door=door,dome=dome,cloth=cloth,trim=trim,wall2=wall2 or wall)
SANDY=PL('sandst','sandcarv','sandjali','sandjalil','daywin','bluedoor','tealdome',('mari','curt','teal_wool'),'giltcarv')
PINKY=PL('pinkst','pinkcarv','mhjali','mhjalil','warmwin','bluedoor','whitedome',('sunh','rosedome','white'),'mhl')
MARB=PL('mhl','mhcarv','mhjali','mhjalil','warmwin','bluedoor','whitedome',('blos1','wist1','sunh'),'gilt','inlay')
RUIN=PL('ruinst','ruincarv','ruinjali','ruinjalil','ruinjalil','shadow','darkdome',('dkpath','navy_wool','dkbark'),'ruincarv')
LANE=[PL(c,'mhcarv',j,'warmwin','warmwin',d,dm,cl,'wcream') for c,j,d,dm,cl in (('wteal','shutr','bluedoor','rosedome',('curt','white','curt')),('wmust','shutg','bluedoor','tealdome',('teal_wool','white','teal_wool')),('wrose','shutb','bluedoor','whitedome',('sunh','white','sunh')),('wblue','shutr','bluedoor','rosedome',('mari','white','mari')),('wviol','shutg','bluedoor','tealdome',('rosedome','white','rosedome')))]
def side(x0,y0,kind,z0=0):
    """where a wall stands and which way it looks. All in half-metre cells. kind: '+x' '-x' '+y' '-y'"""
    return {'+x':lambda u,d,z:(x0+d,y0+u,z0+z),'-x':lambda u,d,z:(x0-1-d,y0+u,z0+z),'+y':lambda u,d,z:(x0+u,y0+d,z0+z),'-y':lambda u,d,z:(x0+u,y0-1-d,z0+z)}[kind]
def dome(S,cx,cy,z,R,b,fin='gilt',rib=None):
    H=int(R*1.5)+1
    for k in range(H+1):
        t=k/H; r_=R*(cos(t*pi/2)**.75)*(1+.16*sin(pi*min(1,t*1.5)))
        for a in range(-int(R*1.3)-1,int(R*1.3)+2):
            for c in range(-int(R*1.3)-1,int(R*1.3)+2):
                d=math.hypot(a,c)
                if d<=r_+.3 and (d>r_-1.5 or k>H-2): S[(cx+a,cy+c,z+k)]=rib if rib and int(math.atan2(c,a)/(pi/4)+8.5)%2 else b
    for k in range(H+1,H+3+(R>3)): S[(cx,cy,z+k)]=fin
def chhatri(S,cx,cy,z,R,h,pal,rib=None):
    """pillared pavilion with a dome"""
    for a in range(-R,R+1):
        for c in range(-R,R+1):
            S[(cx+a,cy+c,z)]=pal['carve']
            if max(abs(a),abs(c))==R:
                if (abs(a)==R and abs(c)==R) or (R>3 and (a==0 or c==0) and max(abs(a),abs(c))==R):
                    for k in range(1,h+1): S[(cx+a,cy+c,z+k)]=pal['trim'] if k in(1,h) else pal['wall']
                else:
                    S[(cx+a,cy+c,z+1)]=pal['jal'] if R>2 else pal['carve']
                    if min(abs(R-abs(a)),abs(R-abs(c)))==0 and (abs(abs(a)-R)==1 or abs(abs(c)-R)==1): S[(cx+a,cy+c,z+h)]=pal['trim']
                S[(cx+a,cy+c,z+h+1)]=pal['carve']
    for a in range(-R-1,R+2):
        for c in range(-R-1,R+2): S[(cx+a,cy+c,z+h+2)]=pal['dome'] if max(abs(a),abs(c))==R+1 else pal['trim']
    dome(S,cx,cy,z+h+3,R,pal['dome'],rib=rib)
def haveli(S,P,W,fl,pal,r,depth=10,shop=.5,tops=True,lit=.35,skip=()):
    """an old city house, 0.5 m blocks: carved pillars, bay windows on brackets, lattice screens, arched doors, shops with awnings, a crowned roof"""
    F=10; H=F*fl; nb=max(1,W//8); o0=(W-nb*8)//2; c1,c2,c3=pal['cloth']
    def B(u,d,z,b): S[P(u,d,z)]=b
    for z in range(H):
        for u in range(W): B(u,-1,z,pal['wall'] if (z//F)%2==0 else pal['wall2'] if z%F<2 else pal['wall'])
        for d in range(-depth,-1): B(0,d,z,pal['wall']); B(W-1,d,z,pal['wall'])
    for u in range(W):
        for d in range(-depth,0): B(u,d,H-1,pal['carve'] if (u+d)%5==0 else pal['wall'])
    for f in range(fl):
        z0=f*F
        for u in range(W):
            B(u,0,z0+F-1,pal['carve']); 
            if u%2: B(u,1,z0+F-1,pal['trim']); B(u,0,z0+F-2,pal['trim'])
            if f==0: B(u,0,0,pal['trim'])
        for b in range(nb+1):
            u=o0+b*8 if b<nb else o0+nb*8-1
            if 0<=u<W:
                for z in range(F-2): B(u,0,z0+z,pal['carve'] if z in(0,1,F-3) else pal['wall2'] if pal['wall2']!=pal['wall'] else pal['trim'] if z==4 else pal['wall'])
        for b in range(nb):
            u=o0+b*8+1; 
            if (f,b) in skip: continue
            on=r.random()<lit
            if f==0:
                if r.random()<shop:                                            # shop: striped cloth roof, crates with fruit and flowers
                    for q in range(6):
                        for z in range(6): B(u+q,-1,z,'warmwin' if z in(3,4) and q in(1,2,4,5) else 'carvw' if False else 'spruce_planks')
                        for d in range(4): B(u+q,d,7-(d+1)//2,c1 if q%2 else c2)
                        if q%2: B(u+q,3,4,c1)
                        for d in (1,2): B(u+q,d,0,'barrel' if (q//2)%2 else 'oak_planks'); B(u+q,d,1,r.choice(('mari','marid','melon','pumpkin','rb0','rb4','blos3','sunh','hedge')))
                        B(u+q,1,2,r.choice(('mari','blos1','rb0','hedge','sunh')))
                else:                                                         # arched door with a carved frame
                    for q in range(1,5):
                        for z in range(1,6):
                            if z==5 and q in(1,4): continue
                            B(u+q,-1,z,pal['door'])
                    for z in range(0,6): B(u,0,z,pal['carve']); B(u+5,0,z,pal['carve'])
                    for q in range(6): B(u+q,0,6,pal['carve']); B(u+q,1,7,pal['dome'])
                    B(u+1,0,5,pal['carve']); B(u+4,0,5,pal['carve']); 
                    for q in range(1,5): B(u+q,0,0,pal['trim']); B(u+q,1,0,pal['wall'])
                    for q in (0,5): B(u+q,1,0,'terracotta'); B(u+q,1,1,r.choice(('mari','hedge','blos3')))
            elif (b+f)%2==0:                                                  # bay window on brackets with its own roof
                for q in (2,3): B(u+q,0,z0-1,pal['carve'])
                for q in range(1,5): B(u+q,0,z0,pal['carve']); B(u+q,1,z0,pal['trim'])
                for q in range(0,6):
                    for d in range(3): B(u+q,d,z0+1,pal['carve'] if d==2 else pal['trim'])
                    B(u+q,2,z0+2,pal['jal']); 
                    for z in range(3,6): B(u+q,-1,z0+z,(pal['jalit'] if on else pal['win']) if 0<q<5 else pal['wall'])
                    B(u+q,2,z0+6,pal['carve'])
                    if q in(0,2,3,5): B(u+q,2,z0+5,pal['trim']) if q in(0,5) else None
                for d in (0,1): B(u,d,z0+2,pal['jal']); B(u+5,d,z0+2,pal['jal']); B(u,d,z0+6,pal['carve']); B(u+5,d,z0+6,pal['carve'])
                for z in range(3,6): B(u,2,z0+z,pal['trim']); B(u+5,2,z0+z,pal['trim'])
                for q in range(-1,7):
                    for d in range(4): B(u+q,d,z0+7,pal['dome'])
                for q in range(1,5):
                    for d in range(2): B(u+q,d,z0+8,pal['dome'])
                if r.random()<.6: [B(u+q,3,z0+2-k,r.choice((c1,c3))) for q in (1,2,3,4) for k in range(1+(q in(2,3)))]                    # cloth over the rail
            else:                                                             # arched window with shutters, sill and flower box
                for q in (2,3):
                    for z in range(2,7): B(u+q,-1,z0+z,pal['win'] if not on else pal['jalit'])
                    B(u+q,0,z0+7,pal['carve'])
                for q in (1,4):
                    for z in range(2,7): B(u+q,0,z0+z,pal['jal'] if pal['jal'].startswith('shut') else pal['trim'])
                for q in range(0,6): B(u+q,1,z0+7,pal['dome']) if 0<q<5 else None; B(u+q,0,z0+1,pal['carve'])
                for q in range(1,5): B(u+q,1,z0+1,'terracotta'); B(u+q,1,z0+2,r.choice(('hedge','blos3','mari','hedge','blos1')))
    for u in range(W):
        B(u,0,H,pal['carve']); B(u,0,H+1,pal['jal'])
        if u%3!=2: B(u,0,H+2,pal['trim'])
    for d in range(-depth,0):
        for u in (0,W-1): B(u,d,H,pal['carve']); (B(u,d,H+1,pal['trim']) if d%3 else None)
    if tops:
        for u in {3,W-4}|({W//2} if W>22 else set()):
            x,y,z=P(u,-4,H); chhatri(S,x,y,z,2 if u!=W//2 else 3,4 if u!=W//2 else 5,pal)
def tower(S,cx,cy,z,R,h,pal,top=True):
    for k in range(h):
        rr=R+(1 if k%12 in(0,11) else 0)+(.6 if k<3 else 0)
        for a in range(-R-2,R+3):
            for c in range(-R-2,R+3):
                d=math.hypot(a,c)
                if rr-1.2<d<=rr+.35: an=int((math.atan2(c,a)+pi)/tau*8); S[(cx+a,cy+c,z+k)]=pal['carve'] if k%12 in(0,11) else pal['jalit'] if k%12 in(5,6,7) and abs((math.atan2(c,a)+pi)/tau*8-an-.5)<.13 else pal['wall']
    for a in range(-R-2,R+3):
        for c in range(-R-2,R+3):
            d=math.hypot(a,c)
            if d<=R+1.4: S[(cx+a,cy+c,z+h)]=pal['carve']
            if R+.4<d<=R+1.4 and (a+c)%2: S[(cx+a,cy+c,z+h+1)]=pal['trim']; S[(cx+a,cy+c,z+h+2)]=pal['trim']
    if top: chhatri(S,cx,cy,z+h,max(2,R-2),6,pal)
def fort(S,cx,cy,z,pal,s_=1.0,wide=26):
    """great gate between round towers, with walls to both sides. Looks to +y"""
    for u in range(-9,10):
        for k in range(34):
            op=abs(u)<=5 and k<14+int(math.sqrt(max(0,30-u*u))*.9)-(abs(u)>4)
            for d in range(4):
                if op: 
                    if d==0 and k>2: S[(cx+u,cy-3,z+k)]='shadow' if pal is RUIN else 'bluedoor' if k<12 else pal['jalit']
                    continue
                S[(cx+u,cy+d-1,z+k)]=pal['carve'] if d==3 and (k in(22,23,31,32) or 5<abs(u)<=6) else pal['wall']
    for b in (-6,0,6):                                                         # three bay windows over the gate
        haveli_bay(S,cx+b-3,cy+3,z+23,pal)
    for sg in (-1,1): tower(S,cx+sg*14,cy,z,6,38,pal)
    for u in range(-9,10): S[(cx+u,cy+2,z+34)]=pal['jal']; S[(cx+u,cy+2,z+35)]=pal['trim'] if u%3 else pal['jal']
    chhatri(S,cx,cy-1,z+34,4,7,pal)
    for sg in (-1,1):
        for q in range(20,20+wide):
            for k in range(26-(q%9==0)*0):
                for d in (0,1): S[(cx+sg*q,cy+d-1,z+k)]=pal['carve'] if k in(12,24) else pal['jalit'] if k in(16,17,18) and q%5==2 and d else pal['wall']
            if q%3: S[(cx+sg*q,cy,z+26)]=S[(cx+sg*q,cy,z+27)]=pal['trim']
        tower(S,cx+sg*(20+wide),cy,z,5,32,pal)
def haveli_bay(S,x,y,z,pal):
    P=side(x,y,'+y',z)
    for q in range(6):
        for d in range(3): S[P(q,d,0)]=pal['carve']
        S[P(q,2,1)]=pal['jal']; S[P(q,2,5)]=pal['carve']
        for k in range(1,5): S[P(q,-1,k)]=pal['jalit']
    for k in range(1,5): S[P(0,2,k)]=S[P(5,2,k)]=pal['trim']
    for q in range(-1,7):
        for d in range(4): S[P(q,d,6)]=pal['dome']
    for q in range(1,5): S[P(q,1,7)]=S[P(q,0,7)]=pal['dome']
    S[P(2,1,8)]=S[P(3,1,8)]='gilt'
def arcade(S,P,n,pal,h=11,step=9,skip=lambda b:False):
    """row of pointed arches on slim pillars with flower inlay"""
    for b in range(n):
        if skip(b): continue
        for z in range(h):
            for u,d in ((0,0),(1,0),(0,1),(1,1)): S[P(b*step+u,d,z)]=pal['carve'] if z in(0,1,h-1) else pal['wall2'] if z%4==2 else pal['wall']
        for q in range(2,step):
            v=abs(q-(step+1)/2)/((step-1)/2); top=int(round((1-v**1.7)*5)); 
            for z in range(h-5+top,h+3): 
                for d in (0,1): S[P(b*step+q,d,z)]=pal['wall2'] if z==h+1 else pal['wall']
        for u in range(0,step):
            for d in range(-1,3): S[P(b*step+u,d,h+3)]=pal['carve']
            if u%2: S[P(b*step+u,2,h+2)]=pal['trim']; S[P(b*step+u,1,h+4)]=pal['trim']
def mandala(w,cx,cy,R,s_,cols,z=.03,k=12,em=.12,nm='rang'):
    """a painted flower circle on the ground, 5 cm blocks"""
    it={c:[] for c in cols}; n=int(R/s_)
    for a in range(-n,n+1):
        for b in range(-n,n+1):
            d=math.hypot(a,b)/n
            if d>1: continue
            th=math.atan2(b,a); p=abs(sin(th*k/2)); q=abs(cos(th*k/2)); c=None
            if d<.12: c=0
            elif d<.34 and d<.14+.20*p: c=1
            elif d<.36: c=2 if d>.33 else None
            elif d<.66 and d<.38+.28*q**.8: c=3 if d<.38+.17*q**.8 else 4
            elif .66<=d<.70: c=0
            elif d<.94 and .72<d<.72+.20*p: c=1 if d<.72+.11*p else 2
            elif d>.95: c=4
            if c is not None: it[cols[c%len(cols)]].append(((cx+a*s_,cy+b*s_,z),(s_,s_,.03)))
    for c,q in it.items():
        if q: cubes(q,plainmat(nm+c,c,em),w,'mandala').visible_shadow=False
def prop(w,S,size,loc,rz=0,em=0,nm='prop',shadow=True):
    """small-block thing with its own turn. S cells sit on z=0, middle at x=y=0"""
    obs=tomesh(facegen(S,size,(-size/2,-size/2,0),lambda q:False,em),nm,size,(-size/2,-size/2,0))
    for o in obs: o.location=loc; o.rotation_euler=(0,0,rad(rz)); showcut(o,w) if 'cut' in(w.enter,w.leave) else show(o,w.tin,w.tout+.35 if w.tout<90 else 999); o.visible_shadow=shadow
    if w.enter=='cut' and w.leave!='cut' and w.tout<90:
        for o in obs:
            for t,q in ((w.tout+.05,1),(w.tout+.40,.01)): o.scale=(q,)*3; o.keyframe_insert('scale',frame=t*FPS)
            o.hide_render=o.hide_viewport=True; [o.keyframe_insert(p,frame=(w.tout+.42)*FPS) for p in('hide_render','hide_viewport')]
    if 'cut' not in (w.enter,w.leave):
        for o in obs:
            for t,q in ([(w.tin+.15,.01),(w.tin+.6,1)] if w.tin>0 else [])+([(w.tout,1),(w.tout+.3,.01)] if w.tout<90 else []): o.scale=(q,)*3; o.keyframe_insert('scale',frame=t*FPS)
    return obs
def nod(obs,t0,t1,f,step=2):
    for fr in range(int(t0*FPS)-2,int(min(t1,DUR)*FPS)+14,step):
        for o in obs: o.rotation_euler=[rad(q) for q in f(fr/FPS)]; o.keyframe_insert('rotation_euler',frame=fr)
def camelS(c1='curt',c2='mari'):
    S={}
    for x in (-3,2):
        for y in (-9,7): fillb(S,x,x+2,y,y+2,0,9,'cameld'); fillb(S,x,x+2,y,y+2,0,1,'dkbark')
    fillb(S,-4,4,-9,10,9,16,'camel'); fillb(S,-3,3,-3,5,16,19,'camel'); fillb(S,-2,2,-1,3,19,21,'camel'); fillb(S,-2,2,10,14,12,16,'camel'); fillb(S,-2,2,13,16,14,26,'camel'); fillb(S,-3,3,13,21,25,30,'camel'); fillb(S,-2,2,21,24,25,28,'cameld')
    for sg in (-4,3): S[(sg,18,28)]='shadow'; S[(sg,19,28)]='shine'
    fillb(S,-5,5,-4,6,13,17,c1); fillb(S,-5,5,-4,6,12,13,c2); [S.__setitem__((x,y,11),c2) for x in(-5,4) for y in range(-4,6,2)]; fillb(S,-3,3,-4,6,17,20,c1); fillb(S,-2,2,-2,4,20,22,c2); fillb(S,-3,3,12,17,20,22,c2); S[(-3,14,30)]=S[(2,14,30)]='cameld'; [S.__setitem__((x,17,31),c1) for x in(-1,0)]; fillb(S,-3,3,16,17,26,30,c1); return S
def peacockS():
    S={}
    fillb(S,-2,3,-3,3,5,10,'peab'); fillb(S,-1,2,2,4,9,17,'peab'); fillb(S,-1,2,2,6,16,19,'peab'); S[(0,6,17)]='gilt'; S[(0,7,17)]='gilt'; S[(-1,5,18)]=S[(1,5,18)]='shine'; [S.__setitem__((x,3,20),'peag') for x in(-1,0,1)]; [S.__setitem__((x,y,z),'cameld') for x in(-1,1) for y in(0,) for z in range(0,5)]
    for a in range(-17,18):
        for z in range(0,20):
            d=math.hypot(a,z)
            if 5<d<=18.4: th=math.atan2(z,a); ry=abs(sin(th*9)); S[(a,-3-int(d*.12),z+6)]='peab' if d>14.4 and ry<.45 else 'gilt' if d>13 and ry<.75 else 'tealdome' if ry<.35 else 'peag' if d<17.4 else 'mint_' if False else 'sunh' if ry>.8 else 'peag'
    return S
def cartS(kind='flower'):
    """street cart, 0.12 m blocks: flowers or tea"""
    S={}; fillb(S,-9,9,-5,5,6,8,'oak_planks'); fillb(S,-9,9,-6,-5,5,9,'spruce_planks'); fillb(S,-9,9,5,6,5,9,'shutb' if kind=='tea' else 'curt'); fillb(S,-10,-9,-5,5,5,9,'spruce_planks'); fillb(S,9,10,-5,5,5,9,'spruce_planks')
    for x in (-6,6):
        for a in range(-4,5):
            for b in range(-4,5):
                d=math.hypot(a,b)
                if d<4.5 and (d>3.1 or a==0 or b==0): S[(x+a,6,4+b)]=S[(x+a,-7,4+b)]='gilt' if d<1 else 'mahog'
    for x in (-9,8):
        for y in (-5,4): fillb(S,x,x+1,y,y+1,8,22,'mahog')
    for x in range(-11,12):
        for y in range(-7,8): z=22+int(2.6*(1-(abs(y)/7.5)**1.5)); S[(x,y,z)]=('curt' if kind!='tea' else 'teal_wool') if (x//2)%2 else 'white'; (S.__setitem__((x,y,21),('curt' if (x//2)%2 else 'white')) if abs(y)==7 else None)
    rr=random.Random(4)
    if kind=='flower':
        for i,c in enumerate(('mari','blos3','sunh','marid','blos4','wist1')):
            for a in range(3):
                for b in range(-4,5):
                    for z in range(2+(b%3==0)+(a==1)): S[(-9+i*3+a,b,8+z)]=c if rr.random()<.85 else 'hedge'
        for x in range(-9,10,2): 
            for z in range(14,21): S[(x,5,z)]=('mari','marid','blos3')[(z+x//2)%3]
    else:
        fillb(S,-7,-2,-3,2,8,13,'metal'); fillb(S,-6,-3,-2,1,13,14,'gilt'); S[(-1,0,11)]=S[(0,0,12)]='metal'; fillb(S,1,4,-2,1,8,10,'gilt'); fillb(S,1,4,-2,1,10,12,'metal'); [S.__setitem__((x,3,8),'ivory') or S.__setitem__((x,3,9),'cameld') for x in(-8,-6,-4,1,3,5,7)]; fillb(S,5,8,-3,0,8,14,'glass'); fillb(S,5,8,-3,0,8,12,'mari'); [S.__setitem__((x,5,20-(x%4==0)),'lampbox') for x in range(-9,10,3)]
    return S
def potS(c='terracotta',b='white',R=4):
    S={}; pr=[.55,.8,1,1.05,1,.85,.6,.45,.62]
    for z,q in enumerate(pr):
        for a in range(-R-1,R+2):
            for c_ in range(-R-1,R+2):
                if math.hypot(a,c_)<=R*q+.2: S[(a,c_,z)]=b if z in(3,) and (a+c_)%2 else c
    return S
def gramS():
    """gramophone: carved box, record, big flower horn that looks to +y and up"""
    S={}; fillb(S,-7,8,-7,8,0,2,'gilt'); fillb(S,-6,7,-6,7,2,7,'mahog'); 
    for x in range(-5,6,2): S[(x,7,4)]='giltcarv'; S[(x,7,5)]='giltcarv'; S[(x,7,3)]='giltcarv'
    fillb(S,-7,8,-7,8,7,8,'giltcarv')
    for a in range(-5,6):
        for b in range(-5,6):
            d=math.hypot(a,b)
            if d<5.4: S[(a,b+1,8)]='curt' if d<1.7 else 'vinyl' if int(d)%2 else 'vinylb'
    for k in range(9): S[(6-k//3,-5,8+k)]='gilt'
    ax=V3((0,.72,.69)); up=V3((0,-.69,.72)); base=V3((3,-5,16))-V3((3,0,0))
    for i in range(0,34):
        u=i/33; L=u*17; r_=1.2+10.5*u**2.3
        for j in range(int(r_*8)+8):
            th=j/(int(r_*8)+8)*tau; rr=r_*(1+.10*u*abs(cos(th*4))); p=base+ax*L+V3((cos(th)*rr,0,0))+up*(sin(th)*rr); k=tuple(int(round(q)) for q in p); S[k]='gilt' if u>.94 else ('hornr' if int((th/tau)*16)%2 else 'horn') if u>.12 else 'gilt'
    return S
def tablaS(R=7,h=11,c='drum'):
    S={}
    for z in range(h+1):
        q=R*(.72+.34*sin(pi*(z+2)/(h+4)))
        for a in range(-R-2,R+3):
            for b in range(-R-2,R+3):
                d=math.hypot(a,b)
                if d<=q and (d>q-1.6 or z==h): S[(a,b,z)]=('mahog' if d<R*.36 else 'skin_') if z==h else 'gilt' if z in(0,h-1) else 'skin_' if int((math.atan2(b,a)+pi)/tau*18)%2 and z>3 else c
    return S
def sitarS():
    S={}
    for z in range(0,13):
        q=7*math.sqrt(max(0,1-((z-6)/7)**2))
        for a in range(-8,9):
            for b in range(-6,6):
                if (a/max(q,.1))**2+(b/max(q*.75,.1))**2<=1 and b<4: S[(a,b,z)]='skin_' if b==3 or (b>=2 and abs(a)<q-1) else 'giltcarv' if z==6 else 'mahog'
    for z in range(12,54): fillb(S,-1,2,1,3,z,z+1,'giltcarv' if z%5==0 else 'mahog'); S[(0,3,z)]='shine' if z%2 else 'gilt'
    fillb(S,-3,4,-2,3,44,49,'mahog'); [S.__setitem__((sg*k,1,z),'ivory') for z in range(26,54,5) for sg in(-1,1) for k in(2,3)]; return S
def paving(w,x0,x1,y0,y1,fn,base='sandst',half=True):
    """ground of half-metre tiles near the couple, fn(x,y in cells) -> block"""
    S={(x,y,-1):fn(x,y) for x in range(x0*2,x1*2) for y in range(y0*2,y1*2)}; emit(w,S,.5,(0,0,.015),near=lambda q:False,nm='paving')
def lampstring(w,a,b,sag,cols,n=14,s_=.17,hc=None,t0=None):
    a,b=V3(a),V3(b); W_=[]; it={c:[] for c in cols}; hl=[]; ww=None if t0 else w
    for i in range(n*4+1): u=i/(n*4); W_.append((tuple(a.lerp(b,u)-V3((0,0,sag*4*u*(1-u)))),((b-a).length/(n*4)*1.05,s_*.2,s_*.2)))
    for i in range(1,n): u=i/n; p=a.lerp(b,u)-V3((0,0,sag*4*u*(1-u)+s_*.8)); it[cols[i%len(cols)]].append((tuple(p),(s_,s_,s_*1.35))); hl.append((p,s_*6))
    obs=[cubes(W_,plainmat('wire','#2a2030'),ww,'wire')]+[cubes(q,plainmat('bulb'+c,c,3.0),ww,'lamps') for c,q in it.items() if q]
    for k,o in enumerate(obs): 
        o.visible_shadow=False
        if t0: show(o,t0+.05*k,w.tout+.3 if w.leave!='cut' else w.tout)
    halo(w,hl,hc or cols[0],.35,t0=t0)
def flags(w,a,b,sag,cols,s_=.42,n=None):
    """little cloth flags on a string"""
    a,b=V3(a),V3(b); n=n or int((b-a).length/.62); it={c:[] for c in cols}; wr=[]
    for i in range(n+1):
        u=i/n; p=a.lerp(b,u)-V3((0,0,sag*4*u*(1-u))); wr.append((tuple(p),((b-a).length/n,.03,.03))); c=cols[i%len(cols)]; it[c]+=[((p.x,p.y,p.z-.06-s_*k/3),(s_*(1-k/3.2),.03,s_/3)) for k in range(3)]
    cubes(wr,plainmat('wire','#2a2030'),w,'wire').visible_shadow=False
    for c,q in it.items(): cubes(q,plainmat('flag'+c,c,.22),w,'flags').visible_shadow=False
def fountain(w,items,c='#bfefff',em=1.0):
    """(place, height, width): jets of small water blocks"""
    rr=random.Random(3); g=NT('fount'+w.name); ce=g.at('c','FLOAT_VECTOR'); r=g.sep(g.at('r','FLOAT_VECTOR')); u=g.m('FRACT',g.add(g.mul(g.T,.85),r[0])); a=g.mul(r[1],tau*40); h=g.m('FLOOR',g.mul(r[2],100)); H=g.mul(h,.1); W=g.m('SUBTRACT',g.mul(r[2],100),h); R=g.mul(g.mul(W,4),u); p=g.xyz(g.mul(R,g.cos(a)),g.mul(R,g.sin(a)),g.mul(g.mul(4,H),g.mul(u,g.m('SUBTRACT',1,u)))); G_=g.end(g.v('ADD',g.v('ADD',ce,p),g.v('SCALE',g.P,g.mul(g.m('SUBTRACT',1.15,g.mul(u,.6)),g.life(w))))); it=[]
    for loc,h_,wd in items:
        for i in range(90): it.append((loc,(rr.random(),rr.random(),(int(h_*10)+min(.99,wd/4*rr.uniform(.5,1)))/100),boxq(rr.choice((.06,.08,.11)))))
    mod(fxmesh('fountain',it,[plainmat('fnt'+c,c,em,.2)],w),G_)
def crowdcity(S,r,pals,x0,x1,y0,y1,n):
    """houses seen from far or above"""
    for _ in range(n):
        x,y=r.randint(x0,x1),r.randint(y0,y1); W=r.choice((16,24)); fl=r.choice((1,2,2,3)); 
        haveli(S,side(x,y,r.choice(('+x','-x','+y'))),W,fl,r.choice(pals),r,12,.2,True,.75)
# ----------------------------------------------------------------- 1. golden desert city, burning sun
_dh=dhoop
def dhoop(w,yc,ys):
    global NC
    r=w.r; W=w.W; NC=yc; Y0=int(yc); S={}
    for x in range(-60,62):
        for y in range(Y0-84,Y0+34):
            h=max(0,int(2.4*nz(x,y,.05,2)+max(0,abs(x-.5)-26)*.16)); 
            for z in range(h-2,h): W[(x,y,z)]=('duneb' if nz(x*.4,y*1.6,.16,7)>.12 else 'dune') if abs(x)>9 or h else 'sandst'
    emit(w,near=near)
    def fl(x,y):
        a=abs(x-1+.5); 
        if a>11: return 'sandst' if (x//2+y//2)%3 else 'dune'
        if a>9.2: return 'tilblue'
        if a>8: return 'sandcarv'
        return 'tilsand' if (x+y)%8==0 or (x-y)%8==0 else 'terracotta' if (x//2+y//2)%2 else 'mesa3'
    paving(w,-9,10,Y0-50,Y0+30,fl)
    y=Y0*2+38; k=0
    for sd in (-1,1):                                                          # two rows of golden houses
        y=Y0*2+30
        while y>Y0*2-104:
            wd=r.choice((16,24,24)); y-=wd; haveli(S,side(-17 if sd<0 else 19,y,'+x' if sd<0 else '-x'),wd,r.choice((2,2,3)),SANDY if (k%3) else PINKY,r,12,.55); y-=r.choice((0,0,3)); k+=1
    fort(S,1,Y0*2-128,0,SANDY); emit(w,S,.5,(0,0,0),near=lambda q:False,nm='city')
    for i,yy in enumerate((-7,-13,-20,-28)): flags(w,(-8,Y0+yy,8.2+i*.5),(9,Y0+yy-1.5,8.2+i*.5),1.7,('#e8483c','#ffc83c','#2a9a94','#ff8ab0','#fff4e0'))
    for i,yy in enumerate((-10,-17)): garland(w,(-8,Y0+yy,7.0),(9,Y0+yy,7.4),1.5,('#ffa01e','#f0581c','#ffd23c'),.2)
    for x,yy,rz in ((-4.6,-3.2,28),(5.8,-9,-35),(5.6,8.5,-90),(-4.9,11.5,90)): prop(w,cartS(),.12,(x,Y0+yy,0),rz)
    for x,yy,rz in ((5.3,-3.4,205),(-5.0,-12.5,160)): o=prop(w,camelS(*(('curt','mari') if x>0 else ('teal_wool','sunh'))),.115,(x,Y0+yy,0),rz); nod(o,w.tin,w.tout,lambda t,rz=rz:(2.5*sin(t*2),0,rz+3*sin(t*1.3)))
    for i,(x,yy) in enumerate(((-3.9,1.2),(-4.5,2.0),(4.8,3.6),(5.3,2.7),(-4.4,6.6),(4.9,7.2),(-3.9,-6.6),(5.0,12),(4.6,5.6),(-4.2,8.4))): prop(w,potS(('terracotta','mesa1','bluedoor' if False else 'teal_wool','mari')[i%4],('white','sunh')[i%2],4),.10+.02*(i%3),(x,Y0+yy,0))
    for cy_,R in ((2.2,1.5),(12.6,2.3),(-6.5,2.2)): mandala(w,PX,Y0+cy_,R,.07,('#fff6e0','#e8306a','#ffc42a','#1fa8a4','#ff7a2c'))
    S=sunface(); obs=solo(S,2.0,(-1,-1,-1),0,'sunface',nf=True)
    rg=[cubes([((0,0,0),(.01,.01,.01))]+[((q*sin(a),-1-n_,q*cos(a)),(s_,2,s_)) for a in np.linspace(0,tau,17)[:-1] for q,s_ in L_],plainmat('sunray'+c,c,e_,fog=False),None,'sunray') for n_,(L_,c,e_) in enumerate((([(29,3.6),(33,2.8),(37,1.9)],'#ffb02c',1.5),([(28,5.0),(32.5,4.0),(37,2.9),(41,1.8)],'#ff7a2c',1.2)))]
    for o in obs+rg: o.visible_shadow=False; show(o,-1,w.tout+.75)
    pos=lambda t:V3(ys)+V3((1.6*sin(t*2.2),7*sm(t,1.2,4.6),1.2*abs(sin(t*pi/.958))))
    for f in range(-4,int((w.tout+.9)*FPS)+1):
        t=f/FPS; k=1-.98*sm(t,w.tout+.1,w.tout+.7)
        for i,o in enumerate(obs+rg): 
            j=i-len(obs); o.location=pos(t); o.scale=(k*(1+(.05*sin(t*6.5+j) if j>=0 else 0)),)*3; o.rotation_euler=(0,rad((16*t if j==0 else -11*t+11) if j>=0 else 5*sin(t*2.2)),0); [o.keyframe_insert(p,frame=f) for p in ('location','scale','rotation_euler')]
    halo(w,[(pos(3)+V3((0,-6,0)),150)],'#ffb040',.55,1.6,.06,near_=20); rays(w,'',[(tuple(pos(3)+V3((a*8,4,-6))),(PX+a*13,Y0-6,0),5) for a in (-2,-1.1,-.2,.7,1.6)],'#ffd070',1.0,.20,w.tin)
    fall(w,('#ffb030','#ff7a28','#ffe48a'),420,(-10,11,Y0-22,Y0+12,0,15),(.3,.5,-.8),.085,.5,3,'box',3.2,11,1.6); fall(w,('#ffa01e','#ff5a8c','#ffd84a'),260,(-9,10,Y0-20,Y0+12,0,12),(.5,.4,-1.0),.17,.6,2.4,'flower',.4,12)
    orbs(w,('#ffc24a','#ff9a3c'),40,(-8,9,Y0-18,Y0+6,.5,9),.08,.8,.5,7,.4,13)
# ----------------------------------------------------------------- 2. palace garden, a roof of blossom rolls out
def chaanv(w,yc,troll):
    global NC
    r=w.r; W=w.W; NC=yc; Y0=int(yc); hx_,hy=HOLE[0],Y0+HOLE[1]; S={}
    for x in range(-40,42):
        for y in range(Y0-76,Y0+24):
            a=abs(x-.5); ch=4.6<a<7.2; W[(x,y,-2 if ch else -1)]='lapis' if ch else 'wcream' if a<4.6 else ('lawn' if (x//2+y//2)%2 else 'lawnb')
            if ch: W[(x,y,-3)]='lapis'
            if not ch and a>7.8 and r.random()<.34 and not(-13<x<-1 and Y0-4<y<Y0+12): W[(x,y,0)]=r.choice(('tulip','daisy','lavender','poppy','cornflower','tulip','tall_grass'))
    hollow(W,hx_,hy,'mahog',15)
    for sd in (-1,1):                                                          # old blossom trees behind the arches
        for i,y in enumerate(range(Y0-70,Y0+20,10)):
            x=int(.5+sd*(12+(i%2)*2)); 
            if sd<0 and abs(y-hy)<8: continue
            for k in range(-1,15):
                for a in (0,1):
                    for b in (0,1): W[(x+a-sd*(k//5),y+b,k)]='cherry_log'
            for k in range(1,6): W[(x-sd*(3+k),y,12+k//2)]='cherry_log'
    emit(w,near=near)
    water(w,-.32,-8,10,Y0-74,Y0+22,'#3ab8d8',.72,step=1,skip=lambda x,y:not 4.6<abs(x+.5-.5)<7.2)
    def fl(x,y):
        a=abs(x+.5-1); 
        if a>8.6: return 'mhcarv'
        if a>7: return 'giltcarv' if y%4==0 else 'mhcarv'
        return 'inlay' if (x//2+y//2)%2==0 and (x%2==0)==(y%2==0) else 'tilrose' if (x//2+y//2)%2 else 'wcream'
    paving(w,-4,5,Y0-60,Y0+22,fl)
    for sd in (-1,1): arcade(S,side(-17 if sd<0 else 19,Y0*2-110,'+x' if sd<0 else '-x'),16,MARB,12,9,lambda b,sd=sd:sd<0 and abs(Y0*2-110+b*9+4-hy*2)<13)
    chhatri(S,1,Y0*2-78,0,9,13,MARB,'blos1'); 
    for sd in (-1,1): tower(S,1+sd*16,Y0*2-78,0,3,26,MARB); chhatri(S,1+sd*24,Y0*2-40,0,4,9,MARB)
    emit(w,S,.5,(0,0,0),near=lambda q:False,nm='garden')
    fountain(w,[((.5+sd*5.95,Y0+y+.5,-.2),h_,.5) for sd in(-1,1) for y,h_ in ((-3,1.9),(-8,2.3),(-13,2.6),(-18,2.9),(-24,3.1),(3,1.7))])
    lil=[]; 
    for i in range(34): x=.5+r.choice((-1,1))*r.uniform(5,6.8); y=Y0+r.uniform(-24,8); cubes([((x,y,-.27),(.6,.6,.05)),((x+.1,y,-.18),(.22,.22,.14))],plainmat('lily'+str(i%2),('#3aa860','#ff8ab8')[i%2],.2),w,'lily'); lil.append((V3((x,y,-.1)),.9)) if i%2 else None
    halo(w,lil,'#ff9ac8',.35)
    L={}                                                                       # the roof of blossom
    for y in range(Y0-68,Y0+20):
        for x in range(-16,18):
            z=12+int(3.0*cos((x-.5)/17*pi/2)+1.7*nz(x,y,.15,9)); b=('blos1','blos2','blos4','blos3','blos1','blos2')[int((nz(x,y,.13,4)+.5)*6)%6]
            if r.random()<.95: L[(x,y,z)]=b
            if r.random()<.5: L[(x,y,z+1)]='blos2'
            if r.random()<.10: L[(x,y,z-1)]=b
            if abs(x-.5)>2.6 and r.random()<.085:
                for k in range(1,r.randint(3,7)): L[(x,y,z-k)]='wist1' if k%2 else 'wist2'
    grown(w,L,1,(0,0,0),troll,lambda c:max(0,.05+.024*math.hypot(c[0]-.5,(c[1]-yc)*.75)),nm='roof',leave='cut')
    lz=[]; it=[]
    for x,y,z in ((-2.6,-6,8.2),(3.4,-8.5,8.6),(-3.6,-12,9),(4.4,-15,9),(0.8,-19,9.4),(-3,-23,9.6),(5.2,-3.5,8.4),(-4.4,1.5,8.2)):
        for k in range(10): it.append(((x,Y0+y,z+.9+k*.4),(.04,.04,.4)))
        lz.append((V3((x,Y0+y,z)),4.2)); prop(w,{**{(a,b,c):'lampbox' if (a in(-2,2))+(b in(-2,2))<2 else 'gilt' for a in range(-2,3) for b in range(-2,3) for c in range(1,7)},**{(a,b,c):'gilt' for a in range(-2,3) for b in range(-2,3) for c in(0,7)},(0,0,8):'gilt',(0,0,-1):'hornr',(0,0,-2):'hornr'},.13,(x,Y0+y,z-.4),20*x,0,'jharf',False)
    o_=cubes(it,plainmat('wire','#2a2030'),None,'chain'); show(o_,troll+.3,w.tout); halo(w,lz,'#ffc060',.5)
    B=[((x,Y0+y,z),s_,k_,troll+.15+d,1.0) for x,y,z,s_,k_,d in ((-3.6,-2.2,1.5,.11,'pink',.1),(4.7,-3.6,1.9,.13,'gold',.25),(-3.9,-7.5,2.0,.14,'violet',.35),(4.6,-8.2,1.7,.12,'rose',.45),(-3.6,3.0,1.0,.085,'gold',.2),(4.5,1.6,1.2,.09,'violet',.3),(-4,-13,2.2,.15,'rose',.6),(4.9,-14,2.4,.15,'pink',.7))]
    blooms(w,B,42); stems(w,B,0)
    for x,y,rz in ((3.6,-1.6,-24),(-3.0,-10.2,22)): o=prop(w,peacockS(),.082,(x,Y0+y,0),rz); nod(o,w.tin,w.tout,lambda t,rz=rz:(3*sin(t*2.4),0,rz+7*sin(t*1.7)))
    rays(w,'',[((x,Y0+y,14),(x-5,Y0+y+6,0),1.5) for x,y in ((-3,-8),(5,-12),(1,-20),(-6,-26),(8,-30),(3,-3),(-1,-38),(9,-18))],'#fff0c0',1.4,.22,troll+.3)
    puffs(w,[(-34,Y0-90,46,2.0,0,1),(30,Y0-100,56,2.4,1,1),(0,Y0-120,70,2.6,2,1)])
    fall(w,('#ff9ec8','#ffd8ea','#ff6aa4','#ffffff'),900,(-9,10,Y0-26,Y0+10,0,13),(.35,.3,-1.15),.17,.6,2.6,'petal',.45,21); fall(w,('#ff8ac0','#fff0f8','#c8a0ff'),320,(-8,9,Y0-18,Y0+9,0,12),(.3,.3,-.95),.19,.6,2.2,'flower',.5,22)
    butterflies(w,(('#ffb02c','#c8401c'),('#5ad0ff','#2448b0'),('#ff8ad0','#a02878')),22,(-5,6,Y0-9,Y0+3,1.2,6),.34,23); orbs(w,('#fff0a0','#ffc0e0'),70,(-8,9,Y0-20,Y0+7,.4,9),.055,.8,.2,8,.45,24)
    fall(w,('#ffb8d8',),1,(0,1,0,1,-9,-8),near_=.1,seed=25)
