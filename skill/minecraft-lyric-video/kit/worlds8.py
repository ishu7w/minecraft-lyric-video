# ================= fourth set, made for Just The Two Of Us =================
def isl(W,cx,cy_,cz,n,top,under='stone',k=.24,sx=1,sy=1,deep=1.3,seed=0):
    H=set()
    for a in range(-int(n/sx)-2,int(n/sx)+3):
        for b in range(-int(n/sy)-2,int(n/sy)+3):
            q=math.hypot(a*sx,b*sy)+1.8*nz(cx+a,cy_+b,k,seed)
            if q<n:
                H.add((cx+a,cy_+b))
                for z in range(-int((n-q)*deep)-2,0): W[(cx+a,cy_+b,cz+z)]=top if z==-1 else under
    return H
def grown(w,S,size,org,t0,fn,t1=None,em=0,nm='grown',near_=lambda q:False,leave='grow'):
    """blocks that build themselves: fn(centre) = seconds after t0 when that block appears"""
    g=wavegroup(nm+str(round(t0*100)),t0,t1 if t1 is not None else w.tout,'grow',leave,PX); obs=tomesh(facegen(S,size,org,near_,em,fn),nm,size,org)
    for o in obs: m=o.modifiers.new('W','NODES'); m.node_group=g; show(o,t0,(t1 or w.tout)+1.6 if (t1 or w.tout)<90 else 999); o.visible_shadow=False
    return obs
def dropvox(c='cryb'):
    S={}
    for z,q in enumerate((1.0,2.0,2.9,3.4,3.5,3.3,2.8,2.2,1.6,1.1,.6,.4)):
        for x in range(-4,5):
            for y in range(-4,5):
                if math.hypot(x,y)<=q: S[(x,y,z-5)]=c
    for k in ((-2,-3,2),(-2,-3,1),(-1,-3,2),(-2,3,2),(-2,3,1),(-1,3,2),(2,3,2),(2,3,1),(2,-3,2),(2,-3,1)): S[k]='shine'
    return S
def bigdrop(w,loc,size,c='cryb'):
    obs=emit(w,dropvox(c),size,(-size/2,)*3,near=lambda q:True,nm='bigdrop')
    for o in obs: o.location=loc; o.visible_shadow=False
    return obs
def spike(W,x,y,z,h,r_,lx,ly,b):
    for k in range(-1,h):
        q=r_*(1-(max(k,0)/h)**1.4)+.35
        for a in range(-int(r_)-1,int(r_)+2):
            for c in range(-int(r_)-1,int(r_)+2):
                if abs(a)+abs(c)*.8<=q: W[(int(round(x+a+lx*k)),int(round(y+c+ly*k)),z+k)]=b
def gems(w,n,v,box_,y0,cols,seed=9,s_=1.0,t0=None):
    """crystal raindrops: small bright diamonds. Call after fly()"""
    r=random.Random(seed); a,b=w.tin if t0 is None else t0,min(w.tout,DUR)+.3; L=v*(b-a)+15; x0,x1,y1,y2=box_; cp=[campose(a+k*.05)[0] for k in range(int((b-a)*20))]
    for c in cols:
        it=[]
        for _ in range(int(n/len(cols)*L/15)):
            for _ in range(30):
                x,y=r.uniform(x0,x1),y0+r.uniform(y1,y2)
                if all((x-q.x)**2+(y-q.y)**2>1.7 for q in cp): break
            z=r.uniform(0,L); k=s_*r.uniform(.7,1.3); it+=[((x,y,z),(.075*k,.075*k,.10*k)),((x,y,z+.085*k),(.05*k,.05*k,.08*k)),((x,y,z+.16*k),(.022*k,.022*k,.09*k))]
        o=cubes(it,plainmat('gem'+c,c,1.5,.2),None,'gems'); o.visible_shadow=False; showcut(o,w) if 'cut' in (w.enter,w.leave) else show(o,a,w.tout)
        for t in (a,b): o.location=(0,0,-v*(t-a)); o.keyframe_insert('location',index=2,frame=t*FPS)
def rays(w,c,items,col,k,a,t0):
    """soft light beams: (from, to, width)"""
    m=bpy.data.materials.new('ray'+w.name); m.surface_render_method='BLENDED'; nt=m.node_tree; nt.nodes.clear(); n=nt.nodes.new; L=nt.links.new; e=n('ShaderNodeEmission'); e.inputs[0].default_value=(*lin(col),1); e.inputs[1].default_value=k; tr=n('ShaderNodeBsdfTransparent'); mx=n('ShaderNodeMixShader'); L(tr.outputs[0],mx.inputs[1]); L(e.outputs[0],mx.inputs[2]); o_=n('ShaderNodeOutputMaterial'); L(mx.outputs[0],o_.inputs[0])
    tc=n('ShaderNodeUVMap'); sp=n('ShaderNodeSeparateXYZ'); L(tc.outputs[0],sp.inputs[0]); mr=n('ShaderNodeMapRange'); mr.inputs[1].default_value=0; mr.inputs[2].default_value=1; mr.inputs[3].default_value=1; mr.inputs[4].default_value=0; L(sp.outputs[1],mr.inputs[0]); mu=n('ShaderNodeMath'); mu.operation='MULTIPLY'; pg=n('ShaderNodeMath'); pg.operation='PINGPONG'; pg.inputs[1].default_value=.5; L(sp.outputs[0],pg.inputs[0]); p2=n('ShaderNodeMath'); p2.operation='MULTIPLY'; p2.inputs[1].default_value=2.6; L(pg.outputs[0],p2.inputs[0]); p3=n('ShaderNodeMath'); p3.operation='MULTIPLY'; L(p2.outputs[0],p3.inputs[0]); L(mr.outputs[0],p3.inputs[1]); L(p3.outputs[0],mu.inputs[0]); L(mu.outputs[0],mx.inputs[0])
    for t,q in ((t0,0),(t0+1.0,a),(w.tout,a)): mu.inputs[1].default_value=q; mu.inputs[1].keyframe_insert('default_value',frame=t*FPS)
    vs=[];fs=[];uv=[]
    for p,q,wd in items:
        p,q=V3(p),V3(q); d=(q-p).normalized(); sd=d.cross(V3((0,1,0))).normalized(); i=len(vs); vs+=[tuple(p-sd*wd*.25),tuple(p+sd*wd*.25),tuple(q+sd*wd),tuple(q-sd*wd)]; fs.append((i,i+1,i+2,i+3)); uv+=[0,0,1,0,1,1,0,1]
    me=bpy.data.meshes.new('rays'); me.from_pydata(vs,[],fs); u=me.uv_layers.new(); u.data.foreach_set('uv',uv); me.materials.append(m); o=link(bpy.data.objects.new('rays',me)); o.visible_shadow=False; showcut(o,w); return o
