# ================= worlds27.py: sets for Something About You: bottle bar, candy hills, inside a soda, sled hill, lodge hall, giant hearth, light floor, neon shaft, dream sky (day and night), flower heart, runway. New: smooth turned shapes (lathe, torus, tube), things copied by the hundred (fxinst), bubbles, flame tongues, jellyfish, equaliser from the song, snow spray, lens covers =================
SHINY|={'barW','rwA','rwB','flo0'}
GLOWB.update({'barB':.60,'barC':.60,'barS':.55,'icnP':.14,'icnM':.14,'icnC':.16,'icnV':.14,'icnB':.14,'spkA':.16,'cakA':.14,'cakB':.08,'wafA':.10,'cdSr':.22,'cdSm':.22,'cdSb':.22,'cdSy':.22,'chcA':.05,'logA':.05,'logB':.05,'hrtA':.05,'hrtB':.05,'knR':.10,'knB':.12,'rwS':.8,'cldP':.30,'cldB':.30,'cldV':.30,'cldN':.22,'cldM':.24,'cldK':.22})
# ---------------------------------------------------------------- tools
def ringmesh(prof,n=20,closed=False):
    """a line of (r,z) points turned round the z line: points, faces, ring number of each face"""
    vs=[(r*cos(i/n*tau),r*sin(i/n*tau),z) for r,z in prof for i in range(n)]; m=len(prof); fs=[]; rn=[]
    for k in range(m if closed else m-1):
        q=(k+1)%m
        for i in range(n): j=(i+1)%n; fs.append((k*n+i,k*n+j,q*n+j,q*n+i)); rn.append(k)
    return vs,fs,rn
def meshob(nm,vs,fs,mats,mi=None,smooth=True):
    me=bpy.data.meshes.new(nm); me.from_pydata([tuple(v) for v in vs],[],fs); [me.materials.append(m) for m in (mats if isinstance(mats,(list,tuple)) else [mats])]
    if mi is not None: me.polygons.foreach_set('material_index',mi)
    if smooth: me.polygons.foreach_set('use_smooth',[True]*len(fs))
    return link(bpy.data.objects.new(nm,me))
def lathe(nm,prof,mats,n=20,mf=None,closed=False,smooth=True):
    """smooth turned thing (bottle, glass, dome). mf(ring, face) = which material"""
    vs,fs,rn=ringmesh(prof,n,closed); return meshob(nm,vs,fs,mats,[mf(k,i%n) for i,k in enumerate(rn)] if mf else None,smooth)
CIRC=lambda R,r,n=12:[(R+r*cos(i/n*tau),r*sin(i/n*tau)) for i in range(n)]
SPH=lambda R,n=8:[(R*sin(i/n*pi),-R*cos(i/n*pi)) for i in range(n+1)]
def tube(nm,pts,r,mats,n=10,mf=None):
    """round tube along points; mf(piece) = which material (stripes)"""
    pts=[V3(p) for p in pts]; vs=[];fs=[];mi=[]
    for i,p in enumerate(pts):
        d=(pts[min(i+1,len(pts)-1)]-pts[max(i-1,0)]).normalized(); a=d.cross(V3((0.02,1,.01))).normalized(); b=d.cross(a)
        vs+=[p+a*r*cos(q/n*tau)+b*r*sin(q/n*tau) for q in range(n)]
    for i in range(len(pts)-1):
        for q in range(n): j=(q+1)%n; fs.append((i*n+j,i*n+q,i*n+n+q,i*n+n+j)); mi.append(mf(i) if mf else 0)
    return meshob(nm,vs,fs,mats,mi)
def glassy(nm,c,em=1.0,base=.10,p=2.2,top=.9):
    """see-through shell that is brighter at its edge"""
    m=bpy.data.materials.get('gls'+nm)
    if m: return m
    m=bpy.data.materials.new('gls'+nm); nt=m.node_tree; nt.nodes.clear(); n=nt.nodes.new; L=nt.links.new; lw=n('ShaderNodeLayerWeight'); lw.inputs[0].default_value=.5; pw=n('ShaderNodeMath'); pw.operation='POWER'; pw.inputs[1].default_value=p; L(lw.outputs['Facing'],pw.inputs[0]); ad=n('ShaderNodeMath'); ad.operation='MULTIPLY_ADD'; ad.inputs[1].default_value=top-base; ad.inputs[2].default_value=base; L(pw.outputs[0],ad.inputs[0]); tr=n('ShaderNodeBsdfTransparent'); e=n('ShaderNodeEmission'); e.inputs[0].default_value=(*lin(c),1); e.inputs[1].default_value=em; mx=n('ShaderNodeMixShader'); L(ad.outputs[0],mx.inputs[0]); L(tr.outputs[0],mx.inputs[1]); L(e.outputs[0],mx.inputs[2]); o=n('ShaderNodeOutputMaterial'); L(mx.outputs[0],o.inputs[0]); m.surface_render_method='BLENDED'; return m
def ns(o): o.visible_shadow=False; return o
def on(o,w): show(o,*SP(w)); return o
def put_(o,loc,rot=(0,0,0),sc=1): o.location=loc; o.rotation_euler=[rad(q) for q in rot]; o.scale=(sc,)*3 if not hasattr(sc,'__len__') else sc; return o
def fxinst(nm,items,vs,fs,mats,w,mi=None,smooth=True):
    """one shape copied to many places: items (place, random3, size, material step). Moved by a node group that reads c and r"""
    V=np.array([tuple(v) for v in vs],'f'); n=len(V); F_a=np.array(fs,'i'); P_=np.concatenate([V*np.array(q[2],'f') for q in items]); me=bpy.data.meshes.new(nm); me.from_pydata(P_.tolist(),[],np.concatenate([F_a+i*n for i in range(len(items))]).tolist())
    a=me.attributes.new('c','FLOAT_VECTOR','POINT'); a.data.foreach_set('vector',np.repeat(np.array([tuple(q[0]) for q in items],'f'),n,0).ravel()); a=me.attributes.new('r','FLOAT_VECTOR','POINT'); a.data.foreach_set('vector',np.repeat(np.array([q[1] for q in items],'f'),n,0).ravel())
    [me.materials.append(m) for m in mats]; b=mi if mi is not None else [0]*len(fs); me.polygons.foreach_set('material_index',[x+(q[3] if len(q)>3 else 0) for q in items for x in b])
    if smooth: me.polygons.foreach_set('use_smooth',[True]*len(me.polygons))
    o=link(bpy.data.objects.new(nm,me)); o.visible_shadow=False; on(o,w) if w else None; return o
def still(nm,items,vs,fs,mats,w,mi=None,smooth=True,shadow=False):
    """same, but nothing moves: many copies of one shape, each at its place"""
    g=NT('still'+nm+w.name); o=mod(fxinst(nm,items,vs,fs,mats,w,mi,smooth),g.end(g.v('ADD',g.at('c','FLOAT_VECTOR'),g.v('SCALE',g.P,g.life(w,.3,.25))))); o.visible_shadow=shadow; return o
def bubbles(w,n,box_,v,size,c='#fff0c0',em=1.3,seed=1,near_=.9,sway=.18):
    """round bubbles that rise for ever"""
    rr=random.Random(seed); x0,x1,y0,y1,z0,z1=box_; g=NT('bub%s%d'%(w.name,seed)); c_=g.sep(g.at('c','FLOAT_VECTOR')); r=g.sep(g.at('r','FLOAT_VECTOR')); z=g.add(z0,g.m('FLOORED_MODULO',g.add(g.m('SUBTRACT',c_[2],z0),g.mul(g.mul(g.T,v),g.add(.6,g.mul(r[0],.8)))),z1-z0)); ph=g.mul(r[1],tau); ce=g.xyz(g.add(c_[0],g.mul(sway,g.sin(g.add(g.mul(g.T,3.2),ph)))),g.add(c_[1],g.mul(sway,g.cos(g.add(g.mul(g.T,2.6),ph)))),z); l=g.sep(g.P); wb=g.mul(.10,g.sin(g.add(g.mul(g.T,9),g.mul(ph,2)))); sc=g.mul(g.life(w),g.ramp(g.v('DISTANCE',ce,g.cam),near_*.5,near_)); p=g.xyz(g.mul(l[0],g.add(1,wb)),g.mul(l[1],g.add(1,wb)),g.mul(l[2],g.m('SUBTRACT',1,wb)))
    vs,fs,_=ringmesh(SPH(1,6),12); return mod(fxinst('bub',[((rr.uniform(x0,x1),rr.uniform(y0,y1),rr.uniform(z0,z1)),(rr.random(),rr.random(),0),size*rr.choice((.35,.5,.7,1,1.5))) for _ in range(n)],vs,fs,[glassy('bub'+c+str(em),c,em,.05,2.6,.95)],w),g.end(g.v('ADD',ce,g.v('SCALE',p,sc))))
def tongues(w,items,seed=1,cols=('#ff3400','#ff7a00','#ffd040'),em=(1.0,1.6,2.6),sp=1.0):
    """tall smooth flames that lick and bend: [(foot, height, width)]"""
    rr=random.Random(seed); g=NT('tong%s%d'%(w.name,seed)); ce=g.at('c','FLOAT_VECTOR'); r=g.sep(g.at('r','FLOAT_VECTOR')); l=g.sep(g.P); T_=g.mul(g.T,sp); ph=g.mul(r[0],20); st=g.add(1,g.add(g.mul(.20,g.sin(g.add(g.mul(T_,8.5),ph))),g.mul(.10,g.sin(g.add(g.mul(T_,17),g.mul(ph,2)))))); h=g.mul(l[2],st); u=g.m('DIVIDE',l[2],r[1]); k=g.mul(g.mul(u,u),g.mul(r[1],.20)); G_=g.end(g.v('ADD',ce,g.v('SCALE',g.xyz(g.add(l[0],g.mul(k,g.sin(g.add(g.mul(T_,7),g.add(ph,g.mul(u,-4)))))),g.add(l[1],g.mul(k,g.cos(g.add(g.mul(T_,5.6),g.add(g.mul(ph,1.4),g.mul(u,-3)))))),h),g.life(w,.25,.2))))
    pr=lambda k:[(k*sin(min(1,(i/11)**.62*1.0)*pi)**.9*(1-.35*i/11)+.0005,i/11) for i in range(12)]; mt=[plainmat('tg%d'%i+c,c,e,fog=False) for i,(c,e) in enumerate(zip(cols,em))]
    for ly,(a,b,y) in enumerate(((1,1,0),(.66,.70,.05),(.36,.42,.09))):
        vs,fs,_=ringmesh(pr(1),12); mod(fxinst('tong',[(V3(p)+V3((0,y*wd*4,0)),(((i*.37+seed*.13)%1),h_*b,0),(wd*a,wd*a*.8,h_*b)) for i,(p,h_,wd) in enumerate(items)],vs,fs,[mt[ly]],w),G_)
