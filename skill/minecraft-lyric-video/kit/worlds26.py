# ================= worlds26.py: sets for We Don't Talk Anymore: loft flat in the rain, neon street, sunset pier, clock hall, snowy station, flower meadow. New: smooth things between the blocks (gears, light trails, neon fish, running rain drops, rings on puddles) =================
SHINY|={'dlgA','dlgB','dlgC','parq'}
GLOWB.update({**{k:2.6 for k in('neoP','neoC','neoY','neoV','neoG','neoR')},'neoW':2.0,'twA':1.15,'twB':1.15,'twC':1.15,'twD':1.0,'twE':.8,'vlvA':.10,'vlvB':.10,'vlvC':.14,'vlvD':.14,'dlgA':.42,'dlgB':.62,'dlgC':.60,'trnA':.10,'trnB':.10,'trnG':.22,'trnW':.42,'mdA':.08,'mdB':.12,'brkN':.07})
# ---------------------------------------------------------------- tools
def metal(nm,c,rough=.26,em=.05,fog=True):
    m=bpy.data.materials.get('met'+nm)
    if m: return m
    m=plainmat('met'+nm,c,em,rough,fog); p=[q for q in m.node_tree.nodes if q.type=='BSDF_PRINCIPLED'][0]; p.inputs['Metallic'].default_value=.86; return m
def rawmesh(nm,vs,fs,mat):
    me=bpy.data.meshes.new(nm); me.from_pydata([tuple(v) for v in vs],[],fs); me.materials.append(mat); return link(bpy.data.objects.new(nm,me))
def boxv(vs,fs,c,s,M=None):
    n=len(vs)
    for a,b,e in ((-1,-1,-1),(1,-1,-1),(1,1,-1),(-1,1,-1),(-1,-1,1),(1,-1,1),(1,1,1),(-1,1,1)): v=V3((c[0]+a*s[0]/2,c[1]+b*s[1]/2,c[2]+e*s[2]/2)); vs.append(M@v if M else v)
    fs+=[tuple(n+i for i in f) for f in ((3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7))]
def gearO(R,n,mat,th=.18,rim=.24,sp=5,hub=.24):
    """smooth toothed wheel in the x-z plane, middle at 0"""
    vs,fs=[],[]; td=R*2.0/n*1.15; O_=[]; ri=R*(1-rim)
    for i in range(n):
        for a,r_ in ((0,R-td),(.20,R-td),(.30,R),(.62,R),(.72,R-td)): O_.append(((i+a)/n*tau,r_))
    m=len(O_)
    for y in(-th/2,th/2):
        for a,r_ in O_: vs.append(V3((r_*cos(a),y,r_*sin(a))))
        for a,_ in O_: vs.append(V3((ri*cos(a),y,ri*sin(a))))
    for i in range(m):
        j=(i+1)%m; fs+=[(i,j,m+j,m+i),(2*m+j,2*m+i,3*m+i,3*m+j),(j,i,2*m+i,2*m+j),(m+i,m+j,3*m+j,3*m+i)]
    k=28; rh=R*hub; b=len(vs)
    for y in(-th*.8,th*.8): vs+=[V3((rh*cos(i/k*tau),y,rh*sin(i/k*tau))) for i in range(k)]
    fs+=[tuple(b+i for i in range(k)),tuple(b+2*k-1-i for i in range(k))]+[(b+(i+1)%k,b+i,b+k+i,b+k+(i+1)%k) for i in range(k)]
    for i in range(sp): boxv(vs,fs,((rh*.8+ri*1.02)/2,0,0),(ri*1.04-rh*.8,th*.6,R*.13),Matrix.Rotation(i/sp*tau,3,'Y'))
    return rawmesh('gearO',vs,fs,mat)
def spin(o,fn,t0,t1,ax='Y',step=1):
    """turns an object about one of its own lines: fn(t) in radians"""
    i='XYZ'.index(ax)
    for f in range(int(t0*FPS)-1,int(t1*FPS)+2,step): o.rotation_euler[i]=fn(f/FPS); o.keyframe_insert('rotation_euler',index=i,frame=f)
def trail(pts,c,t0,t1,th=.022,em=7,tail=.45,show_=None):
    """a ribbon of light that shoots along a smooth line: head goes from start to end in t0..t1, the tail follows"""
    cu=bpy.data.curves.new('trail','CURVE'); cu.dimensions='3D'; cu.bevel_depth=th; cu.bevel_resolution=2; sp=cu.splines.new('NURBS'); sp.points.add(len(pts)-1); sp.use_endpoint_u=True; sp.order_u=4; sp.resolution_u=6
    for p,q in zip(sp.points,pts): p.co=(*q,1)
    n=len(pts)
    for i,p in enumerate(sp.points): p.radius=.35+.65*sin(pi*min(1,max(0,i/(n-1))))
    cu.materials.append(plainmat('trl'+c+str(em),c,em,fog=False)); o=link(bpy.data.objects.new('trail',cu)); o.visible_shadow=False; a,b=show_ or (t0,t1+tail); show(o,t0,min(b,t1+tail))
    for t,v in((t0,0),(t1,1)): cu.bevel_factor_end=v; cu.keyframe_insert('bevel_factor_end',frame=t*FPS)
    for t,v in((t0+tail*.5,0),(t1+tail,1)): cu.bevel_factor_start=v; cu.keyframe_insert('bevel_factor_start',frame=t*FPS)
    return o
def rainfx(w,n,box_,v=11,ln=.42,th=.007,c='#bcd4ff',em=.9,seed=1,near_=.9,slant=.10):
    """long thin rain drops, always falling"""
    rr=random.Random(seed); x0,x1,y0,y1,z0,z1=box_; g=NT('rain%s%d'%(w.name,seed)); c_=g.sep(g.at('c','FLOAT_VECTOR')); r=g.sep(g.at('r','FLOAT_VECTOR')); H=z1-z0; q=g.m('FLOORED_MODULO',g.add(g.m('SUBTRACT',c_[2],z0),g.mul(g.mul(g.T,-v),g.add(.8,g.mul(r[0],.4)))),H); ce=g.xyz(g.add(c_[0],g.mul(q,slant)),c_[1],g.add(z0,q)); sc=g.mul(g.life(w),g.ramp(g.v('DISTANCE',ce,g.cam),near_*.5,near_)); l=g.sep(g.P); G_=g.end(g.v('ADD',ce,g.v('SCALE',g.xyz(g.add(l[0],g.mul(l[2],slant)),l[1],l[2]),sc)))
    it=[((rr.uniform(x0,x1),rr.uniform(y0,y1),rr.uniform(z0,z1)),(rr.random(),rr.random(),rr.random()),boxq(th*rr.uniform(.8,1.5),ln*rr.uniform(.7,1.3))) for _ in range(n)]
    return mod(fxmesh('rain',it,[plainmat('rain'+c+str(em),c,em)],w),G_)
def panedrops(w,n,x0,x1,z0,z1,y,seed=1):
    """drops that sit on the glass and then run down it"""
    rr=random.Random(seed); g=NT('pane%s%d'%(w.name,seed)); c=g.sep(g.at('c','FLOAT_VECTOR')); r=g.sep(g.at('r','FLOAT_VECTOR')); H=z1-z0; u=g.m('FRACT',g.add(g.mul(g.T,g.add(.10,g.mul(r[0],.28))),r[1])); st=g.add(u,g.mul(.05,g.sin(g.mul(u,38)))); z=g.add(z0,g.m('FLOORED_MODULO',g.m('SUBTRACT',c[2],g.add(z0,g.mul(st,H))),H)); x=g.add(c[0],g.mul(.03,g.sin(g.add(g.mul(z,9),g.mul(r[2],6))))); G_=g.end(g.v('ADD',g.xyz(x,c[1],z),g.v('SCALE',g.P,g.life(w)))); it=[]
    for i in range(n):
        s_=rr.choice((.008,.011,.014,.019)); q=boxq(s_,s_*1.5); t_=[([(a*.45,b*.4,e+s_*2.1) for a,b,e in p],m) for p,m in boxq(s_,s_*3.0)]; it.append(((rr.uniform(x0,x1),y+rr.uniform(0,.02),rr.uniform(z0,z1)),(rr.random(),rr.random(),rr.random()),q+(t_ if s_>.012 else [])))
    return mod(fxmesh('pane',it,[plainmat('drop','#b8d0ff',.55,.05)],w),G_)
