# fly.py: the moving camera, made like the @beepbop3d videos (measured 26 Dec 2026). Load after stage.py and worlds.py with exec().
# Rules: go from almost touching to far away and back; short fast bursts, then a slow glide; lean the picture; look straight down; change the set by going THROUGH something.
ZB=lambda t:0.0       # height of the ground under the couple (stairs, islands); the camera follows it
CAMR=120               # camera steps a second (own name, so a song can never overwrite it)
CUTS=[]; CPL={}; PASS=[]                                   # times when the camera may touch things (it goes through them)
class At(tuple): pass                     # At((x,y,z)): a fixed place in the world. Plain (x,y,z): measured from the couple
KIND={'glide':None,'hit':lambda u:.10*u+.90*(1-(1-u)**4),'rush':lambda u:.12*u+.88*u**3.2,'whip':lambda u:u**3*(u*(6*u-15)+10),'line':lambda u:u}
def _pose(t,p,l,lens,roll,zt=None):
    c=np.array([PX,cy(max(t if zt is None else zt,0))+0,ZB(t if zt is None else zt)]); a=np.array(p,float)+(0 if isinstance(p,At) else c); b=np.array(l,float)+(0 if isinstance(l,At) else c); o=a-b; d=np.linalg.norm(o); return np.array([*(o/d),math.log(d),*(b-c),lens,roll,*(a-c)])