def glowball(w,c,R,size,col,em,loc,flat=None,move=None,ring=None):
    """round block sun or moon (flat = only one layer, facing 'x' or 'y')"""
    A,B=[],[]
    for a in range(-R-2,R+3):
        for b in range(-R-2,R+3):
            d=math.hypot(a,b); q=(0,a*size,b*size) if flat=='x' else (a*size,0,b*size)
            if d<=R+.3: A.append((q,(size*1.01,)*3))
            elif ring and d<=R+1.7: B.append((q,(size*1.01,)*3))
    obs=[cubes(A,plainmat('gb'+col,col,em,fog=False),None,c)]+([cubes(B,plainmat('gb'+ring,ring,em*.55,fog=False),None,c)] if B else [])
    for o in obs: o.visible_shadow=False; w.wave(o) if False else (showcut(o,w) if 'cut' in (w.enter,w.leave) else show(o,w.tin,w.tout+.6))
    drift(w,obs,loc,move or (lambda t:(0,0,0)),1 if move else 30); return obs

def crystal(w,yc):
    """valley of glowing crystals in the evening; camera at +y looking -y"""
    global NC
    r=w.r; W=w.W; NC=yc; Y0=int(yc)
    hf=lambda x,y:max(0,int(2.2*nz(x,y,.09,2)+max(0,abs(x-.5)-8)*.55)) if abs(x-.5)>5 else 0
    lane=lambda x,y:'slatefloor' if abs(x-.5)<2.6 and (x+y)%2 else 'crystone' if abs(x-.5)<2.6 else None
    H=ground(w,-34,36,Y0-74,Y0+26,hf,lambda x,y:'crymoss' if nz(x,y,.13,7)>-.12 else 'crystone','crystone',lane,lambda x,y,h:r.choice(('tall_grass','cornflower','lavender','lavender')) if abs(x-.5)>3.5 and r.random()<.20 else None)
    cr=('cryb','cryv','cryt')
    for i in range(62):
        sd=1 if i%2 else -1; x=.5+sd*r.uniform(4.6,30); y=Y0+r.uniform(-70,14); far=abs(x)/30; h=r.randint(3,6)+int(far*16); b=r.choice(cr); z=H.get((int(x),int(y)),0)
        if y>Y0-3 and abs(x)<8: h=min(h,4)
        spike(W,x,y,z,h,1.0+h*.10,sd*r.uniform(-.05,.32),r.uniform(-.12,.12),b)
        for _ in range(2): spike(W,x+r.uniform(-2.5,2.5),y+r.uniform(-2.5,2.5),z,max(2,h//2),.8,r.uniform(-.4,.4),r.uniform(-.4,.4),r.choice(cr))
        if i<16: lamp(w,(x-sd*2.2,y+1,z+2.5),{'cryb':'#7ac8ff','cryv':'#b08aff','cryt':'#6affe0'}[b],150,1)
    for sd in (-1,1):                                                   # crystal gate far behind them
        for k in range(26): 
            a=k/25*pi/2; x=.5+sd*15*cos(a); z=2+19*sin(a); q=2.2-1.0*k/25
            for u in range(-2,3):
                for v in range(-2,3):
                    if abs(u)+abs(v)<=q: W[(int(round(x+u)),Y0-44+v,int(round(z)))]='cryv' if (k//4)%2 else 'cryb'
    emit(w,near=near); clouds(w,58,9,'#4c54ae',.22,0,Y0-95,120,4)
    glowball(w,'moon0',9,2.4,'#e8f0ff',1.9,(-34,Y0-170,74),'y'); stars(w,260,(0,Y0,0),190,260,.9,5,3)
    flurry(w,['#c8f0ff','#e0c8ff'],300,(-8,9,Y0-14,Y0+10,.1,7),(.1,.1,.25),.04,2.2)

def sunrise(w,yc,sun):
    """green river valley: dark clouds part and a big sun comes up; camera first looks +y, then turns round to -y"""
    global NC
    r=w.r; W=w.W; NC=yc; Y0=int(yc)
    rv=lambda y:9+7*sin((y-Y0)*.045)+(y-Y0)*.02
    def hf(x,y):
        if y<Y0+13 and abs(x-.5)<8 and y>Y0-14: return 0
        d=abs(x-rv(y)); 
        if y>Y0+9 and d<5: return -1
        return max(0,int(3.2*nz(x,y,.045,2)+max(0,abs(x-.5)-14)*.42+max(0,Y0-14-y)*.30))
    H=ground(w,-64,66,Y0-64,Y0+128,hf,lambda x,y:'sunny' if nz(x,y,.06,4)>-.05 else 'meadow','dirt',lambda x,y:'path' if abs(x-.5-1.2*sin(y*.12))<1.7 and y<Y0+12 else None,
       lambda x,y,h:None if h<0 or (Y0-14<y<Y0+1 and -7<x<6) else ('sunflower' if nz(x,y,.09,8)>.05 and r.random()<.55 else r.choice(('tall_grass','tall_grass','daisy','poppy')) if r.random()<.12 else None))
    for _ in range(85):
        x,y=r.randint(-60,62),r.randint(Y0-60,Y0+120); h=H.get((x,y),0)
        if h>=0 and abs(x-.5)>12 and abs(x-rv(y))>8: treeas(W,x,y,h,r.choice(('oak_leaves','oak_leaves','cherry_leaves','gold_leaves')),'oak_log',r.randint(5,8),r) if r.random()<.6 else tree(W,x,y,h,'oak',r.randint(5,7),r)
    fillb(W,-10,-8,Y0-8,Y0-6,0,8,'oak_log')                              # the branch the drop hangs from
    for k in range(8): W[(-9+k,Y0-7,7+k//4)]='oak_log'
    for a in range(-13,-1):
        for b in range(Y0-12,Y0-1):
            for z in range(8,12):
                if math.hypot(a+7,(b-Y0+7)*1.1)+abs(z-9)*1.5<5.6 and r.random()<.86: W.setdefault((a,b,z),'oak_leaves')
    for x,y,n in ((-34,40,7),(36,58,8)): house(W,x,Y0+y,H.get((x,Y0+y),0),7,6,4,'plaster','oak_log','shingle')
    emit(w,near=near); water(w,-.35,-24,60,Y0+9,Y0+128,'#2a86b8',.9,.05,.08)
    glowball(w,'sun',10,3.9,'#fff0a8',3.8,(.5,Y0+205,0),'y',lambda t:(0,0,sun(t)),'#ffb648')
    for sd,col in ((-1,'#5a6488'),(1,'#667096')):                         # the rain clouds slide apart
        rr=random.Random(4+sd); it=[]
        for _ in range(34):
            x0,y0=sd*rr.uniform(2,74),Y0+rr.uniform(48,175)
            for _ in range(4): it.append(((x0+rr.randint(-3,3)*3,y0+rr.randint(-2,2)*3,30+(y0-Y0)*.20+rr.random()*8),(rr.randint(2,5)*4,rr.randint(2,4)*4,4.2)))
        o=cubes(it,plainmat('dkcloud'+col,col,.42,1),None,'dkcloud'); o.visible_shadow=False; showcut(o,w); drift(w,[o],(0,0,0),lambda t,sd=sd:(sd*85*sm(t,T[1]+.1,T[1]+2.9),0,6*sm(t,T[1],T[1]+3)),1)
    rays(w,'',[((.5,Y0+190,40),(.5+x,Y0+10,z),wd) for x,z,wd in ((-46,2,7),(-28,-2,5),(-13,0,4),(2,-2,5),(18,0,4),(34,-2,6),(55,4,7),(-40,34,6),(40,38,6))],'#ffe2a0',1.5,.20,T[1]+.5)
    clouds(w,58,16,'#ffe4c0',.6,0,Y0-50,120,9); flurry(w,['#ffe9a0','#ffffff'],260,(-8,9,Y0-10,Y0+12,.2,6),(.25,.1,.2),.04,1.8)

def rainbowS(R,th=1):
    S={}
    for x in range(-R-1,R+2):
        for z in range(-3,R+2):
            d=math.hypot(x,z); k=int((R+.5-d)/th)
            if 0<=k<7 and d<=R+.5: S[(x,0,z)]=S[(x,1,z)]='rb%d'%k
    return S
def dreamland(w,yc):
    """inside his mind: pastel cloud islands with rainbows that build themselves; camera at +y looking -y"""
    global NC
    r=w.r; W=w.W; NC=yc; Y0=int(yc)
    H=isl(W,0,Y0-5,0,17,'pasgrass','pascloud',.13,.95,.8,.6)
    for x,y in H:
        d=math.hypot(x-.5,y-yc)
        if 1.8<d and r.random()<.30: W[(x,y,0)]=r.choice(('tulip','lavender','daisy','cornflower','tulip','poppy'))
        if abs(x-.5)<1.6 and y>Y0-14: W[(x,y,-1)]='pascloud'; W.pop((x,y,0),None)
    for x,y in ((-15,Y0-7),(16,Y0-6),(-15,Y0-15),(17,Y0-16)): treeas(W,x,y,0,'cherry_leaves','white',6,r)
    for a,b,c,n in ((-30,-34,5,8),(33,-40,8,9),(-44,-74,14,11),(46,-84,-4,12),(-24,-22,-9,6),(24,-20,-8,6),(4,-96,2,13)):
        HH=isl(W,a,Y0+b,c,n,'pasgrass','pascloud',.2)
        for q,h_ in ((2,2),(-3,-1)): treeas(W,a+q,Y0+b+h_,c,r.choice(('cherry_leaves','gold_leaves','cherry_leaves')),'white',5,r)
        for z in range(-28,0): W[(a+(1 if a<0 else -1),Y0+b+n-1,c+z)]=W[(a+(2 if a<0 else -2),Y0+b+n-1,c+z)]='cryb'
    emit(w,near=near); t=w.tin
    for R,sz,x,y,z,t0,sg in ((15,1.9,.5,-33,-3,t+.12,1),(11,1.6,-34,-56,4,t+.75,-1),(12,1.6,36,-62,2,t+1.1,1),(10,2.4,4,-104,2,t+1.5,-1)):
        grown(w,rainbowS(R),sz,(x-sz/2,yc+y,z),t0,lambda c,x=x,z=z,sg=sg:.95*(math.atan2(max(0,c[2]-z),-sg*(c[0]-x))/pi),em=.12,nm='bow%d'%R)
    for z,n,c in ((-16,70,'#ffe0f2'),(-24,50,'#e4dcff')): clouds(w,z,n,c,.62,0,Y0-50,130,int(-z))
    clouds(w,60,12,'#fff4fb',.7,0,Y0-60,110,4); glowball(w,'dsun',7,2.6,'#fff6d8',2.2,(-52,Y0-170,72),'y')
    for i,(x,y,z,k) in enumerate(((-6,-9,5.0,.16),(7.4,-10,6.2,.20),(-9,-14,9,.24),(10,-18,11,.26))): heart(w.tin+.5+.45*i,(x,yc+y,z),k,'#ff8ab8',2.9,180)
    flurry(w,['#ffc0e0','#fff2a8','#b8f0ff','#d0c0ff'],420,(-9,10,Y0-12,Y0+10,.1,9),(.3,.2,.5),.07,1.0)

def roofs(w,yc):
    """two roofs apart in a night city with one big moon; camera at -x looking +x"""
    global NC
    r=w.r; W=w.W; NC=yc; Y0=int(yc)
    kinds='ABCDAC'
    def tower(x0,x1,y0,y1,z0,h,q):
        L={}; P_='pier'+q
        for x in range(x0,x1):
            for y in range(y0,y1):
                ex,ey=x in(x0,x1-1),y in(y0,y1-1)
                if ex or ey:
                    c=(y-y0) if ex else (x-x0)
                    for z in range(z0,h): k=(ex,c//3,(z-z0)//4,x if ex else y); L.setdefault(k,r.random()<.42); W[(x,y,z)]=P_ if (ex and ey) or c%3==0 or (z-z0)%4==3 or z>=h-1 else ('winlit' if L[k] else 'win')+q
                W[(x,y,h-1)]=P_
        a,b=(x0+x1)//2,(y0+y1)//2
        if r.random()<.6: fillb(W,a,a+3,b,b+3,h,h+3,'spruce_planks')
        else: fillb(W,a,a+1,b,b+1,h,h+6,'metal'); W[(a,b,h+6)]='redlamp'
    for sd in (-1,1):                                                    # his roof and her roof
        y0,y1=(Y0+1,Y0+9) if sd>0 else (Y0-8,Y0); tower(-3,5,y0,y1,-22,0,'B' if sd<0 else 'D')
        for x in range(-3,5):
            for y in range(y0,y1): W[(x,y,-1)]='oak_planks' if (x+y)%2 else 'spruce_planks'
        ye=y1-1 if sd>0 else y0
        for x in range(-3,5): W[(x,ye,0)]='stone_bricks'
        ch=y1-2 if sd>0 else y0+1; fillb(W,3,5,ch,ch+1,0,4,'bricks'); W[(-3,ch,0)]='barrel'; W[(-3,ch,1)]='tulip' if sd<0 else 'poppy'; W[(3,ch-sd*2,0)]='barrel'; W[(3,ch-sd*2,1)]='lantern'
        lamp(w,(2.2,ch-sd*2+.5,1.9),'#ffb868',70); lamp(w,(-1.6,yc+sd*3.4,2.6),'#ffd0a0',26)
        for k in range(9): W_=.12; cubes([((-2.8+k*.9,yc+sd*(4.6),3.0-.35*sin(k/8*pi)),(.15,.15,.18))],plainmat('bulbs','#ffd890',5,fog=False),w,'bulb')
    for x in range(8,84,12):
        for y in range(Y0-66,Y0+66,12):
            if r.random()<.93 and not(abs(y+4-yc)<9 and x<34): tower(x+r.randint(0,2),x+10,y+r.randint(0,2),y+10,-22,r.randint(-13,-3)+int(max(0,abs(y-yc)-14)*.30)+x//12,r.choice(kinds))
    for x in range(5,90):
        for y in range(Y0-6,Y0+8): W[(x,y,-22)]='wetline' if y==Y0 and x%5<3 else 'wetroad'
    for x in range(10,80,9): lamp(w,(x,yc,-16),'#ffb060',420,.6)
    emit(w,near=near)
    glowball(w,'moon3',12,2.0,'#fff2d0',1.55,(96,yc,58),'x'); stars(w,420,(0,Y0,0),170,250,.8,6,3); skypic(w,'neb_violet.png',(150,yc+70,95),120,(0,yc,0),.8)
    for sd in (-1,1):                                                     # the thought above each of them
        for q,(dy,z,s_) in enumerate(((.55,2.55,.16),(.95,3.05,.24))): cubes([((.5,yc+sd*(2.45+dy*.7),z),(s_*1.5,s_*1.5,s_))],plainmat('puff','#fff4fa',.55),w,'puff',lambda q_:.35)
        S={}; 
        for a in range(-7,8):
            for b in range(-4,5):
                if (a/7.2)**2+(b/4.3)**2+.25*nz(a*3,b*3,.4)<1: S[(0,a,b)]='pascloud'
        for b,row in enumerate(HEART):
            for a,v in enumerate(row):
                if v=='1': S[(-1,a-4,3-b)]='hrt'
        for o in emit(w,S,.13,(-.065,-.065,-.065),near=lambda q:True,nm='thought'): o.location=(.6,yc+sd*3.45,3.85); o.visible_shadow=False
    flurry(w,['#ffe6b0'],120,(-4,6,Y0-8,Y0+9,.3,6),(.1,.1,.2),.035,2)

CF=(30.0,22.0)                       # clock: x of the face, height of its middle
def clocksquare(w,yc):
    """old town square in golden light with a big clock whose hands race; camera at -x looking +x"""
    global NC
    r=w.r; W=w.W; NC=yc; Y0=int(yc)
    for x in range(-34,60):
        for y in range(Y0-44,Y0+46):
            d=math.hypot(x+.5-PX,y+.5-yc); W[(x,y,-1)]='plazab' if int(d)%4==3 and d<17 else ('plaza' if (x+y)%2 else 'plazac') if d<17 else ('cobble' if (x*3+y*5)%7==0 else 'stone_bricks')
    for z in range(0,34):                                                 # tower
        for x in range(30,42):
            for y in range(Y0-7,Y0+8):
                if x in(30,41) or y in(Y0-7,Y0+7): W[(x,y,z)]='quartz' if (x in(30,41) and y in(Y0-7,Y0+7)) or z in(8,9,13,32,33) else 'bricks' if z<8 else 'terracotta'
    for k in range(9):
        for x in range(29+k,43-k):
            for y in range(Y0-8+k,Y0+9-k): W[(x,y,34+k)]='teal_wool' if k%2 else 'green_wool'
    fillb(W,35,37,Y0,Y0+1,43,48,'gold'); fillb(W,29,31,Y0-2,Y0+3,0,6,'spruce_planks')
    P=['#']; col=['plaster','bricks','teal_wool','orange_wool','white','terracotta','pink_wool']
    def hs(x,y,wd,dp,h,c,fx):
        for a in range(wd):
            for b in range(dp):
                if a in(0,wd-1) or b in(0,dp-1):
                    for z in range(h): e=(b if a in(0,wd-1) else a); W[(x+a,y+b,z)]='quartz' if (a in(0,wd-1) and b in(0,dp-1)) or z in(4,h-1) else 'window_lit' if z%4 in(1,2) and e%3==1 else c
        for k in range(min(wd,dp)//2+1):
            for a in range(-1+k,wd+1-k):
                for b in range(-1+k,dp+1-k): W[(x+a,y+b,h+k)]='shingle'
        for a in range(wd):
            if fx=='y+': W[(x+a,y+dp,3)]=W[(x+a,y+dp+1,3)]='awning' if x%2 else 'awning2'
            if fx=='y-': W[(x+a,y-1,3)]=W[(x+a,y-2,3)]='awning2' if x%2 else 'awning3'
    for i,x in enumerate(range(-30,29,10)): hs(x,Y0-30-(i%2),9,9,r.choice((9,12,14)),col[i%7],'y+'); hs(x,Y0+22+(i%2),9,9,r.choice((9,12,14)),col[(i+3)%7],'y-')
    for i,y in enumerate((Y0-24,Y0+13)): hs(33,y,9,11,12,col[i+2],'')
    for i,(x,y) in enumerate(((18,-17),(18,16),(-16,-17),(-16,17),(4,-19),(4,19))): treeas(W,x,Y0+y,0,'gold_leaves' if i%2 else 'cherry_leaves','oak_log',6,r)
    for x,y in ((12,-12),(12,13),(-10,-12),(-10,13)): lamppost(W,x,Y0+y,0,5); lamp(w,(x+.5,Y0+y+.5,5.6),'#ffd090',40)
    for x,y in ((21,-10),(21,9)):
        for a in range(4): W[(x+a%2,Y0+y+a//2,0)]='barrel'; W[(x+a%2,Y0+y+a//2,1)]=r.choice(('tulip','poppy','sunflower','cornflower'))
    emit(w,near=near)
    S={}; R=13
    for a in range(-R-1,R+2):
        for b in range(-R-1,R+2):
            d=math.hypot(a,b)
            if d<=R+.4: S[(0,a,b)]='gold' if d>R-1.2 else 'dial'
    for k in range(12):
        q=k*pi/6
        for u in (9.4,10.4) if k%3 else (8.6,9.5,10.4): S[(-1,int(round(u*sin(q))),int(round(u*cos(q))))]='navy_wool'
    for o in emit(w,S,.5,(-.25,)*3,near=lambda q:True,nm='dial'): o.location=(CF[0]-.35,yc,CF[1]); o.visible_shadow=False
    for ln,wd,sp in ((7.6,.5,-560),(5.0,.75,-75)):
        o=cubes([((0,0,k*.5),(.35,wd,.52)) for k in range(-2,int(ln*2/1.5))],plainmat('hand','#28305a',.1),None,'hand'); showcut(o,w) if 'cut' in (w.enter,w.leave) else show(o,w.tin,w.tout+.4)
        for f in range(int(w.tin*FPS)-2,int(w.tout*FPS)+20): t=f/FPS; o.location=(CF[0]-(1.1 if ln>6 else .9),yc,CF[1]); o.rotation_euler=(rad(sp*(t-w.tin)+(150 if ln>6 else 200)),0,0); o.keyframe_insert('location',frame=f); o.keyframe_insert('rotation_euler',frame=f)
    clouds(w,56,16,'#fff0dc',.62,40,Y0,120,7); flurry(w,['#ffd0e0','#ffe6a0'],260,(-8,14,Y0-9,Y0+10,.2,8),(-.6,.3,-.5),.06,.7)

def discoroof(w,yc):
    """rooftop at dusk with a giant spinning record as the dance floor; first seen from above, then from +y looking -y"""
    global NC
    r=w.r; W=w.W; NC=yc; Y0=int(yc)
    for x in range(-19,21):
        for y in range(Y0-20,Y0+20):
            W[(x,y,-2)]='slatefloor' if (x+y)%2 else 'crystone'; W[(x,y,-3)]='stone'
            if x in(-19,20) or y in(Y0-20,Y0+19): W[(x,y,-1)]=W[(x,y,0)]='bricks' if (x+y)%6 else 'quartz'
    fillb(W,-13,-1,Y0-19,Y0-14,-1,6,'pierA'); fillb(W,-13,0,Y0-19,Y0-13,6,7,'metal'); fillb(W,-3,-1,Y0-14,Y0-13,-1,3,'navy_wool')
    fillb(W,3,10,Y0-17,Y0-12,-1,1,'spruce_planks')                       # little stage for the sax player
    def tower(x0,x1,y0,y1,z0,h,q):
        L={}; P_='pier'+q
        for x in range(x0,x1):
            for y in range(y0,y1):
                ex,ey=x in(x0,x1-1),y in(y0,y1-1)
                if ex or ey:
                    c=(y-y0) if ex else (x-x0)
                    for z in range(z0,h): k=(ex,c//3,(z-z0)//4,x if ex else y); L.setdefault(k,r.random()<.5); W[(x,y,z)]=P_ if (ex and ey) or c%3==0 or (z-z0)%4==3 or z>=h-1 else ('winlit' if L[k] else 'win')+q
                if ex or ey or h<2: W[(x,y,h-1)]=P_
        W[((x0+x1)//2,(y0+y1)//2,h)]='redlamp'
    for x in range(-74,76,13):
        for y in range(Y0-88,Y0+60,13):
            if -33<x<24 and Y0-34<y<Y0+24: continue
            tower(x+r.randint(0,2),x+10,y+r.randint(0,2),y+10,-16,r.randint(3,20)+(8 if y<Y0-50 else 0),r.choice('ABCDRR'))
    emit(w,near=near)
    S={}; R=22                                                            # the record, blocks of half a metre
    for a in range(-R-1,R+2):
        for b in range(-R-1,R+2):
            d=math.hypot(a,b)
            if d<=R+.4: S[(a,b,0)]='labelg' if d<1.6 else ('label' if int(d)%4 else 'labelg') if d<8.2 else 'vinylb' if int(d) in(9,13,17,21) and (math.atan2(b,a)*3)%2<1.75 else 'vinyl'
            if d<=R-.6: S[(a,b,-1)]='chrome'
    for k in range(-3,4): S[(k,5,0)]=S[(k,-5,0)]='ivory'
    rec=emit(w,S,.5,(-.25,-.25,-.48),near=lambda q:True,nm='record'); drift(w,rec,(PX,yc,.0),lambda t:(0,0,0,0,0,-48*(t-w.tin)),1)
    A={}; fillb(A,-3,4,-3,4,-2,6,'chrome'); fillb(A,-1,1,-26,2,4,6,'ivory'); fillb(A,-3,3,-32,-26,2,6,'label'); fillb(A,-2,2,2,6,3,7,'metal')
    arm=emit(w,A,.28,(0,0,0),near=lambda q:True,nm='tonearm')
    for o in arm: o.location=(13.0,yc+7.5,0); o.rotation_euler=(0,0,rad(-52))
    M={}                                                                 # mirror ball
    for a in range(-5,6):
        for b in range(-5,6):
            for c in range(-5,6):
                if 4.2<math.sqrt(a*a+b*b+c*c)<5.4: M[(a,b,c)]='mirrorb' if (a*3+b*5+c*7)%4==0 else 'mirror'
    drift(w,emit(w,M,.26,(-.13,)*3,near=lambda q:True,nm='mball'),(PX+4.2,yc-7,8.6),lambda t:(0,0,0,0,0,70*t),2)
    rr=random.Random(3)                                                   # light dots that turn round the floor
    for c in ('#ff9ad8','#9ad8ff','#ffe08a'):
        it=[]
        for _ in range(20): q,d=rr.uniform(0,tau),rr.uniform(3,17); it.append(((d*cos(q),d*sin(q),.035),(.34,.34,.02)))
        o=cubes(it,plainmat('dots'+c,c,2.6),None,'dots'); o.visible_shadow=False; show(o,w.tin+.7,w.tout-.01); drift(w,[o],(PX,yc,0),lambda t:(0,0,0,0,0,34*t),2)
    for x0,x1,y,z in ((-19,20,-19,7.5),(-19,20,-9,9.5)):                    # bulbs on strings
        it=[((x0+k*1.3,yc+y,z-2.2*sin(k/30*pi)),(.24,.24,.28)) for k in range(31)]; cubes(it,plainmat('bulbs','#ffd890',5,fog=False),w,'bulbs')
    neon(w,MARK,-9.6,Y0-13.8,2.4,.20)
    for x,y,c,e in ((-9,-8,'#ff6ac0',420),(10,-7,'#6a9aff',420),(-8,8,'#9a6aff',300),(9,8,'#ffb060',300)): lamp(w,(x,yc+y,4.5),c,e,1.2)
    q=glowball(w,'moon5',8,2.4,'#ffe0c8',1.8,(30,Y0-150,70),'y'); clouds(w,60,10,'#c07ac8',.35,0,Y0-60,110,5)
    flurry(w,['#ff9ad8','#ffe08a','#9ad8ff'],220,(-9,10,Y0-10,Y0+9,.3,7),(.1,.1,.3),.05,2)
SAX={**{(0,0,z):'gold' for z in range(-6,5)},**{(0,-k,-6-(k in(1,2))):'gold' for k in range(0,4)},**{(0,-3,z):'gold' for z in range(-6,-3)},**{(x,-4+y,-3+z):'gold' for x in(-1,0,1) for y in(0,1) for z in(0,1)},(0,1,5):'gold',(0,2,5):'gold',(0,3,5):'dark_wool',(1,0,1):'chrome',(1,0,-1):'chrome',(1,0,-3):'chrome'}

CS=.135
def carS():
    S={}; W2=8
    fillb(S,-W2,W2,1,31,2,7,'carred'); fillb(S,-W2,W2,2,30,2,3,'chrome'); fillb(S,-W2+1,W2-1,9,19,4,7,'leather')
    for a in range(-W2+1,W2-1):
        for b in range(9,19):
            for z in (4,5,6): S.pop((a,b,z),None)
            S[(a,b,3)]='leather'
    fillb(S,-W2+1,W2-1,8,12,4,5,'ivory'); fillb(S,-W2+1,W2-1,8,9,4,10,'ivory'); fillb(S,-W2+1,W2-1,18,20,6,8,'leather')
    for a in (-W2+1,W2-2): fillb(S,a,a+1,19,20,7,9,'chrome')
    fillb(S,-W2+1,W2-1,19,20,9,10,'chrome')
    for b in (0,31): fillb(S,-W2,W2,b,b+1,2,4,'chrome')
    fillb(S,-4,4,31,32,4,6,'chrome')
    for a in (-W2+1,W2-3): fillb(S,a,a+2,31,32,4,6,'lampbox'); fillb(S,a,a+2,0,1,4,6,'redlamp')
    fillb(S,-W2+1,W2-1,1,7,7,8,'ivory')
    for a in (-W2,W2-1):
        for b0 in (3,22):
            for b in range(b0,b0+7):
                for z in range(0,6):
                    if math.hypot(b-b0-3,z-2)<3.7: S.pop((a,b,z),None); S.pop((a+(1 if a<0 else -1),b,z),None)
    return S
def wheelS():
    S={}
    for b in range(-3,4):
        for z in range(-3,4):
            d=math.hypot(b,z)
            if d<3.5:
                for a in (0,1): S[(a,b,z)]='vinyl' if d>1.9 else 'chrome' if (b+z)%2 or d<1 else 'ivory'
    return S
def carpos(t): return (PX,cy(t)-13.6*CS+.02,.0+.012*sin(t*23))
WHEEL=lambda t:V3((PX-8*CS,cy(t)+(25.5-13.6)*CS,3*CS+.02))
def convertible(t0,t1=999):
    """the red car that carries them; belongs to no world, so the worlds can change around it"""
    obs=tomesh(facegen(carS(),CS,(0,0,0),lambda q:True),'car',CS,(0,0,0)); wh=[]
    for x in (-8,6):
        for b in (6.5,25.5): wh.append((x,b,tomesh(facegen(wheelS(),CS,(0,-CS/2,-CS/2),lambda q:True),'wheel',CS,(0,-CS/2,-CS/2))))
    for o in obs+[o for q in wh for o in q[2]]:
        for f,h in ((-5,True),(t0*FPS,False)): o.hide_render=o.hide_viewport=h; o.keyframe_insert('hide_render',frame=f); o.keyframe_insert('hide_viewport',frame=f)
    st=[(k,0,0) for k in range(-3,4)]; sw=cubes([((.30*cos(q),0,.30*sin(q)),(.11,.05,.11)) for q in np.linspace(0,tau,13)]+[((0,0,0),(.5,.05,.07))],plainmat('swheel','#2a1a14'),None,'swheel'); obs.append(sw); show(sw,t0,999)
    for f in range(int(t0*FPS)-1,N+2):
        t=f/FPS; p=V3(carpos(t)); 
        for o in obs: o.location=p+(V3((-.5,17.0*CS,8.2*CS)) if o is sw else V3((0,0,0))); o.keyframe_insert('location',frame=f)
        if f==int(t0*FPS)-1: sw.rotation_euler=(rad(-28),0,0)
        for x,b,W3 in wh:
            for o in W3: o.location=p+V3((x*CS,b*CS,3*CS+.02)); o.rotation_euler=(-(cy(t)/(3.5*CS))%tau if False else -cy(t)/(3.5*CS),0,0); o.keyframe_insert('location',frame=f); o.keyframe_insert('rotation_euler',frame=f)
def tunnel(ya,yb_,t0,t1):
    """dark road tunnel with light strips; also belongs to no world"""
    S={}
    for y in range(int(ya),int(yb_)+1):
        for x in range(-6,8): S[(x,y,-1)]='roadline' if x in(0,) and y%4<2 else 'asphalt'
        for z in range(0,8): S[(-6,y,z)]=S[(7,y,z)]='stone_bricks' if z else 'white' if y%4<2 else 'red_wool'
        for x in range(-6,8): S[(x,y,8)]='slatefloor'
        for x in (-5,6): S[(x,y,7)]='slatefloor'
        if y%5==0: fillb(S,-1,3,y,y+1,7,8,'glowstone')
        S[(7,y,6)]=S[(-6,y,6)]='rb6' if y%2 else 'rb0'
    obs=tomesh(facegen(S,1,(0,0,0),lambda q:False),'tunnel',1,(0,0,0))
    for o in obs: show(o,t0,t1)
    return obs
def coast(w,yc,ytun):
    """sea road at sunset; the car drives +y, the camera looks back (-y) at the sun; the tunnel mouth is at ytun"""
    global NC
    r=w.r; W=w.W; NC=yc+14; Y0=int(yc)
    for y in range(Y0-120,int(ytun)+26):
        for x in range(-7,60):
            if y>=ytun: h=int(12+4*nz(x,y,.12)) if x>7 or x<-6 else 9
            else: h=0 if x<8 else int(min(16,(x-7)*.8)+2.5*nz(x,y,.12,3))
            if y>=ytun and -6<=x<=7: 
                for z in range(9,h+3): W[(x,y,z)]='stone' if z<h+2 else 'grass'
                continue
            for z in range(max(-1,h-3),h+1): W[(x,y,z-1 if h==0 else z)]=('white' if x in(-6,7) and False else 'roadline' if x==0 and y%5<3 else 'path' if x in(-7,-6,6,7) else 'asphalt') if h==0 else 'grass' if z==h else 'terracotta' if (z//2)%2 else 'sand'
        if y%3!=2: W[(-7,y,0)]='white'
        for z in range(-7,-1): W[(-7,y,z)]='sand' if z>-4 else 'stone'
    for x in range(-22,-7):
        for y in range(Y0-120,int(ytun)+20):
            z=-3-int((-8-x)*.26+1.0*nz(x,y,.1)); W[(x,y,z)]='sand'
            if y>=ytun and x>-14:
                for q in range(z,int(11-(-7-x)*1.6+3*nz(x,y,.15))): W[(x,y,q)]='stone' if q<8 else 'grass'
    for i,y in enumerate(range(Y0-112,int(ytun)-3,8)): palm(W,-9 if i%2 else -11,y,-3,r.randint(9,12),-1,0); (palm(W,9,y+4,2,7,1,0) if i%2 else tree(W,13,y+3,6,'oak',5,r))
    for y in range(Y0-108,int(ytun),16): fillb(W,6,7,y,y+1,0,6,'metal'); W[(5,y,6)]='glowstone'; W[(6,y,6)]='metal'
    emit(w,near=near); water(w,-4.1,-170,-10,Y0-190,Y0+110,'#d87a78',.96,.05,.09)
    glowball(w,'sunset',11,3.2,'#ffd890',2.6,(-26,Y0-235,34),'y',None,'#ff8a5a'); clouds(w,48,18,'#ffb0a0',.55,-20,Y0-110,130,6); clouds(w,74,14,'#e07ab0',.45,0,Y0-120,130,16)
    for i in range(6): 
        o=cubes([((0,0,0),(.5,.14,.10)),((.42,0,.08),(.5,.10,.06)),((-.42,0,.08),(.5,.10,.06))],plainmat('gull','#ffffff',.5),None,'gull'); showcut(o,w); drift(w,[o],(-13-3*(i%3),yc+4+3.2*i,8+1.4*(i%3)),lambda t,i=i:(0,6*(t-w.tin),.4*sin(t*2+i),18*sin(t*8+i),0,0))

def skyroad(w,ye):
    """rainbow road through the night clouds to a castle; the car comes out of the tunnel at ye and drives +y"""
    global NC
    r=w.r; W=w.W; NC=ye+10; Y0=int(ye)
    isl(W,0,Y0-9,0,17,'pasgrass','stone',.16,1,.9,.8,3)
    for k in [k for k in W if -6<=k[0]<=7 and k[2]>-2]: del W[k]
    for y in range(Y0-22,Y0-1):                                           # hill around the tunnel
        for x in range(-13,15):
            h=int(11-abs(x-.5)*.55+2.2*nz(x,y,.15,5)-max(0,y-Y0+3)*.6-max(0,Y0-17-y)*1.4)
            for z in range(0,h):
                if -6<=x<=7 and z<9: continue
                W[(x,y,z)]='grass' if z==h-1 else 'stone'
    for z in range(0,10):
        for x in range(-8,10):
            if not(-6<x<7 and z<8): W[(x,Y0-1,z)]='quartz' if (x+z)%2 else 'marble'
    for x,y in ((-11,Y0+1),(12,Y0)): treeas(W,x,y,0,'cherry_leaves','oak_log',6,r)
    emit(w,near=lambda q:abs(q[1]-Y0)<20 and abs(q[0])<9)
    S={}
    for y in range(Y0,Y0+118):
        for x in range(-3,4): S[(x,y,-1)]='rb%d'%(x+3)
        for x in (-4,4): S[(x,y,-1)]='marble' if y%4 else 'starblock'
    for o in emit(w,S,1.0,(0,0,0),near=lambda q:False,nm='rroad'): o.visible_shadow=False
    C={}; cx=0; cy0=Y0+134                                               # castle on its island
    isl(C,cx,cy0,0,24,'pasgrass','stone',.14,1,1,1.1,7)
    def tow(x,y,q,h,roof):
        for a in range(-q-1,q+2):
            for b in range(-q-1,q+2):
                d=math.hypot(a,b)
                if d<=q+.4:
                    for z in range(0,h):
                        if d>q-1.1: C[(x+a,y+b,z)]='window_lit' if z%5 in(2,3) and z>3 and (abs(a)<1 or abs(b)<1) else 'marble' if z%6 else 'quartz'
                    C[(x+a,y+b,h)]='quartz'
                for k in range(q*3+3):
                    if d<=(q+1.3)*(1-k/(q*3+3)): C[(x+a,y+b,h+1+k)]=roof
        fillb(C,x,x+1,y,y+1,h+q*3+3,h+q*3+7,'gold'); fillb(C,x+1,x+4,y,y+1,h+q*3+5,h+q*3+7,'pink_wool')
    fillb(C,-13,14,cy0-10,cy0-8,0,11,'marble'); fillb(C,-13,14,cy0-10,cy0-8,11,12,'quartz')
    for a in range(-13,14,2): C[(a,cy0-10,12)]='quartz'
    fillb(C,-9,10,cy0-6,cy0+6,0,17,'marble'); 
    for a in range(-8,9,4): fillb(C,a,a+1,cy0-7,cy0-6,4,8,'window_lit'); fillb(C,a,a+1,cy0-7,cy0-6,11,14,'window_lit')
    for z in range(0,7):
        for a in range(-3,4):
            if math.hypot(a,max(0,z-3))<3.6: C[(a,cy0-10,z)]='window_lit' if abs(a)<3 and z<5 else 'gold'
    for x,y,q,h,c in ((-13,-9,2,16,'purple_wool'),(13,-9,2,16,'purple_wool'),(-9,3,3,24,'teal_wool'),(10,3,3,24,'teal_wool'),(0,1,4,32,'purple_wool')): tow(x,cy0+y,q,h,c)
    for x,y in ((-17,-3),(17,-4),(-15,8),(16,7),(-8,-15),(9,-15)): treeas(C,x,cy0+y,0,'cherry_leaves','oak_log',6,r)
    for z in range(-34,0): C[(-15,cy0-17,z)]=C[(-14,cy0-17,z)]=C[(16,cy0-16,z)]=C[(15,cy0-16,z)]='cryb'
    emit(w,C,1.0,(0,0,0),near=lambda q:False,nm='castle')
    for a,b,c,n in ((-46,60,4,8),(44,74,10,9),(-58,120,18,11),(60,140,-2,11),(-26,34,-13,6),(28,30,-12,6)):
        D={}; isl(D,a,Y0+b,c,n,'pasgrass','stone',.2); treeas(D,a,Y0+b,c,r.choice(('cherry_leaves','gold_leaves')),'oak_log',6,r)
        for z in range(-26,0): D[(a,Y0+b-n+1,c+z)]=D[(a+1,Y0+b-n+1,c+z)]='cryb'
        emit(w,D,1.0,(0,0,0),near=lambda q:False,nm='isle')
    for x,y,z,c in ((-10,-8,8,'#ffc070'),(10,-8,8,'#ffc070')): lamp(w,(x,cy0+y-3,z),c,900,1)
    glowball(w,'moon7',15,3.4,'#fff0dc',1.5,(6,Y0+262,42),'y'); stars(w,460,(0,Y0+40,20),230,300,1.1,8,3); skypic(w,'neb_violet.png',(-120,Y0+250,120),170,(0,Y0,0),.9); skypic(w,'galaxy.png',(120,Y0+240,140),90,(0,Y0,0),1.2)
    for z,n,c in ((-20,90,'#e89ad0'),(-30,60,'#a08ae8')): clouds(w,z,n,c,.45,0,Y0+80,150,int(-z))
    flurry(w,['#ffe6a0','#ffc0e8'],420,(-12,14,Y0-4,Y0+60,.2,12),(.1,.2,.3),.06,2.2)