def rings(w,n,box_,z,c='#a8d8ff',R=.34,em=1.3,seed=3,rate=1.5):
    """rings that open on wet ground where a drop falls"""
    rr=random.Random(seed); x0,x1,y0,y1=box_; g=NT('ring%s%d'%(w.name,seed)); ce=g.at('c','FLOAT_VECTOR'); r=g.sep(g.at('r','FLOAT_VECTOR')); u=g.m('FRACT',g.add(g.mul(g.T,rate),r[0])); l=g.sep(g.P); ra=g.add(g.mul(g.mul(u,R),g.add(.6,g.mul(r[1],.8))),g.mul(l[2],g.mul(.012,g.m('SUBTRACT',1,u)))); G_=g.end(g.v('ADD',ce,g.v('SCALE',g.xyz(g.mul(l[0],ra),g.mul(l[1],ra),0),g.life(w)))); it=[]
    for _ in range(n):
        q=[]
        for i in range(14):
            a,b=i/14*tau,(i+1)/14*tau; q.append(([(cos(a),sin(a),-1),(cos(a),sin(a),1),(cos(b),sin(b),1),(cos(b),sin(b),-1)],0))
        it.append(((rr.uniform(x0,x1),rr.uniform(y0,y1),z),(rr.random(),rr.random(),0),q))
    return mod(fxmesh('ring',it,[plainmat('ring'+c,c,em)],w),G_)
def glints(w,n,box_,z,c='#fff0b0',size=.16,em=6,seed=4):
    """sun sparkles on the water: small lights that wink"""
    rr=random.Random(seed); x0,x1,y0,y1=box_; g=NT('gli%s%d'%(w.name,seed)); ce=g.at('c','FLOAT_VECTOR'); r=g.sep(g.at('r','FLOAT_VECTOR')); k=g.m('POWER',g.m('MAXIMUM',g.sin(g.add(g.mul(g.T,g.add(2.5,g.mul(r[1],3))),g.mul(r[0],tau))),0),5); G_=g.end(_face(g,ce,g.mul(k,g.life(w)))); it=[]
    for _ in range(n):
        y=rr.uniform(y0,y1); s_=size*(.6+abs(y)/22)*rr.uniform(.6,1.4); q=[([(-s_*a,-s_*b,0),(s_*a,-s_*b,0),(s_*a,s_*b,0),(-s_*a,s_*b,0)],0) for a,b in((1,.16),(.16,1),(.34,.34))]; it.append(((rr.uniform(x0,x1)*(.35+.65*min(1,abs(y)/60)),y,z+rr.uniform(0,.3)),(rr.random(),rr.random(),0),q))
    return mod(fxmesh('glint',it,[plainmat('glint'+c,c,em,fog=False)],w),G_)