def fly(K,sig=.05,shakes=(),float_=.03):
    """K rows: (time, place, looks at, lens, roll in degrees, how it gets there).
    glide = even and soft; hit = bursts off, then settles slowly; rush = starts slow, ends fast (use before a change); whip = fast in the middle; cut = a hidden jump, only while one thing fills the picture.
    Distance changes by the same share each moment, so a pull-out from 30 cm to 60 m feels even"""
    global CP,cam,tt,CUTS,CPL
    tt=np.arange(-.4,DUR+.6,1/CAMR); K=[tuple(k)+((24.5,0,'glide')[len(k)-3:] if len(k)<6 else ()) for k in K]; tr=[[]]
    for i_,k in enumerate(K):
        zt=k[0]-1e-3 if i_+1<len(K) and K[i_+1][5]=='cut' else None
        if k[5]=='cut': tr.append([])
        tr[-1].append((round(k[0]*60)/60 if k[5]=='cut' or tr[-1]==[] and len(tr)>1 else k[0],_pose(k[0],k[1],k[2],k[3],k[4],zt),k[5]))
    CUTS=[q[0][0] for q in tr[1:]]; out=np.zeros((len(tt),8)); CPL={}
    def viapos(q):                       # the place itself moves in a straight line, so a low camera never dips into the ground
        o=q[9:12]-q[4:7]; D=np.linalg.norm(o); return np.array([*(o/D),math.log(D),*q[4:]])
    def far(A,B,w):                      # one fast move. From very close to far: it backs straight away from the thing first, and only then turns to the new view
        p0,p1=A[4:7]+A[:3]*math.exp(A[3]),B[4:7]+B[:3]*math.exp(B[3])
        if abs(A[3]-B[3])<1.4: return viapos(A+(B-A)*w)
        near0=A[3]<B[3]; pv=(A if near0 else B)[4:7]; v0,v1=p0-pv,p1-pv; d0,d1=np.linalg.norm(v0),np.linalg.norm(v1); d=math.exp(math.log(d0)+(math.log(d1)-math.log(d0))*w); f=(d-d0)/(d1-d0)
        g_=f; dr=v0/d0*(1-g_)+v1/d1*g_; dr/=max(1e-6,np.linalg.norm(dr)); p=pv+dr*d; l=A[4:7]+(B[4:7]-A[4:7])*g_; o=p-l; D=np.linalg.norm(o)
        return np.array([*(o/D),math.log(D),*l,*(A[7:9]+(B[7:9]-A[7:9])*w),*p])
    def seg(Q,ts):
        P=[q[1] for q in Q]; T_=[q[0] for q in Q]; n=len(Q); sl=[(P[i+1]-P[i])/(T_[i+1]-T_[i]) for i in range(n-1)]; g=[Q[i+1][2]=='glide' for i in range(n-1)]; m=[]
        for i in range(n):
            L_=sl[i-1] if i and g[i-1] else None; Rr=sl[i] if i<n-1 and g[i] else None
            if L_ is not None and Rr is not None: h0,h1=T_[i]-T_[i-1],T_[i+1]-T_[i]; lim=2.6*np.minimum(abs(L_),abs(Rr)); m.append(np.where(L_*Rr>0,np.clip((L_*h1+Rr*h0)/(h0+h1),-lim,lim),0*L_))   # never swings past a key
            elif L_ is not None: m.append(L_*.5)
            elif Rr is not None: m.append(Rr*.8)
            else: m.append(P[0]*0)
        r=[]
        for t in ts:
            i=max(0,min(n-2,sum(1 for q in T_ if q<=t)-1)); h=T_[i+1]-T_[i]; u=(t-T_[i])/h
            if t<T_[0]: r.append(P[0]+(sl[0] if g[0] else 0*sl[0])*(t-T_[0])); continue
            if t>T_[-1]: r.append(P[-1]+sl[-1]*.12*(t-T_[-1])); continue
            if g[i]: q_=(2*u**3-3*u*u+1)*P[i]+(u**3-2*u*u+u)*h*m[i]+(3*u*u-2*u**3)*P[i+1]+(u**3-u*u)*h*m[i+1]; r.append(viapos(q_) if abs(P[i][3]-P[i+1][3])<1.4 else q_)
            else: r.append(far(P[i],P[i+1],KIND[Q[i+1][2]](u)))
        return np.array(r)
    k=int(sig*CAMR*3.5); gk=np.exp(-.5*(np.arange(-k,k+1)/(sig*CAMR))**2); gk/=gk.sum(); ed=[-9]+CUTS+[1e9]
    for n_,Q in enumerate(tr):
        ix=[i for i,t in enumerate(tt) if ed[n_]-1e-6<=t<ed[n_+1]-1e-6]; ts=[tt[i] for i in ix]+([ed[n_+1]] if n_<len(CUTS) else []); A_=seg(Q,ts)
        tq=[t-1e-3 if n_<len(CUTS) and t>ed[n_+1]-1e-6 else t for t in ts]; ctr=np.array([[PX,cy(max(t,0))+0,ZB(t)] for t in tq]); dr=A_[:,:3]/np.linalg.norm(A_[:,:3],axis=1)[:,None]; d=np.exp(A_[:,3:4]); lk=A_[:,4:7]; B_=np.concatenate([lk+dr*d,lk,A_[:,7:9]],1); B_=np.stack([np.convolve(np.pad(B_[:,j],k,mode='reflect',reflect_type='odd'),gk,'valid') for j in range(8)],1); ps=B_[:,:3]+ctr; lk=B_[:,3:6]+ctr; ft=np.clip(d[:,0]/5,0,1)*float_; tn=np.array(ts); ps[:,0]+=ft*1.6*np.sin(tn*1.1); ps[:,2]+=ft*np.sin(tn*1.7+1)
        R=np.concatenate([ps,lk,B_[:,6:8]],1)
        if n_<len(CUTS): CPL[len([1 for t in tt if t<ed[n_+1]-1e-6])]=R[-1]; R=R[:-1]
        out[ix]=R
    CP=out
    if 'SPIN' in globals():                                              # the camera turns with a ring round the middle: SPIN(t) in degrees
        for i,t in enumerate(tt):
            q=rad(SPIN(t)); c_,s_=cos(q),sin(q)
            for j in(0,3): x,y=CP[i,j]-PX,CP[i,j+1]; CP[i,j],CP[i,j+1]=PX+x*c_-y*s_,x*s_+y*c_
    for t0,am in shakes:
        u=np.maximum(0,tt-t0); e=am*np.exp(-u*4.2)*np.clip(u*14,0,1); CP[:,1]+=e*np.sin(u*41); CP[:,2]+=e*.8*np.sin(u*47+1); CP[:,7]+=e*22*np.sin(u*33)
    cd=bpy.data.cameras.new('Cam'); cam=link(bpy.data.objects.new('Cam',cd)); s.camera=cam; cam.rotation_mode='QUATERNION'; cd.clip_start=.008; cd.clip_end=900; cd.dof.use_dof=True; s.render.motion_blur_shutter=.42; pq=None
    def key(f,t,side=0):
        nonlocal pq
        a,r_,l=campose(t,side); q=r_.to_quaternion()
        if pq and pq.dot(q)<0: q.negate()
        pq=q.copy(); d=max(.03,(a-V3(camat(t,side)[3:6])).length); dc=(a-C(max(t,0))-V3((0,0,1.3+ZB(t)))).length; near_=sm(d,1.2,3.5); fd=lerp(d,dc if dc<60 else d,near_); cam.location=a; cam.rotation_quaternion=q; cd.lens=l; cd.dof.focus_distance=fd; cd.dof.aperture_fstop=3.4*max(1,4/fd)
        for o,p in ((cam,'location'),(cam,'rotation_quaternion'),(cd,'lens')): o.keyframe_insert(p,frame=f)
        cd.dof.keyframe_insert('focus_distance',frame=f); cd.dof.keyframe_insert('aperture_fstop',frame=f)
        fo.location=a+r_@V3((.8,1.1,max(0,3-d)-.6)); fo.keyframe_insert('location',frame=f); ct_=C(max(t,0)); dr_=V3((ct_.x-a.x,ct_.y-a.y,0)); dr_=dr_.normalized() if dr_.length>.3 else V3((0,1,0)); ro.location=ct_+dr_*2.5+V3((0,0,3.3+ZB(t))); ro.keyframe_insert('location',frame=f)
    for f2 in range(-1,2*N+1):
        t=f2/2/FPS
        if any(abs(t-c)<1e-4 for c in CUTS): key(f2/2-.03,t,-1)
        key(f2/2,t)
