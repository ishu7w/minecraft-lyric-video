# ================= made for Nazar Na Lag Jaaye: the real worlds of the game (cherry lake with a ruined portal, Nether, elytra sky, desert temple, lush cave, the End). Load after worlds27.py =================
import eng
def _nd(nt): return nt.nodes.new,nt.links.new
def flowmat(nm,cols,em,K=None,px=16,sc=1.1,sp=1.2,flow=(0,0,0),dist=1.6,fill=None,fog=True,stop=(.36,.50,.64)):
    """a sheet of game pixels that moves by itself: portal, lava, star field. K: strength keys [(s,v)]. fill: keys 0..1, how many of its cells are there"""
    m=bpy.data.materials.new(nm); nt=m.node_tree; nt.nodes.clear(); n,L=_nd(nt); tc=n('ShaderNodeTexCoord'); sn=n('ShaderNodeVectorMath'); sn.operation='SNAP'; sn.inputs[1].default_value=(1/px,)*3; L(tc.outputs['Object'],sn.inputs[0]); mp=n('ShaderNodeMapping'); L(sn.outputs[0],mp.inputs[0]); tx=n('ShaderNodeTexNoise'); tx.noise_dimensions='4D'; tx.inputs['Scale'].default_value=sc; tx.inputs['Detail'].default_value=1.5; tx.inputs['Distortion'].default_value=dist; L(mp.outputs[0],tx.inputs['Vector'])
    for f,v in((0,0),(1000,1000/FPS)): tx.inputs['W'].default_value=v*sp*.35; tx.inputs['W'].keyframe_insert('default_value',frame=f); mp.inputs['Location'].default_value=[q*v for q in flow]; mp.inputs['Location'].keyframe_insert('default_value',frame=f)
    rp=n('ShaderNodeValToRGB'); rp.color_ramp.interpolation='CONSTANT'; el=rp.color_ramp.elements; el[0].position=0; el[0].color=(*lin(cols[0]),1); el[1].position=stop[0]; el[1].color=(*lin(cols[1]),1)
    for c_,p_ in zip(cols[2:],stop[1:]): q=el.new(p_); q.color=(*lin(c_),1)
    L(tx.outputs[0],rp.inputs[0]); e=n('ShaderNodeEmission'); L(rp.outputs[0],e.inputs[0]); e.inputs[1].default_value=em
    for t,v in(K or ()): e.inputs[1].default_value=v; e.inputs[1].keyframe_insert('default_value',frame=t*FPS)
    al=None
    if fill:
        s2=n('ShaderNodeVectorMath'); s2.operation='SNAP'; s2.inputs[1].default_value=(.25,)*3; L(tc.outputs['Object'],s2.inputs[0]); wn=n('ShaderNodeTexWhiteNoise'); L(s2.outputs[0],wn.inputs[0]); lt=n('ShaderNodeMath'); lt.operation='LESS_THAN'; L(wn.outputs[0],lt.inputs[0]); al=lt.outputs[0]
        for t,v in fill: lt.inputs[1].default_value=v; lt.inputs[1].keyframe_insert('default_value',frame=t*FPS)
    if fog: out(nt,e.outputs[0],al)
    else:
        o=n('ShaderNodeOutputMaterial'); s_=e.outputs[0]
        if al is not None: tp=n('ShaderNodeBsdfTransparent'); mx=n('ShaderNodeMixShader'); L(al,mx.inputs[0]); L(tp.outputs[0],mx.inputs[1]); L(e.outputs[0],mx.inputs[2]); s_=mx.outputs[0]
        L(s_,o.inputs[0])
    return m
def sheet_(nm,vs,mat,w,t0=None,t1=None):
    o=rawmesh(nm,vs,[tuple(range(i,i+4)) for i in range(0,len(vs),4)],mat); o.visible_shadow=False
    if w: on(o,w) if t0 is None else show(o,t0,t1)
    return o
LAVAC=('#7a1a02','#d84404','#ff8a1c','#ffd860'); PORTC=('#2c0a64','#5a16b0','#8c34ea','#d49aff')
def lantS(c='shrm'):
    S={}; put3(S,-3,2,-3,2,0,0,'netA'); put3(S,-2,1,-2,1,1,5,c); [put3(S,a,a,b,b,1,5,'netA') for a in(-3,2) for b in(-3,2)]; put3(S,-3,2,-3,2,6,6,'netA'); put3(S,-1,0,-1,0,7,8,'netA'); return S
