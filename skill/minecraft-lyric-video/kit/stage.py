# stage: everything a song film needs except the song itself. Load it with exec() so it shares names with song.py
import sys,os,time; sys.path.insert(0,os.getcwd()); import bpy
bpy.ops.wm.read_factory_settings(use_empty=True); bpy.context.preferences.edit.keyframe_new_interpolation_type='LINEAR'
from eng import *
random.seed(4); t00=time.time(); s=bpy.context.scene; ASP=9/16; NC=0; SIGNS=[]
def start(frames,beat_,first,changes,speeds,x=.5,styles=()):
    """frames at 30 fps, beat length and first strong beat (s), change times (first is 0), walking speeds [(s, m/s)]. styles: for each change (how the old set leaves, how the new one arrives): grow drop rise slide cut"""
    global N,DUR,BEAT,B0,T,VK,_y,_ph,PX,WD
    N,BEAT,B0,VK,PX=frames,beat_,first,speeds,x; DUR=N/FPS; T=list(changes)+[99]
    s.frame_start=0; s.frame_end=N-1; s.render.fps=FPS; s.render.resolution_x,s.render.resolution_y=1080,1920
    s.view_settings.view_transform='AgX'; s.view_settings.look='AgX - Base Contrast'; s.render.engine='BLENDER_EEVEE'; s.eevee.use_raytracing=True; s.eevee.shadow_pool_size='1024'; s.eevee.shadow_resolution_scale=.7; s.eevee.taa_render_samples=16; s.render.use_motion_blur=True; s.render.motion_blur_shutter=.35
    _y=[0.0]; _ph=[0.0]; st=BEAT if BEAT<.6 else BEAT/2          # one step on each beat, or two on slow songs
    for i in range(int(240*(DUR+3))): v=pl(VK,i/240); _y.append(_y[-1]+v/240); _ph.append(_ph[-1]+(pi/st)*(1+.45*sm(v,1.4,2.6))/240*(1 if v>.02 else 0))
    global ST; ST=list(styles)+[('grow','grow')]*(len(T)-1-len(styles)); WD=[World('w%d'%i,T[i],T[i+1],C(T[i]),C(T[i+1]),i+3,ST[i-1][1] if i else 'grow',ST[i][0]) for i in range(len(T)-1)]; return WD
def pl(K,t):
    for (a,x),(b,y) in zip(K,K[1:]):
        if t<b: return x+(y-x)*sm(t,a,b) if t>a else x
    return K[-1][1]
def at(A,t): x=min(max(t*240,0),len(A)-2); i=int(x); return A[i]+(A[i+1]-A[i])*(x-i)
C=lambda t:V3((PX,at(_y,t),0)); cy=lambda t:at(_y,t)
near=lambda q:(abs(q[0]-.5)<20 and -14<q[1]-NC<18)
def nz(x,y,k,seed=0): return noise.noise(V3((x*k,y*k,seed+.5)))
def ground(w,x0,x1,y0,y1,hf,top,under='dirt',lane=None,deco=None):
    W=w.W; H={}
    for x in range(x0,x1):
        for y in range(y0,y1):
            h=hf(x,y); H[(x,y)]=h; b=top(x,y) if callable(top) else top
            for z in range(h-2,h): W[(x,y,z)]=b if z==h-1 else under
            ln_=lane(x,y) if lane else None
            if ln_: W[(x,y,h-1)]=ln_
            elif deco: 
                q=deco(x,y,h)
                if q: W[(x,y,h)]=q
    return H
