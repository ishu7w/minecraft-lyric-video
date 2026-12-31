# ================= fx.py: living effects. Everything here moves by itself (geometry nodes), no keyframes. Load after worlds9.py =================
class NT:
    """short way to write node maths"""
    def __init__(s,name):
        s.g=bpy.data.node_groups.new(name,'GeometryNodeTree'); s.g.interface.new_socket('G',in_out='INPUT',socket_type='NodeSocketGeometry'); s.g.interface.new_socket('G',in_out='OUTPUT',socket_type='NodeSocketGeometry'); s.n=s.g.nodes.new; s.L=s.g.links.new; s.i=s.n('NodeGroupInput'); s.o=s.n('NodeGroupOutput'); s.T=s.n('GeometryNodeInputSceneTime').outputs['Seconds']; s.P=s.n('GeometryNodeInputPosition').outputs[0]
        ac=s.n('GeometryNodeInputActiveCamera'); oi=s.n('GeometryNodeObjectInfo'); oi.transform_space='RELATIVE'; s.L(ac.outputs[0],oi.inputs[0]); s.cam=oi.outputs['Location']
    def put(s,sock,v):
        if isinstance(v,(int,float)): sock.default_value=v
        elif isinstance(v,(tuple,list,V3)): sock.default_value=tuple(v)
        else: s.L(v,sock)
    def at(s,nm,ty='FLOAT'): a=s.n('GeometryNodeInputNamedAttribute'); a.data_type=ty; a.inputs[0].default_value=nm; return a.outputs[0]
    def m(s,op,a,b=None,c=None):
        q=s.n('ShaderNodeMath'); q.operation=op
        for k,v in enumerate((a,b,c)):
            if v is not None: s.put(q.inputs[k],v)
        return q.outputs[0]
    def add(s,a,b): return s.m('ADD',a,b)
    def mul(s,a,b): return s.m('MULTIPLY',a,b)
    def sin(s,a): return s.m('SINE',a)
    def cos(s,a): return s.m('COSINE',a)
    def clamp(s,a): q=s.n('ShaderNodeClamp'); s.put(q.inputs[0],a); return q.outputs[0]
    def ramp(s,x,a,b): return s.clamp(s.m('DIVIDE',s.m('SUBTRACT',x,a),b-a))
    def v(s,op,a,b=None):
        q=s.n('ShaderNodeVectorMath'); q.operation=op; s.put(q.inputs[0],a)
        if op=='SCALE': s.put(q.inputs[3],b); return q.outputs[0]
        if b is not None: s.put(q.inputs[1],b)
        return q.outputs[1] if op in('LENGTH','DISTANCE','DOT_PRODUCT') else q.outputs[0]
    def xyz(s,x,y,z): q=s.n('ShaderNodeCombineXYZ'); [s.put(q.inputs[k],v) for k,v in enumerate((x,y,z))]; return q.outputs[0]
    def sep(s,v): q=s.n('ShaderNodeSeparateXYZ'); s.L(v,q.inputs[0]); return q.outputs
    def rot(s,v,axis,ang): q=s.n('ShaderNodeVectorRotate'); q.rotation_type=axis+'_AXIS'; s.put(q.inputs['Vector'],v); s.put(q.inputs['Angle'],ang); return q.outputs[0]
    def life(s,w,a=.5,b=.35):
        """0 before the world, 1 in it, 0 after it"""
        i=1 if w.tin<=0 or w.enter=='cut' else s.ramp(s.T,w.tin,w.tin+a); o=1 if w.tout>90 or w.leave=='cut' else s.m('SUBTRACT',1,s.ramp(s.T,w.tout,w.tout+b)); return s.mul(i,o)
    def end(s,pos): sp=s.n('GeometryNodeSetPosition'); s.L(s.i.outputs[0],sp.inputs[0]); s.L(pos,sp.inputs['Position']); s.L(sp.outputs[0],s.o.inputs[0]); return s.g
def fxmesh(name,items,mats,w,uv=False):
    """items: (centre, random3, [ (quad of 4 local points, material number) ]) -> one object"""
    vs=[];fs=[];mi=[];c=[];r=[]
    for ce,rn,qs in items:
        for q,m in qs: n=len(vs); vs+=q; fs.append((n,n+1,n+2,n+3)); mi.append(m); c+=[tuple(ce)]*4; r+=[tuple(rn)]*4
    me=bpy.data.meshes.new(name); me.from_pydata(vs,[],fs); a=me.attributes.new('c','FLOAT_VECTOR','POINT'); a.data.foreach_set('vector',np.array(c,'f').ravel()); a=me.attributes.new('r','FLOAT_VECTOR','POINT'); a.data.foreach_set('vector',np.array(r,'f').ravel()); [me.materials.append(m) for m in mats]; me.polygons.foreach_set('material_index',mi)
    if uv: u=me.uv_layers.new(); u.data.foreach_set('uv',[0,0,1,0,1,1,0,1]*len(fs))
    o=link(bpy.data.objects.new(name,me)); o.visible_shadow=False
    if w: showcut(o,w) if 'cut' in (w.enter,w.leave) else show(o,w.tin,w.tout+.5 if w.tout<90 else 999)
    return o