def chainS(n): return {(0 if z%2 else (z//2)%2,0,z):'netA' for z in range(n)}
def cherryT(W,x,y,z,h,r,R=4,leaf='cherry_leaves',wood='cherry_log'):
    """the tree of the cherry grove: forked trunk, flat wide crown, ends that hang down"""
    for k in range(h): W[(x,y,z+k)]=wood
    a0=r.uniform(0,tau); tp=[(x,y,z+h+1)]; n=r.choice((2,3)); p=None
    for i in range(n):
        a=a0+i*tau/n+r.uniform(-.3,.3)
        for k in range(1,int(R*.55)+2): p=(x+round(cos(a)*k),y+round(sin(a)*k),z+h-1+k//2); W[p]=wood
        tp.append(p)
    for (cx,c2,cz) in tp:
        q=R*r.uniform(.70,.95); I=int(q)+1
        for a in range(-I,I+1):
            for b in range(-I,I+1):
                d=math.hypot(a,b)
                if d>q+.3: continue
                for dz,l in((0,1.0),(1,.86),(2,.5)):
                    if d<=q*l: W.setdefault((cx+a,c2+b,cz+dz),leaf)
                if d>q-1.2 and r.random()<.42: [W.setdefault((cx+a,c2+b,cz-u),leaf) for u in range(1,r.randint(2,4))]
def scatter(w,items,cols,em=.12,nm='sct'):
    """petals and bits that lie on the ground or the water: (x,y,z,size)"""
    r=random.Random(len(items)); G={}
    for x,y,z,s_ in items: G.setdefault(r.choice(cols),[]).append(((x,y,z),(s_*r.choice((1,1.5)),s_,s_*.22)))
    for c,it in G.items(): o=ns(cubes(it,plainmat('sc'+c+str(em),c,em,.6),None,nm)); on(o,w)
# ---- 1. cherry lake: day and night in one place, a ruined portal in the water, sun and moon behind it
PY0=5                                                               # where the portal stands
def portalframe(W,y,z,r,x0=-3,x1=3,h=7,ruin=True):
    for x in range(x0,x1+1):
        for k in range(-1,h):
            if x in(x0,x1) or k in(-1,h-1): W[(x,y,z+k)]='cobs' if r.random()<.22 else 'kobs'
def nazlake(w,tl):
    """tl = the portal lights up"""
    W=w.W; r=random.Random(5); IS=((.5,2.1,3.7),(.5,6,4.6),(-8.5,8,3.2),(9.5,10.5,3.4),(-15,19,4.4),(15,25,5),(-6.6,-3.4,2.3),(7.4,-2.6,2.0),(-7,31,4),(-10,2,2.6),(11,3,2.6))
    land=lambda x,y: 1.0 if abs(x)<3 and -1<=y<4 else -2.0 if y<-1 and abs(x-.5)<4.6 else max(R-math.hypot(x+.5-a,y+.5-b)+1.1*nz(x,y,.35,3) for a,b,R in IS)
    for x in range(-46,47):
        for y in range(-12,64):
            far=max(0,(abs(x)-17-5*nz(x,y,.07,1))*.42,(y-40-6*nz(x,y,.06,2))*.30 if abs(x)>5 else 0); l=land(x,y)
            if far>0:
                h=int(min(9,far+1.6*nz(x,y,.13,4))); [W.__setitem__((x,y,z),'grass' if z==h-1 else 'dirt') for z in range(max(-2,h-3),h)]
                if h>0 and r.random()<.10: W[(x,y,h)]=r.choice(('tall_grass','tulip','tall_grass','daisy'))
                if h>0 and r.random()<.018: cherryT(W,x,y,h,r.randint(3,5),r,r.choice((3,4)))
            elif l>0:
                W[(x,y,-1)]='grass'; W[(x,y,-2)]='dirt'
                if abs(x-.5)>1.6 and y>-1 and r.random()<.30 and not(y==PY0): W[(x,y,0)]=r.choice(('tall_grass','tall_grass','tulip','daisy','tall_grass','poppy'))
            elif l>-3.2: W[(x,y,-3)]='sand' if r.random()<.7 else 'clayb'
    for x,y in((-1,1),(0,2),(1,3),(0,3),(-1,3),(0,4),(1,4),(-1,4),(0,1),(1,1),(1,2)): W[(x,y,-1)]=r.choice(('mossy','stone_bricks','cobble','stone_bricks'))
    portalframe(W,PY0,0,r)
    for q,b in {(-4,5,0):'blks',(-4,5,-1):'blks',(4,5,0):'gblk',(4,5,-1):'blks',(4,6,0):'nrk',(-4,6,0):'nrk',(-4,4,-1):'magma',(4,4,-1):'nrk',(-5,5,-1):'nrk',(5,5,-1):'magma',(4,5,1):'mossy',(-4,5,1):'stone_bricks',(-4,5,2):'mossy',(-5,5,0):'stone_bricks',(5,5,0):'cobble',(5,6,0):'gold',(-5,6,0):'mossy',(3,5,7):'mossy',(-3,5,7):'stone_bricks',(-2,5,7):'mossy'}.items(): W[q]=b
    for q in[k for k in W if k[2]==0 and k[1] in(3,4,5) and W[k] in PLANT]: del W[q]
    for x,y,h,R in((-9,8,5,4),(10,11,5,5),(-15,19,6,5),(15,25,6,5),(-7,-4,3,3),(8,-3,3,3),(-10.5,1.5,5,4),(11.5,2.5,5,4),(-7,31,5,5)): cherryT(W,x,y,0,h,r,R)
    emit(w,near=lambda q:False); L_=lantS(); ch=chainS(14)
    P=[]
    for x,z in((-1.85,4.35),(2.85,4.35)): P+=[(L_,.055,TR(x,PY0+.5,z)),(ch,.055,TR(x,PY0+.5,z+.48))]
    for x,y in((-2.6,-.3),(3.6,-.2),(-3.3,2.4),(4.3,2.2)): P+=[({(0,0,k):'cherry_planks' for k in range(8)}|{(0,0,8):'cherry_planks'},.11,TR(x,y,0)),(L_,.055,TR(x,y,.99))]
    multiw('lant',P,w); LP=[(-1.85,PY0+.3,4.55),(2.85,PY0+.3,4.55),(-2.6,-.3,1.2),(3.6,-.2,1.2),(-3.3,2.4,1.2),(4.3,2.2,1.2)]; halo(w,[(p,1.5) for p in LP],'#ffb050',.34)
    water(w,-.27,-46,47,-14,120,'#1f6f86',.94,.03,.030,1,mir=.55); probe(w,-.27,.5,14,34,30)
    S_=[]; rr=random.Random(8)
    for _ in range(420): x,y=rr.uniform(-9,10),rr.uniform(-9,16); l=land(int(math.floor(x)),int(math.floor(y))); S_.append((x,y,.012 if l>.4 else -.255,rr.choice((.07,.10,.13))))
    scatter(w,S_,('#ffb4d6','#ffd0e6','#f48cbc','#ffffff'),.16)
    lp_=[(FLATP,.0625,TR(x,y,-.245)@RZ(a)) for x,y,a in((-2.2,-4.6,.4),(3.4,-4.9,2),(-3.9,-6.2,1),(2.2,-6.4,3),(5.2,-4.2,.8),(-4.9,-4.6,2.4))]; multiw('lily',lp_,w)
    fall(w,('#ffb4d6','#ffd8ea','#f48cbc'),400,(PX-9,PX+9,.9,16,-.2,10),(.55,.15,-.75),.13,.5,2.4,'petal',.30,411,1.3); fall(w,('#ffb4d6','#ffd8ea','#f48cbc'),90,(PX-6,PX+6,-7,-1.9,-.2,7),(.55,.05,-.75),.10,.3,2.4,'petal',.30,421,2.2)
    pm=flowmat('portalA',PORTC,2.2,[(0,1.0),(tl,2.4),(tl+.4,1.9)],fill=[(tl-.02,0),(tl+.34,1.02)],fog=False); q=[(-2,PY0+.5,0),(3,PY0+.5,0),(3,PY0+.5,6),(-2,PY0+.5,6)]; sheet_('portA',q,pm,w)
    for x in(-1,1.5): l_=lamp(w,(PX+x,PY0-.7,2.6),'#a050ff',0,.9); K=((0,0),(tl,0),(tl+.18,260),(w.tout-.034,320),(w.tout-.001,0)); l_.data.animation_data_clear(); [(setattr(l_.data,'energy',v),l_.data.keyframe_insert('energy',frame=t*FPS)) for t,v in K]
FLATP={(a,b,0):('dleaf' if False else 'dstem' if (a+b)%5 else 'moss') for a in range(-6,7) for b in range(-6,7) if a*a+b*b<=40 and not(b>0 and abs(a)<=b*.35)}
def skysquare(w,size,c,k,fn,t0,t1,spots__=0,nm='sq'):
    """the square sun or moon of the game; fn(t) -> middle. spots__: craters"""
    e=empty(nm); r=random.Random(3); G={}; n=8; s_=size*2/n
    for a in range(n):
        for b in range(n): G.setdefault('c' if not spots__ and (a in(0,n-1) or b in(0,n-1)) else 'b' if spots__ and (a,b) in((2,5),(1,5),(2,6),(5,2),(5,3),(4,2),(6,6),(3,1),(1,2)) else 'a',[]).append((((a+.5)*s_-size,0,(b+.5)*s_-size),(s_*1.002,.2,s_*1.002)))
    for g_,it in G.items(): o=ns(cubes(it,plainmat(nm+g_,c if g_=='a' else '#ffcf52' if g_=='c' else spots__,k if g_=='a' else k*.62 if g_=='c' else k*.62,fog=False),None,nm)); o.parent=e; show(o,t0,t1)
    for f in range(int(t0*FPS)-1,int(t1*FPS)+2): e.location=fn(f/FPS); e.keyframe_insert('location',frame=f)
    return e
# ---- 2. the Nether
def crimT(W,x,y,z,h,r,R=3):
    for k in range(h): W[(x,y,z+k)]='crim_log'
    for a in range(-R,R+1):
        for b in range(-R,R+1):
            d=max(abs(a),abs(b)); 
            for dz in range(-1,3):
                if d==R and abs(a)==R and abs(b)==R: continue
                if (dz==2 and d<R-1) or (dz in(0,1) and d<R) or (dz==0 and d<=R) or (dz==-1 and d==R and r.random()<.6): W.setdefault((x+a,y+b,z+h-1+dz),'shrm' if r.random()<.10 else 'cwart')
            if d==R and r.random()<.35: [W.setdefault((x+a,y+b,z+h-2-u),'cwart') for u in range(1,r.randint(2,5))]
def ghastS(cry=True):
    S={}; put3(S,-7,6,-7,6,0,13,'ghA'); [S.pop(k) for k in[k for k in S if all(-7<k[i]<6 for i in(0,1)) and 0<k[2]<13]]
    for sg in(-1,1):
        for a in range(3): S[(sg*4-(sg>0)*1+ (a-1),-7,9-(a if sg<0 else 2-a)//2)]='ghB'
        S[(sg*4-(sg>0),-7,8)]='ghB'
    put3(S,-2,1,-7,-7,3,6 if cry else 4,'inkb')
    r=random.Random(4)
    for a in(-6,-2,2,5):
        for b in(-6,-2,2,5): l=r.randint(5,11); put3(S,a,a+1 if a<5 else a,b,b+1 if b<5 else b,-l,-1,'ghA')
    return S
def shieldS():
    """the shield of the game: planks, iron rim, a black dot in a white ring as its sign"""
    S={}; H=22; W2=6
    for x in range(-W2,W2):
        for z in range(H): S[(x,0,z)]='shdI' if x in(-W2,W2-1) or z in(0,H-1) else 'shdW'
    for x in range(-W2,W2):
        for z in range(H):
            d=math.hypot(x+.5,z-11.5+.5)
            if d<4.1: S[(x,-1,z)]='inkb' if d<1.5 else 'ivory' if d<2.7 else 'curt'
    put3(S,-1,0,1,2,9,13,'shdW'); return S
def portalgate(w,y,x0=-3,x1=3): W=w.W; portalframe(W,y,0,random.Random(2),x0,x1)
def nether(w):
    W=w.W; r=random.Random(12)
    for x in range(-24,26):
        for y in range(-10,46):
            a=abs(x-.0); shelf=a>=7.2+1.8*nz(x,y,.22,2)+(2 if y>9 else 0)+(3 if y>18 else 0) and a<=14+3*nz(x,y,.15,5)
            if a<=2 and -9<=y<=9: W[(x,y,-1)]='pblk' if a<2 else 'gblk' if r.random()<.35 else 'pblk'; W[(x,y,-2)]='blks'; (W.__setitem__((x,y,-3),'blks') if a<2 and y%5<2 else None)
            elif shelf:
                h=0 if a<10 else int(1.5+1.5*nz(x,y,.2,7)); W[(x,y,h-1)]='nyl' if nz(x,y,.18,9)>-.25 else 'nrk'; W[(x,y,h-2)]='nrk'; W[(x,y,h-3)]='nrk'
                if r.random()<.07: W[(x,y,h)]='poppy'
            c=20+int(4*nz(x,y,.12,11)); W[(x,y,c)]=W[(x,y,c+1)]='nrk'
            if r.random()<.06: [W.__setitem__((x,y,c-u),'nrk') for u in range(1,r.randint(2,5))]
            if nz(x,y,.3,14)>.42: W[(x,y,c-1)]='glowstone'
    for x,y,h in((-10,0,7),(10,2,8),(-10,14,10),(11,12,9),(-14,6,9),(14,7,8),(-9,-6,6),(9,-5,7),(-13,20,11),(12,22,11)): crimT(W,x,y,0,h,r,3 if h>6 else 2)
    for x,y in((-5,13),(7,8),(-9,20),(7,16),(-8,24),(9,26)):
        for a,b in((0,0),(1,0),(0,1),(-1,0),(0,-1)): h=r.randint(3,9) if (a or b) else 12; [W.__setitem__((x+a,y+b,z),'bslt') for z in range(-4,h)]
    for a in range(-24,26):                                          # the fortress at the back
        for z in range(5,8): W[(a,34,z)]=W[(a,35,z)]='nbrk'
        if a%2==0: W[(a,34,8)]='nbrk'
        if a%7==0:
            for z in range(-3,5): W[(a,34,z)]=W[(a+1,34,z)]='nbrk'
        if a%7 in(1,6): W[(a,34,4)]='nbrk'
    portalgate(w,-5); emit(w)
    lm=flowmat('lavasea',LAVAC,2.2,px=8,sc=.42,sp=.8,dist=1.2,flow=(0,.25,0)); sheet_('lsea',[(-40,-14,-2.1),(42,-14,-2.1),(42,70,-2.1),(-40,70,-2.1)],lm,w)
    lf=flowmat('lavafall',LAVAC,3.0,px=8,sc=.8,sp=.3,dist=.6,flow=(0,0,3.2)); q=[]
    for x,y,wd in((-9,17,2),(11,25,3),(-3,30,2),(-14,6,2),(16,12,2)): q+=[(x,y,-2.1),(x+wd,y,-2.1),(x+wd,y,14),(x,y,14)]+[(x+wd*(x<0),y,-2.1),(x+wd*(x<0),y+wd,-2.1),(x+wd*(x<0),y+wd,14),(x+wd*(x<0),y,14)]
    sheet_('lfall',q,lf,w); pm=flowmat('portalB',PORTC,1.9,fog=False); sheet_('portB',[(-2,-4.5,0),(3,-4.5,0),(3,-4.5,6),(-2,-4.5,6)],pm,w)
    probe(w,.004,.5,0,4,12); wet(w,.004,-2,3,-9,10,.10,.80,'#ffc8a0')
    for x,y,z,c,e_,s_ in((-6,5,-.8,'#ff6a1c',420,1.5),(8,6,-.8,'#ff6a1c',420,1.5),(.5,14,-.8,'#ff7a20',700,2),(.5,-3.6,2.8,'#a050ff',160,.8),(-8,16,3,'#ff7a20',500,1.5),(.5,2.6,5,'#ff9a50',120,1)): lamp(w,(x,y,z),c,e_,s_).data.specular_factor=0
    halo(w,[((-8,16.8,2),9),((12.5,24.8,2),11),((-2,29.8,2),9)],'#ff7a20',.30); fall(w,('#ff8a2c','#ffc040','#ff5a18'),420,(PX-9,PX+9,-6,22,-2,11),(.25,.1,1.1),.05,.5,3,'box',3.0,412,1.0)
    bubbles(w,60,(-12,13,0,26,-2.1,-1.0),1.2,.20,'#ff9a30',2.4,413)
def ghasts(w,items,t0,t1):
    """big white floating ghosts of the Nether: (place, size, turn, phase)"""
    A,B=ghastS(True),ghastS(False)
    for i,(p,s_,rz,ph) in enumerate(items):
        e=empty('gh'); kid([ns(o) for o in solo(A,s_,(-s_/2,-s_/2,0),.14,'gh',t0,t1)],e); anim(e,lambda t:((p[0]+.3*sin(t*1.3+ph),p[1],p[2]+.45*sin(t*1.9+ph)),(3*sin(t*2+ph),0,rz)),t0,t1,True)
def fireball(P,t0,t1,size=.42,seed=1):
    e=empty('fb'); kid([ns(o) for o in solo({(a,b,c):'fbl' for a in range(3) for b in range(3) for c in range(3)},size/3,(-size/2,)*3,0,'fb',t0,t1)],e); anim(e,lambda t:(tuple(P(t)),(400*t,260*t,0)),t0,t1,True); pts=[tuple(P(lerp(t0,t1,k/9))) for k in range(10)]; trail(pts,'#ffae3c',t0,t1,size*.26,4,.22); return e
# ---- 3. the sky: a long strip of the overworld far below
def bio(y,x): return y+7*nz(x,y,.05,21)
def overworld(w,Y0=-46,Y1=96,flat=None):
    W=w.W; r=random.Random(31); eng.BUSHY=False
    for x in range(-30,32):
        for y in range(Y0,Y1):
            b=bio(y,x); n1=nz(x,y,.055,5); n2=nz(x,y,.14,6)
            if b<2: h=int(5+9*max(0,n1+.25)+3*n2+max(0,(-b)*.10)); t='packed_snow' if h>6 or n2>-.1 else 'stone'
            elif b<30: h=int(3+3.2*n1+1.4*n2); t='grass'
            elif b<54: h=int(-1+5.5*n1+1.2*n2); t='sand' if h>=0 else None
            else: h=int(2+2.4*n1+1.3*n2); t='sand'
            if flat and flat[0]<=x<=flat[1] and flat[2]<=y<=flat[3]: h=flat[4]; t='sand'
            if t is None or h<=0:
                if t is None and h>-3: W[(x,y,-3)]='sand' if n2>-.1 else 'clayb'
                continue
            for z in range(max(-1,h-3),h): W[(x,y,z)]=t if z==h-1 else 'stone' if b<2 else 'sand' if t=='sand' else 'dirt'
            q=r.random()
            if t=='packed_snow' and q<.020: tree(W,x,y,h,'spruce',r.randint(4,7),r,True)
            elif t=='grass':
                if q<.022: cherryT(W,x,y,h,r.randint(3,4),r,3,r.choice(('cherry_leaves','oak_leaves','cherry_leaves','azaf_leaves')))
                elif q<.26: W[(x,y,h)]=r.choice(('poppy','tulip','cornflower','tall_grass','dandelion','daisy'))
            elif t=='sand' and b>=54 and q<.010: [W.__setitem__((x,y,h+u),'cactus') for u in range(r.randint(2,3))]
    fillb(W,8,15,8,13,3,8,'white'); 
    for k in range(4): fillb(W,7+k,16-k,7,14,8+k,9+k,'spruce_planks')
    for y,z in((9,5),(11,5)): W[(8,y,z)]=W[(14,y,z)]='window_lit'
    emit(w); eng.BUSHY=True
    water(w,-.25,-60,62,Y0-20,Y1+20,'#1c8cc0',.86,.05,.10,2)
def cloudbits(w,items,s_=.5): puffs(w,items,('puffa','puffb','puffc'),0)
# ---- wings of the game, on his back
def elytraS(c,edge,L=20,Wd=10):
    S={}
    for x in range(Wd):
        for z in range(-L,1):
            u=-z/L; x1=Wd-1-(2 if u<.10 else 0)-(1 if u>.72 else 0)-(2 if u>.86 else 0)-(2 if u>.94 else 0); x0=int(max(0,(u-.55)*8))
            if x0<=x<=x1: S[(x,0,z)]=edge if x in(x0,x1) or z in(-L,0) or (x==x0+3 and z%2==0) else c
    return S
def elytra(P,t0,t1,c,edge,fn,sc=1.25,em=.08,down=True,cut_=(7,14),tw=0):
    """fn(t) -> (spread, forward, up[, bend 1, bend 2]): spread 80 = flat to the sides. down: the broad side hangs from the shoulder. The wing has two joints, so it can close round somebody"""
    S=elytraS(c,edge); r_=[]; q=PXS*sc
    for sg in(-1,1):
        a=empty('elA'); a.parent=P.J['body']; a.location=(sg*1.0*PXS,2.35*PXS,10.6*PXS); b=empty('elB'); b.parent=a; J_=[b]; T_={((sg*x if sg>0 else -x-1) if not down else (-x-1 if sg>0 else x),y,z):v for (x,y,z),v in S.items()}
        for i,(z0,z1) in enumerate(((0,cut_[0]),(cut_[0],cut_[1]),(cut_[1],99))):
            if i: h=empty('elJ%d'%i); h.parent=J_[-1]; h.location=(0,0,-(z0-(0 if i==1 else cut_[0]))*q); J_.append(h)
            pt={(x,y,z+z0):v for (x,y,z),v in T_.items() if z0<=-z<z1}; O_=solo(pt,q,(0,-q/2,-q/2),em,'ely',t0,t1); [o.data.transform(RZ(rad(-sg*tw))) for o in O_] if tw else None; kid(O_,J_[-1])
        r_.append(J_)
        for f in range(int(max(t0,0)*FPS)-1,int(t1*FPS)+2):
            v=tuple(fn(f/FPS))+(0,0,0); a.rotation_euler=(0,0,rad(-sg*v[1])); b.rotation_euler=(rad(8+v[2]),rad(-sg*(10+v[0])),0); a.keyframe_insert('rotation_euler',frame=f); b.keyframe_insert('rotation_euler',frame=f)
            for h,k in zip(J_[1:],v[3:5]): h.rotation_euler=(rad(-k),0,0); h.keyframe_insert('rotation_euler',index=0,frame=f)
    return r_
# ---- 4. the desert temple
def dune_(x,y): return max(0,int(.6+2.2*nz(x,y,.09,41)+max(0,(abs(x-.5)-9)*.16)+max(0,(-y-9)*.10)))
def temple(w,hole):
    """hole(x,y) = these cells of the floor are left out (they fall by themselves)"""
    W=w.W; r=random.Random(17); pool=lambda x,y:-4<=x<=4 and -8<=y<=-4
    for x in range(-34,36):
        for y in range(-16,64):
            if hole(x,y): continue
            if pool(x,y): W[(x,y,-2)]='dtrB'; continue
            flat=abs(x-.5)<8 and -15<y<26; h=0 if flat else dune_(x,y); b='sand'
            if -5<=x<=5 and -9<=y<=-3: b='dssT'
            elif -1<=x<=1 and -7<=y<13: b='dssT' if (x+y)%3 else 'dtrA'
            for z in range(h-3,h): W[(x,y,z)]=b if z==h-1 else 'sand'
            if not flat and r.random()<.012: [W.__setitem__((x,y,h+u),'cactus') for u in range(r.randint(2,4))]
            elif not flat and r.random()<.02: W[(x,y,h)]='wheat'
    for k in range(9):                                               # pyramid with steps
        x0,x1,y0,y1=-9+k,10-k,14+k,33-k
        for x in range(x0,x1+1):
            for y in range(y0,y1+1):
                if x in(x0,x1) or y in(y0,y1): W[(x,y,k)]='dsst' if k%3 else 'dssC' if (x+y)%4==0 else 'dsst'
    for sg in(-1,1):                                                 # two towers with the orange signs
        c=.5+sg*7.5; X=[int(math.floor(c+q)) for q in(-2.0,-1.0,0.0,1.0,2.0)]
        for x in X:
            for y in range(11,16):
                for z in range(0,11):
                    if x in(X[0],X[-1]) or y in(11,15) or z==10: W[(x,y,z)]='dsst'
        m=X[2]
        for q in((0,8),(-1,7),(1,7),(0,6),(0,4),(-1,3),(1,3),(-1,5),(1,5)): W[(m+q[0],11,q[1])]='dtrA'
        W[(m,11,7)]='dtrB'; W[(m,11,4)]='dtrB'
        for x in X: W[(x,11,10)]='dssC'
        for x,y in((X[0],11),(X[-1],11),(X[0],15),(X[-1],15)): W[(x,y,11)]='dsst'; W[(x,y,12)]='dssT'
    for x in range(-3,5):                                            # the gate
        for z in range(0,7):
            if x in(-3,4) or z>=5 or (x in(-2,3) and z>=4): W[(x,12,z)]=W[(x,13,z)]='dsst' if z<6 else 'dssC'
            else: W[(x,13,z)]='inkb'
    for x in range(-1,3): W[(x,12,6)]='dtrA' if x%2 else 'dtrB'
    for x,y in((-11,1),(12,0),(-13,9),(14,8)): palm(W,x,y,0,r.randint(5,7),1 if x<0 else -1,0)
    for x,y in((-3,-6),(4,-6)): W[(x,y,0)]='dsst'; W[(x,y,1)]='lantern'
    emit(w); water(w,-.22,-4,5,-8,-3,'#157f98',.90,.03,.03,1,mir=.5); probe(w,-.22,.5,-5.5,4.8,2.8)
    fall(w,('#ffe8b0','#f4d490'),160,(PX-6,PX+6,-7,10,0,5),(1.6,.1,-.05),.035,.4,3,'box',.6,414,1.0)
def sandfall(hole,t0,z0,seed=9,b='sand',t1=99):
    """the floor drops away block by block from the middle, as sand does in the game"""
    r=random.Random(seed); it=[]
    for x in range(-9,11):
        for y in range(-9,11):
            if hole(x,y): it.append((x,y))
    g=NT('sandfall'); c=g.sep(g.at('c','FLOAT_VECTOR')); rn=g.sep(g.at('r','FLOAT_VECTOR')); u=g.m('MAXIMUM',g.m('SUBTRACT',g.T,rn[0]),0); y_=g.mul(-42,g.mul(u,u)); ce=g.xyz(c[0],c[1],g.add(c[2],y_)); p=g.rot(g.rot(g.P,'X',g.mul(u,g.mul(3,g.m('SUBTRACT',rn[1],.5)))),'Y',g.mul(u,g.mul(3,g.m('SUBTRACT',rn[2],.5)))); G_=g.end(g.v('ADD',ce,p))
    obs=[]
    for k in(0,1):
        P=[]
        for x,y in it: d=math.hypot(x+.5-.5,y+.5-0); P.append((({(0,0,0):('dssT' if (x+y)%3 else 'dtrA') if b=='sand' and k==0 and -1<=x<=1 else b}),(x+.5,y+.5,-k-.5),(t0+d*.018+.02*r.random()+k*.02,r.random(),r.random())))
        V=[];F_=[];UV=[];AO=[];CC=[];RR=[]
        for S,cen,rr_ in P:
            q=facegen(S,1,(-.5,-.5,-.5))['solid']; n=len(V); V+=[tuple(a-.5 for a in v) for v in q['v']]; F_+=[tuple(i+n for i in f) for f in q['f']]; UV+=q['uv']; AO+=q['ao']; CC+=[cen]*len(q['v']); RR+=[rr_]*len(q['v'])
        me=bpy.data.meshes.new('sfall'); me.from_pydata(V,[],F_); me.uv_layers.new().data.foreach_set('uv',np.array(UV,'f').ravel()); me.color_attributes.new('AO','FLOAT_COLOR','CORNER').data.foreach_set('color',np.array(AO,'f').ravel()); a=me.attributes.new('c','FLOAT_VECTOR','POINT'); a.data.foreach_set('vector',np.array(CC,'f').ravel()); a=me.attributes.new('r','FLOAT_VECTOR','POINT'); a.data.foreach_set('vector',np.array(RR,'f').ravel()); me.materials.append(atlasmat('mc_solid')); o=link(bpy.data.objects.new('sfall',me)); mod(o,G_); obs.append(o)
    return obs
def villS(robe='camA',c2='mahog',hat=None):
    """a villager with folded arms and the long nose, looking to -y. One cell = one skin pixel"""
    S={}; put3(S,-4,3,-3,2,0,23,robe); [S.__setitem__((x,-3,z),c2) for x in(-1,0) for z in range(0,24)]; put3(S,-6,5,-5,-2,15,19,robe); put3(S,-2,1,-6,-5,15,18,'skin_'); [put3(S,a,a+1,-3,2,14,23,robe) for a in(-6,4)]; put3(S,-4,3,-4,3,24,33,'skin_'); put3(S,-1,0,-6,-5,25,28,'skin_')
    for x in range(-3,3): S[(x,-4,30)]='inkb'
    for x in(-3,2): S[(x,-4,29)]='ivory'; S[(x+(1 if x<0 else -1),-4,29)]='peag'
    if hat: put3(S,-5,4,-5,4,32,33,hat); put3(S,-4,3,-4,3,34,36,hat)
    return S
# ---- 5. the lush cave under the desert
CZ=-18.0                                                             # height of the big leaves
def lushcave(w,hole,Z0=-21,ZC=-8):
    """ZC = its roof (with the hole), Z0 = its floor"""
    W=w.W; r=random.Random(23); 
    rock=lambda x,y,z:'moss' if nz(x+z,y,.22,51)>.10 else 'dslt' if nz(x,y+z*.7,.17,52)>.12 else 'stone' if nz(x-z,y,.3,53)>-.2 else 'clayb'
    for x in range(-17,19):
        for y in range(-16,24):
            d=math.hypot((x-.5)/14.5,(y-3)/17.5)+.16*nz(x,y,.2,54); pl=math.hypot((x+.5-.5)/5.6,(y+.5+.2)/4.9)
            if d>1:
                for z in range(Z0,ZC+1):
                    if d<1.16+.02*(z-Z0): W[(x,y,z)]=rock(x,y,z)
                continue
            f=Z0+1+int(max(0,(d-.62)*7)+1.0*nz(x,y,.25,55))
            if pl>1:
                [W.__setitem__((x,y,z),'moss' if z==f else 'clayb') for z in(f-1,f)]; q=r.random()
                if q<.20: W[(x,y,f+1)]='tall_grass'
                elif q<.225: cherryT(W,x,y,f+1,2,r,2,'azaf_leaves','oak_log')
                elif q<.24 and pl>1.3: [W.__setitem__((x,y,f+1+u),'dript') for u in range(r.randint(1,3))]
            c=ZC+1-int(2.2*max(0,d-.45)*2+1.5*max(0,nz(x,y,.24,56)))
            if not hole(x,y):
                for z in range(c,ZC+2): W[(x,y,z)]='moss' if z==c else rock(x,y,z)
                q=r.random()
                if q<.17: l=r.randint(2,6); [W.__setitem__((x,y,c-1-u),'cvib' if (u+x)%2 else 'cvin') for u in range(l)]
                elif q<.21: [W.__setitem__((x,y,c-1-u),'dript') for u in range(r.randint(1,4))]
    for x in range(-9,11):                                           # the shaft between the desert and the cave
        for y in range(-9,11):
            if hole(x,y): continue
            if any(hole(x+a,y+b) for a in(-1,0,1) for b in(-1,0,1)):
                for z in range(ZC+1,-2): W[(x,y,z)]='dsst' if z>-4 else 'stone' if z>-6 else 'dslt' if (x*3+y*5+z*7)%11 else 'amth'
    for a in range(12):                                              # twelve frames of the End portal round the pool, with their eyes
        th=a/12*tau; x,y=int(math.floor(.5+4.6*cos(th))),int(math.floor(4.0*sin(th)-.2)); W[(x,y,Z0+1)]='efrm'
    emit(w); FR_=[(int(math.floor(.5+4.6*cos(a/12*tau)))+.5,int(math.floor(4.0*sin(a/12*tau)-.2))+.5) for a in range(12)]
    ey={(a,b,c):'eeye' for a in range(-2,3) for b in range(-2,3) for c in range(4) if abs(a)+abs(b)+abs(c-1.5)<5}; multiw('eyes',[(ey,.12,TR(x,y,Z0+1.95)) for x,y in FR_],w); halo(w,[((x,y,Z0+2.25),1.3) for x,y in FR_],'#50ffb0',.30)
    zw=Z0+1.55; pm=flowmat('endpool',('#04040e','#0a1a3a','#2c6a8c','#d0fff4'),1.4,px=12,sc=3.2,sp=.5,dist=0,stop=(.60,.68,.74),fog=False); sheet_('endp_',[(-5,-5,zw-.55),(6,-5,zw-.55),(6,5,zw-.55),(-5,5,zw-.55)],pm,w)
    water(w,zw,-5,6,-5,5,'#1a8aa0',.55,.02,.05,1,mir=.25); probe(w,zw,.5,-.2,5.4,4.8)
    P=[]; sb={}                                                      # spore blossoms on the roof
    for a in range(5):
        th=a/5*tau
        for k in range(1,8): 
            for q in(-1,0,1): sb[(round(cos(th)*k-sin(th)*q),round(sin(th)*k+cos(th)*q),-int(k*k*.05))]='sblm'
    put3(sb,-1,1,-1,1,-3,0,'gbry')
    for x,y in((-3.4,2.6),(4.6,1.2),(1.0,5.4),(-1.8,-4.6),(3.8,-3.6)): P.append((sb,.11,TR(x,y,ZC-.05)))
    multiw('spore',P,w,.14); fall(w,('#ffb0dc','#b0ffb8','#fff0b0'),340,(PX-8,PX+8,-8,10,Z0+1,ZC),(.05,.05,-.35),.05,.5,2,'box',1.2,415,.9)
    for x,y,z,c,e_ in((-7,6,-12,'#ffb84a',260),(8,5,-12,'#ffb84a',260),(-6,-5,-15,'#7affb0',160),(7,-4,-15,'#7ad8ff',160),(.5,11,-14,'#ffc060',320),(.5,0,Z0+1.9,'#50e0ff',120)): lamp(w,(x,y,z),c,e_,1.0)
    halo(w,[((-7,6,-12),4),((8,5,-12),4),((.5,11,-14),6)],'#ffc060',.16)
def leafS(R=8):
    """a big dripleaf: flat, square corners cut, light veins. 16 x 16 cells"""
    S={}
    for a in range(-R,R):
        for b in range(-R,R):
            if abs(a+.5)+abs(b+.5)>R*1.62 or (b>R-3 and abs(a+.5)<1.2): continue
            S[(a,b,0)]='grass_top' if False else ('rb3' if False else ('lime_v' if False else 'lawnb' if a in(-1,0) or abs(abs(a+.5)-abs(b+.5))<.6 else 'dstem'))
            if max(abs(a+.5),abs(b+.5))>R-1: S[(a,b,1)]='dstem'
    return S
def bigleaf(w,x,y,z,s_,z0,fn=None,t0=0,t1=1,rz=0):
    e=empty('leaf'); kid(solo(leafS(),s_,(-s_/2,-s_/2,0),.05,'leaf',*SP(w)),e); st={(0,0,k):'dstem' for k in range(int((z-z0)/.18)+1)}; multiw('stm',[(st,.18,TR(x,y+.35*s_*8,z0))],w); e.location=(x,y,z); e.rotation_euler=(0,0,rad(rz))
    if fn: anim(e,lambda t:((x,y,z+fn(t)[0]),(fn(t)[1],0,rz)),t0,t1,True)
    return e
# ---- 6. the End
def spire(W,cx,c2,R,h,z0=-6):
    for a,b in cellround(R):
        for z in range(z0,h): W[(cx+a,c2+b,z)]='kobs'
def crystal(w,p,t0,t1,s_=1.0):
    """an end crystal: pink heart in two turning glass boxes on a bit of fire"""
    e=empty('cry'); o=ns(cubes([((0,0,0),(.62*s_,)*3)],plainmat('cryheart','#ff5ad0',3.2,fog=False),None,'cry')); o.parent=e; show(o,t0,t1); e.location=p; e2=empty('cry2'); e2.location=p
    for k,q in((1.05,e),(1.45,e2)):
        it=[]; h=k*s_/2; b_=.10*s_
        for a in(-1,1):
            for b in(-1,1): it+=[((a*h,b*h,0),(b_,b_,2*h+b_)),((a*h,0,b*h),(b_,2*h,b_)),((0,a*h,b*h),(2*h,b_,b_))]
        o=ns(cubes(it,plainmat('cryrim','#ffd8f8',1.5,fog=False),None,'cryr')); o.parent=q; show(o,t0,t1)
    for f in range(int(t0*FPS)-1,int(t1*FPS)+2,2):
        t=f/FPS; e.rotation_euler=(.9,t*1.7,t*2.1); e2.rotation_euler=(t*1.2,.7,-t*1.6); z=.18*sin(t*3)
        for q in(e,e2): q.location=(p[0],p[1],p[2]+z); q.keyframe_insert('location',frame=f); q.keyframe_insert('rotation_euler',frame=f)
def chorus(W,x,y,z,r,n=5):
    q=[(x,y,z)]
    for k in range(n):
        q2=[]
        for a,b,c in q:
            for u in range(r.randint(1,3)): W[(a,b,c)]='chor'; c+=1
            for dx,dy in r.sample([(1,0),(-1,0),(0,1),(0,-1)],r.choice((1,1,2))):
                if len(q2)<4: W[(a,b,c-1)]='chor'; W[(a+dx,b+dy,c-1)]='chor'; q2.append((a+dx,b+dy,c))
        q=q2
    for a,b,c in q: W[(a,b,c)]='chorf'
def endcity(W,x,y,z,r,fl=3):
    for k in range(fl):
        R=3 if k%2==0 else 2
        for a in range(-R,R+1):
            for b in range(-R,R+1):
                for u in range(6):
                    if abs(a)==R or abs(b)==R or u==5: W[(x+a,y+b,z+k*6+u)]='purpP' if abs(a)==R and abs(b)==R else 'endb' if u in(0,5) else 'purp'
        for a in range(-R-1,R+2):
            for b in range(-R-1,R+2):
                if max(abs(a),abs(b))==R+1: W[(x+a,y+b,z+k*6+5)]='purp'; (W.__setitem__((x+a,y+b,z+k*6+6),'erod') if abs(a)==abs(b) else None)
        W[(x,y-R,z+k*6+2)]=W[(x,y-R,z+k*6+3)]='shrm'; W[(x-R,y,z+k*6+2)]=W[(x+R,y,z+k*6+2)]='shrm'
def endship(W,x,y,z):
    for a in range(-9,10):
        w2=3 if abs(a)<6 else 2 if abs(a)<8 else 1
        for b in range(-w2,w2+1):
            for u in range(0,4):
                if abs(b)==w2 or u==0 or abs(a)==9: 
                    if not(u==0 and abs(b)>1): W[(x+a,y+b,z+u+(1 if abs(a)>7 else 0))]='purp' if u<3 else 'endb'
    for u in range(4,13): W[(x,y,z+u)]='purpP'
    for a in range(-4,5):
        for u in range(6,12): W[(x+a,y,z+u)]='dkcarpet' if a else 'purpP'
    W[(x,y,z+13)]='erod'; W[(x+10,y,z+4)]='inkb'
def SPX(a): th=a/9*tau+.35; return (-10,-6) if a==6 else (int(.5+17*cos(th)),int(9+15*sin(th)))
def theend(w):
    W=w.W; r=random.Random(41)
    for x in range(-34,36):
        for y in range(-26,46):
            d=math.hypot(x-.5,y-8)+5*nz(x,y,.10,61)
            if d<27 and not(abs(x-.5)<5 and abs(y)<5):
                h=int(1.2*nz(x,y,.12,62)-(1 if math.hypot(x-.5,y)<9 else 0)); W[(x,y,h-1)]=W[(x,y,h-2)]='ends'; q=nz(x,y,.2,63)
                for u in range(3,3+int(max(0,(27-d)*.25+2*q))): W[(x,y,h-u)]='ends'
    for x in range(-4,5):                                            # the obsidian floor where every player arrives
        for y in range(-4,5): W[(x,y,-1)]='kobs' if (x*7+y*3)%9 else 'cobs'
    for a in range(9): th=a/9*tau+.35; h=(11,16,9,20,13,18,10,15,12)[a]; spire(W,*SPX(a),2.3 if h>12 else 1.7,h)
    for x,y in((-7,6),(8,4),(-9,13),(10,-4),(-8,-5),(6,14)): chorus(W,x,y,0,r,r.randint(3,5))
    for x,y,R,z in((-26,40,8,6),(24,48,9,8),(4,60,10,12)):           # islands in the void with a city
        for a,b in cellround(R):
            for u in range(int(1+(R-math.hypot(a,b))*.6)): W[(x+a,y+b,z-u)]='ends'
    endcity(W,-26,40,7,r,3); endcity(W,24,48,9,r,4); endship(W,6,44,15); emit(w)
    CR=[]
    for a in range(9): th=a/9*tau+.35; h=(11,16,9,20,13,18,10,15,12)[a]; CR.append((SPX(a)[0]+.5,SPX(a)[1]+.5,h+1.6))
    [crystal(w,p,*SP(w),1.5) for p in CR]; halo(w,[(p,5) for p in CR],'#ff70d8',.34)
    r2=random.Random(3); it=[]
    probe(w,.004,.5,0,5,5); wet(w,.004,-4,5,-4,5,.10,.80,'#d8c0ff')
    for x,y,z,c,e_ in((-5,4,3,'#c070ff',300),(6,5,3,'#ff70d0',260),(.5,9,4,'#8a5aff',420),(-2.6,-4.5,3.2,'#e8c8ff',240),(2.8,-2.5,2.6,'#ffb8e8',90)): lamp(w,(x,y,z),c,e_,1.2).data.specular_factor=0
    fall(w,('#c070ff','#ff8ae0','#8a6aff','#ffffff'),380,(PX-9,PX+9,-8,14,-.5,9),(.05,.05,.5),.05,.6,2,'box',2.6,416,.9)
    return CR
def dragonS():
    B={}; put3(B,-3,2,-9,9,0,5,'inkb'); put3(B,-1,0,-8,8,6,7,'netA'); put3(B,-2,1,-15,-10,1,4,'inkb'); put3(B,-1,0,-14,-10,5,5,'netA'); put3(B,-3,2,-22,-16,0,5,'inkb'); put3(B,-2,1,-27,-22,0,2,'inkb'); [S_x for S_x in ()]
    for x in(-3,2): B[(x,-22,4)]='elyG'; B[(x,-23,4)]='elyG'; put3(B,x,x,-18,-17,6,7,'netA')
    for k in range(18): w_=2 if k<6 else 1; put3(B,-w_,w_-1,10+k,10+k,2,2+w_,'inkb'); (B.__setitem__((0,10+k,3+w_),'netA') if k%3==0 else None)
    for x in(-4,3): put3(B,x,x,-6,-4,-4,1,'inkb'); put3(B,x,x,6,9,-5,1,'inkb')
    return B
def dwingS(sg):
    S={}
    for x in range(0,30):
        L=13-int(x*.18)+int(2.5*abs(sin(x*.42)))
        for y in range(0,L): S[(sg*x-(sg<0),y-5,0)]='netA' if y>0 and x%8 else 'inkb'
    return S
def dragon(P,t0,t1,s_=.32,f=1.4):
    """P(t) -> place; it looks where it flies"""
    e=empty('drg'); kid([ns(o) for o in solo(dragonS(),s_,(-s_/2,-s_/2,0),.03,'drg',t0,t1)],e); Wg=[]
    for sg in(-1,1): q=empty('dw'); q.parent=e; q.location=(sg*3*s_,0,5*s_); kid([ns(o) for o in solo(dwingS(sg),s_,(-s_/2,-s_/2,0),.05,'dwg',t0,t1)],q); Wg.append((sg,q))
    for fr in range(int(t0*FPS)-1,int(t1*FPS)+2):
        t=fr/FPS; p=V3(P(t)); d=(V3(P(t+.05))-V3(P(t-.05))).normalized(); e.location=p; e.rotation_mode='QUATERNION'; e.rotation_quaternion=d.to_track_quat('-Y','Z'); [e.keyframe_insert(k,frame=fr) for k in('location','rotation_quaternion')]
        for sg,q in Wg: q.rotation_euler=(0,-sg*rad(34*sin(t*f*tau)+6),0); q.keyframe_insert('rotation_euler',frame=fr)
    return e
def starrush(t0,t1,n=260,R=(1.2,9),v=70,seed=4,cols=('#ffffff','#a8c8ff','#d0a0ff','#80ffe0'),L_=2.2,th=.028,half=.12):
    """light streaks that shoot past the lens in the direction it flies; they ride on the camera"""
    r=random.Random(seed); e=empty('rush'); g=NT('rush%d'%seed); c=g.sep(g.at('c','FLOAT_VECTOR')); z=g.add(-60,g.m('FLOORED_MODULO',g.add(c[2],g.mul(g.T,v)),62)); k=g.mul(g.ramp(g.T,t0,t0+half),g.m('SUBTRACT',1,g.ramp(g.T,t1-half,t1))); p=g.sep(g.P); G_=g.end(g.xyz(g.add(c[0],g.mul(p[0],k)),g.add(c[1],g.mul(p[1],k)),g.add(z,p[2])))
    for i,cl in enumerate(cols):
        it=[]
        for _ in range(n//len(cols)): a,q=r.uniform(0,tau),r.uniform(*R); it.append(((q*cos(a),q*sin(a),r.uniform(0,62)),(0,0,0),boxq(th*r.choice((.6,1,1.6)),L_*r.uniform(.4,1.4)))) 
        o=fxmesh('rush',it,[plainmat('rsh'+cl,cl,5,fog=False)],None); mod(o,G_); o.parent=e; show(o,t0,t1)
    e.parent=cam; return e
def raybeam(w,items,c,k=.10,em=1.2):
    """slanting beams of sun: (top, bottom, width)"""
    spots(w,[(a,b,b,wd,c,4.0) for a,b,wd in items],k)