FLU=[]
def flurry(*a,**k): FLU.append((a,k))          # made at the end, when the camera path is known
def _flurry(w,cols,n,box_,v,size,em=.25,seed=5):
    rr=random.Random(seed); x0,x1,y0,y1,z0,z1=box_; tl=min(w.tout,DUR)-w.tin+1.4; ks=np.arange(0,tl,.04); cams=np.array([campose(min(w.tin+k,DUR))[0]-V3(v)*k for k in ks]); far=.75+9*size
    for i,c in enumerate(cols):
        it=[((rr.uniform(x0,x1)-v[0]*tl/2,rr.uniform(y0,y1)-v[1]*tl/2,rr.uniform(z0,z1)-v[2]*tl*rr.random()),(size*rr.uniform(.7,1.3),size*rr.uniform(.7,1.3),size*(.35 if size<.09 else 1))) for _ in range(n//len(cols))]
        it=[q for q in it if np.linalg.norm(cams-np.array(q[0]),axis=1).min()>far]          # none may fly into the lens
        o=cubes(it,plainmat('fl'+c+str(em),c,em),w,'flurry'); o.visible_shadow=False
        for f,k in ((w.tin*FPS-2,-2/FPS),((w.tin+tl)*FPS,tl)): o.location=[q*k for q in v]; o.keyframe_insert('location',frame=f)
def sunrot(v): return V3([-k for k in v]).to_track_quat('-Z','Y')
REFL=.45; SGLOW=1.0        # how much of the sky the light and the reflections see; how strong the sky glows round the sun
def sky(SK,moods=()):
    """one row per world: horizon, top, sun colour, sun strength, sun direction (from), haze, soft light, soft light colour, ambient colour, rim colour, rim strength.
    moods: (time, row, seconds): the light of the same world jumps to a new look, for example on a beat"""
    global fo,ro
    g=foggroup(); wd=bpy.data.worlds.new('W'); s.world=wd; nt=wd.node_tree; nt.nodes.clear(); n=nt.nodes.new; L=nt.links.new; tc=n('ShaderNodeTexCoord'); sp=n('ShaderNodeSeparateXYZ'); mr=n('ShaderNodeMapRange'); mr.interpolation_type='SMOOTHSTEP'; mr.inputs[1].default_value=-.02; mr.inputs[2].default_value=.62; hz=n('ShaderNodeRGB'); zn=n('ShaderNodeRGB'); mx=n('ShaderNodeMix'); mx.data_type='RGBA'; bg=n('ShaderNodeBackground'); ow=n('ShaderNodeOutputWorld')
    sd_=n('ShaderNodeCombineXYZ'); nz_=n('ShaderNodeVectorMath'); nz_.operation='NORMALIZE'; L(tc.outputs['Generated'],nz_.inputs[0]); dt_=n('ShaderNodeVectorMath'); dt_.operation='DOT_PRODUCT'; L(nz_.outputs[0],dt_.inputs[0]); L(sd_.outputs[0],dt_.inputs[1]); sc_=n('ShaderNodeRGB'); gl_=n('ShaderNodeValue'); ad_=[]
    for pw_,am_ in ((6,.30),(40,.55)): a_=n('ShaderNodeMath'); a_.operation='POWER'; a_.inputs[1].default_value=pw_; c_=n('ShaderNodeMath'); c_.operation='MAXIMUM'; c_.inputs[1].default_value=0; L(dt_.outputs[1],c_.inputs[0]); L(c_.outputs[0],a_.inputs[0]); b_=n('ShaderNodeMath'); b_.operation='MULTIPLY'; b_.inputs[1].default_value=am_; L(a_.outputs[0],b_.inputs[0]); ad_.append(b_)
    su_=n('ShaderNodeMath'); L(ad_[0].outputs[0],su_.inputs[0]); L(ad_[1].outputs[0],su_.inputs[1]); mu_=n('ShaderNodeMath'); mu_.operation='MULTIPLY'; L(su_.outputs[0],mu_.inputs[0]); L(gl_.outputs[0],mu_.inputs[1]); gm_=n('ShaderNodeVectorMath'); gm_.operation='SCALE'; L(sc_.outputs[0],gm_.inputs[0]); L(mu_.outputs[0],gm_.inputs[3]); ga_=n('ShaderNodeVectorMath'); ga_.operation='ADD'; rm_=n('ShaderNodeMix'); rm_.data_type='RGBA'; rm_.inputs[0].default_value=REFL
    L(tc.outputs['Generated'],sp.inputs[0]); L(sp.outputs[2],mr.inputs[0]); L(mr.outputs[0],mx.inputs[0]); L(hz.outputs[0],mx.inputs[6]); L(zn.outputs[0],mx.inputs[7]); L(mx.outputs[2],ga_.inputs[0]); L(gm_.outputs[0],ga_.inputs[1]); L(ga_.outputs[0],bg.inputs[0]); am=n('ShaderNodeRGB'); b2=n('ShaderNodeBackground'); L(am.outputs[0],rm_.inputs[6]); L(ga_.outputs[0],rm_.inputs[7]); L(rm_.outputs[2],b2.inputs[0]); lp=n('ShaderNodeLightPath'); mw=n('ShaderNodeMixShader'); L(lp.outputs['Is Camera Ray'],mw.inputs[0]); L(b2.outputs[0],mw.inputs[1]); L(bg.outputs[0],mw.inputs[2]); L(mw.outputs[0],ow.inputs[0])
    rl=bpy.data.lights.new('Rim','POINT'); rl.use_shadow=False; rl.shadow_soft_size=.5; rl.specular_factor=0; ro=link(bpy.data.objects.new('Rim',rl)); SK=[tuple(r)+(('#8088a8','#ffe0c0',90)[len(r)-8:] if len(r)<11 else ()) for r in SK]
    sl=bpy.data.lights.new('Sun','SUN'); sl.angle=.012; so=link(bpy.data.objects.new('Sun',sl)); so.rotation_mode='QUATERNION'; fl=bpy.data.lights.new('Fill','POINT'); fl.use_shadow=False; fl.shadow_soft_size=1.2; fl.specular_factor=0; fo=link(bpy.data.objects.new('Fill',fl)); pq=None
    fill_=lambda r:tuple(r)+(('#8088a8','#ffe0c0',90)[len(r)-8:] if len(r)<11 else ()); EV=sorted([(T[i],SK[i],.03 if i and 'cut' in ST[i-1] else globals().get('SKB',{}).get(i,1.0)) for i in range(len(SK))]+[(m[0],fill_(m[1]),m[2] if len(m)>2 else .12) for m in moods],key=lambda e:e[0])
    for f in range(0,N+1):
        t=f/FPS; i=max(k for k in range(len(EV)) if EV[k][0]<=t+1e-6); t0_,_,bl_=EV[i]; u=(sm(t,t0_+(.05 if bl_>.5 else 0),t0_+bl_+(.05 if bl_>.5 else 0)) if bl_>.04 else 1) if i else 1; A,B=EV[max(i-1,0)][1],EV[i][1]; mixc=lambda a,b:[lerp(x,y,u) for x,y in zip(lin(a),lin(b))]
        for soc,v in ((hz.outputs[0],mixc(A[0],B[0])),(zn.outputs[0],mixc(A[1],B[1])),(g.nodes['C'].outputs[0],mixc(A[0],B[0]))): soc.default_value=(*v,1); soc.keyframe_insert('default_value',frame=f)
        sv_=V3(A[4]).normalized().lerp(V3(B[4]).normalized(),u).normalized(); sc_.outputs[0].default_value=(*mixc(A[2],B[2]),1); sc_.outputs[0].keyframe_insert('default_value',frame=f); gl_.outputs[0].default_value=SGLOW*min(1.6,lerp(A[3],B[3],u)*.45); gl_.outputs[0].keyframe_insert('default_value',frame=f)
        for k_ in range(3): sd_.inputs[k_].default_value=sv_[k_]; sd_.inputs[k_].keyframe_insert('default_value',frame=f)
        k=g.nodes['K'].outputs[0]; k.default_value=lerp(A[5],B[5],u); k.keyframe_insert('default_value',frame=f)
        sl.color=mixc(A[2],B[2]); sl.energy=lerp(A[3],B[3],u); fl.color=mixc(A[7],B[7]); fl.energy=lerp(A[6],B[6],u); am.outputs[0].default_value=(*mixc(A[8],B[8]),1); am.outputs[0].keyframe_insert('default_value',frame=f); rl.color=mixc(A[9],B[9]); rl.energy=lerp(A[10],B[10],u); [a.keyframe_insert(p,frame=f) for a,p in ((rl,'color'),(rl,'energy'))]; q=sunrot(A[4]).slerp(sunrot(B[4]),u)
        if pq and pq.dot(q)<0: q.negate()
        pq=q.copy(); so.rotation_quaternion=q; [a.keyframe_insert(p,frame=f) for a,p in ((sl,'color'),(sl,'energy'),(fl,'color'),(fl,'energy'),(so,'rotation_quaternion'))]
def catmull(K):
    out=[]; ts=[k[0] for k in K]; P=np.array([[*k[1],*k[2],k[3]] for k in K],float); m=np.zeros_like(P)
    for i in range(1,len(K)-1): m[i]=(P[i+1]-P[i-1])/(ts[i+1]-ts[i-1])
    for t in tt:
        i=max(0,min(len(K)-2,sum(1 for q in ts if q<=t)-1)); h=ts[i+1]-ts[i]; u=(t-ts[i])/h; out.append((2*u**3-3*u*u+1)*P[i]+(u**3-2*u*u+u)*h*m[i]+(3*u*u-2*u**3)*P[i+1]+(u**3-u*u)*h*m[i+1])
    return np.array(out)
R_=120
def smooth(A,sig): k=int(sig*R_*3.5); g_=np.exp(-.5*(np.arange(-k,k+1)/(sig*R_))**2); g_/=g_.sum(); return np.stack([np.convolve(np.pad(A[:,j],k,mode='edge'),g_,'valid') for j in range(A.shape[1])],1)
def camat(t): x=(t+.4)*R_; i=int(max(0,min(len(CP)-2,x))); return CP[i]+(CP[i+1]-CP[i])*(x-i)
def campose(t): p=camat(t); a,b=V3(p[:3]),V3(p[3:6]); z=(a-b).normalized(); x=V3((0,0,1)).cross(z).normalized(); y=z.cross(x); return a,Matrix((x,y,z)).transposed(),p[6]
def camera(CK,sig=.085,shakes=()):
    """one take: (time, offset from the couple, look-at offset, lens). Smoothed, so there are never jumps. Close keys = fast move, far keys = slow. shakes: (time, metres) for big hits"""
    global CP,cam,tt
    tt=np.arange(-.4,DUR+.6,1/R_)
    CP=catmull(CK); ctr=np.array([cy(max(t,0)) for t in tt])+np.where(tt<0,tt*1.3,0); CP[:,1]+=ctr; CP[:,4]+=ctr; CP[:,0]+=PX; CP[:,3]+=PX
    CP[:,0]+=.05*np.sin(tt*1.1); CP[:,2]+=.03*np.sin(tt*1.7+1); CP=smooth(CP,sig)          # tiny float, then smoothed: no jumps, no punches
    for t0,am in shakes:
        u=np.maximum(0,tt-t0); e=am*np.exp(-u*4.2)*np.clip(u*14,0,1); CP[:,1]+=e*np.sin(u*41); CP[:,2]+=e*.8*np.sin(u*47+1)*np.clip(u*14,0,1); CP[:,5]+=e*1.6*np.sin(u*37)
    cd=bpy.data.cameras.new('Cam'); cam=link(bpy.data.objects.new('Cam',cd)); s.camera=cam; cam.rotation_mode='QUATERNION'; cd.clip_start=.05; cd.clip_end=900; cd.dof.use_dof=True; cd.dof.aperture_fstop=3.2; pq=None
    for f2 in range(-1,2*N+1):
        f=f2/2; t=f/FPS; a,r_,l=campose(t); q=r_.to_quaternion()
        if pq and pq.dot(q)<0: q.negate()
        pq=q.copy(); cam.location=a; cam.rotation_quaternion=q; cd.lens=l; cd.dof.focus_distance=max(1.5,(a-C(t)-V3((0,0,1.3))).length); [o.keyframe_insert(p,frame=f) for o,p in ((cam,'location'),(cam,'rotation_quaternion'),(cd,'lens'))]; cd.dof.keyframe_insert('focus_distance',frame=f)
        if f2%2==0: fo.location=a+r_@V3((.8,1.1,-.6)); fo.keyframe_insert('location',frame=f); ct_=C(t); dr_=V3((ct_.x-a.x,ct_.y-a.y,0)).normalized(); ro.location=ct_+dr_*2.5+V3((0,0,3.3)); ro.keyframe_insert('location',frame=f)
def cast(fits):
    """fits: one outfit per world for both; the same outfit twice in a row is kept on"""
    global boy,girl; boy,girl=Person('boy'),Person('girl')
    for P in (boy,girl):
        i=0
        while i<len(fits):
            j=i
            while j+1<len(fits) and fits[j+1]==fits[i]: j+=1
            qi=i>0 and 'cut' in ST[i-1]; qo=j<len(fits)-1 and 'cut' in ST[j]; P.dress(fits[i],-9 if i==0 else T[i]+(0 if qi else .1),999 if j==len(fits)-1 else T[j+1]+(0 if qo else .1),qi,qo); i=j+1
def pk(K,t): 
    for (a,x),(b,y) in zip(K,K[1:]):
        if t<b: u=sm(t,a,b); return tuple(lerp(p,q,u) for p,q in zip(x,y)) if hasattr(x,'__len__') else lerp(x,y,u)
    return K[-1][1]
ZP=lambda t:0.0       # height the couple stands at (stairs, islands, jumps)
DANCE=None       # (start, end, twirl from, twirl to): slow dance, set in song.py
TH=lambda t:180+360*sm(t,DANCE[0],DANCE[1]-.3)
def place(who,t):
    c=C(t); b=who=='boy'; x,y=pk(BO if b else GO,t); yaw=pk(BY if b else GY,t)
    if DANCE:
        a0,a1,t0,t1=DANCE; k=sm(t,a0-.2,a0+.5)*(1-sm(t,a1-.3,a1+.4)); th=rad(TH(t)); sg=1 if b else -1; R=.60; dx,dy=sg*R*cos(th),sg*R*sin(th); x,y=lerp(x,dx,k),lerp(y,dy,k)
        if a0-.1<t<a1+.45: base=yaw0(b); yaw=base+TH(t)-180+(0 if b else 360*sm(t,t0,t1)); yaw=lerp(yaw,base+450 if b else base+630,sm(t,a1-.3,a1+.45))
    return (c.x+x,c.y+y,ZP(t)),yaw
def yaw0(b): return pk(BY if b else GY,DANCE[0]-.1)
def swap(p): return {(k[:-1]+('R' if k[-1]=='L' else 'L') if k[-1] in 'LR' and k[:3] in('arm','elb','leg','kne') else k):((v[0],-v[1],-v[2]) if hasattr(v,'__len__') else v) for k,v in p.items()}
Z=(0,0,0); AR=dict(armL=Z,armR=Z,elbL=Z,elbR=Z,legL=Z,legR=Z,kneL=Z,kneR=Z,body=Z,head=Z,hair=Z,hipz=0.0)
WIND=lambda t:.25         # 0 still air, 1 strong wind: moves her hair
def beat(t): return (t-B0)/BEAT
OV=[]        # (who, from, to, fade, pose function)
def ov(who,a,b,fade,fn): OV.append((who,a,b,fade,fn))
hold=lambda s_:(lambda t:{('arm'+s_):(-4,14 if s_=='L' else -14,0),('elb'+s_):(-8,0,0)})
def _move(n):                 # one pose per beat; arms go up by the side, so they never cross a face
    k=(n//2)%4; o=n%2; g=1 if o else -1; up=lambda q:dict(zip(('armL','elbL') if q else ('armR','elbR'),((0,156 if q else -156,0),(-10,0,0)))); lo=lambda q:dict(zip(('armL','elbL') if q else ('armR','elbR'),((14,40 if q else -40,0),(-72,0,0))))
    if k in(0,2): p={**up(o),**lo(not o)}
    elif k==1: p=dict(armL=(0,112 if o else 66,0),armR=(0,-66 if o else -112,0),elbL=(-12,0,0),elbR=(-12,0,0))
    else: p=dict(armL=(0,150 if o else 122,0),armR=(0,-150 if o else -122,0),elbL=(-8,0,0),elbR=(-8,0,0))
    kick=-34 if k in(1,2) else -8; p.update(body=(0,8*g,(12 if k==2 else 6)*g),head=(-4,-5*g,(6 if k==1 else 14)*g),legL=(kick if o else 4,0,0),legR=(4 if o else kick,0,0),kneL=(30 if o and kick<-9 else 6,0,0),kneR=(6 if o or kick>-9 else 30,0,0)); return p
def dance(t):
    b=beat(t); n=int(math.floor(b)); u=b-n; e=1-(1-min(1,u/.62))**3; A,B_=_move(n-1),_move(n); p={q:tuple(lerp(x,y,e) for x,y in zip(A[q],B_[q])) for q in B_}; bo=sin(u*pi)**2; dip=max(0,1-u/.3)*u*8
    p['hipz']=.085*bo-.03*dip; return p
# ready-made acting: use like  act_wave('girl','L',1.9,3.0)
def act_hold(a,b): ov('boy',a,b,.4,hold('L')); ov('girl',a,b,.4,hold('R'))
def act_look(who,a,b,yaw,pitch=0): ov(who,a,b,.5,lambda t:dict(head=(pitch,0,yaw)))
def act_wave(who,side,a,b): sg=1 if side=='L' else -1; ov(who,a,b,.3,lambda t:{'arm'+side:(-155,9*sg,0),'elb'+side:(-22,0,sg*24*sin(t*12))})
def act_eyes(a,b):
    for w_ in ('boy','girl'): ov(w_,a,b,.45,lambda t:dict(armL=(-52,-6,0),armR=(-52,6,0),elbL=(-22,0,0),elbR=(-22,0,0),body=(7,0,0),head=(-5,0,5*sin(t*1.6))))
def act_heart(who,a,b): ov(who,a,b,.25,lambda t:dict(armL=(-120,30,0),armR=(-120,-30,0),elbL=(-78,0,-34),elbR=(-78,0,34),head=(-6,0,9*sin(t*3.4))))
def act_groove(a,b): ov('boy',a,b,.3,dance); ov('girl',a,b,.3,lambda t:swap(dance(t)))
def act_ballroom():
    a,b,t0,t1=DANCE; up=lambda t:sm(t,t0-.15,t0+.15)*(1-sm(t,t1-.1,t1+.3))
    ov('boy',a,b,.4,lambda t:dict(armL=(-78,26,0),elbL=(-14,0,0),armR=(lerp(-52,-168,up(t)),4,0),elbR=(-30,0,0),body=(3,2.5*sin(beat(t)*pi/2),0),head=(-3,0,0)))
    ov('girl',a,b,.4,lambda t:dict(armR=(-78,-26,0),elbR=(-14,0,0),armL=(lerp(-60,-168,up(t)),-4,0),elbL=(-34,0,0),body=(2,-2.5*sin(beat(t)*pi/2),0),head=(-9,0,0)))
# ---- a small story: something changes between them (added after studying @beepbop3d, 2026-12-26) ----
def act_turn(who,a,b,deg,fade=.5): ov(who,a,b,fade,lambda t:dict(turn=deg))                     # turns the whole body, e.g. away from the other
def act_sad(who,a,b): ov(who,a,b,.6,lambda t:dict(head=(30,0,3*sin(t*1.3)),body=(7,0,0),armL=(-3,3,0),armR=(-3,-3,0),elbL=(-4,0,0),elbR=(-4,0,0)))
def act_sit(who,a,b,drop=.52): ov(who,a,b,.35,lambda t:dict(legL=(-84,-5,0),legR=(-84,5,0),kneL=(78,0,0),kneR=(78,0,0),hipz=-drop,armL=(-32,4,0),armR=(-32,-4,0),elbL=(-26,0,0),elbR=(-26,0,0)))
def act_offer(who,side,a,b): sg=1 if side=='L' else -1; ov(who,a,b,.45,lambda t:{'arm'+side:(-62+2*sin(t*1.8),4*sg,0),'elb'+side:(-34,0,0),'head':(4,0,0)})     # holds something out; put it in the hand with handheld()
def act_walkoff(who,a,b,dx,dy,until,deg=0,steps=2.0):
    """walks dx,dy metres between a and b, turned by deg, and stays there until the scene changes"""
    def fn(t):
        u=sm(t,a,b); k=sin(pi*min(1,max(0,(t-a)/(b-a))))**.5 if a<t<b else 0; q=sin((t-a)*steps*2*pi); return dict(step=(dx*u,dy*u,0),turn=deg*sm(t,a,a+.45),legL=(-26*q*k,0,0),legR=(26*q*k,0,0),kneL=(20*k*max(0,-q),0,0),kneR=(20*k*max(0,q),0,0),armL=(20*q*k,4,0),armR=(-20*q*k,-4,0))
    ov(who,a,until,.02,fn)
def handheld(who,side,S,size,t0,t1,tilt=62):
    """puts a small block thing (bottom at z=0) into a hand"""
    P=boy if who=='boy' else girl; obs=tomesh(facegen(S,size,(-size/2,-size/2,0),lambda q:True,.25),'held',size,(-size/2,-size/2,0))
    for o in obs: o.parent=P.J['elb'+side]; o.location=(0,-.07,-.30); o.rotation_euler=(rad(tilt),0,0); show(o,t0,t1)
    return obs
def flowerS(petal='sunc',mid='mahog',stem='hedge'):
    S={(0,0,z):stem for z in range(-3,9)}; S[(1,0,3)]=S[(2,0,4)]=S[(-1,0,5)]=stem
    for x in range(-3,4):
        for z in range(-3,4):
            d=abs(x)+abs(z)
            if d<=4 and max(abs(x),abs(z))<=3: S[(x,-1,11+z)]=mid if max(abs(x),abs(z))<=1 else petal; S[(x,0,11+z)]=petal
    return S
def act_cheer(a,b=99,stop=None):
    e=stop or b
    ov('boy',a,b,.25,lambda t:dict(armR=(-165,-14,0),elbR=(-14,0,14*sin(t*9)),hipz=.075*abs(sin(beat(t)*pi/2))*(1-sm(t,e,e+.6)))); ov('girl',a,b,.25,lambda t:dict(armL=(-165,14,0),elbL=(-14,0,-14*sin(t*9)),hipz=.075*abs(sin(beat(t)*pi/2))*(1-sm(t,e,e+.6))))
def animate(gown=(),backwards=(99,99)):
    """writes all the acting. gown: times when a long dress hides her legs. backwards: time the boy walks backwards"""
    for P in (boy,girl):
        who=P.who; rr=random.Random(3 if who=='boy' else 8); bl=[]; x=rr.uniform(.8,1.6)
        while x<DUR: bl.append(x); x+=rr.uniform(1.7,3.4)
        for f in range(-1,N+1):
            t=f/FPS; pos,yaw=place(who,t); v=pl(VK,t); ph=at(_ph,max(t,0)); k=min(v/1.3,1.7); A=24*k; back=-1 if who=='boy' and backwards[0]<t<backwards[1] else 1; q=sin(ph)*back; ru=sm(v,1.5,2.5)
            dr=who=='girl' and any(a<t<b for a,b in gown); lA=A*(.35 if dr else 1); br=sin(t*2.2+(0 if who=='boy' else 1.4))
            p=dict(AR); p['turn']=0.0; p['step']=(0,0,0); p.update(legL=(-lA*q,0,0),legR=(lA*q,0,0),kneL=(max(0,cos(ph))*lA*(1.1+ru)+3,0,0),kneR=(max(0,-cos(ph))*lA*(1.1+ru)+3,0,0),armL=(A*.9*q+2*br,5+1.5*br,0),armR=(-A*.9*q-2*br,-5-1.5*br,0),elbL=(-10-55*ru,0,0),elbR=(-10-55*ru,0,0),body=(2*k+7*ru,0,3*q*k),head=(1.5*br,0,0),hipz=-.012*k+.03*k*abs(cos(ph)))
            for w_,a,b,fd,fn in OV:
                if w_!=who or t<a or t>b+fd: continue
                u=sm(t,a,a+fd)*(1-sm(t,b,b+fd))
                for n_,val in fn(t).items(): p[n_]=lerp(p[n_],val,u) if n_ in('hipz','turn') else tuple(lerp(m,o,u) for m,o in zip(p[n_],val))
            g_=WIND(t); p['hair']=(5+13*g_+5*k+(2+7*g_)*sin(t*3.1)+2*sin(t*7.3)*g_,3*g_*sin(t*2.3),(2+5*g_)*sin(t*2.1)); p['blink']=max([max(0,1-abs(t-b-.07)/.075) for b in bl]+[0]); p['blink']*=0 if globals().get('NOBLINK') and NOBLINK(who,t) else 1; st_=p.pop('step'); p['pos']=tuple(q+w_ for q,w_ in zip(pos,st_)); p['yaw']=yaw+p.pop('turn'); P.key(f,p)
def crowd(i,people):
    """market people: (look a-d, x, y, facing, phase)"""
    for q,(k_,x,y,yw,ph) in enumerate(people):
        P=Person('npc'); P.dress(k_,T[i]+.15+q*.05,T[i+1]+.1+q*.03)
        for f in range(int(T[i]*FPS)-2,int(T[i+1]*FPS)+45,3): t=f/FPS; P.key(f,dict(pos=(x,y,0),yaw=yw+10*sin(t*1.3+ph),head=(4*sin(t*2+ph),0,16*sin(t*1.1+ph)),armR=(-60-25*sin(t*3.2+ph),-6,0),elbR=(-30,0,0),armL=(-6*sin(t*2),5,0)))
def ball(t0,t1,a,b,h=.5):
    o=cubes([((0,0,0),(.2,.2,.2))],plainmat('snowb','#ffffff',.35),None,'ball'); show(o,t0,t1)
    for q in range(11): u=q/10; o.location=V3(a).lerp(V3(b),u)+V3((0,0,4*h*u*(1-u))); o.rotation_euler=(u*7,u*5,0); o.keyframe_insert('location',frame=(t0+(t1-t0)*u)*FPS); o.keyframe_insert('rotation_euler',frame=(t0+(t1-t0)*u)*FPS)
    burst(t1,b,['#ffffff'],34,.9,.11,.5,.7,.4,int(t1*10))
WW=[]
def word(text,sung,out,vs,loc,rot=(0,0,0),ent='rise',**k):
    st={a:k.pop(a) for a in ('gap','sway','wob','exit') if a in k}; w_=Word(text,vs,loc,rot,**k).times(sung,out,ent,**st); WW.append((text,sung,out,w_)); return w_
def bounce(w_,t,h=2.6):
    """the letters hop when the word is sung again"""
    for i,(x,obs) in enumerate(w_.L):
        for o in obs:
            for u,z in ((0,0),(.09,h),(.2,-.27*h),(.32,.115*h),(.45,0)): o.location[2]=z; o.keyframe_insert('location',index=2,frame=(t+i*.05+u)*FPS)
HEART=["01100110","11111111","11111111","11111111","01111110","00111100","00011000"]
def heart(t,loc,sz,c,life=2.2,rz=0):
    o=cubes([(((a-3.5)*sz,0,(3-b)*sz),(sz,sz,sz)) for b,row in enumerate(HEART) for a,v in enumerate(row) if v=='1'],plainmat('h'+c,c,1.1),None,'heart'); show(o,t,t+life); o.visible_shadow=False
    for q in range(23): u=q/22; o.location=V3(loc)+V3((.18*sin(u*7+loc[0]),0,1.5*u)); o.rotation_euler=(0,0,rad(rz)+.5*sin(u*8)); o.scale=(max(.001,min(1,u*6)*(1-sm(u,.75,1))),)*3; [o.keyframe_insert(p,frame=(t+u*life)*FPS) for p in ('location','rotation_euler','scale')]
def proj(p,t): a,r_,l=campose(t); q=r_.transposed()@(p-a); return (q.x/-q.z*l/18/ASP,q.y/-q.z*l/18) if q.z<-.01 else (9,9)
def check_words():
    """prints where every word sits: ! = leaves the safe area, FACE = covers a face"""
    for text,a,b,w_ in WW:
        ln=[]
        for t in np.linspace(a+.45,min(b,DUR)-.05,5):
            P=[proj(p,t) for p in w_.corners()]; hd=[proj(V3(place(k,t)[0])+V3((0,0,z)),t) for k in ('boy','girl') for z in (1.35,1.95)]; x0,x1,y0,y1=min(p[0] for p in P),max(p[0] for p in P),min(p[1] for p in P),max(p[1] for p in P)
            hit=any(x0<h[0]<x1 and y0-.02<h[1]<y1+.02 for h in hd); ln.append(f'{x0:.2f}..{x1:.2f}/{y0:.2f}..{y1:.2f}'+('!' if max(abs(x0),abs(x1))>.96 or max(abs(y0),abs(y1))>.86 else '')+('FACE' if hit else ''))
        print(f'{text:9}',' | '.join(ln))
    for text,w,x,y,z,wd in SIGNS:
        for t in np.linspace(w.tin+.8,min(w.tout,DUR),7): c=[proj(V3((x+a,y,z+b)),t) for a in (0,wd) for b in (0,1.2)]; print('sign',text,round(t,2),f'{min(q[0] for q in c):.2f}..{max(q[0] for q in c):.2f}/{min(q[1] for q in c):.2f}..{max(q[1] for q in c):.2f}')
def finish_film():
    keys_done()
    eng.one_mirror()
    for a,k in FLU: _flurry(*a,**k)
    if 'mc_leaf' in bpy.data.materials: bpy.data.materials['mc_leaf'].use_transparent_shadow=False      # solid leaf shadows: same look, much faster
    for o in bpy.data.objects:
        if o.type=='MESH' and o.data.materials and o.data.materials[0].name=='mc_see': o.visible_shadow=False
    bad=[]                                                          # the camera must never touch a block, or have one between it and the couple
    for j in range(0,2*N):
        t=j/60; a=campose(t)[0]
        if any(p<=t<=q for p,q in globals().get('PASS',())): continue
        for w in WD:
            if not(w.tin-.02<=t<=w.tout+1.0): continue
            for d in [(x,y,z) for x in(-.3,.3) for y in(-.3,.3) for z in(-.25,.25)]:
                if w.W.get(tuple(math.floor(a[k]+d[k]) for k in range(3)),'tall_grass') not in PLANT: bad.append((w.name,round(t,2),'touch',w.W.get(tuple(math.floor(a[k]+d[k]) for k in range(3))),tuple(round(q-c,1) for q,c in zip(a,C(t))))); break
            for who in ('boy','girl'):
                p=V3(place(who,t)[0])+V3((0,0,1.5))
                if p.z<-20: continue
                if any(w.W.get(tuple(math.floor(q) for q in a.lerp(p,k/24)),'tall_grass') not in PLANT for k in range(1,22)): bad.append((w.name,round(t,2),'hides '+who))
    print('CAMERA HITS',len(bad),bad[::6][:24])
    print('INFO_frames',2*N); print('INFO_seconds',round(DUR,3)); print('INFO_words',*[round(min((q[1]+q[2])/2,q[1]+1.2,DUR-.1),2) for q in WW]); print('INFO_span',*[round(x,2) for q in WW for x in q[1:3]]); print('INFO_cuts',*globals().get('CUTS',[])); print('INFO_joins',*[round(t+d,2) for t in T[1:-1] for d in (0,.15,.3,.5,.8,1.2)])
    for i_ in bpy.data.images:                                        # the pictures travel inside the file: a new block in tex.py cannot disturb a render that is already running
        if i_.source=='FILE' and not i_.packed_file and os.path.isfile(bpy.path.abspath(i_.filepath)): i_.pack()
    keys_done(); bpy.ops.wm.save_as_mainfile(filepath=HERE+'/film.blend'); print('BUILT',len(bpy.data.objects),'objects',sum(len(o.data.polygons) for o in bpy.data.objects if o.type=='MESH'),'faces',round(time.time()-t00,1),'s')