def medusa(w,P,size,c1,c2,seed=1,em=1.0,t0=None,t1=None):
    """a jellyfish of light: the bell opens and closes, long arms wave behind it"""
    a,b=SP(w); t0,t1=a if t0 is None else t0,b if t1 is None else t1; vs,fs,rn=ringmesh([(sin(i/7*pi/2)*1.0,.75*cos(i/7*pi/2)) for i in range(8)][::-1]+[],24); vs=[tuple(v) for v in vs]; n0=len(vs); mi=[0 if k>0 else 1 for k in rn]; v2,f2,r2=ringmesh([(.62*sin(i/5*pi/2),.05+.48*cos(i/5*pi/2)) for i in range(6)][::-1],16); fs+=[tuple(q+n0 for q in f) for f in f2]; vs+=v2; mi+=[2]*len(f2); rr=random.Random(seed)
    for i in range(13):
        a_=i/13*tau; R=.86 if i%2 else .42; L=rr.uniform(1.5,2.6); wd=.035 if i%2 else .085
        for k in range(16):
            n=len(vs); z0,z1=-L*k/16,-L*(k+1)/16; q0,q1=wd*(1-k/17),wd*(1-(k+1)/17); tx,ty=-sin(a_),cos(a_); vs+=[(R*cos(a_)-tx*q0,R*sin(a_)-ty*q0,z0),(R*cos(a_)+tx*q0,R*sin(a_)+ty*q0,z0),(R*cos(a_)+tx*q1,R*sin(a_)+ty*q1,z1),(R*cos(a_)-tx*q1,R*sin(a_)-ty*q1,z1)]; fs.append((n,n+1,n+2,n+3)); mi.append(1 if i%2 else 2)
    o=ns(meshob('medu',vs,fs,[glassy('md'+c1+str(em),c1,em*1.5,.38,1.4,.95),plainmat('mdr'+c2+str(em),c2,em*2.4,fog=False),plainmat('mdi'+c2+str(em),c2,em*1.2,fog=False)],mi)); g=NT('medu%s%d'%(w.name,seed)); l=g.sep(g.P); ph=g.add(g.mul(g.T,4.6),seed*1.7); up=g.ramp(l[2],-.05,.05); pu=g.mul(.17,g.sin(g.add(ph,g.mul(l[2],-1.2)))); k=g.add(1,g.mul(pu,up)); dn_=g.m('MINIMUM',l[2],0); wv=g.mul(dn_,.17); G_=g.end(g.xyz(g.add(g.mul(l[0],k),g.mul(wv,g.sin(g.add(g.mul(g.T,3.1),g.mul(l[2],2.6))))),g.add(g.mul(l[1],k),g.mul(wv,g.cos(g.add(g.mul(g.T,2.6),g.mul(l[2],2.2))))),g.mul(l[2],g.m('SUBTRACT',1,g.mul(pu,.7))))); mod(o,G_)
    show(o,t0,t1); anim(o,lambda t:(P(t),(9*sin(t*1.3+seed),9*cos(t*1.1+seed),20*t),size),t0,t1,True,True,2); movehalo(w,lambda t:V3(P(t))+V3((0,0,.2*size)),4.2*size,c1,.34,t0,t1,nm='mdh'); return o
def spray(w,items,c,t0,t1,size=.06,life=.6,grav=6.0,em=.5,near_=.7):
    """bits that are thrown off a moving thing: items (birth second, place, speed (x,y,z))"""
    g=NT('spr%s%s'%(w.name,c)); ce=g.at('c','FLOAT_VECTOR'); r=g.at('r','FLOAT_VECTOR'); b=g.at('b'); a=g.m('SUBTRACT',g.T,b); u=g.m('DIVIDE',a,life); al=g.mul(g.m('GREATER_THAN',a,0),g.m('MAXIMUM',g.m('SUBTRACT',1,u),0)); p=g.v('ADD',g.v('ADD',ce,g.v('SCALE',r,a)),g.xyz(0,0,g.mul(g.mul(a,a),-grav/2))); sc=g.mul(al,g.ramp(g.v('DISTANCE',p,g.cam),near_*.5,near_)); rr=random.Random(5); q=boxq(1)
    o=fxmesh('spr',[(pl_,v_,[([tuple(x*size*k for x in p_) for p_ in f],m) for f,m in q]) for (tb,pl_,v_),k in zip(items,[rr.uniform(.5,1.6) for _ in items])],[plainmat('spr'+c,c,em)],None); at_=o.data.attributes.new('b','FLOAT','POINT'); at_.data.foreach_set('value',[tb for tb,_,_ in items for _ in range(24)]); show(o,t0,t1); return mod(o,g.end(g.v('ADD',p,g.v('SCALE',g.P,sc))))
def emkey(m,K):
    """glow of a material over time: [(second, strength)]"""
    s_=[n for n in m.node_tree.nodes if n.type=='BSDF_PRINCIPLED'][0].inputs['Emission Strength']
    for t,v in K: s_.default_value=v; s_.keyframe_insert('default_value',frame=t*FPS)
def lensob(o,fn,t0,t1):
    """a thing that lives on the lens: fn(t) -> (right, up, distance), turn in degrees, scale. Half the picture is .547 x .973 of the distance"""
    o.parent=cam; o.visible_shadow=False; show(o,t0,t1); f=int(t0*FPS)-1
    while f<=t1*FPS+1.6:
        p,r_,k=fn(f/FPS); o.location=(p[0],p[1],-p[2]); o.rotation_euler=(0,0,rad(r_)); o.scale=(k,)*3; [o.keyframe_insert(q,frame=f) for q in('location','rotation_euler','scale')]; f+=.5
def cover(tc,cols,half=.17,way=90,edge='#fff6e0',cell=.075,d=.95,em=.8,H=2.5,patt=None,bump=.05,seed=3):
    """a sheet of blocks that sweeps over the lens in the direction way (90 = up) and hides the change at tc"""
    r=random.Random(seed); W_=int(2.7/cell); n=int(H/cell); G_={}
    for i in range(W_):
        a=(i-W_/2)*cell; e0=int(2.2*sin(i*.62)+1.6*sin(i*.27+1)); 
        for j in range(e0,n+int(2*sin(i*.5+2))): 
            c=edge if j<e0+2 or j>n+int(2*sin(i*.5+2))-3 else patt(i,j) if patt else cols[(r.random()<.35)+(r.random()<.12)] if len(cols)>2 else cols[0]; G_.setdefault(c,[]).append((((j-n/2)*cell,a,-bump*(.5+.5*sin(i*.55+j*.35))-r.random()*.02),(cell*1.01,cell*1.01,cell)))
    e=empty('cov')
    for c,it in G_.items(): o=ns(cubes(it,plainmat('cov'+c+str(em),c,em,fog=False),None,'cov')); o.parent=e; show(o,tc-half,tc+half)
    w_=rad(way); lensob(e,lambda t:(lambda k:((cos(w_)*k*(H/2+1.2)*d,sin(w_)*k*(H/2+1.2)*d,d),way,d))((t-tc)/half),tc-half,tc+half); return e
def shutter(tc,a=.20,b=.24,n=9,c=('#ff4f96','#8a4aff','#ff9a3c'),d=.30):
    """camera blades that close over the lens at tc and open again"""
    m1,m2=[plainmat('blade'+q,q,.75,.3,fog=False) for q in c],plainmat('bladeE','#fff4e0',1.6,fog=False); f=lambda t:1.35*(1-sm(t,tc-a,tc-.012))**1.25 if t<tc else 1.35*sm(t,tc+.030,tc+b)**1.2
    for i in range(n):
        vs,fs=[],[]; boxv(vs,fs,(.9,0,0),(1.8,3.6,.004)); vs=[V3((x+.0,y,z+.012*y/3.6)) for x,y,z in vs]; o=meshob('blade',vs,fs,[m1[i%3]],None,False); v2,f2=[],[]; boxv(v2,f2,(.006,0,.004),(.012,3.6,.004)); v2=[V3((x,y,z+.012*y/3.6)) for x,y,z in v2]; o2=meshob('bladeE',v2,f2,m2,None,False); o2.parent=o; ns(o2); show(o2,tc-a,tc+b)
        lensob(o,lambda t,i=i:(lambda q,r_:((cos(q)*r_*d,sin(q)*r_*d,d+.0006*i),q*180/pi,d))(i/n*tau+1.1*(1-min(1,f(t)/1.35))*(1 if t<tc else -1),f(t)-.012),tc-a,tc+b)
def doorpair(w,loc,op,em=.42):
    """a big double door of planks. op(t) = degrees it stands open (to -y)"""
    a,b=SP(w); S={}
    for x in range(12):
        for z in range(26): S[(x,0,z)]='iron' if z in(4,20) else 'logB' if x%3 else 'waln'
    for z in(4,20): 
        for x in range(9): S[(x,1,z)]='gilt' if x%2==0 else 'iron'
    for x in range(3,9): 
        for z in range(12,18): S[(x,0,z)]='waln' if x in(3,8) or z in(12,17) else 'lampbox'
    for z in range(8,12): S[(10,1,z)]='gldP'
    for sg in(-1,1):
        e=empty('door'); T_={((x if sg<0 else -x-1),y,z):k for (x,y,z),k in S.items()}; kid(solo(T_,.10,(0,0,0),em,'door',a,b),e); anim(e,lambda t,sg=sg:((loc[0]+sg*1.2,loc[1],loc[2]),(0,0,sg*op(t))),a,b,True)
def tierS(S,x,y,z0,R,h,body,ice,r,top=True):
    """one round layer of a cake with icing that runs down"""
    for a,b in cellround(R):
        for z in range(h):
            if math.hypot(a,b)>R-1.5 or z==h-1: S[(x+a,y+b,z0+z)]=body
        if top: S[(x+a,y+b,z0+h)]=ice
        if math.hypot(a,b)>R-1.0:
            for k in range(1+int(2.6*r.random()**1.5+1.2*(1+sin(math.atan2(b,a)*6)))): S[(x+a+(a>R*.7)-(a<-R*.7),y+b+(b>R*.7)-(b<-R*.7),z0+h-k)]=ice
def smallcrowd(w,items,r,nm='crowd'):
    """people made of few blocks: (x,y,z,yaw,seated)"""
    P_=[]; C_=('navy_wool','dor1','teal_wool','purple_wool','dark_wool','curt','blue_wool','ivory'); H_=('waln','dkbark','inkb','mahog','hay')
    for x,y,z,yaw,se in items:
        S={}; c=r.choice(C_); h=r.choice(H_); lo=0 if se else 6; put3(S,-2,1,-1,0,lo,lo+5,c); put3(S,-3,-3,-1,0,lo+1,lo+5,c); put3(S,2,2,-1,0,lo+1,lo+5,c); put3(S,-2,1,-2,1,lo+6,lo+9,'nrst'); put3(S,-2,1,-2,1,lo+9,lo+10,h); put3(S,-2,1,1,1,lo+6,lo+9,h); [put3(S,a,a,-1,0,0,lo-1,'inkb') for a in(-2,1)] if not se else put3(S,-2,1,-4,-2,-1,0,'inkb')
        if r.random()<.45: put3(S,-1,0,-4,-3,lo+7,lo+8,'inkb'); S[(0,-5,lo+8)]='chrome'
        P_.append((S,.115,TR(x,y,z)@RZ(rad(yaw))))
    return multiw(nm,P_,w,.10)