def mod(o,g): m=o.modifiers.new('FX','NODES'); m.node_group=g; return o
def boxq(s,h=None,m=0):
    h=h or s; a,b,z=s/2,s/2,h/2; p=[(-a,-b,-z),(a,-b,-z),(a,b,-z),(-a,b,-z),(-a,-b,z),(a,-b,z),(a,b,z),(-a,b,z)]; return [([p[i] for i in f],m) for f in ((3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7))]
def fq(cx,cy,z0,z1,s,m): return ([(cx-s/2,cy-s/2,z0),(cx+s/2,cy-s/2,z0 if not cx>0 else z1),(cx+s/2,cy+s/2,z1 if cx>0 or cy>0 else z0),(cx-s/2,cy+s/2,z0 if not cy>0 else z1)],m)
def flowerq(s):
    """a small pixel flower: four petals and a yellow heart"""
    k=s/3; z=k*.45; q=[([(-k/2,-k/2,0),(k/2,-k/2,0),(k/2,k/2,0),(-k/2,k/2,0)],1)]
    for dx,dy in ((1,0),(-1,0),(0,1),(0,-1)):
        a=[(-k/2,-k/2),(k/2,-k/2),(k/2,k/2),(-k/2,k/2)]; q.append(([(dx*k+x,dy*k+y,z*max(0,(dx*x+dy*y)/(k/2)*.5+.5)) for x,y in a],0))
    return q