def camat(t,side=0):
    x=(t+.4)*CAMR; i=int(max(0,min(len(CP)-2,math.floor(x+1e-6)))); u=min(max(x-i,0),1)
    if side<0 and i in CPL: return CPL[i]
    b=CPL[i+1] if i+1 in CPL and u>1e-6 else CP[i+1]; return CP[i]+(b-CP[i])*u
def campose(t,side=0):
    p=camat(t,side); a,b=V3(p[:3]),V3(p[3:6]); z=(a-b).normalized(); x=V3((0,0,1)).cross(z); x=x.normalized() if x.length>1e-4 else V3((1,0,0)); y=z.cross(x); r=Matrix((x,y,z)).transposed()
    return a,(r@Matrix.Rotation(rad(p[7]),3,'Z') if len(p)>7 and p[7] else r),p[6]
# ---- places to fly through ----
def eye(P,t,side=1):
    """(point on her or his pupil, direction it faces) at time t. Call after animate(). side 1 = the eye on their left"""
    f=t*FPS; s.frame_set(int(f),subframe=f-int(f)); m=P.J['head'].matrix_world; q=m@V3((1.5*PXS*side,-4*PXS,3.0*PXS)); return q,(m.to_3x3()@V3((0,-1,0))).normalized()
def off(q,d,k): return At(tuple(q+d*k))                    # a place k metres in front of a point
def letter(w_,i,front=0): return w_.e.matrix_basis@V3((w_.L[i][0],-front,0))        # middle of letter i (fly through O, D, or the gap in U)
def solidheart(w,loc,size=.8,rz=0,em=.4,pulse=True):
    """a big Minecraft heart to fly into. Two of these in two worlds make one hidden change"""
    obs=emit(w,heartcells(),size,(0,-size/2,0),near=lambda q:True,em=em,nm='wheart')
    for o in obs: o.location=loc; o.rotation_euler=(0,0,rad(rz)); o.visible_shadow=False
    return obs
def heartfront(loc,size=.8,rz=0):
    """middle of the front of a solidheart, and the way it faces: fly here"""
    m=Matrix.Rotation(rad(rz),3,'Z'); return V3(loc)+m@V3((.5*size,-1.5*size,.5*size)),m@V3((0,-1,0))
def gate(w,blocks,hole,loc,size=1.0,rz=0,w_=9,h_=9,depth=2,fill_=None):
    """a wall with an opening, to fly through or to pull back out of (window, portal, picture frame, screen). blocks(x,z)->name, hole=(x0,x1,z0,z1) in blocks, middle at loc"""
    S={}; x0,x1,z0,z1=hole
    for x in range(-(w_//2),w_-w_//2):
        for z in range(-(h_//2),h_-h_//2):
            if x0<=x<x1 and z0<=z<z1: continue
            b=blocks(x,z)
            if b:
                for y in range(depth): S[(x,y,z)]=b
    obs=emit(w,S,size,(-size*.5*(1-w_%2)-size*.5*(w_%2),-size*depth/2,-size*.5),near=lambda q:True,nm='gate')
    for o in obs: o.location=loc; o.rotation_euler=(0,0,rad(rz))
    return obs