# ---------------------------------------------------------------- A. the bottle bar
BTL=[(0,0),(.075,0),(.08,.015),(.08,.22),(.066,.27),(.030,.33),(.028,.45),(.036,.455),(.036,.48),(0,.485)]
GLS=[(0,0),(.105,0),(.115,.012),(.140,.36),(.132,.36),(.108,.03),(0,.03)]
GP=V3((PX-.34,.62,1.125))                                        # where the glass stands
PINK='#ff4f96'
def bar(w):
    r=random.Random(21); S={}; q=.125; X=30; Yb=-19; ZT=58; NI=((-19,8),(0,9),(19,8))
    for x in range(-X,X):
        ni=[(c,h) for c,h in NI if abs(x+.5-c)<h]
        for z in range(0,ZT):
            c,h=ni[0] if ni else (0,0); d_=abs(x+.5-c); arch=44+(0 if not ni else math.sqrt(max(0,h*h-d_*d_)))
            if ni and 9<=z<arch: 
                S[(x,Yb-4,z)]=('barB','barC','barB')[NI.index(ni[0])] if (z-9)%7 else 'gilt'
                if (z-9)%7==0: 
                    for y in(Yb-3,Yb-2,Yb-1,Yb): S[(x,y,z)]='gldP' if y==Yb else 'barS'
                if d_>h-1.1: S[(x,Yb,z)]='gldP'; S[(x,Yb+1,z)]='gilt'
            elif ni and z<9: S[(x,Yb+(z<8),z)]='barW' if z<8 else 'gldP'
            else: 
                S[(x,Yb,z)]='gilt' if z in(8,45) else 'barW'
                if ni and arch<=z<arch+1.3: S[(x,Yb+1,z)]='gldP'
            if not ni and z%6<5 and abs(x)%19 in(9,10): S[(x,Yb+1,z)]='waln'
    for sg in(-1,1):
        for y in range(Yb,40):
            for z in range(ZT): S[(sg*X-(sg<0),y,z)]='barW' if z<9 else 'gilt' if z in(9,45) else 'curt' if (y//2)%2 else 'curtd'
    for x in range(-X,X):
        for y in range(Yb,60): S[(x,y,-1)]='gilt' if (x%8==0 and y%8==0) else 'barW' if (x//4+y//4)%2 else 'parq'
        for y in range(3,8):
            for z in range(0,8): 
                if y in(3,7) or z==7: S[(x,y,z)]='gilt' if z in(0,7) or x%10==0 else 'barW'
        for y in range(2,9): S[(x,y,8)]='gldP' if y in(2,8) else 'marbleb'
    emit(w,S,q,(PX,0,0),near=nof,nm='bar')
    # bottles that hop on the beat, one after another
    cols=('#ff5a8a','#ffb83c','#4ae0a0','#5ab0ff','#b06aff','#ff7a3c','#f4f0ff','#ffe05a'); g=NT('hop'+w.name); ce=g.at('c','FLOAT_VECTOR'); rr=g.sep(g.at('r','FLOAT_VECTOR')); l=g.sep(g.P); u=g.m('FRACT',g.m('SUBTRACT',g.mul(g.m('SUBTRACT',g.T,.02),1/(2*BEAT)),rr[0])); hop=g.mul(.13,g.m('MAXIMUM',g.sin(g.mul(u,pi*2.6)),0)); hop=g.mul(hop,g.m('LESS_THAN',u,.385)); sq=g.mul(.18,g.mul(g.sin(g.mul(u,pi*5.2)),g.m('LESS_THAN',u,.385))); til=g.mul(.30,g.mul(g.sin(g.add(g.mul(g.T,7),g.mul(rr[1],20))),g.m('LESS_THAN',u,.5))); G_=g.end(g.v('ADD',ce,g.v('SCALE',g.xyz(g.add(g.mul(l[0],g.m('SUBTRACT',1,g.mul(sq,.5))),g.mul(til,g.mul(l[2],.35))),l[1],g.add(g.mul(l[2],g.add(1,sq)),hop)),g.life(w,.3,.3)))); vs,fs,rn=ringmesh(BTL,12); it=[]
    for c,h in NI:
        for s_ in range(6):
            z=(9+s_*7+1)*q; x=c*q-h*q+.16
            while x<c*q+h*q-.12:
                if s_<5 or abs(x-c*q)<.7: k=r.uniform(.95,1.35); it.append(((PX+x,(Yb-1.4)*q,z),((x*.10+s_*.12)%1,r.random(),0),(k*r.uniform(.85,1.2),k,k*r.uniform(.85,1.25)),r.randrange(8)))
                x+=r.uniform(.20,.28)
    mod(fxinst('btls',it,vs,fs,[plainmat('btl'+c,c,.62,.15) for c in cols],w),G_)
    # lamps that swing, hanging glasses, ropes of light
    for x,y,ph in((-1.55,.55,0),(1.55,.55,1.6),(-3.0,1.2,2.4),(3.0,1.2,.8)):
        e=empty('pend'); o=ns(lathe('shade',[(.05,0),(.09,-.03),(.26,-.20),(.30,-.30),(.28,-.30),(.07,-.04)],[metal('gold','#f0b850',.24,.22)],24)); o2=ns(lathe('bulb',SPH(.10,8),[plainmat('blb','#ffe0a0',7,fog=False)],14)); o2.location=(0,0,-.24); ro_=ns(cubes([((0,0,1.6),(.018,.018,3.2))],plainmat('crdk','#c89a50',.2),None,'crd'))
        for z_ in(o,o2,ro_): z_.parent=e; show(z_,SP(w)[0],min(99,w.tout+.28))
        anim(e,lambda t,x=x,y=y,ph=ph:((PX+x*(1+3*max(0,t-w.tout)),y,2.72),(5*sin(t*2.1+ph),9*sin(t*2.6+ph),0),1-.99*sm(t,w.tout,w.tout+.26)),SP(w)[0],min(DUR,w.tout+.28),True,True)
    halo(w,[((PX+x,y,2.46),1.7) for x,y in((-1.55,.55),(1.55,.55),(-3.0,1.2),(3.0,1.2))],'#ffb860',.6); halo(w,[((PX+c*q,-2.0,z),4.2) for c,z in((-19,2.6),(19,2.6),(-19,5),(19,5))],'#ff8a5a',.22); halo(w,[((PX,-2.0,3.4),5.4)],'#5a9aff',.26)
    lampstring(w,(PX-3.6,-1.7,6.4),(PX+3.6,-1.7,6.4),.7,('#ffd070','#ff9ab8','#8ae0ff'),21,.08,'#ffb860')
    for x,y,z,e_,c in((-1.6,2.2,2.6,65,'#ffd8b0'),(1.7,2.0,2.4,55,'#ffc0d8'),(0,-1.4,3.2,90,'#8ab0ff'),(-2.4,-1.2,2.4,90,'#ff9a5a'),(2.4,-1.2,2.4,90,'#ff9a5a')): lamp(w,(PX+x,y,z),c,e_,.8)
    orbs(w,('#ffd070','#ff9ac8'),34,(PX-2.8,PX+2.8,-1.6,1.4,.8,4.4),.020,.4,.08,7,.4,2701,1.0,3,1.0)
def glassset(w,lv,t0,t1,ice=()):
    """the drink on the counter. lv(t) = how full (0..1). ice: seconds when a cube falls in"""
    a,b=t0,t1; mg=glassy('glass','#dff4ff',1.0,.03,2.6,.70); o=ns(lathe('glass',GLS,[mg],28)); o.location=GP; show(o,a,b); o=ns(lathe('rim',CIRC(.136,.005,6),[plainmat('rim','#ffffff',1.6)],28,closed=True)); o.location=GP+V3((0,0,.362)); show(o,a,b)
    lq=plainmat('drink',PINK,.62,.15); d=ns(lathe('drink',[(0,0),(.104,0),(.128,.29),(.122,.296),(0,.30)],[lq,plainmat('drinkT','#ff9ac0',1.25,.1)],28,lambda k,i:1 if k==3 else 0)); show(d,a,b)
    for f in range(int(a*FPS)-1,int(b*FPS)+2):
        v=max(.01,lv(f/FPS)); d.location=GP+V3((0,0,.032)); d.scale=(.83+.17*v if v<1 else 1,)*2+(v,); d.keyframe_insert('location',frame=f); d.keyframe_insert('scale',frame=f)
    im=glassy('icec','#eafaff',1.25,.30,1.4,.95); rr=random.Random(4)
    for i,ti in enumerate(ice):
        vs,fs=[],[]; boxv(vs,fs,(0,0,0),(.082,)*3); o=ns(meshob('icec',vs,fs,im,None,False)); show(o,max(a,ti-.22),b); ax,ay=(-.045,.045,.0)[i%3],(.02,.0,-.045)[i%3]
        def fn(t,ti=ti,ax=ax,ay=ay,i=i):
            top=.032+.30*max(.02,lv(t)); u=(t-ti)/.22; k=max(0,t-ti); z=top+.55*u*u if u<0 else top+.012-.07*math.exp(-k*5)*sin(k*16)+.006*sin(t*3+i); return ((GP.x+ax,GP.y+ay,GP.z+z),(20*sin(t*1.7+i)+(300*u if u<0 else 0),18*cos(t*1.4+i),40*i+12*t),1)
        anim(o,fn,max(a,ti-.22),b,True,True)
    s_=ns(tube('straw',[(-.10,.02,.05),(.10,-.02,.52)],.013,[plainmat('strw','#ffffff',.5),plainmat('strr','#ff3a6a',.8)],10)); vs=[]
    s_.location=GP; show(s_,a,b); o=ns(meshob('slice',*ringmesh([(0,-.012),(.085,-.012),(.095,0),(.085,.012),(0,.012)],24)[:2],[plainmat('lem','#ffd23c',.8)])); o.location=GP+V3((.125,0,.37)); o.rotation_euler=(pi/2,0,.25); show(o,a,b)
# ---------------------------------------------------------------- B. candy hills
def candy(w):
    r=random.Random(31); S={}; q=.5; HB=lambda x,y:0 if abs(x)<6 and y>-13 else int(max(0,1.0+2.2*nz(x,y,.10,3)+.10*max(0,abs(x)-7)+.05*max(0,-y-14)))
    for x in range(-52,52):
        for y in range(-104,16):
            if 7<=x<13 and y>-30: continue
            h=HB(x,y); pa=abs(x+.5)<3; k=nz(x,y,.14,9); S[(x,y,h-1)]='wafA' if pa and y>-22 else 'icnP' if k>.10 else 'icnM' if k<-.16 else 'icnC'; S[(x,y,h-2)]='cakA'
            if h>1: S[(x,y,h-3)]='cakB'
            if not pa and r.random()<.05: S[(x,y,h)]=r.choice(('cdSr','cdSm','cdSb','cdSy','spkA'))
    emit(w,S,q,(PX,0,0),near=nof,nm='candy'); seablocks(w,-.52,(PX+3.5,PX+6.5,-15,8),.5,.10,('#4a200c','#5a2a12','#6a3418','#7c4020'),31,.5,1.7,1.6,None,False,None,.14,.05)
    P_=[]; CN=[]
    for x,y,s_,ks in((-4.6,-5.2,.17,(('cakA','icnP'),('cakB','icnC'),('cakA','icnM'))),(9.2,-9.5,.24,(('cakB','icnV'),('cakA','icnP'),('cakB','icnB'),('cakA','icnC'))),(-11,-15,.34,(('cakA','icnB'),('cakB','icnP'),('cakA','icnV'))),(3.2,-19,.36,(('cakA','icnC'),('cakB','icnP'),('cakA','icnM'),('cakB','icnV')))):
        S={}; z=0; R=8.4
        for b_,i_ in ks: tierS(S,0,0,z,R,6,b_,i_,r); [S.__setitem__((int(round((R-.6)*cos(a))),int(round((R-.6)*sin(a))),z+7),r.choice(('cdSr','icnC','spkA'))) for a in np.linspace(0,tau,int(R*2.6),endpoint=False)]; z+=7; R-=2.1
        [S.__setitem__((a,b,z+c),'curt') for a in(-1,0,1) for b in(-1,0,1) for c in range(3)]; S[(0,0,z+3)]=S[(1,0,z+4)]='lime_leaves' if False else 'tlS'; P_.append((S,s_,TR(PX+x,y,.3 if abs(x)>8 else 0)))
    for x,y,s_,cs in((4.9,-2.6,.13,('icnP','icnC','spkA')),(-3.1,-2.4,.085,('icnM','spkA','icnC')),(-7.5,-9,.2,('icnV','icnP','icnC')),(6.2,-15,.24,('icnB','icnC','spkA')),(-14,-26,.4,('icnP','icnM','icnC')),(13,-28,.42,('icnV','spkA','icnP'))):
        S={}
        for z in range(13): [S.__setitem__((a,b,z),'wafA') for a,b in cellround(1.0+z*.30) if math.hypot(a,b)>z*.30-1.2 or z==12]
        for k,(c,(a0,b0,z0)) in enumerate(zip(cs,((-3,0,15),(3,0,15),(0,0,20)))): ballS(S,a0,b0,z0,4.4,(c,),r) if False else [S.__setitem__((a0+a,b0+b,z0+e),c) for a in range(-5,6) for b in range(-5,6) for e in range(-4,5) if a*a+b*b+e*e<=20 and a*a+b*b+e*e>9]
        [S.__setitem__((a,b,25+c),'curt') for a in(-1,0,1) for b in(-1,0,1) for c in(0,1,2) if abs(a)+abs(b)+abs(c-1)<3]; P_.append((S,s_,TR(PX+x,y,0)))
    multiw('cakes',P_,w,.10)
    # turning donuts and lollipops, jumping gumdrops
    a,b=w.tin,w.tout+.22; pr=CIRC(1,.46,14); hole=lambda k,i:0 if 1<=k<=6 else 1; rr=random.Random(6)
    for i,(x,y,z,s_,c,sp_) in enumerate(((-2.35,-1.5,1.9,.40,'#ff8abf',2.2),(2.7,-4.6,3.5,.80,'#b48aff',-1.6),(-6.6,-7.5,5.2,1.25,'#6ae0c4',1.2),(6.5,-12,7.4,1.8,'#ff7a9a',-1.0),(-1.6,-13,7.6,1.5,'#ffd05a',1.1))):
        o=ns(lathe('donut',pr,[plainmat('don'+c,c,.34,.35),plainmat('dough','#e0a458',.16)],30,hole,True)); its=[]
        for _ in range(60): u,v=rr.random()*tau,rr.uniform(.25,pi-.35); its.append((((1+.47*cos(v))*cos(u),(1+.47*cos(v))*sin(u),.47*sin(v)),(.10,.035,.035)))
        kk=[ns(cubes(its[j::4],plainmat('spk'+cc,cc,.9),None,'spk')) for j,cc in enumerate(('#ffffff','#ffe04a','#4ad8ff','#ff3a6a'))]; e=empty('don')
        for z_ in[o]+kk: z_.parent=e; show(z_,a,b)
        anim(e,lambda t,x=x,y=y,z=z,sp_=sp_,i=i,s_=s_:((PX+x,y,z+.16*s_*sin(t*2.6+i)),(-80+14*sin(t*2.2+i),20*sin(t*1.4+i),42*sin(t*abs(sp_)*1.1+i*1.7)),s_*min(1,max(.01,sm(t,a+.05*i,a+.35+.05*i)*(1-sm(t,b-.22,b))))),a,b,True,True)
    for i,(x,y,h,R,c1,c2,sp_) in enumerate(((1.85,-1.2,1.75,.42,'#ff5a8a','#ffffff',2.6),(-1.75,-3.0,2.5,.55,'#4ad8c0','#ffffff',-2.2),(4.0,-7,3.4,.95,'#ffb03c','#fff8e0',1.7),(-4.0,-9.5,3.9,1.05,'#a878ff','#ffffff',-1.6),(-9.5,-5,4,1.0,'#ff7ab8','#fff0a0',1.8),(1.6,-11,4.2,1.0,'#5ab8ff','#ffffff',2.0))):
        n,m=40,9; vs=[(R*k/m*cos(j/n*tau),yy,R*k/m*sin(j/n*tau)) for yy in(.055,-.055) for k in range(m+1) for j in range(n)]; fs=[];mi=[]; L_=(m+1)*n
        for si in(0,1):
            for k in range(m):
                for j in range(n): f=(k*n+j,k*n+(j+1)%n,(k+1)*n+(j+1)%n,(k+1)*n+j); fs.append(tuple(q_+si*L_ for q_ in (f[::-1] if si==0 else f))); mi.append(int((j/n*4+k/m*1.6)%1>.5))
        fs+=[(m*n+j,m*n+(j+1)%n,L_+m*n+(j+1)%n,L_+m*n+j) for j in range(n)]; mi+=[0]*n; o=ns(meshob('lolli',vs,fs,[plainmat('lol'+c1,c1,.42,.25),plainmat('lol'+c2,c2,.36,.25)],mi,False)); st=ns(cubes([((0,0,-h/2),(.05,.05,h))],plainmat('stick','#fff8f0',.3),None,'stick')); st.location=(PX+x,y,h); show(o,a,b); show(st,a,b)
        gz=lambda t,i=i:max(.01,sm(t,a+.08+.05*i,a+.36+.05*i)*(1-sm(t,b-.22,b))); anim(o,lambda t,x=x,y=y,h=h,sp_=sp_,gz=gz:((PX+x,y,h*gz(t)),(0,t*sp_*70,10*sin(t*2)),gz(t)),a,b,True,True); anim(st,lambda t,x=x,y=y,h=h,gz=gz:((PX+x,y,h*gz(t)),(0,0,0),gz(t)),a,b,True,True)
    GD_=[(0,.34),(.12,.335),(.21,.29),(.26,.20),(.285,.06),(.27,0),(0,0)][::-1]
    for i,(x,y,k,c) in enumerate(((-1.25,.35,.85,'#ff4a6a'),(1.30,.25,.95,'#4ad86a'),(-1.55,-.8,1.2,'#ffc23c'),(1.5,-2.2,1.4,'#a05aff'),(-2.8,.4,1.2,'#4ab8ff'),(2.9,-.6,1.3,'#ff8a3c'),(-.6,-3.6,1.5,'#ff6ab0'),(.8,-5.4,1.7,'#4ad8c0'),(-3.2,-5.8,2.0,'#ff4a6a'),(3.0,-9,2.4,'#ffc23c'))):
        o=ns(lathe('gum',GD_,[plainmat('gum'+c,c,.40,.5)],18)); show(o,a,b)
        def fn(t,x=x,y=y,k=k,i=i):
            u=((t-.02-i*.06)/BEAT)%1; h=sin(min(1,u/.72)*pi) if u<.72 else 0; q_=1+.24*(h>0)*sin(min(1,u/.72)*pi)-.30*(sin((u-.72)/.28*pi) if u>=.72 else 0); return ((PX+x+.05*sin(t*2+i),y,.42*k*h+.003),(0,0,60*t*(1 if i%2 else -1)),0 or k*q_*sm(t,a+.05,a+.35)*(1-.98*sm(t,b-.22,b)))
        for f in range(int(a*FPS)-1,int(b*FPS)+2):
            p,ro_,k_=fn(f/FPS); u_=k_/k if k else 1; o.location=p; o.rotation_euler=(0,0,rad(ro_[2])); o.scale=(k*max(.01,min(1.4,(1/max(.3,u_))**.5 if u_>.4 else u_)),)*2+(max(.01,k_),); [o.keyframe_insert(z_,frame=f) for z_ in('location','rotation_euler','scale')]
    for x,y,h,sg in((-2.2,-7.0,4.2,1),(2.2,-7.0,4.2,-1)):
        pts=[(0,0,z) for z in np.linspace(0,h,22)]+[(sg*1.1*(1-cos(a_)),0,h+1.1*sin(a_)) for a_ in np.linspace(.12,pi*1.15,16)]; o=ns(tube('cane',pts,.17,[plainmat('canw','#ffffff',.35,.3),plainmat('canr','#ff3a5a',.45,.3)],12,lambda i:(i//2)%2)); o.location=(PX+x,y,0); show(o,a,b); anim(o,lambda t,x=x,y=y:((PX+x,y,0),(0,2*sin(t*2+x),0),max(.01,sm(t,a+.15,a+.5)*(1-sm(t,b-.22,b)))),a,b,True,True)
    fall(w,('#ff5a8a','#ffe04a','#5ad8ff','#ffffff','#8aea8a','#b47aff'),420,(PX-5,PX+5,-11,3.0,0,7),(.1,.1,-1.7),.055,.25,5,'box',.8,3101,1.3); puffs(w,[(PX-40,-80,22,1.7,1,1.5),(PX+36,-84,26,1.9,2,-1.4),(PX-12,-90,40,1.8,3,1),(PX+14,-86,14,1.4,4,-1)],('cldP','cldV','cldB'),em=.4); puffs(w,[(PX-24,-50,12,.9,1,1.5),(PX+22,-46,14,.9,3,-1.4)],('cldB','cldP','cldV'),em=.4)
    glowball(w,'sunD',9,1.9,'#fff2c8',1.9,(PX+26,-120,40),'y',None,'#ffd0a0'); halo(w,[((PX+26,-118,40),80)],'#ffd8a8',.4,1.7,.03,near_=20)
    for x,y,z,e_,c in((-1.7,2.6,2.4,75,'#ffe8d8'),(1.7,2.4,2.2,70,'#ffd8ec')): lamp(w,(PX+x,y,z),c,e_,.9)
# ---------------------------------------------------------------- C. inside the soda
def soda(w):
    r=random.Random(41); a,b=SP(w); im=glassy('icebig','#f4fcff',.95,.24,1.5,.9)
    for i,(x,y,z,s_) in enumerate(((-2.3,-1.9,1.0,1.0),(2.5,-2.6,3.2,1.3),(-2.6,-4.4,4.6,1.5),(2.2,-1.4,-.6,.8),(-3.9,-6.5,1.6,1.9),(4.4,-7,6.2,2.0),(-1.9,-7.5,8.0,1.9),(3.2,-5,-1.6,1.4),(1.4,-11,9.8,2.4),(-5,-10,-2,2.4))):
        vs,fs=[],[]; boxv(vs,fs,(0,0,0),(1,1,1)); o=ns(meshob('iceb',vs,fs,im,None,False)); on(o,w); vs,fs=[],[]
        for ax in range(3):
            for u in(-.5,.5):
                for v in(-.5,.5): c=[0,0,0]; c[(ax+1)%3]=u; c[(ax+2)%3]=v; s3=[.03]*3; s3[ax]=1.03; boxv(vs,fs,c,s3)
        o2=ns(meshob('iceE',vs,fs,plainmat('iceE','#ffffff',1.1,fog=False),None,False)); o2.parent=o; on(o2,w); anim(o,lambda t,x=x,y=y,z=z,i=i,s_=s_:((PX+x+.12*sin(t*1.6+i),y,z+.25*sin(t*1.9+i*2)),(30*t+40*i,24*t+20*i,30*i),s_),a,b,True,True)
    for i,(x,y,z,s_,c1,c2) in enumerate(((1.75,-1.7,2.1,.62,'#ffb02c','#ff8a1c'),(-1.9,-2.8,3.2,.75,'#ffe04a','#ffc21c'),(3.6,-4.4,1.2,1.0,'#ffb02c','#ff8a1c'),(-3.4,-3.6,-.6,.8,'#ffb02c','#ff8a1c'),(-1.0,-6,6.4,1.1,'#ffe04a','#ffc21c'),(2.6,-8,9,1.5,'#ffb02c','#ff8a1c'))):
        n=40; R_a=[0,.12,.78,.86,1.0]; vs=[(q_*cos(j/n*tau),yy,q_*sin(j/n*tau)) for yy in(.07,-.07) for q_ in R_a for j in range(n)]; fs=[];mi=[]; L_=5*n
        for si in(0,1):
            for k in range(4):
                for j in range(n): f=(k*n+j,k*n+(j+1)%n,(k+1)*n+(j+1)%n,(k+1)*n+j); fs.append(tuple(q_+si*L_ for q_ in(f[::-1] if si==0 else f))); mi.append(1 if k in(0,2) else 2 if k==3 else (1 if j%5==0 else 0))
        fs+=[(4*n+j,4*n+(j+1)%n,L_+4*n+(j+1)%n,L_+4*n+j) for j in range(n)]; mi+=[2]*n; o=ns(meshob('oslice',vs,fs,[plainmat('os'+c1,c1,1.2),plainmat('oswh','#fff6dc',.9),plainmat('os'+c2,c2,.8)],mi,False)); on(o,w); anim(o,lambda t,x=x,y=y,z=z,i=i,s_=s_:((PX+x,y,z+.2*sin(t*2+i)),(16*sin(t*1.5+i),(70 if i%2 else -80)*t,30*sin(t*1.1+i)),s_),a,b,True,True)
    o=ns(tube('bigstraw',[(PX-4.2+q_*.42,-4.6,-7+q_*1.0) for q_ in range(34)],.42,[plainmat('strw2','#ffffff',.7),plainmat('strr2','#ff3a6a',1.0)],18,lambda i:(i//1)%2)); on(o,w)
    bubbles(w,420,(PX-5,PX+5,-11,2.4,-4,13),3.4,.13,'#fff6d8',1.6,41,1.0); bubbles(w,900,(PX-4,PX+4,-8,2.6,-4,12),5.2,.035,'#ffffff',2.4,42,.7,.08)
    rays(w,(PX,-3,8),[((PX+x,-4-abs(x),14),(PX+x*1.7+.6,-2.5-abs(x),-3),.8) for x in(-3.2,-1.6,0,1.5,3.1)],'#fff0b0',.9,.30,-2); halo(w,[((PX,-13,12),26)],'#fff0b0',.8,1.6,.05,near_=4)
    for x,y,z,e_,c in((-1.6,2.4,2.8,70,'#fff0d0'),(1.6,2.2,1.4,60,'#ffd890'),(0,-2.0,3.5,90,'#ffb040')): lamp(w,(PX+x,y,z),c,e_,.9)
# ---------------------------------------------------------------- D. sled hill at dusk
LDY=-46.0
def pineS(h,r):
    S={(0,0,z):'spruce_log' for z in range(2)}; R=h*.34
    for z in range(2,h):
        k=(z-2)%4; q=max(.6,(R*(1-(z-2)/(h-1)))+(.9 if k==0 else .3 if k==1 else -.2 if k==2 else -.6))
        for a,b in cellround(q): S[(a,b,z)]='packed_snow' if (k==0 and math.hypot(a,b)>q-1.4 and r.random()<.7) or z>h-3 else 'spruce_leaves'
    return S
def sledS():
    S={}; [put3(S,x,x,-9,8,3,3,'dor1' if x%2 else 'curt') for x in range(-4,5)]; put3(S,-4,4,-10,-10,4,5,'gldP')
    for sg in(-4,4): put3(S,sg,sg,-10,9,0,0,'gldP'); [S.__setitem__((sg,-11-(k>1),k),'gldP') for k in range(4)]; S[(sg,-10,4)]='gldP'; [put3(S,sg,sg,y,y,1,2,'gilt') for y in(-6,0,6)]
    put3(S,-4,4,8,8,4,8,'dor1'); put3(S,-4,4,8,8,9,9,'gldP'); return S
def lodgeS():
    """the front of a big wooden lodge, 0.25 m cells, a round-topped roof of snow, glowing windows. Open where the door goes"""
    S={}; HW=26
    for x in range(-HW,HW):
        ax=abs(x+.5); top=int(40-ax*1.15)
        for z in range(0,max(12,top)):
            if ax<5 and z<11: continue
            wi=(9<ax<16 and 3<=z<10) or (ax<4 and 17<=z<25) or (8<ax<13 and 15<=z<21); fr=(ax<10 or ax>15 or z in(3,9)) if 9<ax<16 and 3<=z<10 else (ax>3 or z in(17,24)) if ax<4 and 17<=z<25 else (ax<9 or ax>12 or z in(15,20)) if wi else False
            S[(x,0,z)]='waln' if fr else 'lampbox' if wi else 'gilt' if (5<=ax<6 and z<12) or (ax<6 and z==11) else 'logA'
        for k in range(4): S[(x,3-k*2,max(12,top))]=S[(x,2-k*2,max(12,top))]='packed_snow'; S[(x,3-k*2,max(12,top)-1)]=S[(x,2-k*2,max(12,top)-1)]='waln'
        if x%2: S[(x,3,max(12,top)-2)]='icest'
        S[(x,3,max(12,top)+1)]='packed_snow'
    return S
def sledhill(w):
    r=random.Random(51); S={}; q=.5
    for x in range(-60,60):
        for y in range(-140,40):
            ax=abs(x+.5); h=0 if ax<5 else int(min(9,(ax-5)*.42)*(.7+.6*nz(x,y,.09,4)+.2)); S[(x,y,h-1)]='icest' if ax<1 and y>-86 else 'packed_snow' if (ax<4 or r.random()<.8) else 'snowr'; S[(x,y,h-2)]='packed_snow'
            if h>1: S[(x,y,h-3)]='packed_snow'
    emit(w,S,q,(PX,0,0),near=nof,nm='snow'); T_=[pineS(n,r) for n in(16,20,25,13)]; P_=[]
    for i in range(74):
        sg=1 if i%2 else -1; y=8-i*.78; x=sg*(2.95+abs(r.gauss(0,1.0)) if i%3 else r.uniform(5,15)); s_=r.uniform(.13,.22); x+=1.9 if sg==1 and -37<y<0 and x<4.7 else 0   # the camera rides on this side
        if y<-41 and abs(x)<9: continue
        P_.append((T_[i%4],s_,TR(PX+x,y,max(0,(abs(x)-2.5)*.36))@RZ(r.random()*3)))
    for y in range(-38,6,6):
        for sg in(-1,1): F={(0,0,z):'gilt' for z in range(16)}; [F.__setitem__((sg*a,0,z),('curt','lemonb','skyb')[(y//6)%3] if (a+z)%5 else 'ivory') for a in range(1,7-0) for z in range(10,15) if a<7-abs(z-12)]; P_.append((F,.10,TR(PX+(3.4 if sg==1 and -34<y<0 else sg*2.0),y,0)))
    RA={}; [RA.__setitem__((x,y,z),'icest' if z<int((8-y)*.55) else 'packed_snow') for x in range(-9,9) for y in range(-8,9) for z in range(int((8-y)*.55)+1)]; P_.append((RA,.11,TR(PX,-15.6,0))); LS=lodgeS(); P_.append((LS,.25,TR(PX+.125,LDY-.30,0))); multiw('pines',P_,w,.10)
    for y in(4,-8,-20,-32): lampstring(w,(PX-2.7,y,3.1),(PX+2.7,y-6,3.3),.5,('#ffd070','#ff8a9a','#8ae0ff'),15,.12,'#ffb860')
    halo(w,[((PX+x,LDY+.6,z),s_) for x,z,s_ in((-3.1,1.6,4),(3.1,1.6,4),(0,5.2,4.4),(-2.6,4.5,3),(2.6,4.5,3))],'#ffb050',.6); halo(w,[((PX,LDY+1.2,1.3),6)],'#ffa040',.5,2.0,.05,near_=1.6); lamp(w,(PX,LDY+2.4,2.6),'#ffb868',160,.8)
    glowball(w,'moonC',10,1.6,'#fff0dc',2.2,(PX-26,-130,38),'y',None,'#ffc8a0'); halo(w,[((PX-26,-128,38),70)],'#ffb0a0',.45,1.7,.03,near_=20); M_={}
    for x in range(-60,60):
        h=int(9+9*abs(nz(x,2,.07,8))+4*nz(x,7,.2,2)); [M_.__setitem__((x,-z//3,z),'packed_snow' if z>h-5+int(2*nz(x,z,.3,2)) else 'rockm' if z%3 else 'rockn') for z in range(-2,h)]
    emit(w,M_,2.4,(PX,-108,-2),near=nof,nm='mount'); aurora(w,[(-60,70,-120,30,26,'#ff8ac8','#8a7aff',3),(-40,50,-128,46,24,'#6ae0ff','#c07aff',5)],.7)
    fall(w,('#ffffff','#e8ecff'),900,(PX-7,PX+7,-46,6,0,8),(.6,2.0,-1.4),.05,.3,2,'box',.6,5101,.8); stars(w,200,(0,-20,10),90,130,.5,52,2)
    for y in(0,-10,-20,-30,-40): lamp(w,(PX-2.2,y,3.0),'#ffc8a0',90,.9); lamp(w,(PX+2.2,y-5,3.0),'#c0b8ff',90,.9)
# ---------------------------------------------------------------- E. lodge hall
LHY=5.6                                                            # the door stands here
def coatS(c,d,g='gldP'):
    """a winter coat on its own: 1 block = 4.6 cm"""
    S={}
    for z in range(0,17):
        h=5 if z>5 else 5+(6-z)//3
        for x in range(-h,h+1):
            for y in range(-2,3):
                if abs(x)==h or abs(y)==2 or z in(0,16): S[(x,y,z)]=d if z<2 or (x==0 and y==2) or z==16 else c
    for sg in(-1,1): put3(S,min(sg*6,sg*8),max(sg*6,sg*8),-1,1,4,15,c); put3(S,min(sg*6,sg*8),max(sg*6,sg*8),-1,1,4,5,d)
    [S.__setitem__((1,3,z),g) for z in(5,8,11)]; return S
def hatS(c,d): S={(a,b,z):d if z<2 else c for z in range(6) for a,b in cellround((4.4,4.6,4.3,3.8,2.8,1.4)[z])}; [S.__setitem__((a,b,6+k),d) for a,b in cellround(1.3) for k in(0,1)]; return S
def scarfS(c,d): return {(x,int(1.4*sin(x*.5)),z+int(1.2*sin(x*.35))):(c if (x//2)%3 else d) for x in range(-13,14) for z in range(3)}
def lodgehall(w):
    r=random.Random(61); S={}; q=.25; X=17; Y0=-15; Y1=int(LHY/q)
    for x in range(-X,X):
        ax=abs(x+.5); top=int(27-ax*.72)
        for z in range(0,top):
            d=math.hypot(x+.5,(z-10.5)); 
            if d>7.2 or z<4: S[(x,Y0,z)]='gilt' if 7.2<d<8.2 and z>=4 else 'waln' if ax%6<1 and False else 'logA'
            elif abs(x+.5)<.8 or z==10: S[(x,Y0,z)]='waln'
            if not(ax<5 and z<11): S[(x,Y1,z)]='logA' if not(ax<6 and z<12) else 'gilt'
        for y in range(Y0,Y1+1): 
            S[(x,y,top)]='waln' if y%8<2 else 'logB'
            if y%8<2 : S[(x,y,top-1)]='walnd'
    for y in range(Y0,Y1+1):
        for sg in(-1,1):
            for z in range(0,17):
                wi=y%14 in(4,5,6,7,8) and 5<=z<11; S[(sg*X-(sg<0),y,z)]='nightst' if wi and y%14 not in(4,8) and z not in(5,10) else 'waln' if wi or y%14 in(0,) else 'logA'
        for x in range(-X,X): S[(x,y,-1)]='logB' if (x//3)%2 else 'logA'
    emit(w,S,q,(PX,0,0),near=nof,nm='hall27')
    RG={(a,b,0):('knR' if max(abs(a),abs(b*1.3))>12 else 'ivory' if max(abs(a),abs(b*1.3))>10.6 else 'knB') for a in range(-15,16) for b in range(-11,12)}; BN={}; put3(BN,-12,12,-3,3,6,7,'waln'); [put3(BN,a,a,b,b,0,5,'walnd') for a in(-11,11) for b in(-2,2)]; put3(BN,-10,-3,-2,2,8,9,'knR'); put3(BN,4,9,-2,2,8,11,'baskd')
    RK={}
    for z in range(0,46): RK[(0,0,z)]='waln'
    for a,b in cellround(5): RK[(a,b,0)]='walnd'
    for a,b in((1,0),(-1,0),(0,1)): [RK.__setitem__((a*k,b*k,34+k//2),'gldP') for k in range(1,6)]; [RK.__setitem__((a*k,b*k,43+k//2),'gldP') for k in range(1,4)]
    SK={}; [put3(SK,-6+z//9 if z<48 else -1,-5+z//9 if z<48 else 0,0,0,z,z,'curt') for z in range(48)]; [put3(SK,5-z//9,6-z//9,1,1,z,z,'teal_wool') for z in range(48)]
    LG={(a,b,z):'logB' if math.hypot(a,b)<2.2 else 'dkbark' for a,b in cellround(3) for z in range(10)}; BT={}; [put3(BT,sg*4-2,sg*4+1,-4,2,0,2,'mahog') or put3(BT,sg*4-2,sg*4+1,-1,2,3,9,'mahog') or put3(BT,sg*4-2,sg*4+1,-1,2,9,10,'ivory') for sg in(-1,1)]
    multiw('hallth',[(RG,.115,TR(PX,-.1,.005)),(BN,.05,TR(PX+3.0,-1.6,0)@RZ(-.5)),(RK,.046,TR(PX-1.42,-1.15,0)),(RK,.046,TR(PX+1.42,-1.15,0)),(SK,.05,TR(PX-3.3,-3.45,0)),(SK,.05,TR(PX+3.3,-3.45,0)),(BT,.045,TR(PX-2.3,-.9,0)),(BT,.045,TR(PX+2.35,-.75,0)),(pineS(20,r),.13,TR(PX-3.1,-2.4,0))],w,.10)
    # the fire is in the next room: warm light from the left, lamps that swing
    for i,(x,y,z) in enumerate(((-2.0,-1.8,3.6),(2.0,-1.8,3.7),(-2.6,2.0,3.4),(2.6,2.2,3.4))):
        L_={(a,b,z_):'lampbox' for a,b in cellround(2.3) for z_ in range(1,6)}; [L_.__setitem__((a,b,z_),'gldP') for a,b in cellround(2.8) for z_ in(0,6)]; [L_.__setitem__((0,0,z_),'gldP') for z_ in range(7,40)]; e=empty('lnt'); kid(noshadow(solo(L_,.06,(-.03,-.03,0),.8,'lnt',*SP(w))),e); 
        for o in e.children: o.location=(0,0,-2.4)
        anim(e,lambda t,x=x,y=y,z=z,i=i:((PX+x,y,z+1.2),(9*math.exp(-(t-w.tin)*.6)*sin(t*4+i)+2*sin(t*2+i),6*sin(t*2.6+i),0)),*SP(w),True)
    halo(w,[((PX+x,y,z-1.0),1.9) for x,y,z in((-2.0,-1.8,3.6),(2.0,-1.8,3.7),(-2.6,2.0,3.4),(2.6,2.2,3.4))],'#ffb458',.55); PT_=[(PX+x,-1.2,3.05-.10*(1-(x/3.6)**2)) for x in np.linspace(-3.6,3.6,20)]; lampstring(w,(PX-4,-2.8,4.3),(PX+4,-2.8,4.3),.6,('#ffd070','#ff8a7a','#8ae0a0'),23,.07,'#ffb860')
    M_={}; [M_.__setitem__((x,0,z),'packed_snow' if z>int(5+4*abs(nz(x,1,.12,5)))-2 else 'rockm') for x in range(-30,30) for z in range(-6,int(6+7*abs(nz(x,1,.12,5))))]; emit(w,M_,1.0,(PX,-34,-1),near=nof,nm='hmount'); glowball(w,'moonE',6,.55,'#fff4e0',2.0,(PX-2.2,-30,9.0),'y',None,'#ffd8b0'); halo(w,[((PX-2.2,-29.8,9.0),16)],'#c0c8ff',.4)
    fall(w,('#ffffff',),260,(PX-4,PX+4,-14,-4.6,0,7),(.3,.1,-1.0),.05,.3,2,'box',.7,6101,.5); orbs(w,('#ffc060',),40,(PX-3,PX+3,-2.6,2.6,.3,3.6),.020,.4,.1,7,.4,6102,1.0,3,1.0)
    for x,y,z,e_,c in((-1.6,2.3,2.5,70,'#ffd0a0'),(1.7,2.2,2.3,60,'#ffc8b0'),(-3.4,.2,1.4,90,'#ff9040'),(2.6,-2,2.6,70,'#ffb868'),(0,-2.4,3.2,60,'#a0b0ff'),(0,LHY-1.2,2.8,60,'#ffc080')): lamp(w,(PX+x,y,z),c,e_,.8)
# ---------------------------------------------------------------- F. the giant hearth
def hearth(w):
    r=random.Random(71); S={}; q=.125; Yb=-15; HW=17
    for x in range(-40,40):
        ax=abs(x+.5)
        for z in range(0,64):
            ar=17+math.sqrt(max(0,HW*HW-ax*ax))*.52
            if ax<HW and z<ar: 
                for y in(Yb-12,): S[(x,y,z)]='hrtB'
                if ax>HW-1.2 or z>ar-1.2: [S.__setitem__((x,y,z),'hrtB') for y in range(Yb-11,Yb)]
                continue
            ch=ax<27; y0=Yb+(4 if ch else 0); ed=ax<HW+3 and z<ar+3
            S[(x,y0,z)]='hrtC' if ed or (ch and ax>25) else ('hrtA' if ch else 'logA'); 
            if ch: S[(x,y0-1,z)]='hrtA'; 
            if ed: S[(x,y0+1,z)]='gldP' if (ax>HW+1.9 or z>ar+1.9) else 'hrtC'
        if ax<31:
            for y in range(Yb,Yb+9): 
                for z in(31,32): S[(x,y,z)]='gldP' if z==31 and y==Yb+8 else 'waln'
            if x%6==0: S[(x,Yb+7,30)]='gilt'
        for y in range(Yb-12,46): S[(x,y,-1)]='hrtB' if y<Yb+8 and ax<27 else 'logB' if (x//5)%2 else 'logA'
    for sg in(-1,1):
        for y in range(Yb,46):
            for z in range(64): S[(sg*34,y,z)]='logA' if z%12<11 else 'waln'
    emit(w,S,q,(PX,0,0),near=nof,nm='hearth'); LG_={}; 
    for k,(y,z) in enumerate(((0,0),(6,0),(3,5))): [LG_.__setitem__((x,y+a,z+b+3),'dkbark' if math.hypot(a,b)>1.7 else 'magma') for x in range(-14-k*2,15+k*2) for a,b in cellround(2.8)]
    [LG_.__setitem__((x,y,0),'emb' if False else 'magma' if r.random()<.5 else 'ashb') for x in range(-17,18) for y in range(-4,12)]
    CD={}; put3(CD,-1,1,-1,1,0,9,'waxa'); RG={(a,b,0):('knR' if max(abs(a),abs(b*1.2))>13 else 'gldP' if max(abs(a),abs(b*1.2))>11.8 else 'ivory' if (abs(a)+abs(b))%6 else 'knR') for a in range(-17,18) for b in range(-13,14)}; CU={}; put3(CU,-5,4,-5,4,0,2,'knB'); CU2={}; put3(CU2,-5,4,-5,4,0,2,'knR'); SO={}; put3(SO,-1,1,0,1,0,7,'knR'); put3(SO,-1,3,0,1,-2,0,'knR'); put3(SO,-2,2,-1,2,7,9,'ivory')
    ML=32.5*q+.06; P_=[(LG_,.062,TR(PX,-2.55,0)),(RG,.105,TR(PX,.25,.005)),(CU,.075,TR(PX-.36,-.02,.02)),(CU2,.075,TR(PX+.36,-.02,.02))]+[(SO,.055,TR(PX+x,-.78,2.95)) for x in(-2.4,2.4)]; C_=[]
    for x,h in((-3.2,1.0),(-2.95,1.4),(3.2,1.1),(2.95,1.5)): P_.append((CD,.05*h,TR(PX+x,-1.25,ML))); C_.append(((PX+x,-1.25,ML+.5*h),.16))
    LP={(a,b,z):'lampbox' for a,b in cellround(2.4) for z in range(1,7)}; [LP.__setitem__((a,b,z),'gldP') for a,b in cellround(3) for z in(0,7)]; P_+=[(LP,.06,TR(PX+x,-.9,0)) for x in(-2.35,2.35)]; multiw('hthings',P_,w,.12); flames(w,C_,7101)
    rr=random.Random(3); tongues(w,[((PX+rr.uniform(-1.45,1.45),-2.75+rr.uniform(-.25,.45),.25),rr.uniform(1.1,2.2)*(1.15-.35*abs(i%7-3)/3),rr.uniform(.20,.34)) for i in range(26)],11); tongues(w,[((PX+rr.uniform(-1.5,1.5),-2.15,.15),rr.uniform(.5,1.0),rr.uniform(.12,.2)) for i in range(16)],12,sp=1.3)
    fall(w,('#ffb040','#ff7a2a','#ffe08a'),420,(PX-2.0,PX+2.0,-3.0,1.4,.1,6.0),(.05,.35,2.2),.026,.35,3,'box',4.5,7102,.9); halo(w,[((PX,-2.0,1.3),6.5)],'#ff8a30',.55,1.7,.22); halo(w,[((PX+x,-.9,.25),1.4) for x in(-2.35,2.35)],'#ffb050',.6)
    trail([(PX+(1.25-.05*k)*cos(k*.75),-2.0+.35*sin(k*.75),.30+k*.17) for k in range(16)],'#ffb84a',w.tin+.05,w.tin+1.3,.012,6,.5,(w.tin,w.tout+.1)); trail([(PX-(1.25-.05*k)*cos(k*.75),-2.0-.35*sin(k*.75),.30+k*.17) for k in range(16)],'#ff6a4a',w.tin+.15,w.tin+1.4,.010,6,.5,(w.tin,w.tout+.1))
    for x,y,z,e_,c in((0,-1.6,1.5,190,'#ff8a34'),(-1.5,2.3,2.0,55,'#ffc890'),(1.6,2.2,1.8,55,'#ffb8a0'),(-2.4,-.4,1.2,50,'#ffa850'),(2.4,-.4,1.2,50,'#ffa850')): lamp(w,(PX+x,y,z),c,e_,.7)
# ---------------------------------------------------------------- G. light floor
EQ=json.load(open(HERE+'/eq.json'))
DRUM=(11.73,12.40,12.63,13.33,13.75)
def lightfloor(w):
    r=random.Random(81); S={}; q=.25; cols=('#ff3fa8','#2ff0ff','#ffd23c','#a45cff','#4affa0','#ff6a3c'); a,b=SP(w); b+=.45
    for x in range(-40,40):
        for y in range(-36,40):
            if abs(x+.5)>18 or abs(y+.5)>18: S[(x,y,-1)]='rwA' if (x//2+y//2)%2 else 'rwB'
    for x in range(-40,40):
        for z in range(0,40):
            d=math.hypot(x+.5,z-5); S[(x,-34,z)]='rwB' if d>22 or (x%6==0) else 'flo0'
            if d<23.4 and d>22: S[(x,-33,z)]='neoP'
    for sg in(-1,1):
        for y in range(-34,24):
            for z in range(40): S[(sg*30,y,z)]='neoV' if y%10==0 and z<30 else 'flo0' if y%10 in(1,9) else 'rwB'
    emit(w,S,q,(PX,0,0),near=nof,nm='club')
    for k in range(9):                                       # the floor: square rings that light up from the middle on every drum
        it=[(((i+.0)*.5,j*.5,-.045),(.46,.46,.10)) for i in range(-8,9) for j in range(-8,9) if max(abs(i),abs(j))==k]; c=cols[k%6]; m=plainmat('lf%d'%k,c,.35,.18); o=cubes(it,m,None,'lfl'); o.location=(PX,0,0); show(o,a,b if k>2 else 15.62); K=[(a,.35)]
        for t in DRUM: K+=[(t+k*.035,.45),(t+k*.035+.05,4.0),(t+k*.035+.34,.7)]
        emkey(m,sorted(K))
        if k<=2: anim(o,lambda t:((PX,0,ZB(t)),),13.6,15.6)
    n=22                                                       # equaliser: driven by the song itself
    for i in range(n):
        th=rad(205+(i+.5)/n*130); x,y=6.6*cos(th),1.0+6.6*sin(th); c=cols[i%4]; o=ns(cubes([((0,0,.5),(.40,.22,1))],plainmat('eq'+c,c,2.2),None,'eq')); o2=ns(cubes([((0,0,0),(.44,.26,.09))],plainmat('eqw','#ffffff',3),None,'eqc')); o.location=o2.location=(PX+x,y,.05); o.rotation_euler=o2.rotation_euler=(0,0,th+pi/2); show(o,a,b); show(o2,a,b); pk_=0; bi=int(abs(i-n/2+.5)*2)
        for f in range(int(a*FPS)-1,int(b*FPS)+2): v=.25+4.6*EQ[min(810,max(0,f))][min(23,bi)]**1.4; pk_=max(v,pk_-.22); g_=min(1,max(.01,sm(f/FPS,a+.1,a+.45)))*(1-.99*sm(f/FPS,b-.35,b)); o.scale[2]=v*g_; o.keyframe_insert('scale',index=2,frame=f); o2.location[2]=pk_*g_+.12; o2.keyframe_insert('location',index=2,frame=f)
    vs,fs,rn=ringmesh(SPH(.62,14),26); mb=[metal('mb0','#e8ecff',.12,.25),plainmat('mb1','#ffffff',4,fog=False),metal('mb2','#c0a0ff',.12,.5),metal('mb3','#ff9ad8',.12,.6)]; o=ns(meshob('ball',vs,fs,mb,[r.choice((0,0,0,1,2,3)) for _ in fs],False)); st=ns(cubes([((0,0,2.0),(.03,.03,2.8))],plainmat('crdk','#c89a50',.2),None,'crd')); st.parent=o; show(o,a,b); show(st,a,b); anim(o,lambda t:((PX,-1.9,3.95+3*max(0,t-13.75)**2),(0,0,140*t),min(1,max(.01,sm(t,a+.1,a+.4)))),a,b,True,True); halo(w,[((PX,-1.9,3.95),4.6)],'#ffffff',.35)
    spots(w,[((PX+x,-6.5,7.2),(PX+x*.2-1.5,.5,0),(PX+x*.4+2.0,-1.0,0),.55,c,s_) for x,c,s_ in((-4.6,'#ff3fa8',1.8),(-2.2,'#2ff0ff',1.35),(2.2,'#ffd23c',1.35),(4.6,'#a45cff',1.8))],.62); orbs(w,('#ffffff','#ff9ad8','#8af0ff','#ffe08a'),150,(PX-6,PX+6,-7.6,2.5,.2,7),.030,1.6,.0,5,.4,8101,3.4,5,1.2)
    comet(w,'#2ff0ff',170,1.7,2.4,2.0,(PX,-.2,.1),11.9,13.75,.9,.030,3,.8,.35); comet(w,'#ff3fa8',150,2.1,2.8,1.8,(PX,-.4,.1),12.0,13.75,-.8,.030,4,.8,.35)
    for t,c in((11.75,'#ff70c0'),(12.42,'#60e8ff'),(12.65,'#ffd060'),(13.35,'#b080ff')): flashlamp((PX+.4,1.6,3.4),c,[(t-.03,0),(t+.04,260),(t+.40,0)],1.0)
    for x,y,z,e_,c in((-1.8,2.4,2.4,60,'#ffb8e0'),(1.8,2.3,2.2,60,'#b8e8ff'),(-3.4,-3,3,140,'#ff50b0'),(3.4,-3,3,140,'#50c8ff')): lamp(w,(PX+x,y,z),c,e_,.9)
# ---------------------------------------------------------------- H. neon shaft: straight up through the night city
def shaft(w):
    r=random.Random(91); IT=[]; a,b=SP(w)
    for i in range(26):
        th=i/26*tau+r.uniform(-.08,.08); R=(9.5,15,22)[i%3]+r.uniform(-1,1); x,y=R*cos(th),R*sin(th)-1
        if y>5 and abs(x)<9: continue
        IT.append((x-2,y+2,-14,r.randint(4,6),r.randint(4,6),r.uniform(78,100),r.choice(('twA','twB','twC','twA')),r.choice(('#ff3fa8','#2ff0ff','#a45cff','#ffd23c'))))
    towers(w,IT,1.0,63); cols=('#ff3fa8','#2ff0ff','#ffd23c','#a45cff','#4affa0'); vs,fs,rn=ringmesh(CIRC(1,.020,6),40,True)
    for k in range(17): z=3.2+k*3.7; R=4.15+.4*sin(k*1.3); c=cols[k%5]; o=ns(meshob('hoop',vs,fs,plainmat('hoop'+c,c,5,fog=False))); o.location=(PX,-.2,z); on(o,w); anim(o,lambda t,z=z,k=k,R=R:((PX,-.2,z),(14*sin(t*2+k),14*cos(t*1.7+k),0),R*(1+.10*sin(t*13+k))),a,b,True,True)
    halo(w,[((PX+R*cos(th),-.2+R*sin(th),z),3.2) for k in range(17) for z in(3.2+k*3.7,) for R in(3,) for th in(3.6,5.6)],'#c070ff',.26)
    for i in range(24): th=r.uniform(pi*.95,tau*1.03); R=r.uniform(3.4,7); x,y=PX+R*cos(th),R*sin(th); t=a+r.uniform(-.3,1.2); trail([(x+.3*sin(k*.9+i),y+.3*cos(k*.7+i),-6+k*9) for k in range(9)],cols[i%5],max(a+HF,t),t+.5,.022,6,.3,(a,b))
    for i,(x,y,z,k) in enumerate(((-4.0,-3.4,9,'star'),(4.1,-3.6,17,'heart'),(-4.3,-3.0,26,'note'),(4.2,-3.4,35,'moon'),(-4.1,-3.4,45,'bolt'),(4.0,-3.2,54,'star'))): neonsign(w,SHP[k],(PX+x,y,z),1.2,cols[i%5],None,True,180)
    stars(w,240,(0,0,40),120,170,.6,93,3); puffs(w,[(PX+x,y,58,.9,i%5,0) for i,(x,y) in enumerate(((-9,-6),(8,-8),(0,-14),(-14,-16),(14,-15)))],('cldM','cldN','cldN'),em=.2)
    for z,c in((2,'#ff80d0'),(12,'#80e0ff'),(22,'#ffb0e0'),(32,'#c0a0ff'),(42,'#ffd090'),(52,'#a0c0ff')): lamp(w,(PX+1.8,2.6,z),c,130,1.0); lamp(w,(PX-1.8,2.6,z+5),c,130,1.0)
# ---------------------------------------------------------------- I, J. dream sky, by day and by night
def dreamsky(w,night):
    r=random.Random(101); a,b=SP(w); C3=('cldN','cldM','cldK') if night else ('cldP','cldB','cldV'); q=.5; S={}
    HC=lambda x,y:int(round(-1.6+2.0*nz(x,y,.11,3)+.9*nz(x,y,.27,8)+max(0,(abs(x+.5)-9)*.20)*(1 if y>-60 else 1.4)))
    for x in range(-56,56):
        for y in range(-120,16):
            if math.hypot(x,y)<3.2: h=-1
            else: h=HC(x,y); h=min(h,-1) if abs(x+.5)<6 and y>-9 else h
            c=C3[0] if nz(x,y,.13,11)>.12 else C3[1] if nz(x,y,.13,12)>-.05 else C3[2]; S[(x,y,h)]=c; S[(x,y,h-1)]=c; S[(x,y,h-2)]=c
    emit(w,S,q,(PX,0,0),near=nof,nm='cloud%d'%night)
    P_=[]; WK=('ivory','ivory','inkb') if not night else ('dlgB','dlgA','inkb')
    for i in range(34):                                      # a stair of piano keys that winds up into the sky
        th=-2.35-i*.20; R=3.5+i*.10; x,y,z=R*cos(th),R*sin(th)-1.2,.15+i*.24
        if y>.2: continue
        K_={}; put3(K_,-2,1,-6,5,0,1,'ivory' if not night else 'dlgB'); put3(K_,-2,1,5,5,0,1,'gldP'); [K_.__setitem__((a_,b_,2),'inkb') for a_ in(1,2) for b_ in range(-6,1)] if i%7 in(0,1,3,4,5) else None; P_.append((K_,.11,TR(PX+x,y,z)@RZ(th+pi/2)))
    for x,y,z,s_ in((-5.4,-9,1.4,.30),(6.4,-12,3.2,.36),(-9.5,-20,5.2,.6),(10.5,-26,7,.7)):
        I_={}
        for a_,b_ in cellround(8): 
            for k in range(int(6*(1-math.hypot(a_,b_)/8.5)**.7)+1): I_[(a_,b_,-k)]=C3[k%2+1] if k else C3[0]
        blossom(I_,0,0,1,12,6,('blos1','blos2','ivory','cherry_leaves') if not night else ('wist1','wist2','dlgB','cryc'),r,'dkbark',4); P_.append((I_,s_,TR(PX+x,y,z)))
    multiw('stair%d'%night,P_,w,.16 if not night else .30)
    J_=((-2.35,-2.6,3.1,.50,'#ff9ad8','#ffe0f4'),(1.95,-2.6,2.7,.55,'#9ac0ff','#ffffff'),(-3.6,-5.5,4.6,.95,'#c8a0ff','#fff0ff'),(3.9,-7.5,5.6,1.15,'#ffb0a0','#fff4d0'),(-7.5,-14,9,1.9,'#8ae0ff','#ffffff'),(7.5,-17,11,2.2,'#ff9ad0','#ffe8ff'))
    for i,(x,y,z,s_,c1,c2) in enumerate(J_): medusa(w,lambda t,x=x,y=y,z=z,i=i:(PX+x+.25*sin(t*.8+i),y+.2*cos(t*.7+i),z+.28*sin(t*2.3-.9*cos(t*2.3)*.3+i)+.10*(t-15.5)),s_,('#ff5ad0','#5a8aff','#a45cff','#ff8a5a','#2ff0ff','#ff5ab0')[i] if night else c1,c2,i+1,1.7 if night else 1.0)
    if night:
        glowball(w,'moonN',12,1.5,'#dfe8ff',2.6,(PX+17,-90,40),'y',None,'#a8b8ff'); halo(w,[((PX+17,-89,40),70)],'#8a9cff',.5,1.6,.04,near_=20); stars(w,420,(0,0,10),110,170,.55,103,3.5); aurora(w,[(-70,70,-105,16,40,'#4affc0','#6a7aff',3),(-50,60,-112,30,34,'#ff6ad8','#8a5aff',7)],1.0); shootstars(w,[(18.05,(PX-24,-70,50),(PX+6,-64,24),.22),(18.35,(PX+30,-80,56),(PX+2,-70,30),.22),(18.62,(PX-34,-80,44),(PX-4,-70,22),.22)]); orbs(w,('#8af0ff','#ff9ae8','#ffe08a'),130,(PX-6,PX+6,-13,2.0,0,6),.045,.7,.5,7,.5,1031,1.0,5,1.2)
    else:
        glowball(w,'sunI',12,2.0,'#fff4d8',2.0,(PX-20,-110,30),'y',None,'#ffd8a8'); halo(w,[((PX-20,-108,30),110)],'#ffe0b8',.5,1.7,.03,near_=20); puffs(w,[(PX-48,-100,36,2.0,1,1.5),(PX+40,-104,44,2.2,2,-1.4),(PX+4,-110,60,2.0,3,1),(PX-20,-60,16,1.0,4,1),(PX+24,-58,12,1.0,0,-1)],('white','cldP','cldB'),em=.4); fall(w,('#ffffff','#ffd0ec','#fff0b8'),260,(PX-5,PX+5,-10,2.6,0,7),(.3,.1,-.5),.085,.7,2.0,'petal',.6,1011,1.6); orbs(w,('#fff0b0','#ffd0f0'),90,(PX-5,PX+5,-9,1.8,.2,5),.035,.7,.3,7,.45,1012,1.0,4,1.2)
        rays(w,(PX-4,-12,12),[((PX-9+k*2.4,-20,15),(PX-2+k*2.2,-10,0),1.2) for k in range(4)],'#fff4d0',.8,.12,15.4)
    for x,y,z,e_,c in((-1.7,2.6,2.6,80,'#ffe4f4' if not night else '#a8c0ff'),(1.7,2.5,2.4,75,'#e8ecff' if not night else '#e0a0ff')): lamp(w,(PX+x,y,z),c,e_,.9)
# ---------------------------------------------------------------- K. the flower heart
STARC='#ffc02a'
def flowerheart(w,tb):
    r=random.Random(111); S={}; q=.5
    for x in range(-50,50):
        for y in range(-80,14):
            h=max(0,int((abs(x+.5)-8)*.18+1.6*nz(x,y,.1,4)+.06*max(0,-y-20))); S[(x,y,h-1)]=r.choice(('mdA','mdB','mdA','sunny')); S[(x,y,h-2)]='dirt'
            if abs(x+.5)>3 and r.random()<.34: S[(x,y,h)]=r.choice(('tall_grass','poppy','cornflower','daisy','tulip','lavender','dandelion'))
    emit(w,S,q,(PX,0,0),near=nof,nm='garden'); P_=[]; BL=('blos1','blos2','blos3','cherry_leaves')
    for x,y,s_,k in((-5.4,-7,.24,0),(5.8,-8.5,.26,1),(-9,-16,.36,1),(9.5,-19,.4,0),(-3.4,-22,.34,0),(3.8,-25,.36,1)): T_={}; blossom(T_,0,0,0,17,9,BL if k else ('wist1','wist2','blos1','ivory'),r,'dkbark',6); P_.append((T_,s_,TR(PX+x,y,0)))
    multiw('gtrees',P_,w,.16); RC=V3((PX+.02,-1.05,1.62)); F_c=('pink','rose','gold','white','violet','fire','blue','mint'); IT=[]
    for k in range(13): th=k/13*tau+.2; IT.append(((RC.x+1.30*cos(th),RC.y-.10*(k%2),RC.z+1.52*sin(th)),(.066,.052,.060)[k%3],F_c[(k*3)%8],tb+.10+.055*k,1.0))
    for k in range(9): th=k/9*tau+.5; IT.append(((RC.x+2.15*cos(th),RC.y-.75,RC.z+2.35*sin(th)),.098,F_c[(k*5+2)%8],tb+.42+.06*k,1.0))
    blooms(w,IT,96,.1,.34); IT2=[]
    for k in range(22): sg=1 if k%2 else -1; IT2.append(((PX+sg*r.uniform(1.1,4.2),-r.uniform(.2,7),r.uniform(.3,.8)),r.uniform(.05,.09),F_c[k%8],tb+.1+.03*k,1.0))
    blooms(w,IT2,34,.5,.30); STEM(w,IT2,.02); H_={(a_,0,b_):'gldP' for a_,b_ in cellround(33) if math.hypot(a_,b_)>31.8}; o=noshadow(solo(H_,.048,(-.024,)*3,.5,'hoopF',*SP(w))); e=empty('hoopF'); kid(o,e); e.scale=(1.0,1,1.16); e.location=RC-V3((0,.12,0))
    glowball(w,'sunK',11,2.2,'#fff0c0',2.0,(PX+4,-140,36),'y',None,'#ffd080'); halo(w,[((PX+4,-138,36),130)],'#ffdc98',.5,1.7,.03,near_=20); halo(w,[(tuple(RC+V3((0,-.5,0))),5.2)],'#ffd8a0',.35,1.7,.08); puffs(w,[(PX-52,-130,34,2.2,1,1.2),(PX+48,-134,44,2.3,2,-1),(PX-20,-136,64,2.0,3,1)],('white','cldP','puffc'),em=.35)
    fall(w,('#ffc4dc','#ffffff','#ff9dc3','#ffe0a0'),300,(PX-4,PX+4,-9,2.6,.1,6),(.45,.2,-.62),.085,.6,2.4,'petal',.45,1111,1.5); butterflies(w,(('#ffb03a','#fff0b0'),('#7ac8ff','#f0faff'),('#ff8ac0','#fff0fa')),18,(PX-2.6,PX+2.6,-5,-1.2,.6,3.4),.15,507,1.1,1.5); orbs(w,('#fff0b0','#ffd0e0'),70,(PX-3,PX+3,-6,1.4,.3,3.8),.028,.6,.2,7,.45,1112,1.0,4,1.0)
    for x,y,z,e_,c in((-1.5,2.6,2.4,75,'#ffe8d0'),(1.5,2.5,2.0,75,'#ffd8e4'),(0,-2.4,2.8,60,'#ffd890')): lamp(w,(PX+x,y,z),c,e_,.9)
# ---------------------------------------------------------------- L. the runway
def runwayset(w):
    r=random.Random(121); S={}; q=.25; a,b=SP(w); Yb=-58
    for y in range(Yb,40):
        for x in range(-7,7): S[(x,y,1)]='rwA' if (x//2+y//4)%2 else 'rwB'; S[(x,y,0)]='flo0'
        for x in range(-36,36):
            if abs(x+.5)>7: S[(x,y,-1)]='rwA' if (x//3+y//3)%2 else 'flo0'
        for sg in(-1,1):
            for z in range(0,40): S[(sg*26,y,z)]='rwS' if z%8<6 and y%12<10 and z>8 else 'rwB'
    for x in range(-26,27):
        for z in range(0,44):
            d=math.hypot(x+.5,z-12); S[(x,Yb,z)]='rwS' if d>21 else 'rwB'
            for k,c in((19,'neoP'),(16,'neoY'),(13,'neoC')):
                if k<=d<k+1: S[(x,Yb+3+(19-k)//3*4,z)]=c
    emit(w,S,q,(PX,0,0),near=nof,nm='run')
    cols=('#ffffff','#ff6ac0','#ffe08a')
    for k in range(10):                                      # light that runs along the edge of the walk, towards the lens
        m=plainmat('rl%d'%k,('#ff8ad0','#ffffff')[k%2],1.0,fog=False); o=ns(cubes([((sg*1.78,-14.4+(j*10+k)*.5,.50+.02),(.07,.42,.05)) for sg in(-1,1) for j in range(5)],m,None,'rlight')); o.location=(PX,0,0); on(o,w); K=[]; t=a-.3+k*.045
        while t<b+.2: K+=[(t,.6),(t+.03,9),(t+.22,.6)]; t+=.4495
        emkey(m,K)
    it=[]
    for sg in(-1,1):
        for row in range(4):
            for y in np.arange(-13.5,3.2,.92): 
                if sg<0 and row==0 and -.9<y<1.4: continue
                it.append((PX+sg*(2.55+row*.85+r.uniform(-.08,.08)),y+r.uniform(-.12,.12),.02+row*.30,(-90 if sg<0 else 90)+180+r.uniform(-16,16)+(0),1))
    smallcrowd(w,it,r); ST_={}; [put3(ST_,0,1,-60,16,0,k*3+1,'rwB') for k in range(0)]; multiw('steps',[({(x,y,z):'rwB' for x in range(0,3) for y in range(-56,14) for z in range(0,k+1)},.28,TR(PX+sg*(3.1+k*.85)-(0 if sg>0 else .28*2),0,-.1)) for sg in(-1,1) for k in range(1,4)],w,.05)
    g=NT('flash'+w.name); ce=g.at('c','FLOAT_VECTOR'); rr=g.sep(g.at('r','FLOAT_VECTOR')); u=g.m('FRACT',g.add(g.mul(g.T,g.add(.55,g.mul(rr[1],.7))),rr[0])); k=g.m('POWER',g.m('SUBTRACT',1,g.clamp(g.mul(u,7))),1.5); G_=g.end(_face(g,ce,g.mul(k,g.ramp(g.v('DISTANCE',ce,g.cam),.9,1.8)))); F_i=[]
    for x,y,z,_,_ in it:
        if r.random()<.62: s_=r.uniform(.5,1.0); F_i.append(((x-.35*(1 if x>PX else -1),y,z+1.12),(r.random(),r.random(),0),[([(-s_*p*.5,-s_*v*.5,0),(s_*p*.5,-s_*v*.5,0),(s_*p*.5,s_*v*.5,0),(-s_*p*.5,s_*v*.5,0)],0) for p,v in((1,.05),(.05,1),(.22,.22),(.55,.035))]))
    mod(fxmesh('flash',F_i,[plainmat('flsh','#ffffff',14,fog=False)],w),G_)
    spots(w,[((PX+x,y,8.6),(PX-x*.1-.6,y+3.5,.5),(PX+x*.1+.6,y+1.5,.5),.7,c,s_) for x,y,c,s_ in((-4.4,-4,'#ff8ad8',1.6),(4.4,-5,'#8ad8ff',1.4),(-4.4,-10,'#ffe0a0',1.8),(4.4,-11,'#c89aff',1.5),(0,-7,'#ffffff',2.0))],.5)
    bulbtext(w,MARK,(PX,-13.35,9.1),.25,'#ffd878'); halo(w,[((PX,-13.2,9.1),8)],'#ffb860',.45); fall(w,('#ffd86a','#ff8ac0','#ffffff','#8ae0ff'),340,(PX-4,PX+4,-12,2.6,0,8),(.1,.1,-1.5),.05,.3,6,'box',1.0,1211,1.3)
    for x,y,z,e_,c in((-1.6,2.6,2.9,70,'#ffe8dc'),(1.6,2.5,2.6,70,'#ffdcec'),(0,-4,4.5,170,'#ff9ad8'),(0,-9,4.5,190,'#9ab8ff'),(-2.8,-1,3.0,70,'#ffb0d8'),(2.8,-1,3.0,70,'#a8d0ff')): lamp(w,(PX+x,y,z),c,e_,.9)