def koi(w,P,t0,t1,c1,c2,size=1.0,seed=1,em=2.6):
    """a fish of light that swims in the air: glowing edges, fins and spots. Nose to -y"""
    rr=random.Random(seed); it=[[],[],[]]; q=.055*size; W_=lambda v:.20*size*max(0,sin(pi*min(1,max(0,(v+1.05)/2.0))**.72))**.8; n=int(2.0*size/q)
    for i in range(n):
        y=-1.0*size+i*q; h=W_(y/size); k=max(1,int(h/q))
        for a in range(-k,k+1):
            for b in(-1,0,1):
                if abs(a)<k and b==0: continue
                e=abs(a)==k; zz=b*h*.62*math.sqrt(max(0,1-(a/(k+.4))**2)); m=1 if e or (nz(i,a,.23,seed)>.12) else 0; it[m if not(i<3) else 1].append(((a*q,y,zz),(q*1.02,q*1.02,q*.8)))
    for sg in(-1,1):
        for i in range(9):
            for j in range(9-i): it[2].append(((sg*(W_(-.45)+(i+.3)*q),(-.45*size)+(i*.75+j)*q,-.04*size-i*q*.25),(q,q,q*.3)))
        for i in range(15):
            for j in range(3+i//3): it[2].append(((sg*(j+i*.42)*q*.75,1.0*size+i*q*.95,0),(q,q,q*.4)))
    for i in range(16): [it[2].append(((0,-.45*size+i*q,.16*size+j*q),(q*.4,q,q))) for j in range(int(4.5*sin((i+1)/17*pi)+1))]
    e=empty('koi'); g=NT('koi%s%d'%(w.name,seed)); l=g.sep(g.P); s_=g.add(l[1],1.0*size); G_=g.end(g.xyz(g.add(l[0],g.mul(g.mul(s_,.17),g.sin(g.add(g.mul(l[1],-2.7/size),g.mul(g.T,7.5))))),l[1],g.add(l[2],g.mul(.03,g.sin(g.add(g.mul(l[0],6),g.mul(g.T,6)))))))
    for k,(c,m_) in enumerate(((c1,em*.32),(c1,em),(c2,em))):
        if it[k]: o=cubes(it[k],plainmat('koi'+c+str(round(m_,2)),c,m_,fog=False),None,'koi'); o.visible_shadow=False; mod(o,G_); o.parent=e; show(o,t0,t1)
    flypath(e,P,t0,t1); movehalo(w,P,2.3*size,c1,.30,t0,t1,nm='kh'); return e
def phonepic(loc,rz,H,ex,t0,t1,ex2=None,mixt=None):
    """the picture on a phone that lies on a table: H high, 9:16, its top points to -y (turned by rz)"""
    W_=H*9/16; u=(9/16)/(4/3)/2; me=bpy.data.meshes.new('phs'); me.from_pydata([(W_/2,H/2,0),(-W_/2,H/2,0),(-W_/2,-H/2,0),(W_/2,-H/2,0)],[],[(0,3,2,1)]); q=me.uv_layers.new(); q.data.foreach_set('uv',[.5-u,0,.5-u,1,.5+u,1,.5+u,0]); mt=picmat('phs',ex)
    if ex2 and os.path.exists(ex2):
        nt=mt.node_tree; em=[z for z in nt.nodes if z.type=='EMISSION'][0]; i1=[z for z in nt.nodes if z.type=='TEX_IMAGE'][0]; i2=nt.nodes.new('ShaderNodeTexImage'); i2.image=bpy.data.images.load(ex2); i2.extension='EXTEND'; mx=nt.nodes.new('ShaderNodeMix'); mx.data_type='RGBA'; nt.links.new(i1.outputs[0],mx.inputs[6]); nt.links.new(i2.outputs[0],mx.inputs[7]); nt.links.new(mx.outputs[2],em.inputs[0])
        for k,v in((mixt[0],0),(mixt[1],1)): mx.inputs[0].default_value=v; mx.inputs[0].keyframe_insert('default_value',frame=k*FPS)
    me.materials.append(mt); o=link(bpy.data.objects.new('phs',me)); o.location=loc; o.rotation_euler=(rz.to_euler() if hasattr(rz,'to_euler') else (0,0,rad(rz))); o.visible_shadow=False; show(o,t0,t1); return o
def cords(w,pts,top,c='#c8a060',em=.25,th=.014): return threads(w,[((x,y,top),z) for x,y,z in pts],c,em,th)
def neonsign(w,shape,loc,s_,c,c2=None,flick=None,rz=0):
    """sign made of light tubes. shape: lines of (x,z) points"""
    e=empty('nsg'); e.location=loc; e.rotation_euler=(0,0,rad(rz)); a,b=SP(w); r=random.Random(int(loc[0]*50+loc[2]*9))
    for i,L in enumerate(shape):
        cu=bpy.data.curves.new('nsg','CURVE'); cu.dimensions='3D'; cu.bevel_depth=.028; cu.bevel_resolution=1; sp=cu.splines.new('POLY'); sp.points.add(len(L)-1)
        for p,q in zip(sp.points,L): p.co=(q[0]*s_,0,q[1]*s_,1)
        cl=(c2 or c) if i%2 else c; cu.materials.append(plainmat('neon'+cl,cl,5,fog=False)); o=link(bpy.data.objects.new('nsg',cu)); o.parent=e; o.visible_shadow=False; show(o,a,b)
        t=a+r.uniform(.05,.5)
        while flick and t<b-.1:
            for q,h in((t,True),(t+.035,False)): o.hide_render=o.hide_viewport=h; o.keyframe_insert('hide_render',frame=q*FPS); o.keyframe_insert('hide_viewport',frame=q*FPS)
            t+=r.uniform(.12,.8)
    halo(w,[(tuple(loc),3.4*s_)],c,.34); return e
ARC=lambda x,z,r,a,b,n=14:[(x+r*cos(rad(a+(b-a)*i/n)),z+r*sin(rad(a+(b-a)*i/n))) for i in range(n+1)]
SHP=dict(bowl=[ARC(0,.1,.9,180,360)+[(-.9,.1)],[(-.3,.3),(-.45,.65),(-.25,.95)],[(.15,.3),(0,.65),(.2,.95)],[(.45,.1),(1.05,.95)]],heart=[[(0,-.8),(-.8,.05),(-.85,.45),(-.5,.75),(-.15,.65),(0,.35),(.15,.65),(.5,.75),(.85,.45),(.8,.05),(0,-.8)]],star=[[(math.sin(i*tau/5*2)*.95,math.cos(i*tau/5*2)*.95) for i in range(6)]],moon=[ARC(0,0,.9,60,300,18)+ARC(.45,0,.78,270,90,12)[1:]+[(.45,.78)]],glass=[[(-.7,.8),(.7,.8),(0,-.05),(-.7,.8)],[(0,-.05),(0,-.8),(-.4,-.8),(.4,-.8)],ARC(.45,.95,.18,0,360)],
 fish=[ARC(0,-.35,.95,35,145)+ARC(0,.72,.95,215,325),[(.75,.18),(1.25,.6),(1.25,-.25),(.75,.18)],ARC(-.42,.3,.09,0,360,8)],arrow=[[(-.2,.95),(.2,.95),(.2,-.1),(.55,-.1),(0,-.8),(-.55,-.1),(-.2,-.1),(-.2,.95)]],note=[[(-.35,-.55),(-.35,.75),(.55,.95),(.55,-.35)],ARC(-.6,-.55,.25,0,360,10),ARC(.3,-.35,.25,0,360,10)],bolt=[[(.2,.95),(-.5,0),(0,0),(-.2,-.95),(.5,.12),(0,.12),(.2,.95)]])
def towers(w,items,cell=1.0,seed=5):
    """far tall houses of small lit windows with neon edges and roof lamps: (x,y,z0,w,d,h,skin,neon)"""
    r=random.Random(seed); S={}; red=[]
    for x,y,z0,a,b,h,k,ne in items:
        x,y=int(x/cell),int(y/cell)
        for i in range(a):
            for j in range(b):
                for z in range(int(z0/cell),int((z0+h)/cell)):
                    if i in(0,a-1) or j in(0,b-1) or z==int((z0+h)/cell)-1: S[(x+i,y-j,z)]=k if r.random()>.05 else 'twE'
        zt=int((z0+h)/cell); [S.__setitem__((x+i,y-j,zt),'twE') for i in range(1,a-1) for j in range(1,b-1)]
        if ne: neonbar(w,[(x*cell-.05+PX,y*cell+cell+.05,z0),(x*cell-.05+PX,y*cell+cell+.05,zt*cell),((x+a)*cell+.05+PX,y*cell+cell+.05,zt*cell),((x+a)*cell+.05+PX,y*cell+cell+.05,z0)],ne,.16,3.4)
        for q in range(3): S[(x+a//2,y-b//2,zt+q)]='inkb'
        red.append((((x+a//2+.5)*cell+PX,(y-b//2+.5)*cell,(zt+3.4)*cell),2.6))
    emit(w,S,cell,(PX,0,0),near=nof,nm='tower%d'%seed); bulbs(w,[p for p,_ in red],'#ff4a4a',.34,2.6,.5,5)
# ---------------------------------------------------------------- A. his flat
PHH=.236; PHA=14; PHB=14; PHM=Matrix.Rotation(rad(PHA),3,'Z')@Matrix.Rotation(rad(-PHB),3,'X'); PHN=PHM@V3((0,0,1)); PHZ=.398+.118*sin(rad(PHB)); PHL=V3((PX+.02,.96,PHZ))
def flat(w):
    r=random.Random(3); S={}; q=.125; Yw=-2.6; X=34; ZT=56; hw=20; arch=lambda a:43-(0 if abs(a+.5)<8 else int((abs(a+.5)-8)**1.7*.30))
    for x in range(-X,X+1):
        for z in range(0,ZT):
            win=abs(x+.5)<hw and 5<=z<arch(x)
            if not win: 
                ed=abs(x+.5)<hw+2 and 3<=z<arch(max(-hw,min(hw-1,x)))+2
                for d in(0,1): S[(x,-21-d,z)]='walnd' if ed else 'waln' if z<3 else 'brkN'
                if ed and z==4: [S.__setitem__((x,-20+d,4),'waln') for d in range(3)]
            elif (x+20)%8==0 or (z-5)%10==0: S[(x,-22,z)]='inkb'
    paving(w,-9,9,-6,10,lambda x,y:'parq',base='waln') if False else None
    for x in range(-X,X+1):
        for y in range(-22,46): S[(x,y,-1)]='parq'
    for z in range(0,ZT):
        for y in range(-20,46):
            for sg in(-1,1): S[(sg*X,y,z)]='waln' if z<8 or z%16==0 or y%12==0 else 'plswin' if False else 'navy_wool' if z<9 else 'brkN'
    emit(w,S,q,(PX,0,0),near=nof,nm='room')
    # sofa
    Q={}; put3(Q,-12,11,-9,3,1,2,'vlvB'); put3(Q,-11,-1,-6,4,3,4,'vlvA'); put3(Q,0,10,-6,4,3,4,'vlvA'); put3(Q,-12,11,-10,-7,3,11,'vlvA'); [Q.__setitem__((x,-7,z),'vlvB') for x in range(-12,12) for z in range(5,11) if (x+z)%3==0]
    for sg in(-13,12): put3(Q,sg-(sg<0),sg+(sg>0),-10,4,1,7,'vlvA'); put3(Q,sg-(sg<0),sg+(sg>0),4,4,2,6,'vlvB')
    for a in(-13,13):
        for b in(-9,3): Q[(a,b,0)]='gilt'
    put3(Q,-10,-6,-6,-5,5,9,'vlvC'); put3(Q,6,10,-6,-5,5,9,'vlvD'); put3(Q,3,6,-5,-4,5,8,'ivory')
    multiw('sofa',[(Q,.072,TR(PX,-.06,0)),(kilimS(33,23,'vlvD','ivory'),.105,TR(PX,1.95,.012)@RX(-pi/2))],w,.05)
    # table, phone, mug, books
    TB_={}; put3(TB_,-13,13,-6,6,8,8,'waln'); [TB_.__setitem__((a,b,8),'walnd') for a in range(-13,14) for b in(-6,6)]; [TB_.__setitem__((a,b,z),'gilt') for a in(-11,11) for b in(-5,5) for z in range(8)]
    MU={(a,b,z):'curt' if z not in(1,) else 'ivory' for a,b in cellround(2.4) for z in range(5) if math.hypot(a,b)>1.4 or z==0}; [MU.__setitem__((a,b,3),'waln') for a,b in cellround(1.4)]; [MU.__setitem__((3+a,0,b),'curt') for a,b in((0,1),(1,1),(1,2),(1,3),(0,3))]
    multiw('table',[(TB_,.042,TR(PX,.98,.003)),(MU,.022,TR(PX-.40,.92,.381)),(bookS('navy_wool',7,3,2),.018,TR(PX+.02,.96,.382)@RZ(rad(PHA))@TR(0,-.085,0)),(bookS('dor1',9,13,3),.024,TR(PX+.42,.94,.381)@RZ(.3)),(bookS('teal_wool',8,12,3),.022,TR(PX+.41,.95,.48)@RZ(-.2))],w,.06)
    fall(w,('#ffffff','#e8ecff'),14,(PX-.44,PX-.36,.88,.96,.50,1.15),(0,0,.32),.045,.03,.6,'orb',.22,2601,.35)
    B_K={}; put3(B_K,-3,2,-6,5,0,0,'inkb'); cubes([((PHL.x,PHL.y,PHZ-.008),(.001,.001,.001))],plainmat('zz','#000000'),w,'zz')
    e=empty('phone'); e.location=(PHL.x,PHL.y,PHZ); e.rotation_euler=PHM.to_euler(); it=[((0,0,-.007),(.150,.254,.011)),((.0755,.03,-.006),(.004,.05,.007))]; o=cubes(it,metal('phone','#22242e',.3,.03),None,'phoneb'); o.parent=e; show(o,*SP(w))
    # lamps, plants, shelf, pictures on both sides
    LP={(a,b,0):'gilt' for a,b in cellround(3)}; [LP.__setitem__((0,0,z),'gilt') for z in range(1,26)]; [LP.__setitem__((a,b,z),'lampbox') for z in range(26,33) for a,b in cellround(5.2-(z-26)*.38)]
    PL_={(a,b,z):'terracotta' if z<5 else 'dkbark' for a,b in cellround(3.4) for z in range(6)}
    for i in range(46):
        a=r.uniform(0,tau); L=r.uniform(8,17); [PL_.__setitem__((int(cos(a)*k*.62),int(sin(a)*k*.62),6+int(k*1.1-(k*k)*.030)),r.choice(('oak_leaves','lime_leaves','dark_leaves'))) for k in range(int(L))]
    SH_={}
    for z in(0,14,28,42,56): put3(SH_,-13,13,-4,4,z,z,'waln')
    for a in(-14,14): put3(SH_,a,a,-4,4,0,56,'walnd')
    put3(SH_,-13,13,-5,-5,0,56,'walnd')
    for z in(1,15,29,43):
        x=-13
        while x<11:
            k=r.random()
            if k<.72: h=r.randint(7,11); t_=r.choice((1,1,2)); put3(SH_,x,x+t_-1,-3,3,z,z+h,r.choice(('dor1','teal_wool','mari','curt','ivory','navy_wool','vlvD','vlvC'))); x+=t_
            elif k<.86: [SH_.__setitem__((x+1+a,b,z+c),r.choice(('lampbox','oak_leaves','gilt'))) for a in(0,1) for b in(0,1) for c in range(4)]; x+=5
            else: x+=2
    multiw('side',[(LP,.056,TR(PX-1.72,-.55,0)),(PL_,.060,TR(PX+1.95,-.95,0)),(PL_,.050,TR(PX-2.75,-1.6,0)),(SH_,.055,TR(PX+3.05,-1.95,0)),(SH_,.055,TR(PX-3.35,-1.95,0))],w,.10)
    halo(w,[((PX-1.72,-.55,1.66),2.3)],'#ffb860',.55); lamp(w,(PX-1.72,-.40,1.62),'#ffb468',70,.25); lamp(w,(PX+1.6,1.6,2.6),'#8a9cff',55,.8); lamp(w,(PX-1.4,2.3,2.5),'#ffd8b0',55,.8); lamp(w,(PX+1.9,-1.4,2.6),'#ff70c0',60,.6)
    lampstring(w,(PX-2.45,-2.28,5.35),(PX+2.45,-2.28,5.35),.55,('#ffd070','#ffe8b0'),17,.07,'#ffb860')
    # night city outside
    panedrops(w,300,PX-2.5,PX+2.5,.65,5.4,-2.60,4); rainfx(w,650,(PX-14,PX+14,-26,-3.6,-8,14),14,.9,.0055,'#9ab4ff',.7,2601)
    IT=[]
    for i in range(34):
        x=-40+i*2.5+r.uniform(-.8,.8); y=-24-abs(x)*.2-r.uniform(0,40); IT.append((x,y,-30,r.randint(4,7),r.randint(3,5),r.uniform(24,44)+(-6 if abs(x)<7 and y>-34 else 4),r.choice(('twA','twB','twC','twD')),r.choice((None,None,'#ff3fa8','#2ff0ff','#a45cff','#ffb84a'))))
    IT.append((-11,-14,-30,9,5,32.2,'twB','#ff3fa8')); towers(w,IT,1.0,61)
    o=tag(MARK,.21,'#4af0ff',5.0); o.location=(PX-4.7,-13.0,4.05); o.rotation_euler=(0,0,pi); show(o,*SP(w)); halo(w,[((PX-4.7,-12.6,4.05),8)],'#2ff0ff',.42); cubes([((PX-4.7+a,-13.3,3.0),(.10,.10,2.0)) for a in(-2,-.7,.7,2)]+[((PX-4.7,-13.3,z),(4.9,.08,.08)) for z in(3.1,4.95)],plainmat('scaf','#3a3e60',.12),w,'scaf')
    glowball(w,'moonA',9,1.1,'#dfe6ff',1.8,(PX+20,-95,44),'y',None,'#a8b8ff'); halo(w,[((PX+20,-94,44),46)],'#8a9cff',.4,1.6,.04,near_=20)
    puffs(w,[(PX-30,-80,30,1.6,1,2),(PX+6,-84,36,1.8,2,2),(PX+34,-86,26,1.7,3,1.5)],('nuffa','nuffb','nuffc'),em=.12)
    rays(w,(PX,-40,10),[((PX+a,-50,-6),(PX+b,-60,58),4) for a,b in((-16,-30),(10,26))],'#8ab0ff',.8,.30,-2)
    orbs(w,('#ffd070',),26,(PX-2.4,PX+2.4,-1.6,1.6,.5,3.4),.022,.4,.05,7,.4,2602,1.0,3,.9)
# ---------------------------------------------------------------- B. neon street
def pal(wall,wall2,trim,lit,win,door,box,leaf,fl,roof): return dict(wall=wall,wall2=wall2,trim=trim,lit=lit,win=win,door=door,box=box,leaf=leaf,fl=fl,roof=roof)
def street(w):
    r=random.Random(8); S={}; Q={}
    PA=pal('brkN','navy_wool','inkb','warmwin','nightst','navy_wool','walnd',('dark_leaves','oak_leaves'),('neoP','neoV'),'navy_wool'); PB=pal('navy_wool','inkb','gilt','window_lit','nightst','teal_wool','waln',('dark_leaves','oak_leaves'),('neoC','neoY'),'inkb')
    for sg in(-1,1):
        y=34
        for i in range(9):
            Wd=r.choice((23,25,34)); H=r.choice((53,66,79)); X=17+(i%2)
            fac=lambda u,d,z,y=y,X=X,sg=sg:(sg*(X-d)-(1 if sg<0 else 0),y-u,z)
            facade(S,fac,Wd,H,(PA,PB)[(i+(sg>0))%2],r,4,True); y-=Wd
    for x in range(-18,18):
        for y in range(-190,48): S[(x,y,-1)]='wetline' if x in(-1,0) and y%14<7 else 'wetroad' if abs(x+.5)<12 else 'slatefloor'
        if abs(x+.5)>12:
            for y in range(-190,48): S[(x,y,0)]='slatefloor'
    emit(w,S,.25,(PX,0,0),near=nof,nm='street')
    towers(w,[(-46+i*7+r.uniform(-1,1),-58-r.uniform(0,24),0,r.randint(5,7),4,r.uniform(24,60),r.choice(('twA','twB','twC')),r.choice(('#ff3fa8','#2ff0ff','#a45cff','#ffd23c'))) for i in range(14)],1.0,62)
    glowball(w,'ringB',11,1.0,'#ff8ad0',2.6,(PX,-70,20),'y',None,'#ffd0f0'); halo(w,[((PX,-69,20),46)],'#ff60c0',.45,1.6,.06,near_=20)
    # signs of light tubes on brackets
    L_=[('bowl',1,3.9,3.4,1.0,'#ff3fa8','#ffd23c'),('star',-1,3.4,4.0,.8,'#ffd23c',None),('fish',1,.2,4.9,.95,'#2ff0ff','#ff3fa8'),('heart',-1,-.6,3.4,.85,'#ff4a6a',None),('glass',1,-3.6,3.5,1.0,'#4affa0','#ff3fa8'),('moon',-1,-4.4,4.9,1.0,'#ffd23c',None),('bolt',1,-7.4,5.4,1.1,'#2ff0ff',None),('note',-1,-8.0,3.6,1.0,'#a45cff','#2ff0ff'),('arrow',1,-11,3.6,1.1,'#ffd23c',None),('heart',-1,-12,5.4,1.2,'#ff3fa8',None),('fish',-1,-16,3.6,1.3,'#4affa0',None),('star',1,-16,5.0,1.2,'#ff3fa8',None),('bowl',-1,-21,5.0,1.4,'#2ff0ff',None),('moon',1,-22,3.8,1.3,'#a45cff',None)]
    for k,sg,y,z,s_,c,c2 in L_: neonsign(w,SHP[k],(PX+sg*3.1,y,z),s_*.62,c,c2,True,180); cubes([((PX+sg*3.75,y-.05,z+.75*s_),(1.5,.05,.05)),((PX+sg*3.1,y-.08,z),(1.35*s_,.05,1.3*s_))],plainmat('sgb','#181a2c',.03),w,'sgb')
    for sg,x in((1,3.7),(-1,3.7)):
        for y in(6,-3,-12,-21): lampstring(w,(PX-4.2,y,6.2),(PX+4.2,y-2.5,6.4),1.1,('#ff6ab8','#6ae8ff','#ffd070'),17,.13,'#ff9ad0') if sg>0 else None
    LPS=bridgelamp('gilt'); multiw('lampsB',[(LPS,.20,TR(PX+sg*2.75,y,.02)) for sg,y in((1,-5.3),(-1,-2.2),(-1,-15),(1,-13))],w,.35); halo(w,[((PX+sg*2.75,y,2.7),2.6) for sg,y in((1,-5.3),(-1,-2.2),(-1,-15),(1,-13))],'#ffc070',.55); lamp(w,(PX+2.3,-4.3,2.5),'#ffd090',150,.3)
    VM={}; put3(VM,-4,3,-3,2,0,15,'curt'); put3(VM,-3,1,3,3,6,14,'lampbox'); [VM.__setitem__((a,3,z),r.choice(('neoC','neoY','neoP','neoG'))) for a in(-3,-1,1) for z in(7,9,11,13)]; multiw('vend',[(VM,.115,TR(PX+3.15,1.9,.02)@RZ(rad(75))),(VM,.115,TR(PX-3.2,-2.6,.02)@RZ(rad(-75)))],w,.12)
    # wet air: rain, rings, splashes, steam
    rainfx(w,900,(PX-5,PX+5,-16,7.4,0,9),11,.38,.008,'#c8dcff',1.1,2610,1.1); rings(w,150,(PX-2.9,PX+2.9,-12,3.4),.012,'#9adcff',.30,.9,5); splash(w,130,(PX-3.2,PX+3.2,-9,3.0),.02,'#cfe0ff',.013,2611)
    puffs(w,[(PX+2.0,-9.5,.5,.10,1,.2),(PX-1.8,-13.5,.6,.13,2,-.2)],('nuffa','nuffb','nuffc'),em=.25)
    for x,y,z,e,c in((-2.6,2.2,3.2,120,'#ff60b8'),(2.6,2.4,3.2,120,'#50d8ff'),(0,-3.5,4.2,160,'#c070ff'),(2.4,-8,3.4,160,'#ff60b8'),(-2.4,-13,3.6,180,'#50d8ff')): lamp(w,(PX+x,y,z),c,e,.6)
    a,b=w.tin,w.tout; TRL=[]
    for i in range(16):
        sg=1 if i%2 else -1; x=PX+sg*r.uniform(1.9,2.7); z=r.choice((.34,.5,.72)); t=a-.25+i*.13; c=('#ff3a5a','#fff0c0')[i%2]; d=1 if i%2 else -1; ys=[-46,-34,-22,-12,-4,3,10][::d]; trail([(x+.25*sin(y*.13+i),y,z) for y in ys],c,max(a+HF,t),min(t+.62,b-.02),.020,6,.35,(a,b-HF))
# ---------------------------------------------------------------- C. pier
SUNC='#ffd488'; SUN=V3((PX,-120,15.0)); SUNK=1.75
def pierS(r):
    S={}
    for y in range(-60,34):
        for x in range(-9,9):
            S[(x,y,-1)]=('walnc','hbwood','walnd')[(y//2+x//9*3)%3] if y%2 else 'waln'
        if y%16==0:
            for sg in(-10,9):
                for z in range(-14,6): S[(sg,y,z)]='waln' if z<5 else 'gilt'
        for sg in(-10,9):
            S[(sg,y,3)]='walnd'; S[(sg,y,1)]='walnd' if y%16 else 'waln'
    return S
def pierset(w):
    r=random.Random(5); emit(w,pierS(r),.25,(PX,0,0),near=nof,nm='pier')
    seablocks(w,-1.25,(PX-64,PX+64,-118,14),1.0,.17,('#5a4a9c','#7a54a8','#b0649c','#e88a88','#ffb478'),7,.36,1.6,2.0,lambda x,y:abs(x-PX)<2.2 and y>-15.5,True,None,.16,.10)
    slabk(w,PX-200,PX+200,-150,-117,-1.3,'#ffb478',.35)
    glowball(w,'sunC',11,2.2,SUNC,SUNK,tuple(SUN),'y',None,'#ff9a5a'); halo(w,[((PX,-118,15),86)],'#ffb060',.42,1.8,.03,near_=6)
    glints(w,420,(PX-34,PX+34,-104,-4),-.72,'#ffe8a0',.11,7,6)
    LPS=bridgelamp('gilt'); P_=[(sg*2.42,y) for y in(2.0,-2.0,-6,-10,-14) for sg in(-1,1)]; multiw('lampsC',[(LPS,.17,TR(PX+x,y,.55)) for x,y in P_],w,.4); halo(w,[((PX+x,y,2.8),1.9) for x,y in P_],'#ffc060',.55)
    GT={}; 
    for sg in(-1,1): put3(GT,sg*21-1,sg*21+1,-1,1,0,42,'whcarv'); put3(GT,sg*21-2,sg*21+2,-2,2,42,43,'gilt'); put3(GT,sg*21-2,sg*21+2,-2,2,0,2,'gilt')
    for a in range(-25,26): h=int(44+7*(1-(a/25)**2)); put3(GT,a,a,-1,1,h,h+1,'whcarv'); put3(GT,a,a,0,0,44,44,'gilt'); GT[(a,0,h+2)]='gilt' if a%3==0 else 'whcarv'
    for a in range(-24,25):
        h=int(44+7*(1-(a/25)**2)); [GT.__setitem__((a+int(r.gauss(0,1)),r.choice((-2,2)),h+r.randint(-2,3)),r.choice(('blos1','blos2','blos3','cherry_leaves','ivory'))) for _ in range(5)]
        if a%4==0: [GT.__setitem__((a,2,h-1-k),r.choice(('wist1','wist2','blos1'))) for k in range(r.randint(2,8))]
    multiw('gateC',[(GT,.105,TR(PX,-1.75,0))],w,.12)
    for sg in(-1,1): lampstring(w,(PX+sg*2.42,2,3.0),(PX+sg*2.42,-2,3.0),.5,('#ffd070','#ff9ab8'),9,.09,'#ffb860'); lampstring(w,(PX+sg*2.42,-2,3.0),(PX+sg*2.42,-6,3.0),.5,('#ffd070','#ff9ab8'),9,.09,'#ffb860')
    SL_={}; put3(SL_,-7,7,-2,2,0,2,'mahog'); put3(SL_,-5,5,-3,3,1,2,'mahog'); put3(SL_,0,0,0,0,3,26,'waln'); [put3(SL_,1,max(1,int((25-z)*.55)),0,0,z,z,'ivory') for z in range(5,25)]; [put3(SL_,-max(1,int((22-z)*.4)),-1,0,0,z,z,'curt') for z in range(6,22)]
    for i,(x,y,s_,v) in enumerate(((-15,-34,.24,.5),(18,-48,.28,-.5),(-30,-70,.3,.6),(9,-26,.17,-.35),(34,-82,.34,-.5))): o_=prop(w,SL_,s_,(PX+x,y,-1.0),0,.2); drift(w,o_,(PX+x,y,-1.0),lambda t,v=v,i=i:(v*(t-w.tin),0,.10*sin(t*1.9+i),3*sin(t*1.5+i),4*sin(t*1.7+i),0),2)
    puffs(w,[(PX-46,-112,24,1.8,1,1.2),(PX+44,-114,30,2.0,2,-1),(PX-30,-116,42,1.6,3,.8),(PX+24,-116,50,1.7,4,-.8),(PX-70,-112,12,1.8,5,1),(PX+72,-112,14,1.8,0,-1)],('puffa','blos3','puffc'),em=.35)
    for i in range(9):
        a=r.uniform(0,tau); o=paperbird(.42,'#ffffff',.7,'#e8c0b0'); cx,cy_,cz,R=r.uniform(-7,7),r.uniform(-26,-9),r.uniform(5,9.5),r.uniform(2,4); flypath(o,lambda t,a=a,cx=cx,cy_=cy_,cz=cz,R=R:(PX+cx+R*cos(a+t*.9),cy_+R*.7*sin(a+t*.9),cz+.5*sin(t*1.7+a)),w.tin,w.tout)
    LN={(a,b,z):'lampbox' for a,b in cellround(2.4) for z in range(5)}; [LN.__setitem__((a,b,0),'gilt') for a,b in cellround(2.0)]; IL=[(r.uniform(-12,12),r.uniform(-40,-6),r.uniform(1,9)) for _ in range(26)]
    for k,(x,y,z) in enumerate(IL): o_=solo(LN,.095+.004*abs(y)*.6,None,1.1,'skl',*SP(w)); e=empty('skl'); kid(noshadow(o_),e); anim(e,lambda t,x=x,y=y,z=z,k=k:((PX+x+.25*sin(t*.9+k),y,z+.42*(t-w.tin)),),w.tin,w.tout,step=3)
    halo(w,[((PX+x,y,z+.9),1.5+abs(y)*.03) for x,y,z in IL],'#ffb050',.35)
    fall(w,('#ffc4dc','#ffffff','#ff9dc3','#ffd8a0'),170,(PX-4,PX+4,-9,3.4,0,6),(.7,.2,-.55),.075,.5,2.4,'petal',.4,2621,1.5); lamp(w,(PX-1.6,2.8,2.4),'#ffd8b8',75,.9); lamp(w,(PX+1.7,2.6,2.2),'#ffc8c0',70,.9)
# ---------------------------------------------------------------- D. clock hall
DY=-7.4; DZ=4.7; DR=44; DC=.11
def dialS():
    S={}; R=DR
    for a,b in cellround(R):
        d=math.hypot(a,b); th=math.atan2(a,b)/tau%1; k=int(th*24); f24=(th*24)%1; f12=((th*12+.5)%1)-.5; ar=abs(f12)/12*tau*d
        if d>R-3: c='gldP' if d>R-1.2 else 'gilt'
        elif d>R-11: c='gldP' if (ar<(1.8 if int(round(th*12))%3==0 else .9) and R-10<d<R-4.4) else 'dlgA'
        elif d>R-13: c='gilt'
        elif d>14: e=abs(((th*24)%1)-.5)*2; pet=(d-14)/(R-27); c='gilt' if min(f24,1-f24)/24*tau*d<.55 else ('dlgB' if e<1-pet*.8 else 'dlgA') if k%2 else ('dlgA' if e<pet else 'dlgB')
        elif d>12: c='gilt'
        elif d>5: c='dlgB' if (int(th*12)+(d>8.6))%2 else 'dlgA'
        else: c='gldP'
        S[(a,0,b)]=c; S[(a,-1,b)]='gilt'
        if d>R-3 or R-13>=d>R-13 or (c in('gldP','gilt') and d>R-13.5): S[(a,1,b)]=c
        if d>R-1.5: S[(a,2,b)]='gldP'
        if d<=5: S[(a,1,b)]=S[(a,2,b)]='gldP'
    return S
THT=lambda t:2.4*(t-10.17)+sum(1.5*sm(t,h-.02,h+.34) for h in(10.77,11.22,11.66,11.96,12.56,13.17,13.61))
def watchO(R=6,s_=.03):
    """little clock with its own hands: (empty, parts)"""
    S={}
    for a,b in cellround(R): d=math.hypot(a,b); S[(a,0,b)]='gldP' if d>R-1.2 else 'dial'; S[(a,1,b)]='gldP' if d>R-1.2 else 'dial'; S[(a,-1,b)]='gilt'
    put3(S,0,0,0,0,R+1,R+2,'gldP'); return S
def clockhall(w,T4):
    r=random.Random(6); S={}; q=.25
    for x in range(-28,28):
        for y in range(-32,18):
            d=math.hypot(x+.5,y+.5); k=(math.atan2(y+.5,x+.5)/tau*16)%1; S[(x,y,-1)]='gilt' if 11<=d<12 or 19<=d<20 else 'dlgA' if 12<=d<19 and k<.5 else 'gldP' if d<11 and k<.16 and d>2 else 'nightfl'
    for sg in(-1,1):
        for y in range(-32,18):
            X=20 if y%12<9 else 17
            for z in range(0,52):
                if y%12>=9: 
                    for x in(17,18,19): S[(sg*x-(sg<0),y,z)]='gilt' if z in(0,1,30,31) else 'whcarv' if y%12==10 and z%6==3 else 'navy_wool'
                else: S[(sg*20-(sg<0),y,z)]='waln' if z%10<1 else 'mahog' if z<30 else 'navy_wool'
            if y%12<9:
                for z in(10,20): S[(sg*19-(sg<0),y,z)]='gilt'
                for z in(1,11,21): 
                    if r.random()<.8: S[(sg*19-(sg<0),y,z)]=S[(sg*19-(sg<0),y,z+1)]=r.choice(('dor1','teal_wool','gilt','curt','ivory','lampbox','navy_wool'))
    for x in range(-21,21):
        for z in range(0,64):
            d=math.hypot(x+.5,z-DZ/q)
            if d>19.6: S[(x,-32,z)]='gilt' if d<20.8 else 'giltcarv' if (x+z)%7==0 and d<26 else 'navy_wool'
    emit(w,S,q,(PX,0,0),near=nof,nm='hall'); a,b=w.tin,T4+.34; keep=[]
    emit(w,dialS(),DC,(PX-DC/2,DY,DZ-DC/2),near=nof,nm='dial')
    gold=metal('gold','#f0b850',.24,.22); br=metal('brass','#c8883a',.30,.10); cu=metal('copper','#c86a48',.30,.10); st=metal('steel','#8aa0d0',.28,.08)
    def grow_out(o,s0=1): 
        for t,v in((T4+.02,s0),(T4+.32,.01)): o.scale=(v,)*3; o.keyframe_insert('scale',frame=t*FPS)
    for L,wd,k,y in((3.1,.17,1.0,.36),(2.1,.26,1/12,.28)):
        vs,fs=[],[]; boxv(vs,fs,(0,0,L*.42),(wd,.06,L*1.16)); boxv(vs,fs,(0,0,L*.80),(wd*2.1,.055,wd*2.1),Matrix.Rotation(0,3,'Y')); o=rawmesh('hand',vs,fs,gold); o.location=(PX,DY+y,DZ); show(o,a+HF,b); spin(o,lambda t,k=k:THT(t)*2.1*k+.9,a,b); grow_out(o)
    # wheels that turn each other: (x,z,R,teeth,y,mat). First turns with the hands, neighbours the other way
    def chain(L_,sg0,y):
        w0=None
        for i,(x,z,R,n,m,sg) in enumerate(L_):
            if w0 is None: w0=n
            o=gearO(R,n,m,.22,.26,5+(i%3)); o.location=(PX+x,y,z); show(o,a+HF,b); spin(o,lambda t,n=n,sg=sg:sg*sg0*THT(t)*.55*w0/n+(pi/n if sg<0 else 0),a,b); grow_out(o)
    chain([(-3.95,1.55,1.30,20,br,1),(-2.35,.95,.42,8,gold,-1),(-4.1,3.9,1.02,16,gold,-1),(-3.6,5.75,.86,14,cu,1),(-4.4,7.7,1.12,18,br,-1)],1,-4.6); chain([(4.0,1.25,1.10,18,cu,1),(3.9,3.15,.80,13,gold,-1),(4.25,5.0,1.05,17,br,1),(3.4,6.6,.86,14,gold,-1),(4.3,8.4,1.15,18,cu,1)],-1,-4.9)
    chain([(-1.6,-.1,1.0,16,st,1),(1.7,-.35,1.25,20,br,-1)],1,-6.7)
    for sg,y,L,ph in((-1,-2.6,4.4,0),(1,-3.2,4.8,pi),(-1,1.2,5.2,pi),(1,.6,5.0,0)):
        vs,fs=[],[]; boxv(vs,fs,(0,0,-L/2),(.05,.05,L)); n=len(vs); k=26; vs+=[V3((.42*cos(i/k*tau),yy,-L+.42*sin(i/k*tau))) for yy in(-.05,.05) for i in range(k)]; fs+=[tuple(n+i for i in range(k)),tuple(n+2*k-1-i for i in range(k))]+[(n+(i+1)%k,n+i,n+k+i,n+k+(i+1)%k) for i in range(k)]
        o=rawmesh('pend',vs,fs,gold); o.location=(PX+sg*(3.35 if y<0 else 3.5),y,L+.75+1.0); show(o,a+HF,b); spin(o,lambda t,ph=ph:rad(19)*sin((t-.57)/1.2*tau+ph),a,b); grow_out(o)
    WS=watchO(); hm=plainmat('whd','#1c2450',.1)
    for i in range(11):
        e=empty('wat'); R=1.45+.75*(i%3); z0=.75+.34*(i%6); s_=.020+.008*(i%3); kid(noshadow(solo(WS,s_,(-s_/2,)*3,.45,'wat',a+HF,b)),e)
        for L,wd,k in((4.4,.9,3.0),(2.8,1.1,.6)): vs,fs=[],[]; boxv(vs,fs,(0,s_*1.9,L*s_*.45),(wd*s_,s_*.3,L*s_)); h=rawmesh('wh',vs,fs,hm); h.parent=e; h.visible_shadow=False; show(h,a+HF,b); spin(h,lambda t,k=k,i=i:k*3.2*t+i,a,b,'Y',2)
        def fn(t,i=i,R=R,z0=z0):
            u=i/11*tau+.75*THT(t)*.42; p=V3((PX+R*cos(u),R*.82*sin(u)-.2,(z0+.16*sin(t*2+i))*(1-.62*sm(sin(u),-.45,.35)))); hide=1-.98*sm(t,T4,T4+.3); near=1-.9*sm(p.y,1.05,1.45)*(1-min(1,abs(p.x-PX)/1.6)); return (tuple(p),(8*sin(t*2+i),0,22*sin(t*1.3+i)),max(.02,hide*sm(t,10.35+.03*i,10.7+.03*i)*near))
        anim(e,fn,a,b,True,True)
    # the seat: a wheel lying on two boxes
    ST={}; [ST.__setitem__((x,y,z),'navy_wool' if z<4 else 'gldP') for x in range(-5,5) for y in range(-5,4) for z in range(5) if z in(0,4) or x in(-5,4) or y in(-5,3)]; [ST.__setitem__((x,3,z),'gilt') for x in(-4,3) for z in(1,2,3)]; multiw('seat',[(ST,.075,TR(PX,-.03,0))],w,.10)
    comet(w,'#ffd070',170,2.0,2.6,2.2,(PX,-.3,.1),a+.35,T4+.1,.6,.030,3,.8,.35); comet(w,'#8ac0ff',120,2.7,3.6,1.8,(PX,-.6,.1),a+.5,T4+.1,-.5,.030,4,.8,.3)
    fall(w,('#ffd86a','#ffe8a8','#ffc040'),420,(PX-3.6,PX+3.6,-6.6,3.2,0,8.5),(.04,.0,-1.35),.024,.12,2,'box',2.4,2631,.9); orbs(w,('#ffd070','#8ac8ff'),70,(PX-4,PX+4,-6.5,2.4,.3,6),.035,.6,.1,7,.5,2632,1.0,4,1.2)
    halo(w,[((PX,DY+.7,DZ),12)],'#5a8aff',.30,1.5,.06,near_=3); halo(w,[((PX+sg*4.0,y,z),2.4) for sg in(-1,1) for y in(-3.4,-.4) for z in(5.2,)],'#ffb060',.5)
    rays(w,(PX,-4,8),[((PX+x,-6.5,9.5),(PX+x*2.0+1.2,-2.0,0),.9) for x in(-2.6,-1.0,.8,2.4)],'#ffe0a0',.8,.16,a-.5)
    for x,y,z,e,c in((-1.7,2.2,2.6,80,'#ffd8a8'),(1.9,2.0,2.2,60,'#a8c0ff'),(-3,-4,4,240,'#ffb060'),(3,-4,4,240,'#ffb060'),(0,-6.2,2,120,'#5a8aff')): lamp(w,(PX+x,y,z),c,e,.8)
    for t,c in((11.66,'#ffb060'),(12.56,'#ff70a0'),(13.17,'#70a0ff')): flashlamp((PX+.2,-3.4,4.6),c,[(t-.03,0),(t+.05,620),(t+.5,0)],.8)
# ---------------------------------------------------------------- E. station in the snow
def wagonS(r,L=80):
    """one wagon, 0.125 m cells, long along x, windows on +y. The middle window bay stays open and shows the inside"""
    S={}; D=20; H=25
    for x in range(L):
        for z in range(0,H):
            i=(x-4)%12; wi=4<=x<L-4 and i<9 and 9<=z<=18; fr=4<=x<L-4 and i in(0,8) and 9<=z<=18 or (wi and z in(9,18))
            for y in(0,-D):
                if wi and not fr: continue
                S[(x,y,z)]='gldP' if fr else 'trnG' if z in(6,) else 'trnB' if z<8 else 'trnA' if z<20 else 'ivory' if z in(20,21) else 'trnA'
            if x in(0,L-1): [S.__setitem__((x,y,z),'trnA' if z<20 else 'ivory') for y in range(-D,1)]
        for y in range(-D,1): S[(x,y,0)]='walnd'; S[(x,y,1)]='mahog'
        for y in range(-D-1,2): e=abs(y+D/2); S[(x,y,H+int(3.2*(1-(e/11.5)**2)))]='snow' if (x*7+y*3)%11 else 'packed_snow'; S[(x,y,H)]='navy_wool' if e>9 else S.get((x,y,H),'navy_wool')
        for z in range(2,24): S[(x,-D+1,z)]='trnW' if z>9 else 'mahog'
        if (x-4)%12==4 and 4<=x<L-4: 
            for a in range(-3,4): [S.__setitem__((x+a,b,z),'curt' if z>3 else 'waln') for b in(-6,-7) for z in range(2,11)]
        if x%26 in(5,6,7,8,9,18,19,20,21,22): [S.__setitem__((x,1,-z),'inkb' if (x+z)%2 else 'iron') for z in range(1,5)]
    return S
TNY=-2.05
def TNX(t):
    """where her window is (x, metres from the middle): in fast, crawls, away fast"""
    k=[(14.38,-9.2),(14.62,-4.8),(14.92,-2.6),(15.40,-1.45),(15.92,-.80),(16.18,1.6),(16.48,15.0)]
    if t<=k[0][0]: return k[0][1]
    for i in range(len(k)-1):
        if t<=k[i+1][0]+1e-6:
            (a,p),(b,q)=k[i],k[i+1]; m=lambda j:(k[min(j+1,len(k)-1)][1]-k[max(j-1,0)][1])/(k[min(j+1,len(k)-1)][0]-k[max(j-1,0)][0]); h=b-a; u=(t-a)/h; return (2*u**3-3*u*u+1)*p+(u**3-2*u*u+u)*h*m(i)+(-2*u**3+3*u*u)*q+(u**3-u*u)*h*m(i+1)
    return k[-1][1]
def fir(S,x,y,z,h,r):
    for k in range(h):
        q=(h-k)*.42*(1-.32*(k%3)); [S.__setitem__((x+a,y+b,z+2+k),'snow' if (r.random()<.40 and math.hypot(a,b)>q-1.4) or k==h-1 else r.choice(('spruce_leaves','dark_leaves'))) for a,b in cellround(max(.3,q))]
    [S.__setitem__((x,y,z+k),'dkbark') for k in range(3)]
def station(w,T4,T5):
    r=random.Random(9); S={}; q=.25
    for x in range(-60,60):
        for y in range(-7,20): S[(x,y,-1)]='mari' if y==-6 else 'ivory' if y==-7 else 'snow' if nz(x,y,.21,4)>.02 or y>12 else 'slatefloor'; S[(x,y,-2)]='stone' if y==-7 else S.get((x,y,-2),'stone')
        for y in range(-22,-7): S[(x,y,-6)]='snow' if (x*3+y)%5 else 'gravel' if False else 'packed_snow'
        for y in(-10,-16): S[(x,y,-5)]='iron'
        if x%4==0: [S.__setitem__((x,y,-6),'dkbark') for y in range(-19,-8)]
    emit(w,S,q,(PX,0,0),near=nof,nm='plat'); F_={}; 
    for x in range(-90,90):
        for y in range(-130,-11):
            h=int(-2+max(0,(-y-26)*.16)+3.2*nz(x,y,.045,3)); [F_.__setitem__((x,y,z),'snow' if z==h else 'packed_snow') for z in range(h-1,h+1)]
            if r.random()<.020 and y<-15: fir(F_,x,y,h,r.randint(8,15),r)
    emit(w,F_,.5,(PX,0,0),near=nof,nm='hills'); M={}
    for x in range(-60,60): h=int(12+13*abs(nz(x,3,.07,8))+9*abs(nz(x,1,.19,2))); [M.__setitem__((x,-y,z),'snow' if z>h-4-(x%3) else 'rokA' if (x+z)%3 else 'rokB') for y in(0,1) for z in range(max(0,h-16),h)]
    emit(w,M,2.6,(PX,-120,-2),near=nof,nm='mount')
    # roof over the platform on thin posts: the words hang from it
    RF={}; put3(RF,-44,44,-2,2,36,36,'waln'); [put3(RF,-44,44,b,b,37+abs(abs(b)//3-1),37+abs(abs(b)//3-1),'snow') for b in range(-4,5)]; [put3(RF,x,x,-1,1,34,35,'gilt') for x in range(-44,45,4)]
    for x in(-26,26): put3(RF,x-1,x+1,-1,1,0,35,'navy_wool'); put3(RF,x-2,x+2,-2,2,0,2,'gilt'); put3(RF,x-2,x+2,-2,2,28,29,'gilt'); [RF.__setitem__((x+sg*k,0,29+k),'gilt') for sg in(-1,1) for k in range(1,6)]
    multiw('roof',[(RF,.115,TR(PX,-.95,0))],w,.12)
    LPS=bridgelamp('gilt'); P_=[(-4.6,.7),(4.6,.7),(-8,.7),(8,.7)]; multiw('lampsE',[(LPS,.19,TR(PX+x,y,0)) for x,y in P_],w,.4); halo(w,[((PX+x,y,2.5),2.4) for x,y in P_],'#ffc070',.6)
    BN={}; put3(BN,-9,9,-2,2,4,4,'waln'); put3(BN,-9,9,-3,-3,6,9,'waln'); [put3(BN,x,x,-2,2,0,3,'inkb') for x in(-8,8)]; put3(BN,-9,9,-2,2,5,5,'snow'); CS={}; put3(CS,-5,4,-2,1,0,6,'mahog'); put3(CS,-5,4,-2,1,3,3,'gilt'); put3(CS,-1,0,0,0,7,8,'gilt')
    multiw('bench',[(BN,.085,TR(PX+2.75,.55,0)),(CS,.055,TR(PX-.62,.10,0))],w,.10)
    glowball(w,'moonE',10,1.7,'#f4f6ff',2.0,(PX-24,-118,54),'y',None,'#b8c8ff'); halo(w,[((PX-24,-117,54),70)],'#a0b8ff',.45,1.6,.04,near_=20); stars(w,420,(0,0,10),160,200,.75,59,3.4); aurora(w,[(-90,90,-112,26,46,'#50f0c0','#a070ff',2.0),(-100,80,-116,40,50,'#ff80c8','#6a7aff',5.0)],1.25)
    fall(w,('#ffffff','#e4f0ff'),520,(PX-7,PX+7,-12,3.4,0,8),(.35,.1,-1.0),.045,.4,1.5,'flake',.7,2641,1.3); lamp(w,(PX-1.8,2.6,2.5),'#ffe0c0',85,.8); lamp(w,(PX+2.0,2.2,2.3),'#a8c4ff',75,.8)
    # the train
    e=empty('train'); a,b=T4+.02,T5; wg=wagonS(r); FN={}; put3(FN,0,1,-19,-1,2,22,'trnA'); put3(FN,2,2,-19,-1,19,21,'ivory'); put3(FN,2,2,-17,-3,11,18,'gldP'); put3(FN,2,2,-16,-4,12,17,'trnW'); put3(FN,2,2,-10,-10,11,18,'gldP'); put3(FN,2,3,-13,-7,5,9,'gldP'); put3(FN,4,4,-12,-8,6,8,'neoW'); [put3(FN,0,3+(4-z)//2,-18,-2,z-1,z-1,'inkb' if z%2 else 'gilt') for z in range(1,4)]
    parts=[(wg,.125,TR((i*81-40)*.125-.0,0,0)) for i in range(-3,1)]+[(FN,.125,TR(40.5*.125,0,0))]
    hl=bpy.data.lights.new('hl','POINT'); hl.energy=70; hl.specular_factor=0; hl.color=lin('#fff0d0'); hl.shadow_soft_size=.3; hl.use_shadow=False; hl=link(bpy.data.objects.new('hl',hl)); hl.parent=e; hl.location=(6.6,.6,1.5); show(hl,a,14.80)
    BX=.125*(4+12*3+4.5-40); obs=multi('train',parts,None,.10); [show(o,a,b-HF) for o in obs]; kid(obs,e)
    X0=lambda t:TNX(t)-BX; anim(e,lambda t:((PX+X0(t),TNY,-1.02+.012*sin(t*31)),),T4-.1,T5+.05); 
    for i in range(-4,2): l=bpy.data.lights.new('tl','POINT'); l.energy=48; l.color=lin('#ffd090'); l.shadow_soft_size=.6; l.use_shadow=False; o=link(bpy.data.objects.new('tl',l)); o.parent=e; o.location=(BX+i*3.0,.9,2.2); show(o,a,b-HF)
    puffs(w,[(PX-6,-3.4,4.5,.16,1,5),(PX+5,-3.6,5.0,.18,2,6)],('nuffa','nuffb','cdC'),em=.3); return e,BX
# ---------------------------------------------------------------- F. meadow at sunrise
YF=-9.4
def STEM(w,items,down):
    """stems that shoot up just before their flower opens"""
    for loc,s_,_,t0,_ in items:
        n=int((loc[2]-down)/s_/1.6)+1; it=[((.5*s_*sin(k*.5),-s_*(n-k)*.10,(k+.5)*s_*1.6),(s_*1.5,s_*1.5,s_*1.62)) for k in range(n)]+[((sg*s_*(2+j),0,(n*.45+j*.5)*s_*1.6),(s_*1.2,s_*2.4,s_*.8)) for sg in(-1,1) for j in range(3)]
        o=cubes(it,plainmat('stem','#3aa85a',.12),None,'stem'); o.visible_shadow=False; o.location=(loc[0],loc[1],down); show(o,w.tin+.5/FPS,99)
        for t,v in((t0-.16,.01),(t0+.02,1.12),(t0+.14,1)): o.scale=(min(1,v*2),min(1,v*2),v); o.keyframe_insert('scale',frame=t*FPS)
FLH=lambda x,y:(.55 if abs(x)>1.4 else 0)*0+max(0,(abs(x)-3.2)*.10)+(.55*(nz(x,y,.11,6)+.35) if abs(x)>2.2 else 0)
def meadowset(w):
    r=random.Random(12); S={}; q=.5; Hh=lambda x,y:max(-1,int(FLH(x*q,y*q)/q+(-y-60)*.05*(y<-60)))
    for x in range(-66,66):
        for y in range(-170,14):
            pa=abs(x+.5+1.6*sin(y*.16)*min(1,abs(y)/8.0)*0)<2.6; h=-1 if abs(x+.5)<4 else Hh(x,y)
            S[(x,y,h)]='sandst' if pa and r.random()<.75 and y>-19 else r.choice(('mdA','mdB','mdA','sunny')); S[(x,y,h-1)]='dirt'
            if not pa and abs(x+.5)<40 and r.random()<(.36 if abs(x+.5)<14 else .16): S[(x,y,h+1)]=r.choice(('tall_grass','poppy','cornflower','daisy','tulip','lavender','daisy'))
    emit(w,S,q,(PX,0,0),near=nof,nm='mead'); BL=('blos1','blos2','blos3','cherry_leaves'); TT={}; blossom(TT,0,0,0,24,11,BL,r,'dkbark',7); T2_={}; blossom(T2_,0,0,0,15,9,('blos1','blos2','blos2','ivory'),r,'dkbark',5)
    multiw('treeF',[(TT,.21,TR(PX+3.1,YF-4.4,0)),(T2_,.24,TR(PX-6.8,-16,.3)),(T2_,.26,TR(PX+8.6,-20,.4)),(T2_,.22,TR(PX-5.6,-3,.1)),(T2_,.22,TR(PX+5.9,-4.2,.1)),(T2_,.3,TR(PX-13,-30,1)),(T2_,.3,TR(PX+15,-34,1))],w,.16)
    glowball(w,'sunF',11,2.4,'#fff0c0',2.0,(PX-9,-150,34),'y',None,'#ffd080'); halo(w,[((PX-9,-148,34),120)],'#ffd890',.45,1.7,.03,near_=20); puffs(w,[(PX-58,-140,30,2.2,1,1.2),(PX+46,-144,40,2.4,2,-1),(PX-34,-146,66,2.0,3,1),(PX+20,-148,74,2.2,4,-1),(PX+74,-140,18,2.4,5,-1)],('white','puffb','puffc'),em=.35)
    HL={}
    for x in range(-60,60):
        h=int(6+7*abs(nz(x,2,.06,5))+3*nz(x,9,.2,1)); [HL.__setitem__((x,-z//3,z),'mdA' if z>h-3 else 'grass_top') for z in range(-2,h)]
    emit(w,HL,2.4,(PX,-104,-2),near=nof,nm='ridge')
    IT=[]; cols=('rose','gold','pink','violet','white','fire','blue')
    for k in range(17):
        y=.2-k*.62; sg=1 if k%2 else -1; tt=16.80+max(0,(k-1))*.092; s_=r.uniform(.050,.068); IT.append(((PX+sg*r.uniform(1.0,1.5),y,r.uniform(.42,.75)),s_,cols[k%7],max(16.50,tt),1.0))
        if k%2==0: IT.append(((PX-sg*r.uniform(1.9,2.7),y-.3,r.uniform(.6,1.1)),r.uniform(.07,.095),cols[(k+3)%7],max(16.50,tt+.04),1.0))
    blooms(w,IT,34,.5,.32); STEM(w,IT,.02)
    fall(w,('#ffc4dc','#ffffff','#ff9dc3'),420,(PX-6,PX+6,-17,3,.1,7.5),(.5,.25,-.7),.10,.6,2.4,'petal',.4,2651,1.6); butterflies(w,(('#ffb03a','#fff0b0'),('#7ac8ff','#f0faff'),('#ff8ac0','#fff0fa')),22,(PX-3,PX+3,-12,.5,.7,2.8),.17,503,1.1,1.6); orbs(w,('#fff0b0','#ffd0e0'),60,(PX-4,PX+4,-13,2,.3,4),.04,.7,.2,7,.45,2652,1.0,4,1.4)
    comet(w,'#ff9ac8',240,1.5,4.2,2.6,(PX,YF,.1),17.9,19.42,.7,.045,8,1.0,.35); comet(w,'#ffe08a',200,1.9,4.6,2.0,(PX,YF,.1),17.9,19.42,-.6,.040,9,1.0,.35)
    lamp(w,(PX-1.6,YF+3.2,2.6),'#ffe8d0',110,.9); lamp(w,(PX+1.4,YF+3.0,2.0),'#ffd0d8',90,.9); lamp(w,(PX,2.4,2.4),'#ffe8d0',80,.9); rays(w,(PX-5,-12,12),[((PX-7+k*1.4,-19,13),(PX-1+k*1.6,-12,0),1.1) for k in range(4)],'#fff0c0',.8,.12,16.0)