def petalq(s): return [([(-s/2,-s*.36,0),(s/2,-s*.36,s*.12),(s/2,s*.36,s*.12),(-s/2,s*.36,0)],0)]
def fall(w,cols,n,box_,v=(.3,.2,-.9),size=.17,sway=.5,spin=2.2,kind='flower',em=.35,seed=1,near_=1.5,pulse=0,follow=None):
    """things that fall (or rise) for ever inside a box: flower, petal, box (embers, confetti, snow). box_: x0,x1,y0,y1,z0,z1 in the world. They shrink before they touch the lens"""
    rr=random.Random(seed); x0,x1,y0,y1,z0,z1=box_; g=NT('fall%s%d'%(w.name,seed)); T=g.T; c=g.sep(g.at('c','FLOAT_VECTOR')); r=g.sep(g.at('r','FLOAT_VECTOR')); sp=g.add(.65,g.mul(r[0],.7))
    def wrap(c_,lo,hi,vel): return g.add(lo,g.m('FLOORED_MODULO',g.add(g.m('SUBTRACT',c_,lo),g.mul(g.mul(T,vel),sp)),hi-lo))
    ph=g.mul(r[1],tau); x=g.add(wrap(c[0],x0,x1,v[0]),g.mul(g.sin(g.add(g.mul(T,1.5),ph)),sway)); y=g.add(wrap(c[1],y0,y1,v[1]),g.mul(g.cos(g.add(g.mul(T,1.15),g.mul(ph,1.7))),sway)); zz=wrap(c[2],z0,z1,v[2]); ce=g.xyz(x,y,zz)
    edge=g.mul(g.ramp(zz,z0,z0+.5),g.m('SUBTRACT',1,g.ramp(zz,z1-1.2,z1))); sc=g.mul(g.mul(edge,g.life(w)),g.ramp(g.v('DISTANCE',ce,g.cam),near_*.45,near_))
    if pulse: sc=g.mul(sc,g.add(1-pulse,g.mul(pulse,g.sin(g.add(g.mul(T,3.4),g.mul(ph,3))))))
    p=g.rot(g.rot(g.P,'Z',g.add(ph,g.mul(T,g.mul(spin,g.m('SUBTRACT',r[2],.5))))),'X',g.add(g.mul(ph,2),g.mul(g.mul(T,spin),sp))) if kind!='orb' else g.P
    G_=g.end(g.v('ADD',ce,g.v('SCALE',p,sc))); hrt_=plainmat('fxheart','#ffd84a',.5)
    for i,cl in enumerate(cols):
        it=[]
        for _ in range(n//len(cols)): s_=size*rr.choice((.7,1,1,1.4)); it.append(((rr.uniform(x0,x1),rr.uniform(y0,y1),rr.uniform(z0,z1)),(rr.random(),rr.random(),rr.random()),flowerq(s_*1.35) if kind=='flower' else petalq(s_) if kind=='petal' else boxq(s_,s_*(.3 if kind=='flake' else 1))))
        mod(fxmesh('fall',it,[plainmat('fx'+cl+str(em),cl,em),hrt_],w),G_)
def halomat(c,k,soft=2.2):
    nm='halo%s%s%s'%(c,k,soft); m=bpy.data.materials.get(nm)
    if m: return m
    m=bpy.data.materials.new(nm); m.surface_render_method='BLENDED'; nt=m.node_tree; nt.nodes.clear(); n=nt.nodes.new; L=nt.links.new; uv=n('ShaderNodeUVMap'); d=n('ShaderNodeVectorMath'); d.operation='DISTANCE'; d.inputs[1].default_value=(.5,.5,0); L(uv.outputs[0],d.inputs[0]); mr=n('ShaderNodeMapRange'); mr.inputs[1].default_value=0; mr.inputs[2].default_value=.5; mr.inputs[3].default_value=1; mr.inputs[4].default_value=0; L(d.outputs['Value'],mr.inputs[0]); p=n('ShaderNodeMath'); p.operation='POWER'; p.inputs[1].default_value=soft; L(mr.outputs[0],p.inputs[0]); mu=n('ShaderNodeMath'); mu.operation='MULTIPLY'; mu.inputs[1].default_value=k; L(p.outputs[0],mu.inputs[0])
    e=n('ShaderNodeEmission'); e.inputs[0].default_value=(*lin(c),1); L(mu.outputs[0],e.inputs[1]); tr=n('ShaderNodeBsdfTransparent'); ad=n('ShaderNodeAddShader'); L(e.outputs[0],ad.inputs[0]); L(tr.outputs[0],ad.inputs[1]); o=n('ShaderNodeOutputMaterial'); L(ad.outputs[0],o.inputs[0]); return m
def _face(g,ce,sc):
    d=g.v('NORMALIZE',g.v('SUBTRACT',g.cam,ce)); ri=g.v('NORMALIZE',g.v('CROSS_PRODUCT',(0.0012,.0008,1),d)); up=g.v('CROSS_PRODUCT',d,ri); l=g.sep(g.P); return g.v('ADD',g.v('ADD',ce,g.v('SCALE',ri,g.mul(l[0],sc))),g.v('SCALE',up,g.mul(l[1],sc)))
QD=lambda s:[([(-s/2,-s/2,0),(s/2,-s/2,0),(s/2,s/2,0),(-s/2,s/2,0)],0)]
def halo(w,items,c,k=.5,soft=2.2,pulse=.12,t0=None,near_=.6):
    """soft light around lamps: [(place, size)]. Always turned to the camera"""
    rr=random.Random(len(items)); g=NT('halo'+w.name); ce=g.at('c','FLOAT_VECTOR'); r=g.sep(g.at('r','FLOAT_VECTOR')); sc=g.mul(g.mul(g.life(w),g.add(1-pulse,g.mul(pulse,g.sin(g.add(g.mul(g.T,2.6),g.mul(r[0],20)))))),g.ramp(g.v('DISTANCE',ce,g.cam),near_*.5,near_*2))
    if t0: sc=g.mul(sc,g.ramp(g.T,t0,t0+.6))
    return mod(fxmesh('halo',[(p,(rr.random(),0,0),QD(s_)) for p,s_ in items],[halomat(c,k,soft)],w,True),g.end(_face(g,ce,sc)))
def orbs(w,cols,n,box_,size=.09,wander=.8,rise=.15,glow=6,k=.55,seed=3,speed=1.0,em=5,near_=2.0,shape=None):
    """fireflies, spirits, floating lights: a bright cube in a soft halo, drifting and breathing"""
    rr=random.Random(seed); x0,x1,y0,y1,z0,z1=box_
    def grp(kind):
        g=NT('orb%s%s%d'%(kind,w.name,seed)); c=g.sep(g.at('c','FLOAT_VECTOR')); r=g.sep(g.at('r','FLOAT_VECTOR')); T=g.mul(g.T,speed); a=g.mul(r[0],tau); b=g.mul(r[1],tau); q=g.mul(r[2],tau)
        z=g.add(z0,g.m('FLOORED_MODULO',g.add(g.m('SUBTRACT',c[2],z0),g.mul(g.T,rise)),z1-z0)); ed=g.mul(g.ramp(z,z0,z0+.6),g.m('SUBTRACT',1,g.ramp(z,z1-1.5,z1)))
        ce=g.xyz(g.add(c[0],g.mul(wander,g.add(g.sin(g.add(g.mul(T,.9),a)),g.mul(.5,g.sin(g.add(g.mul(T,2.1),b)))))),g.add(c[1],g.mul(wander,g.cos(g.add(g.mul(T,.8),b)))),g.add(z,g.mul(wander*.5,g.sin(g.add(g.mul(T,1.3),q)))))
        sc=g.mul(g.mul(ed,g.life(w)),g.mul(g.add(.62,g.mul(.38,g.sin(g.add(g.mul(T,2.7),g.mul(q,2))))),g.ramp(g.v('DISTANCE',ce,g.cam),near_*.5,near_*1.2)))
        return g.end(_face(g,ce,sc) if kind=='h' else g.v('ADD',ce,g.v('SCALE',g.P,sc)))
    A,B_=grp('b'),grp('h')
    for cl in cols:
        it=[((rr.uniform(x0,x1),rr.uniform(y0,y1),rr.uniform(z0,z1)),(rr.random(),rr.random(),rr.random()),rr.choice((.6,1,1,1.5))) for _ in range(n//len(cols))]
        mod(fxmesh('orb',[(p,r,shape(size*q) if shape else boxq(size*q)) for p,r,q in it],[plainmat('orb'+cl+str(em),cl,em)],w),A); mod(fxmesh('orbh',[(p,r,QD(size*q*glow)) for p,r,q in it],[halomat(cl,k)],w,True),B_)
def lanternq(s): return [(q,m) for q,m in boxq(s,s*1.35)]
def butterflies(w,cols,n,box_,size=.26,seed=2,speed=1.0,near_=1.6):
    """pixel butterflies with beating wings"""
    rr=random.Random(seed); x0,x1,y0,y1,z0,z1=box_; g=NT('fly%s%d'%(w.name,seed)); T=g.mul(g.T,speed); c=g.sep(g.at('c','FLOAT_VECTOR')); r=g.sep(g.at('r','FLOAT_VECTOR')); a=g.mul(r[0],tau); b=g.mul(r[1],tau); th=g.add(a,g.mul(T,g.add(.6,g.mul(r[2],.8)))); R=g.add(.8,g.mul(r[1],1.6))
    ce=g.xyz(g.add(c[0],g.mul(R,g.cos(th))),g.add(c[1],g.mul(R,g.sin(th))),g.add(c[2],g.add(g.mul(.45,g.sin(g.add(g.mul(T,2.3),b))),g.mul(.10,g.sin(g.add(g.mul(T,11),a)))))); l=g.sep(g.P); fl=g.add(.35,g.mul(.95,g.sin(g.add(g.mul(g.T,17),g.mul(b,3))))); ax=g.m('ABSOLUTE',l[0]); p=g.xyz(g.mul(l[0],g.cos(fl)),l[1],g.add(l[2],g.mul(ax,g.sin(fl)))); p=g.rot(g.rot(p,'X',.5),'Z',th); sc=g.mul(g.life(w),g.ramp(g.v('DISTANCE',ce,g.cam),near_*.5,near_)); G_=g.end(g.v('ADD',ce,g.v('SCALE',p,sc))); WG=['.oo.','oxxo','oxwo','.oxo','.oo.']
    for cl,ed in cols:
        it=[]
        for _ in range(max(1,n//len(cols))):
            s_=size*rr.uniform(.8,1.3)/4; q=[]
            for sg in (-1,1):
                for j,row in enumerate(WG):
                    for i,ch in enumerate(row):
                        if ch!='.': X=sg*(i+.3)*s_; X2=sg*(i+1.3)*s_; Y=(2-j)*s_; q.append(([(X,Y,0),(X2,Y,0),(X2,Y+s_,0),(X,Y+s_,0)],{'o':1,'x':0,'w':2}[ch]))
            q+=[([(-s_*.25,-2.4*s_,.01),(s_*.25,-2.4*s_,.01),(s_*.25,2.9*s_,.01),(-s_*.25,2.9*s_,.01)],3)]; it.append(((rr.uniform(x0,x1),rr.uniform(y0,y1),rr.uniform(z0,z1)),(rr.random(),rr.random(),rr.random()),q))
        mod(fxmesh('bfly',it,[plainmat('bf'+cl,cl,1.1),plainmat('be'+ed,ed,.35),plainmat('bfw','#fffdf0',1.4),plainmat('bfb','#2a1c30',.1)],w),G_)
PET={'rose':('#c8285a','#ff5a8c','#ffb0cc'),'pink':('#e85a9c','#ff9ac8','#ffe0f0'),'gold':('#f08a1c','#ffc23a','#fff0a0'),'violet':('#6a3ad0','#a678ff','#e6d4ff'),'blue':('#2a5ae0','#5ab0ff','#d0f0ff'),'mint':('#1a9a8a','#5ae6c8','#dcfff4'),'white':('#ffb8d8','#fff0f6','#ffffff'),'fire':('#d8281c','#ff7a34','#ffd87a')}
def petalcells(n=7,wd=3):
    """one petal of small blocks: (along, across, lift, tone 0..2)"""
    C_=[]
    for i in range(n):
        h=wd*sin(pi*min(1,(i+1.2)/(n+.9))**.8)
        for j in range(-wd,wd+1):
            if abs(j)<=h: C_.append((i+.6,j,(j*j)*.10+(i*i)*.035,min(2,int((i+abs(j)*.4)/n*3))))
    return C_
def blooms(w,items,tilt=30,near_=.1,em=.30,center='#ffd23c'):
    """giant block flowers that open: (place of the flower, size of one block, colour name, second when it opens, how far open 0..1). Two rings of petals and a glowing heart"""
    kinds=sorted({q[2] for q in items}); rr=random.Random(7)
    g=NT('bloom'+w.name+str(len(items))+str(tilt)); ce=g.at('c','FLOAT_VECTOR'); r=g.sep(g.at('r','FLOAT_VECTOR')); u=g.m('MAXIMUM',g.m('SUBTRACT',g.T,r[0]),0); e=g.m('SUBTRACT',1,g.mul(g.m('POWER',2.718,g.mul(u,-4.2)),g.cos(g.mul(u,7.5)))); br=g.mul(.05,g.sin(g.add(g.mul(g.T,2.4),g.mul(r[0],9))))
    an=g.add(g.add(-1.42,g.mul(e,r[1])),br); p=g.rot(g.rot(g.P,'Y',an),'Z',r[2]); p=g.rot(p,'X',g.add(-rad(tilt)*1.0,g.mul(.07,g.sin(g.add(g.mul(g.T,1.6),g.mul(r[0],5)))))); sc=g.mul(g.ramp(u,0,.35),g.life(w,.01,.3)); G_=g.end(g.v('ADD',ce,g.v('SCALE',p,sc)))
    for kd in kinds:
        it=[]
        for (loc,s_,k_,t0,op) in items:
            if k_!=kd: continue
            a0=rr.random()
            for ring,(n,ln,wd,ex) in enumerate(((7,8,3,1.32),(6,6,2,.85))):
                for i in range(n):
                    az=(i+ring*.5+a0)/n*tau; qs=[]
                    for x,y,z,t_ in petalcells(ln,wd):
                        for q,m in boxq(s_*1.02,s_*.7): qs.append(([(a+x*s_,b+y*s_,c+z*s_+ring*s_*.8) for a,b,c in q],t_))
                    it.append((loc,(t0+ring*.10+i*.018,ex*op,az),qs))
            hq=[]
            for a in range(-1,2):
                for b in range(-1,2):
                    if abs(a)+abs(b)<2:
                        for q,m in boxq(s_*1.02,s_*1.6): hq.append(([(x+a*s_,y+b*s_,z+1.5*s_) for x,y,z in q],3))
            it.append((loc,(t0,1.42,0),hq))
        mod(fxmesh('bloom',it,[plainmat('pt'+kd+str(i),c,em) for i,c in enumerate(PET[kd])]+[plainmat('ptc'+center,center,2.4)],w),G_)
def stems(w,items,down):
    """green stems under the giant flowers: (place, block size, ground height)"""
    for loc,s_,_,t0,_ in items:
        n=int((loc[2]-down)/s_/1.6)+1; it=[((loc[0]+.5*s_*sin(k*.5),loc[1]-s_*(n-k)*.10,down+(k+.5)*s_*1.6),(s_*1.5,s_*1.5,s_*1.62)) for k in range(n)]+[((loc[0]+sg*s_*(2+j),loc[1],down+(n*.45+j*.5)*s_*1.6),(s_*1.2,s_*2.4,s_*.8)) for sg in (-1,1) for j in range(3)]
        cubes(it,plainmat('stem','#3aa85a',.12),w,'stem').visible_shadow=False
def comet(w,col,n,R,H,turns,loc,t0,t1,speed=.55,size=.075,seed=1,flat=1.0,k=.55):
    """a ribbon of light that winds up round the couple. loc: place, or fn(t)"""
    rr=random.Random(seed)
    def grp(h):
        g=NT('comet'+str(h)+str(seed)+w.name); r=g.sep(g.at('r','FLOAT_VECTOR')); s_=r[0]; a=g.add(g.mul(s_,turns*tau),g.add(g.mul(g.T,2.2),seed)); q=g.m('FLOORED_MODULO',g.m('SUBTRACT',g.mul(g.T,speed),s_),1.0); tail=g.m('POWER',g.m('SUBTRACT',1,q),2.2); jit=g.mul(g.m('SUBTRACT',r[1],.5),.22); rad_=g.add(R,g.add(jit,g.mul(.12,g.sin(g.add(g.mul(s_,17),g.T))))); ce=g.xyz(g.mul(rad_,g.cos(a)),g.mul(g.mul(rad_,flat),g.sin(a)),g.add(g.mul(s_,H),g.mul(g.m('SUBTRACT',r[2],.5),.2))); sc=g.mul(g.mul(tail,g.mul(g.ramp(g.T,t0,t0+.4),g.m('SUBTRACT',1,g.ramp(g.T,t1-.3,t1)))),g.ramp(g.v('DISTANCE',ce,g.cam),.7,1.8)); return g.end(_face(g,ce,sc) if h else g.v('ADD',ce,g.v('SCALE',g.P,sc)))
    it=[((0,0,0),((i+rr.random())/n,rr.random(),rr.random()),rr.choice((.6,1,1.5))) for i in range(n)]
    for h,o in ((0,fxmesh('comet',[(c,r,boxq(size*q)) for c,r,q in it],[plainmat('cm'+col,col,5)],None)),(1,fxmesh('cometh',[(c,r,QD(size*6*q)) for c,r,q in it[::2]],[halomat(col,k)],None,True))):
        mod(o,grp(h)); show(o,t0,t1)
        if callable(loc):
            for f in range(int(t0*FPS)-1,int(t1*FPS)+2): o.location=loc(f/FPS); o.keyframe_insert('location',frame=f)
        else: o.location=loc
def aurora(w,items,k=.8,t0=0):
    """curtains of light in the sky: (x0,x1,y,z,height,bottom colour,top colour,seed)"""
    for x0,x1,y,z,h,c1,c2,sd in items:
        n=90; vs=[];fs=[];uv=[]
        for i in range(n+1): x=lerp(x0,x1,i/n); vs+=[(x,y,z),(x,y,z+h)]
        for i in range(n): fs.append((2*i,2*i+2,2*i+3,2*i+1)); uv+=[i/n,0,(i+1)/n,0,(i+1)/n,1,i/n,1]
        me=bpy.data.meshes.new('aur'); me.from_pydata(vs,[],fs); u=me.uv_layers.new(); u.data.foreach_set('uv',uv); m=bpy.data.materials.new('aur'); m.surface_render_method='BLENDED'; nt=m.node_tree; nt.nodes.clear(); n_=nt.nodes.new; L=nt.links.new; U=n_('ShaderNodeUVMap'); sp=n_('ShaderNodeSeparateXYZ'); L(U.outputs[0],sp.inputs[0]); mx=n_('ShaderNodeMix'); mx.data_type='RGBA'; mx.inputs[6].default_value=(*lin(c1),1); mx.inputs[7].default_value=(*lin(c2),1); L(sp.outputs[1],mx.inputs[0])
        wv=n_('ShaderNodeTexNoise'); wv.noise_dimensions='4D'; mp=n_('ShaderNodeVectorMath'); mp.operation='MULTIPLY'; mp.inputs[1].default_value=(26,.5,1); L(U.outputs[0],mp.inputs[0]); L(mp.outputs[0],wv.inputs['Vector']); wv.inputs['Scale'].default_value=1; [(setattr(wv.inputs['W'],'default_value',v),wv.inputs['W'].keyframe_insert('default_value',frame=f)) for f,v in ((0,sd),(1038,sd+18))]
        cr=n_('ShaderNodeMapRange'); cr.inputs[1].default_value=.38; cr.inputs[2].default_value=.72; L(wv.outputs[0],cr.inputs[0]); fa=n_('ShaderNodeValToRGB'); fa.color_ramp.elements[0].color=(0,0,0,1); fa.color_ramp.elements[1].position=.18; e2=fa.color_ramp.elements.new(1.0); e2.color=(0,0,0,1); L(sp.outputs[1],fa.inputs[0]); ex=n_('ShaderNodeValToRGB'); ex.color_ramp.elements[0].color=(0,0,0,1); ex.color_ramp.elements[1].position=.2; e3=ex.color_ramp.elements.new(.8); e3.color=(1,1,1,1); e4=ex.color_ramp.elements.new(1.0); e4.color=(0,0,0,1); L(sp.outputs[0],ex.inputs[0])
        a=n_('ShaderNodeMath'); a.operation='MULTIPLY'; L(cr.outputs[0],a.inputs[0]); L(fa.outputs[0],a.inputs[1]); b=n_('ShaderNodeMath'); b.operation='MULTIPLY'; L(a.outputs[0],b.inputs[0]); L(ex.outputs[0],b.inputs[1]); st=n_('ShaderNodeMath'); st.operation='MULTIPLY'; L(b.outputs[0],st.inputs[0])
        for t,q in ((w.tin,0 if w.enter!='cut' and w.tin>0 else k),(w.tin+.9,k),(w.tout,k),(w.tout+.4,0)):
            if t<90: st.inputs[1].default_value=q; st.inputs[1].keyframe_insert('default_value',frame=t*FPS)
        e=n_('ShaderNodeEmission'); L(mx.outputs[2],e.inputs[0]); L(st.outputs[0],e.inputs[1]); tr=n_('ShaderNodeBsdfTransparent'); ad=n_('ShaderNodeAddShader'); L(e.outputs[0],ad.inputs[0]); L(tr.outputs[0],ad.inputs[1]); o_=n_('ShaderNodeOutputMaterial'); L(ad.outputs[0],o_.inputs[0]); me.materials.append(m); o=link(bpy.data.objects.new('aur',me)); o.visible_shadow=False; showcut(o,w) if 'cut' in(w.enter,w.leave) else show(o,w.tin,w.tout+.5 if w.tout<90 else 999)
        g=NT('aur'+w.name+str(sd)); q=g.sep(g.P); s_=abs(x1-x0); f1=g.sin(g.add(g.mul(q[0],14/s_),g.add(g.mul(g.T,.9),sd))); f2=g.sin(g.add(g.mul(q[0],31/s_),g.mul(g.T,-1.4))); mod(o,g.end(g.xyz(q[0],g.add(q[1],g.add(g.mul(f1,s_*.05),g.mul(f2,s_*.018))),g.add(q[2],g.mul(f1,h*.10)))))
_PM={}
def puffs(w,items,cols=('puffa','puffb','puffc'),em=0,t0=None):
    """round block clouds: (x,y,z,block size,seed 0-5,drift m/s). cols: top, middle, bottom"""
    for x,y,z,s_,sd,v in items:
        ky=(sd%6,cols)
        if ky not in _PM:
            rr=random.Random(sd%6+20); P=lump([(0,0,0,7,4,4)]+[(rr.randint(-9,9),rr.randint(-2,2),rr.randint(-2,2),rr.uniform(3.4,6),rr.uniform(3,4.4),rr.uniform(2.6,4.6)) for _ in range(6)]); P={k for k in P if k[2]>-4}; S={k:cols[0] if k[2]>1 else cols[1] if k[2]>-2 else cols[2] for k in P}; _PM[ky]=[o.data for o in tomesh(facegen(S,1,em=em),'puff'+str(sd))]; [bpy.data.objects.remove(o) for o in list(bpy.data.objects) if o.name.startswith('puff'+str(sd)) and not o.animation_data and o.data in _PM[ky]]
        for me in _PM[ky]:
            o=link(bpy.data.objects.new('puffo',me)); o.visible_shadow=False; o.scale=(s_,)*3; a=w.tin if t0 is None else t0; showcut(o,w) if 'cut' in(w.enter,w.leave) and t0 is None else show(o,a,w.tout+.55 if w.tout<90 else 999); b=min(w.tout,DUR)+.6
            for t in (a,b): o.location=(x+v*(t-a),y,z); o.keyframe_insert('location',frame=t*FPS)
            for t,q in ([(a,.01),(a+.55,1)] if w.enter!='cut' and a>0 else [])+([(w.tout,1),(w.tout+.5,.01)] if w.leave!='cut' and w.tout<90 else []): o.scale=(s_*q,)*3; o.keyframe_insert('scale',frame=t*FPS)
def shootstars(w,items,c='#e8f4ff'):
    """(start second, from, to, thickness)"""
    for t,a,b,s_ in items:
        a,b=V3(a),V3(b); L=(b-a).length*.34; o=cubes([((0,0,-L*i/14),(s_*(1-i/15),)*2+(L/14*1.02,)) for i in range(15)],plainmat('shoot'+c,c,7,fog=False),None,'shoot'); o.visible_shadow=False; o.rotation_euler=(b-a).to_track_quat('Z','Y').to_euler(); show(o,t,t+.75)
        for u in (0,1): o.location=a.lerp(b,u); o.keyframe_insert('location',frame=(t+u*.7)*FPS)
        for u,q in ((0,.05),(.25,1),(.8,1),(1,.05)): o.scale=(q,q,1); o.keyframe_insert('scale',frame=(t+u*.7)*FPS)
def whale(w,path,size=.55,t0=None,t1=None):
    """a gentle whale made of night sky that swims through the air. path(t) -> (x,y,z,yaw degrees, roll)"""
    S={}
    for i in range(-14,13):
        u=(i+14)/26; hw=6.2*math.sqrt(max(0,sin(pi*min(1,.10+u*.92))))**1.0*(.35+.65*sm(u,0,.55)); hh=hw*.86
        for j in range(-8,9):
            for k in range(-7,8):
                if hw>0 and (j/hw)**2+(k/hh)**2<=1: S[(i,j,k)]='whaleb' if k<-hh*.30 and j%2 else 'whalew' if k<-hh*.30 else ('starblock' if (i*7+j*13+k*5)%41==0 else 'whale')
    for sg in (-1,1):
        S[(8,sg*6,0)]='shine'; S[(9,sg*6,0)]='navy_wool'; S[(9,sg*5,0)]='navy_wool'; S[(8,sg*5,1)]='shine'
    B=noshadow(solo(S,size,(0,0,0),.12,'whale')); F1,F2=[],[]
    D={}
    for sg in (-1,1):
        for a in range(0,8):
            for b in range(-2,3-a//3): D[(b-a//2,sg*(a+1),0)]='whale' if a%7 else 'whalew'
    T_=noshadow(solo(D,size,(0,0,0),.12,'wtail')); FN=[]
    for sg in (-1,1): FN.append((sg,noshadow(solo({(b-a//2,sg*a,0):'whale' for a in range(0,8) for b in range(-2,3-a//3)},size,(0,0,0),.12,'wfin'))))
    e=link(bpy.data.objects.new('whale',None)); a=w.tin if t0 is None else t0; z_=w.tout if t1 is None else t1
    for o in B+T_+[x for _,q in FN for x in q]: o.parent=e; (showcut(o,w) if t0 is None else show(o,a,z_))
    for o in T_: o.location=(-14.5*size,0,.4*size)
    for sg,q in FN:
        for o in q: o.location=(3*size,sg*5*size,-2*size)
    for f in range(int(a*FPS)-2,int(min(z_,DUR)*FPS)+20,2):
        t=f/FPS; x,y,z,yw,rl=path(t); e.location=(x,y,z+.6*sin(t*1.6)); e.rotation_euler=(rad(rl),rad(5*sin(t*1.6+1)),rad(yw)); [e.keyframe_insert(p,frame=f) for p in('location','rotation_euler')]
        for o in T_: o.rotation_euler=(0,rad(24*sin(t*2.6)),0); o.keyframe_insert('rotation_euler',frame=f)
        for sg,q in FN:
            for o in q: o.rotation_euler=(rad(sg*(-18-20*sin(t*1.7))),0,rad(-20*sg)); o.keyframe_insert('rotation_euler',frame=f)
    return e
def spots(w,items,k=.55):
    """moving stage lights: (lamp place, first target, second target, width, colour, seconds for one swing)"""
    for a,b,c,wd,col,per in items:
        m=bpy.data.materials.get('spot'+col)
        if not m:
            m=bpy.data.materials.new('spot'+col); m.surface_render_method='BLENDED'; nt=m.node_tree; nt.nodes.clear(); n=nt.nodes.new; L=nt.links.new; U=n('ShaderNodeUVMap'); sp=n('ShaderNodeSeparateXYZ'); L(U.outputs[0],sp.inputs[0]); x1=n('ShaderNodeMath'); x1.operation='PINGPONG'; x1.inputs[1].default_value=.5; L(sp.outputs[0],x1.inputs[0]); x2=n('ShaderNodeMath'); x2.operation='MULTIPLY'; x2.inputs[1].default_value=2*k; L(x1.outputs[0],x2.inputs[0]); y=n('ShaderNodeMath'); y.operation='SUBTRACT'; y.inputs[0].default_value=1; L(sp.outputs[1],y.inputs[1]); z=n('ShaderNodeMath'); z.operation='MULTIPLY'; L(x2.outputs[0],z.inputs[0]); L(y.outputs[0],z.inputs[1]); e=n('ShaderNodeEmission'); e.inputs[0].default_value=(*lin(col),1); L(z.outputs[0],e.inputs[1]); tr=n('ShaderNodeBsdfTransparent'); ad=n('ShaderNodeAddShader'); L(e.outputs[0],ad.inputs[0]); L(tr.outputs[0],ad.inputs[1]); o_=n('ShaderNodeOutputMaterial'); L(ad.outputs[0],o_.inputs[0])
        a,b,c=V3(a),V3(b),V3(c); Ln=(b-a).length; me=bpy.data.meshes.new('spot'); h=wd/2; me.from_pydata([(-h*.08,0,0),(h*.08,0,0),(h,0,Ln),(-h,0,Ln)],[],[(0,1,2,3)]); u=me.uv_layers.new(); u.data.foreach_set('uv',[0,0,1,0,1,1,0,1]); me.materials.append(m); o=link(bpy.data.objects.new('spot',me)); o.visible_shadow=False; o.location=a; showcut(o,w) if 'cut' in(w.enter,w.leave) else show(o,w.tin,w.tout+.3)
        if w.leave!='cut':
            for t,q_ in ((w.tout,1),(w.tout+.5,.01)): o.scale=(q_,1,1); o.keyframe_insert('scale',frame=t*FPS)
            o.hide_render=True; o.keyframe_insert('hide_render',frame=(w.tout+.52)*FPS)
        for f in range(int(w.tin*FPS)-1,int(w.tout*FPS)+12,2): q=b.lerp(c,.5+.5*sin(f/FPS*tau/per+a.x)); d=(q-a).normalized(); x=d.cross(V3((0,1,0))).normalized(); y=d.cross(x); o.rotation_euler=Matrix((x,y,d)).transposed().to_euler('XYZ',o.rotation_euler); o.keyframe_insert('rotation_euler',frame=f)
def splash(w,n,box_,z,c='#cfe8ff',size=.05,seed=5,rate=2.4):
    """rain drops that hit the ground: little crowns that jump and rings that open"""
    rr=random.Random(seed); x0,x1,y0,y1=box_; g=NT('spl'+w.name); ce=g.at('c','FLOAT_VECTOR'); r=g.sep(g.at('r','FLOAT_VECTOR')); u=g.m('FRACT',g.add(g.mul(g.T,rate),r[0])); l=g.sep(g.P); sp=g.add(1,g.mul(u,3.2)); up=g.mul(g.mul(u,g.m('SUBTRACT',1,u)),1.0); s_=g.m('SUBTRACT',1,u); mod(fxmesh('splash',[((rr.uniform(x0,x1),rr.uniform(y0,y1),z),(rr.random(),0,0),[([(p[0]+.07*cos(a),p[1]+.07*sin(a),p[2]) for p in q],m) for a in np.linspace(0,tau,6)[:-1] for q,m in boxq(size*.7)]) for _ in range(n)],[plainmat('spl'+c,c,.35)],w),g.end(g.v('ADD',ce,g.xyz(g.mul(l[0],sp),g.mul(l[1],sp),g.mul(g.add(up,l[2]),1)))))
def garland(w,a,b,sag,cols,s_=.16,n=None,lights=None):
    """string of flowers or lights between two places, swinging a little"""
    a,b=V3(a),V3(b); n=n or int((b-a).length/(s_*1.5)); it={c:[] for c in cols}; hl=[]
    for i in range(n+1): u=i/n; p=a.lerp(b,u)-V3((0,0,sag*4*u*(1-u))); it[cols[i%len(cols)]].append((tuple(p),(s_,)*3)); hl.append((p,s_*5)) if lights and i%3==0 else None
    for c,q in it.items():
        o=cubes(q,plainmat('gar'+c,c,1.6 if lights else .45),w,'garland'); o.visible_shadow=False
    if hl: halo(w,hl,lights,.45)
def swaying():
    """every flower, blade of grass and leaf in the film moves in the wind"""
    gs={}
    for k,(am,sp) in {'mc_see':(.16,2.2),'mc_leaf':(.05,1.6)}.items():
        g=NT('SWAY'+k); c=g.sep(g.at('c','FLOAT_VECTOR')); p=g.sep(g.P); h=g.m('MAXIMUM',g.m('SUBTRACT',p[2],c[2]),0) if k=='mc_see' else 1; ph=g.add(g.mul(g.T,sp),g.add(g.mul(c[0],.55),g.mul(c[1],.8))); gs[k]=g.end(g.xyz(g.add(p[0],g.mul(g.mul(h,am),g.sin(ph))),g.add(p[1],g.mul(g.mul(h,am*.6),g.cos(g.mul(ph,1.3)))),p[2]))
    for o in bpy.data.objects:
        if o.type=='MESH' and o.data.materials and o.data.materials[0] and o.data.materials[0].name in gs and 'c' in o.data.attributes: m=o.modifiers.new('SW','NODES'); m.node_group=gs[o.data.materials[0].name]; o.modifiers.move(len(o.modifiers)-1,0)
