# ================= eighth set, made for O Meri Laila: a tiny planet, a golden scale, an attic, a rooftop, a lotus lake, a shrine. Load after worlds14.py =================
GLOWB.update({'ember':1.5,'ironc':.10,'coin':.42,'coind':.25,'coinl':.75,'lota':.24,'lotb':.32,'lotc':.42,'podg':.35,'podd':.15,'autA':.12,'autB':.18,'autC':.10,'autD':.24,'kurt':.14,'kurtd':.08,'kurte':.30,'thr':.22,'thrg':.45,'snowm':.10,'mhflr':.08})
from mathutils import Euler
RX=lambda a:Matrix.Rotation(a,4,'X'); RY=lambda a:Matrix.Rotation(a,4,'Y'); RZ=lambda a:Matrix.Rotation(a,4,'Z'); TR=lambda *p:Matrix.Translation(V3(p))
_FG={}
def multi(name,parts,w=None,em=0,shadow=True):
    """many block things in one mesh: [(cells, block size, matrix)]. Cells sit on z=0, middle at x=y=0"""
    G={}
    for S,size,M in parts:
        k=(id(S),size,em)
        if k not in _FG: _FG[k]=(S,facegen(S,size,(-size/2,-size/2,0),lambda q:False,em))
        A=np.array(M)[:3]
        for gk,g in _FG[k][1].items():
            q=G.setdefault(gk,dict(v=[],f=[],uv=[],ao=[],c=[],d=[],n=0)); v=np.array(g['v'],'f')*size+np.array((-size/2,-size/2,0)); c=np.array(g['c'],'f')*size+np.array((-size/2,-size/2,0)); q['v'].append(v@A[:,:3].T+A[:,3]); q['c'].append(c@A[:,:3].T+A[:,3]); q['f'].append(np.array(g['f'])+q['n']); q['n']+=len(v); q['uv'].append(np.array(g['uv'],'f')); q['ao'].append(np.array(g['ao'],'f')); q['d'].append(np.array(g['d'],'f'))
    obs=[]
    for gk,g in G.items():
        me=bpy.data.meshes.new(name+gk); me.from_pydata(np.concatenate(g['v']).tolist(),[],np.concatenate(g['f']).tolist()); l=me.uv_layers.new(); l.data.foreach_set('uv',np.concatenate(g['uv']).ravel()); at_=me.color_attributes.new('AO','FLOAT_COLOR','CORNER'); at_.data.foreach_set('color',np.concatenate(g['ao']).ravel())
        a=me.attributes.new('c','FLOAT_VECTOR','POINT'); a.data.foreach_set('vector',np.concatenate(g['c']).astype('f').ravel()); a=me.attributes.new('d','FLOAT','POINT'); a.data.foreach_set('value',np.concatenate(g['d']))
        me.materials.append(atlasmat('mc_'+gk,{'leaf':'leaf','see':True}.get(gk,False))); o=link(bpy.data.objects.new(name+gk,me)); o.visible_shadow=shadow; obs.append(o)
        if w: showcut(o,w)
    return obs
def grab(fn):
    """runs fn and returns the new top objects it made"""
    a=set(bpy.data.objects); r=fn(); bpy.context.view_layer.update(); return [o for o in bpy.data.objects if o not in a and o.parent is None],r
def empty(n): e=link(bpy.data.objects.new(n,None)); e.empty_display_size=.2; return e
def rolls(e,c,fn,t0,t1):
    """turns an empty about the x line through c: fn(t) in degrees. Children keep their places of angle 0"""
    c=V3(c)
    for f in range(int(t0*FPS)-1,int(t1*FPS)+2): a=rad(fn(f/FPS)); e.location=c-Matrix.Rotation(a,3,'X')@c; e.rotation_euler=(a,0,0); e.keyframe_insert('location',frame=f); e.keyframe_insert('rotation_euler',index=0,frame=f)
def rollm(c,a): return TR(*c)@RX(rad(a))@TR(*(-V3(c)))
def ridew(w_,e,c,a):
    """hangs a word on a turning empty; its loc and rot are where it is seen when the angle is a"""
    M=rollm(c,a).inverted()@TR(*w_.loc)@w_.rot.to_4x4(); w_.e.parent=e; w_.e.location=M.translation; w_.e.rotation_euler=M.to_euler(); return w_
def kid(objs,e):
    for o in objs: o.parent=e
    return objs
class Extra:
    """one more person (for example a second Laila). fn(t) -> pose with pos and yaw; e = something to ride on"""
    def __init__(s,who,outfit,t0,t1,fn,e=None,step=1):
        s.P=Person(who); s.P.dress(outfit,t0 if t0>0 else -9,t1,True,True); s.P.root.parent=e; s.P.root.rotation_euler=(0,0,0)
        for o in s.P.lids: show(o,t0,t1-1/FPS) if t0>0 else show(o,-1,t1-1/FPS)
        for f in range(int(t0*FPS)-1,int(t1*FPS)+2,step):
            t=f/FPS; p=dict(AR); p['blink']=max(0,1-abs((t%2.7)-1.3)/.075); g_=WIND(t); p['hair']=(8+16*g_+5*sin(t*3.1),3*sin(t*2.3),4*sin(t*2.1)); p.update(fn(t)); s.P.key(f,p)
def walkp(t,A=24,f=.95,ph=0): q=sin((t+ph)*f*tau); c_=cos((t+ph)*f*tau); return dict(legL=(-A*q,0,0),legR=(A*q,0,0),kneL=(max(0,c_)*A*1.1+3,0,0),kneR=(max(0,-c_)*A*1.1+3,0,0),armL=(A*.8*q,5,0),armR=(-A*.8*q,-5,0),elbL=(-14,0,0),elbR=(-14,0,0),body=(3,0,2.5*q),hipz=.03*abs(c_)-.012)
# ----------------------------------------------------------------- 1. the tiny planet
def chinar(leaf,h,R,r,wood='dkbark'):
    """a chinar: short thick trunk, wide round crown in several balls. 0.3 m cells"""
    S={}
    for k in range(h):
        for a,b in cellround(1.5 if k>1 else 2.2): S[(a,b,k)]=wood
    for i in range(6):
        a=i/6*tau+r.random(); L=R*.55; bx,by,bz,q=cos(a)*L,sin(a)*L,h+r.randint(-1,3),R*r.uniform(.42,.58)
        for k in range(int(L)): S[(int(cos(a)*k),int(sin(a)*k),h-2+k//2)]=wood
        for x in range(-int(q)-1,int(q)+2):
            for y in range(-int(q)-1,int(q)+2):
                for z in range(-int(q*.7)-1,int(q*.8)+2):
                    d=math.sqrt(x*x+y*y+(z*1.3)**2)
                    if q-1.6<d<=q+.3: S.setdefault((int(bx+x),int(by+y),int(bz+z)),leaf[int(r.random()*len(leaf))] if r.random()<.35 else leaf[(i+(z>0))%len(leaf)])
    q=R*.6
    for x in range(-int(q)-1,int(q)+2):
        for y in range(-int(q)-1,int(q)+2):
            for z in range(-2,int(q)+2):
                d=math.sqrt(x*x+y*y+(z*1.15)**2)
                if q-1.6<d<=q+.3: S.setdefault((x,y,h+3+z),leaf[int(r.random()*len(leaf))])
    return S
def kothi(wall,roof,r,w_=9,d_=8,h=7):
    """little hill house with a steep roof, wooden balcony and lit windows. 0.22 m cells, front to +y"""
    S={}; X=w_//2
    for x in range(-X,X+1):
        for y in range(-d_//2,d_//2+1):
            for z in range(h):
                e=abs(x)==X or y in(-d_//2,d_//2)
                if e: S[(x,y,z)]='brickh' if z<2 else 'hbcarv' if z in(2,h-1) else 'waln' if abs(x)==X and abs(y)==d_//2 else ('waxglow' if z in(4,5) and (x%3==1 or y%3==1) else wall)
    for z in range(0,4): S[(0,d_//2,z)]=S[(1,d_//2,z)]='dor2'
    for x in range(-X,X+1): S[(x,d_//2+1,2)]='waln'; S[(x,d_//2+1,3)]='hbcarv' if x%2 else 'gilt'
    for k in range(X+2):
        for y in range(-d_//2-1,d_//2+2):
            for sg in(-1,1): S[(sg*(X+1-k),y,h+k)]=roof; S[(sg*(X+1-k),y,h+k+1)]=roof
        for x in range(-X+k,X-k+1): S.setdefault((x,d_//2,h+k),wall); S.setdefault((x,-d_//2,h+k),wall)
    for z in range(h+2,h+X+4): S[(2,-2,z)]='brickh'
    S[(0,d_//2+1,h+1)]=S[(0,d_//2+1,h+2)]='timwin'; return S
def ziarat(r):
    """small wooden shrine with stacked roofs and a spire (Kashmir style). 0.22 m cells"""
    S={}; z=0
    for lv,(R,h) in enumerate(((7,6),(5,5),(3,4))):
        for x in range(-R,R+1):
            for y in range(-R,R+1):
                for k in range(h):
                    if max(abs(x),abs(y))==R: S[(x,y,z+k)]='gilt' if k==h-1 else 'waln' if abs(x)==R and abs(y)==R else ('mhjalil' if k in(2,3) and (x+y)%3 else 'hbcarv')
        z+=h
        for k in range(2):
            for x in range(-R-2+k,R+3-k):
                for y in range(-R-2+k,R+3-k): S[(x,y,z+k)]='rooft' if max(abs(x),abs(y))<R+2-k else 'gilt'
        z+=2
    for k in range(12): 
        for a,b in cellround(1.6-k*.13): S[(a,b,z+k)]='gilt' if k>6 else 'rooft'
    for q in (0,1): S[(q,7,0)]=S[(q,7,1)]=S[(q,7,2)]='waxglow'
    return S
def bridgelamp(c='gilt'): S={(0,0,k):'waln' for k in range(11)}; S.update({(a,0,11):c for a in(-1,0,1)}); S[(0,0,12)]=S[(0,0,13)]='lampbox'; S[(0,0,14)]=c; return S
def littleworld(w,R,e,th,seed=3,avoid=()):
    """a round world of half-metre blocks with a road round it, houses, trees and lamps. e: the empty it turns with. th: 'aut' or 'spr'. avoid: road angles (degrees from the top, + = ahead) kept free"""
    r=random.Random(seed); aut=th=='aut'; c0=V3((PX,0,-R)); n=int(R/.5); S={}; G=('stlaw','stlawb','autD','autB') if aut else ('lawn','sunny','lawn','lawnb')
    for x in range(-n-2,n+2):
        for y in range(-n-2,n+2):
            for z in range(-n-2,n+2):
                p=V3((x+.5,y+.5,z+.5))*.5; d=p.length
                if d<R-2.0 or d>R+.6: continue
                q=noise.noise(p*.23+V3((seed,0,0))); q2=noise.noise(p*.6+V3((0,seed,0))); lat=abs(p.x); lim=R-.42 if lat<1.9 else R+(.55 if q>.18 else 0.0)
                if d<=lim: S[(x,y,z)]=('lakeice' if q<-.38 and lat>3 else (G[2] if q2>.30 else G[3] if q2<-.34 else G[1] if q>.05 else G[0])) if d>lim-.75 else ('dirt' if d>R-1.4 else 'rockm')
    ob=tomesh(facegen(S,.5,tuple(c0),nof),'lw'+th,.5,tuple(c0)); [showcut(o,w) for o in ob]; P=[]
    road=[{(x,y,z):('roadd' if x in(-3,3) or (x*3+y+k)%7==0 else 'roadc') for x in range(-3,4) for y in range(-1,2) for z in(-1,)} for k in range(3)]
    N_=int(tau*R/1.0)
    for i in range(N_): a=i/N_*360; P.append((road[i%3],.34,TR(*c0)@RX(rad(a))@TR(0,0,R+.0)))
    put_=lambda S_,s_,ang,lat,rz=0,dz=0:P.append((S_,s_,TR(*c0)@RX(rad(-ang))@RY(lat/R)@TR(0,0,R+dz-.1)@RZ(rad(rz))))
    leafs=(('autA','autB','autA'),('autC','autA','autC'),('autD','autB','autD'),('autB','autD','autA')) if aut else (('blos1','blos2','blos1'),('blos3','blos2','blos2'),('blos4','bougl','blos4'),('wist1','wist2','wist1'))
    T_=[chinar(q,r.randint(8,11),r.randint(8,11),r,'mahog' if aut else 'walnd') for q in leafs]; H_=[kothi(*q,r) for q in ((('hcream','roofc'),('hmint','rooft'),('hsky','roofo')) if not aut else (('hcream','roofc'),('hlem','rooft'),('hpink','roofv')))]; Z_=ziarat(r); LP=bridgelamp(); used=[]
    free=lambda a,l,g:all(abs((a-b+180)%360-180)*R*pi/180>g or abs(l-m)>g for b,m in used) and all(abs((a-q[0]+180)%360-180)>q[1] or len(q)>2 and l*q[2]<0 for q in avoid)
    for a,l in ((-112,6.6),(128,-6.4)): put_(Z_,.22,a,l,180 if l<0 else 0); used.append((a,l))
    for i in range(400):
        a=r.uniform(0,360); l=r.choice((-1,1))*r.uniform(3.1,R*1.2); k=r.random()
        if not free(a,l,3.4): continue
        used.append((a,l))
        if k<.30: put_(H_[i%3],.22,a,l,-90 if l>0 else 90)
        else: put_(T_[i%4],r.choice((.2,.24,.29)),a,l,r.uniform(0,360))
        if len(used)>58: break
    for i in range(18): put_(LP,.17,i*20+10,1.75 if i%2 else -1.75)
    F_={(a,b,0):('autB','autD','autA')[(a+b)%3] if aut else ('blos2','lemonb','bougl')[(a+b)%3] for a,b in cellround(2.4) if (a*3+b*5)%4}
    for i in range(70): put_(F_,.16,r.uniform(0,360),r.choice((-1,1))*r.uniform(1.6,7),r.uniform(0,90),.12)
    fe={(x,0,z):'waln' for x in range(9) for z in (range(4) if x%4==0 else (2,))}
    for i in range(16): a=i*22.5; (put_(fe,.18,a,-2.5,90) if i%3 else None); (put_(fe,.18,a+8,2.5,90) if i%4 else None)
    if aut: 
        for a,b in cellround(1): pass
    ob+=multi('lwp'+th,P,w); kid(ob,e); hl=[]
    for i in range(18): a=i*20+10; hl.append((TR(*c0)@RX(rad(-a))@RY((1.75 if i%2 else -1.75)/R)@TR(0,0,R+2.05)).translation)
    kid([cubes([(tuple(p),(.24,.24,.3)) for p in hl],plainmat('pllamp','#ffd27a',6,fog=False),w,'pll')],e)
    # soft lights on the lamps turn with the planet: small glowing balls, no camera-facing planes needed
    return c0
def orrery(w,R,Ro,e,x,big=1.0):
    """golden orbit with the sun and the moon opposite each other. Seen from +x. e turns with them"""
    c0=V3((x,0,-R)); ob=[]
    A=[];B=[];n=int(4.2*big/.40)
    def face(sun):
        P_={}
        for a in range(-n-3,n+4):
            for b in range(-n-3,n+4):
                d=math.hypot(a,b); an=math.atan2(b,a)
                if d<=n+.2: P_[(0,a,b)]=('sunh' if d<n-2.2 else 'sunf') if sun else ('moonb' if nz(a,b,.22,3)<.18 else 'moond')
                elif sun and d<=n+2.6 and abs(sin(an*6))>(d-n)/3.2: P_[(0,a,b)]='sunc'
                elif not sun and d<=n+1.2: P_[(0,a,b)]='steps'
        return {**P_,**{(-1,a,b):v for (_,a,b),v in P_.items()}}
    for sun,a in ((1,0),(0,180)):
        o=multi('orb%d'%sun,[(face(sun),.40,TR(*c0)@RX(rad(a))@TR(0,0,Ro))],w,.15,False); nofog(o); ob+=o
    it=[]; N_=150
    ring={(0,y,z):'gilt' if z else 'giltcarv' for y in range(-1,2) for z in(0,1)}; tick={(0,y,z):'coinl' for y in(-1,0,1) for z in(-1,0,1)}; P=[(ring,.33,TR(*c0)@RX(i/N_*tau)@TR(0,0,Ro)) for i in range(N_) if min(abs((i/N_*360-q+180)%360-180) for q in(0,180))>13]+[(tick,.40,TR(*c0)@RX(rad(i*15))@TR(0,0,Ro)) for i in range(24) if i%12]
    o=multi('oring',P,w,0,False); nofog(o); ob+=o; kid(ob,e); hw=[]
    for k,(a,c,s_) in enumerate(((0,'#ffb040',26),(180,'#a8b8ff',22))):
        p=(TR(*c0)@RX(rad(a))@TR(-1.2,0,Ro)).translation; me=bpy.data.meshes.new('oh'); h=s_/2; me.from_pydata([(p.x,p.y-h,p.z-h),(p.x,p.y+h,p.z-h),(p.x,p.y+h,p.z+h),(p.x,p.y-h,p.z+h)],[],[(0,1,2,3)]); u=me.uv_layers.new(); u.data.foreach_set('uv',[0,0,1,0,1,1,0,1]); me.materials.append(halomat(c,.8 if k==0 else .6,1.7)); q=link(bpy.data.objects.new('oh',me)); q.visible_shadow=False; showcut(q,w); q.parent=e
    return c0
def boards(w,e,c0,a_top,x,y,words,s_=.12,t0=6.42):
    """wooden signpost with arrow boards, standing by the road. Seen from +y when the planet angle is a_top. words: [(z, width in cells, turn)]"""
    P=[]; S={(q,p,z):'waln' for q in(0,1) for p in(0,1) for z in range(0,34)}; S.update({(q,p,34):'gilt' for q in(-1,0,1,2) for p in(-1,0,1,2)}); base=TR(x,y,0); P.append((S,s_,base))
    for z,wd,tz,sg in words:
        B={}
        for q in range(-wd//2,wd//2+1):
            for k in range(-3,5):
                tip=abs(k-.5)<=4-max(0,(q*sg-(wd//2-4))); 
                if q*sg<=wd//2-4 or tip: B[(q,1,k+4)]='hcream' if k in range(-2,4) else 'waln'; B[(q,0,k+4)]='waln'
        P.append((B,s_,base@TR(0,.22,z)@RZ(rad(tz))))
    q=empty('signe'); P=[(S_,z_,TR(-x,-y,0)@M_) for S_,z_,M_ in P]; ob=multi('sign',P,w); kid(ob,q); q.parent=e; M=rollm(c0,a_top).inverted()@TR(x,y,0); q.location=M.translation; q.rotation_euler=M.to_euler()
    for f in range(int((t0-.1)*FPS),int((t0+.7)*FPS)): u=f/FPS-t0; k=0.001 if u<=0 else min(1,u/.10)*(1+.35*math.exp(-u*7)*sin(u*24)); q.scale=(k,k,k); q.keyframe_insert('scale',frame=f)
    return ob
# ----------------------------------------------------------------- 2. the golden scale
def panS(kind,R=11):
    """one pan, 0.25 m cells, floor at z=0"""
    S={}; d_=kind=='sin'; r=random.Random(5 if d_ else 6)
    for k in range(6):
        q=R-(5-k)**1.55*.62
        for a,b in cellround(q):
            d=math.hypot(a,b)
            if k==5 or d>q-1.5 or k==0: S[(a,b,k-6)]=('iron' if (a+b)%5 else 'ironc') if d_ else ('giltcarv' if k in(2,3) else 'gilt')
    for a,b in cellround(R+.8):
        d=math.hypot(a,b)
        if d>R-.6: S[(a,b,0)]='ironc' if d_ else 'mhcarv'; S[(a,b,-1)]='gilt'; (S.__setitem__((a,b,1),'ember' if (int(math.atan2(b,a)*9)%4==0) else 'iron') if d_ else S.__setitem__((a,b,1),'giltjali' if int(math.atan2(b,a)*9)%2 else 'gilt'))
        elif d<=R-.6: S[(a,b,-1)]=('ashb' if nz(a,b,.3,2)<.15 else 'ember' if nz(a,b,.5,7)>.33 else 'shadow') if d_ else ('mhflr' if d<5 else 'mhl' if (a+b)%2 else 'mhcarv')
    if d_:                                                           # thorns
        for i in range(9):
            a0=i/9*tau+.3; x,y,z=cos(a0)*(R-2.4),sin(a0)*(R-2.4),0; vx,vy=cos(a0+1.4)*.55,sin(a0+1.4)*.55
            if y>-1: continue
            for k in range(26):
                z=max(0,8.5*sin(k/26*pi)*(1+.25*sin(i*2))); x+=vx; y+=vy; vx-=x*.012; vy-=y*.012; p=(int(x),min(-4,int(y)),int(z)); S.setdefault(p,'iron'); S.setdefault((p[0],p[1],p[2]+1),'shadow')
                if k%5==2: S[(p[0],p[1],p[2]+2)]='ironc'; S[(p[0]+1,p[1],p[2]+1)]='iron'
    else:                                                            # small marble arch with flowers
        for x in range(-7,8):
            z=int(round(17*math.sqrt(max(0,1-(x/7.6)**2)))); 
            for k in range(0 if abs(x)>5 else z-2,z+1): 
                for y in(-8,-7): S[(x,y,k)]='mhcarv' if k==z else 'mhl'
            if abs(x)<6 and x%2: S[(x,-6,z-3)]='waxglow'
        for x in (-7,-6,6,7):
            for k in range(0,18,2): S[(x+(1 if x<0 else -1)*(k%4==0),-6,k)]=('blos2','bougl','whdome' if False else 'blos4')[k//2%3]
    return S
def chain(n,c='gilt'):
    S={}
    for k in range(n):
        for q in ((0,0),(1,0)) if k%4<2 else ((0,0),(0,1)): S[(q[0],q[1],k)]=c if k%4 else 'coinl'
    return S
def scale(w,XL,XR,ZB_,hL,hR,t0,t1):
    """the balance above the clouds. hL/hR(t): heights of the pans; the beam (at height ZB_) tilts with them. Gives the two empties of the pans"""
    r=random.Random(9); EL,ER=empty('panL'),empty('panR'); L_=XR-XL; cx=(XL+XR)/2
    for e,X_,kind in ((EL,XL,'sin'),(ER,XR,'good')):
        S=panS(kind); P=[(S,.25,Matrix.Identity(4))]; C_=chain(1); H=ZB_-.4
        for i in range(4):
            a=i/4*tau+pi/4; p=V3((2.75*cos(a),2.75*sin(a),.3)); q=V3((0,0,H)); d=q-p; n_=int(d.length/.17); m=TR(*p)@d.to_track_quat('Z','Y').to_matrix().to_4x4(); C2=chain(n_,'iron' if kind=='sin' else 'gilt'); P.append((C2,.17,m@RZ(i)))
        kid(multi('pan'+kind,P,w),e); e.location=(X_,0,0)
        if kind=='sin':
            f_,_=grab(lambda:(flames(w,[((2.75*cos(a),2.75*sin(a),.45),.62) for a in np.linspace(.2,tau+.2,12)[:-1] if sin(a)<.72],41,cols=('#e8281c','#ff6a24','#ffc05a'),hc='#ff4a24',hk=.5),blooms(w,[((-1.9,-1.3,1.15),.085,'rose',t0-3,.8),((1.8,-1.5,1.5),.10,'rose',t0-3,.85),((-.9,-2.1,2.2),.075,'fire',t0-3,.8),((1.95,.75,.55),.06,'rose',t0-3,.8),((-2.05,.8,.5),.055,'fire',t0-3,.8)],40,em=.25,center='#ffb03a')))
        else: f_,_=grab(lambda:(flames(w,[((2.75*cos(a),2.75*sin(a),.45),.5) for a in np.linspace(.2,tau+.2,14)[:-1] if sin(a)<.72],42,cols=('#ffb03a','#ffdc7a','#fff8dc'),hc='#ffd070',hk=.5),blooms(w,[((-1.95,-1.0,.75),.075,'white',t0-3,.8),((1.95,-1.0,.8),.08,'gold',t0-3,.85),((1.9,.85,.5),.055,'white',t0-3,.8),((-1.95,.85,.5),.055,'pink',t0-3,.8)],40,em=.45)))
        kid(f_,e)
    for f in range(int(t0*FPS)-1,int(t1*FPS)+2):
        t=f/FPS; EL.location=(XL,0,hL(t)); ER.location=(XR,0,hR(t)); [e.keyframe_insert('location',frame=f) for e in(EL,ER)]
    n=int(L_/2/.25)+2; B={}                                           # beam: carved, curls up at both ends
    for x in range(-n,n+1):
        u=abs(x)/n; h=int(3.4*(1-u)**.7)+1; lift=int(5*u**5)
        for z in range(-h,h+1):
            for y in(-1,0,1): B[(x,y,z+lift)]='giltcarv' if abs(z)<h and y==1 and abs(x)%6<4 else 'gilt' if abs(z)==h else 'coind'
    for sg in(-1,1):
        for a,b in cellround(3.2):
            if math.hypot(a,b)>1.4: B[(sg*(n+1)+a,0,b+6)]='coinl'
    BE=empty('beam'); BE.location=(cx,0,ZB_)
    ob=tomesh(facegen(B,.25,(-.125,-.125,-.125),nof),'beam',.25,(-.125,-.125,-.125)); [showcut(o,w) for o in ob]; kid(ob,BE)
    for f in range(int(t0*FPS)-1,int(t1*FPS)+2): t=f/FPS; BE.rotation_euler=(0,-math.asin(max(-.9,min(.9,(hR(t)-hL(t))/L_))),0); BE.keyframe_insert('rotation_euler',index=1,frame=f)
    S={}                                                              # the pillar behind him, with the lock
    Y_=-6
    for z in range(-90,int(ZB_/.25)+10):
        q=2.6 if z>8 else 3.4; q+=1.3 if z%26 in(0,1,24,25) else 0
        for a,b in cellround(q): S[(a,Y_+b,z)]='giltcarv' if z%26 in(0,25) else ('coinl' if (a+b)%3==0 and z%26 in(1,24) else 'coind' if int(math.atan2(b,a)*3+z*.35)%2 else 'gilt')
    dome(S,0,Y_,int(ZB_/.25)+10,4,'whitedome',rib='gilt')
    for a,b in cellround(8.2):                                        # his round stage
        d=math.hypot(a,b); S[(a,b,-1)]='mhflr' if d<3.4 else ('nightfl' if a<0 else 'mhl') if d<6.6 else 'giltcarv'; S[(a,b,-2)]='gilt'
        if d<6: S[(a,b,-3)]='coind'
        if d<3.5: [S.__setitem__((a,b,-k),'gilt' if k%4 else 'giltcarv') for k in range(4,24)]
    for y in range(-6,0): 
        for a in(-1,0,1): S[(a,y,-3)]='gilt'
    H_={}                                                             # heart lock with a keyhole
    for (a,_,b) in heartcells(): 
        for q in(0,1): H_[(a*2+q,0,b*2)]=H_[(a*2+q,0,b*2+1)]='coinl'
    xs=[k[0] for k in H_]; zs=[k[2] for k in H_]; mx=(min(xs)+max(xs))//2; mz=(min(zs)+max(zs))//2; H2={}
    for (a,_,b) in H_:
        a2,b2=a-mx,b-mz; hole=math.hypot(a2-.5,b2-1.5)<3.3 or (0<=a2<=1 and -6<=b2<1)
        ed=any((a+i,0,b+j) not in H_ for i,j in((1,0),(-1,0),(0,1),(0,-1)))
        H2[(a2,0,b2+9)]='giltcarv' if ed else ('waxhot' if hole else 'hrt'); H2[(a2,-1,b2+9)]='gilt'
    prop(w,S,.25,(PX,0,0),nm='pillar'); K=V3((PX,-.62,4.15)); noshadow(prop(w,H2,.10,(K.x,K.y-.05,K.z-1.05),nm='lock')); K.z=K.z-1.05+.10*(9+1.2)
    wh={}; R_=42                                                      # slow golden wheel far behind
    for a in range(-R_-3,R_+4):
        for b in range(-R_-3,R_+4):
            d=math.hypot(a,b); th=math.atan2(b,a)
            if R_-3<d<=R_ or R_*.62<d<R_*.66: wh[(a,0,b)]='gilt' if int(d)%2 else 'giltcarv'
            elif R_<d<=R_+3 and int(th/tau*48)%2: wh[(a,0,b)]='gilt'
            elif R_*.66<=d<=R_-3 and abs(sin(th*8))>.93: wh[(a,0,b)]='giltjali'
            elif R_*.7<d<R_*.9 and abs(sin(th*8+pi/2))>.80-.3*sin((d/R_-.7)/.2*pi): wh[(a,0,b)]='giltcarv'
    nofog(noshadow(spinner(w,wh,.30,(PX,-19,7.5),7,nm='wheel')))
    for i in range(34):
        x,yy,z=r.uniform(-62,62),r.uniform(-70,-8),-9-r.uniform(0,7); s_=r.uniform(1.1,2.2); puffs(w,[(PX+x,yy,z,s_,i,.5 if x>0 else -.5)],('cnA','cnA','cnB') if x>3 else ('nuffc','nuffc','cdC') if x<-3 else ('cnB','cnC','cdB'))
    for i in range(12):
        sg=1 if i%2 else -1; puffs(w,[(PX+sg*r.uniform(14,40),r.uniform(-60,-28),r.uniform(6,34),r.uniform(1.0,1.8),i+2,.5*sg)],('cnA','cnA','cnB') if sg>0 else ('nuffc','cdC','cdC'))
    stars(w,420,(PX,0,20),120,190,.7,12,3.0); skypic(w,'galaxy.png',(PX-34,-120,62),76,(PX,0,0),1.1); skypic(w,'neb_violet.png',(PX+30,-130,52),110,(PX,0,0),.8)
    fall(w,('#ffffff','#ffe6b0'),110,(PX+1,PX+9,-6,5,-3,10),(.15,.1,-.7),.16,.7,2.2,'petal',.5,61,1.8); fall(w,('#ff5a24','#ff9a3c'),130,(PX-9,PX-1,-6,5,-3,10),(-.1,.1,1.1),.05,.6,2.0,'box',4,62,1.4); fall(w,('#a01028','#d82440'),60,(PX-9,PX-1,-6,5,-3,10),(-.1,.1,-.7),.17,.7,2.2,'petal',.3,63,1.8); orbs(w,('#ffe6a0',),30,(PX+1,PX+8,-5,4,0,9),.05,.8,.3,7,.5,64)
    lamp(w,(XL,2.2,1.6),'#ff5a3a',160,.8); lamp(w,(XL,-2.2,2.4),'#ff2a3a',160,.6); lamp(w,(XR,2.4,2.6),'#ffe4b8',170,.8); lamp(w,(XR,-2,3),'#ffd070',130,.6); lamp(w,(PX,-3.2,7.0),'#ffc870',380,.8)
    return EL,ER,K
# ----------------------------------------------------------------- 3. the attic and the trunk
def sandook(cw=26,cd=15,ch=12):
    """old wedding trunk, 0.1 m cells: (box, lid). The lid's hinge is its back bottom edge"""
    B={}; L={}; X=cw//2
    for x in range(-X,X+1):
        for y in range(cd):
            for z in range(ch):
                if abs(x)==X or y in(0,cd-1) or z==0:
                    f=y==cd-1; c='shutb' if f or y==0 else 'dor2'
                    if z in(0,ch-1) or abs(x)==X and y in(0,cd-1): c='coin'
                    elif f and abs(abs(x)-X+4)<1: c='gilt' if z%3 else 'coinl'
                    elif f and z in(1,ch-2) and x%2: c='kurte'
                    B[(x,y,z)]=c
                elif z==ch-3: B[(x,y,z)]='waxhot'
    for x in range(-X,X+1):
        for y in range(cd):
            h=int(round(5*math.sqrt(max(0,1-((y-(cd-1)/2)/(cd/2+.3))**2))))
            for z in range(0,h+1):
                if z>=h-1 or abs(x)==X or y in(0,cd-1): L[(x,y,z)]='coin' if abs(x)==X or z==0 else 'gilt' if abs(abs(x)-X+4)<1 else ('dor2' if (x+y)%6 else 'lemonb')
    return B,L
def rockhorse():
    S={}
    for y in range(-9,10):
        z=int((y/9)**2*3); S[(-3,y,z)]=S[(3,y,z)]='curt'
    for x in(-2,2):
        for y in(-4,3): [S.__setitem__((x,y,z),'camel') for z in range(1,8)]
    fillb(S,-3,4,-5,5,7,12,'camel'); fillb(S,-1,2,4,7,10,18,'camel'); fillb(S,-1,2,5,10,16,20,'camel'); fillb(S,-1,2,3,5,12,21,'walnd'); fillb(S,-3,4,-2,2,11,13,'kurte'); fillb(S,-1,2,-8,-5,6,11,'walnd'); S[(-2,8,18)]=S[(2,8,18)]='inkb'; return S
def lattu(c='curt',d='lemonb'):
    S={}
    for z,q in enumerate((0,.8,1.8,2.8,3.4,3.4,2.6,1.2,.6,.6)):
        for a,b in cellround(q): S[(a,b,z)]=('shine' if z==0 else c if z%2 else d) if z<8 else 'waln'
    return S
def kiteS(c,d,R=8):
    S={}
    for a in range(-R,R+1):
        for b in range(-R,R+1):
            if abs(a)+abs(b)<=R: S[(a,0,b)]=d if a==0 or (abs(a)+abs(b)>=R-1) else c if (a>0)==(b>0) else d if abs(a)+abs(b)<R//2 else c
    for k in range(1,9): S[(int(1.5*sin(k)),0,-R-k)]=d if k%2 else c
    return S
def naav(c='sailw'):
    S={}
    for y in range(-7,8):
        h=abs(y)//2
        for x in range(-3+abs(y)//3,4-abs(y)//3): S[(x,y,h)]=c; 
        for z in range(h,h+3): S[(-3+abs(y)//3,y,z)]=c; S[(3-abs(y)//3,y,z)]=c
    for z in range(3,10): [S.__setitem__((0,y,z),c) for y in range(-(9-z)//1+0,(9-z)//1+1)]
    return S
def goli(c): return {(a,b,z+2):c if (a+z)%3 else 'shine' for a,b in cellround(2.3) for z in range(-2,3) if a*a+b*b+z*z<=5.6}
def attic(w,topen,TY=-1.7):
    """roof room full of old things, moon through the round window. topen: second when the trunk opens. Trunk stands at (PX,TY). Gives keyhole and mouth of the trunk"""
    r=random.Random(12); S={}; Y0_,Y1_=-13,17; X0_,X1_=-13,14
    for x in range(X0_,X1_+1):
        for y in range(Y0_,Y1_+1): S[(x,y,-1)]='parq' if (x//2+y//2)%2 else 'parqb'
    for x in range(X0_,X1_+1):
        h=int(17-abs(x-.5)*1.0)
        for z in range(0,h):
            d=math.hypot(x-.5,z-9.3); S[(x,Y0_,z)]='walnc' if 3.7<d<4.9 else 'waln' if (x-X0_)%5==0 or z==5 else 'hbwood'
            if d<=3.7: S[(x,Y0_,z)]='walnc' if x in(0,1) and False or abs(d)<.0 else S.pop((x,Y0_,z)) and 'walnc' if (x==0 or z==9) and d<3.7 else None
            if S.get((x,Y0_,z),1) is None: S.pop((x,Y0_,z))
        for y in range(Y0_,Y1_+1): S[(x,y,h)]='walnd' if y%5 else 'waln'; (S.__setitem__((x,y,h-1),'waln') if y%5==0 else None)
    for y in range(Y0_,Y1_+1,10):
        for x in range(X0_+5,X1_-4): S[(x,y,11)]='waln'
        for z in range(11,17): S[(0,y,z)]=S[(1,y,z)]='waln'
    CB_(w,S); Y=TY
    B,L=sandook(); n_=15*.1; box=multi('sandook',[(B,.1,TR(PX,Y-n_/2,0))],w); le=empty('lid'); le.location=(PX,Y-n_/2,1.2); kid(multi('slid',[(L,.1,Matrix.Identity(4))],w),le)
    for f in range(int((topen-.2)*FPS),int((topen+1.3)*FPS)):
        t=f/FPS; u=sm(t,topen,topen+.42); le.rotation_euler=(rad(112*u+7*sin((t-topen)*17)*math.exp(-(t-topen)*5)*(1 if t>topen+.3 else 0)),0,0); le.keyframe_insert('rotation_euler',index=0,frame=f)
    KH=V3((PX,Y+n_/2+.12,1.10)); lk={}
    for a,b in cellround(5.4): lk[(a,0,b)]='coinl' if math.hypot(a,b)>4.2 else 'waxhot' if math.hypot(a,b-1)<1.8 or (abs(a)<=.6 and -4<=b<1) else 'coin'; lk[(a,-1,b)]='coind'
    noshadow(multi('tlock',[(lk,.055,TR(*KH)@TR(0,-.02,0))],w)); MO=V3((PX,Y,1.0))
    P=lambda S_,s_,x,y,z=0,rz=0:prop(w,S_,s_,(PX+x,y,z),rz)
    sh={}                                                             # shelves of old things
    for z in (0,12,24,36): 
        for x in range(-14,15): 
            for y in range(-3,4): sh[(x,y,z)]='waln'
    for x in(-14,14):
        for z in range(0,40): sh[(x,-3,z)]=sh[(x,3,z)]='walnd'
    for sx,rz in ((-5.3,90),(5.3,-90)):
        P(sh,.09,sx,-3.6,0,rz); P(sh,.09,sx,-.8,0,rz)
        for i in range(12):
            z=(1.17,2.25,.09)[i%3]; y=-4.6+i*.43; q=r.random(); P(booksF(r.randint(3,7),i),.055,sx,y,z,rz+r.uniform(-20,20)) if q<.45 else P(potS(r.choice(('tealdome','curt','lemonb','rooft')),'white',4),.06,sx,y,z) if q<.75 else P(lattu(*r.choice((('curt','lemonb'),('dor2','white'),('dor4','coralb')))),.05,sx,y,z)
    P(gramS(),.075,3.1,-4.6,0,200); P(rockhorse(),.085,-2.9,-3.9,0,150); P(tablaS(),.06,-3.6,-1.3); P(tablaS(6,9,'curt'),.06,-3.0,-.8); P(sitarS(),.045,3.9,-3.0,0,170); P(trunkF(),.12,3.5,-2.0,0,-70); P(booksF(6,3),.08,3.3,-1.9,.96,20); P(portraitF(),.09,-4.3,-5.7,1.2,14); P(clockF(),.09,4.6,-5.6,0,170); P(lampF(),.10,-1.9,-5.5,0)
    for i,(x,z,c,d,t_) in enumerate(((-3.0,4.6,'dor1','lemonb',12),(3.2,4.9,'dor2','white',-16),(-1.9,6.4,'dor4','coralb',30))): prop(w,kiteS(c,d),.10,(PX+x,-6.0,z),180+t_)
    stars(w,150,(PX,0,8),80,120,.5,4,3); glowball(w,'amoon',12,.55,'#e8ecff',1.9,(PX+1.5,-50,13.5),'y'); halo(w,[((PX+1.5,-49,13.5),34)],'#90a8ff',.8,1.6,.03,near_=3)
    beam_=[]                                                          # moonlight shaft
    m=halomat('#9ab4ff',.16,.8)
    for k in range(5):
        x0=-1.2+k*.6; me=bpy.data.meshes.new('shaft'); me.from_pydata([(PX+x0,-6.2,5.9),(PX+x0+.5,-6.2,5.9),(PX+x0*1.7+.9,.6,0),(PX+x0*1.7-.1,.6,0)],[],[(0,1,2,3)]); u=me.uv_layers.new(); u.data.foreach_set('uv',[.3,.5,.7,.5,.8,.9,.2,.9]); me.materials.append(m); o=link(bpy.data.objects.new('shaft',me)); o.visible_shadow=False; showcut(o,w)
    orbs(w,('#c8d8ff','#ffe6b0'),70,(PX-4,PX+4,-5,3,.2,5),.022,.35,.12,5,.35,71,.6,4,1.0)
    CH_=[]; fl=[]; Q={}; chandelier(w,Q,0,0,0,7,'brass',6,3,.09,fl); [setattr(o,'location',(PX-2.6,-.6,4.4)) for o in emit(w,Q,.09,(0,0,0),near=nof,nm='chan')]; flames(w,[((p[0]+PX-2.6,p[1]-.6,p[2]+4.4),h*.32) for p,h in fl],72)
    lamp(w,(PX+1.2,-4.6,5.0),'#90a8ff',240,.6); lamp(w,(PX-2.6,.2,3.7),'#ffb060',130,.5); lamp(w,(PX+3.4,1.6,2.2),'#ffa050',70,.6)
    lw=World('tlight',topen+.05,w.tout,(0,0,0),(0,0,0),1,'cut','cut'); halo(lw,[(MO+V3((0,0,.5)),6.5)],'#ffc050',1.0,1.6,.08); halo(lw,[(MO+V3((0,.1,.3)),2.6)],'#fff0b0',1.2,1.6,.05); flashlamp(tuple(MO+V3((0,.3,1.0))),'#ffc860',[(topen,0),(topen+.3,420),(w.tout,520),(w.tout+.01,0)],.4)
    # what comes out of the trunk
    IT=[(kiteS('dor1','lemonb'),.075),(lattu(),.075),(naav(),.075),(kiteS('dor2','white'),.07),(goli('cryb'),.07),(birdsS() if False else naav('lemonb'),.065),(lattu('dor2','white'),.07),(goli('cryc'),.08),(goli('cryt'),.07),(kiteS('dor4','coralb'),.065),(booksF(2,5),.06),(rockhorse(),.045)]
    for i,(S_,s_) in enumerate(IT):
        ob=noshadow(prop(w,S_,s_,(0,0,-50))); t0=topen+.22+i*.075; a0=i*2.4
        for f in range(int(t0*FPS)-1,int(w.tout*FPS)+2,2):
            u=max(0,f/FPS-t0); z=.9+2.9*(1-math.exp(-u*1.7))+.25*u; q=.25+1.75*(1-math.exp(-u*1.6)); a=a0+u*1.5; p=(PX+q*cos(a),TY+.3+q*.75*sin(a),z)
            for o in ob: o.location=p; o.rotation_euler=(.5*sin(u*2+i),.6*cos(u*1.7+i),a0+u*2.0); o.scale=(sm(u,0,.25) or .001,)*3; [o.keyframe_insert(k,frame=f) for k in('location','rotation_euler','scale')]
    cw=World('trise',topen+.1,w.tout,(0,0,0),(0,0,0),1,'cut','cut'); fall(cw,('#ffe08a','#fff6d0'),160,(PX-1.3,PX+1.3,TY-.6,TY+.8,.8,5),(0,0,2.4),.035,.5,2,'box',5,73,.8)
    return KH,MO
# ----------------------------------------------------------------- 4. the rooftop of his childhood
def coinS(R=16):
    S={}
    for a,b in cellround(R):
        d=math.hypot(a,b); th=math.atan2(b,a)
        for y in((-1,0,1) if d>R-2.2 else (0,)): S[(a,y,b)]='coinl' if d>R-1.1 else 'coin' if d>R-2.2 else ('coinl' if R-4.6<d<R-3.2 and int(th/tau*40)%2 else 'coind' if d>R-5.2 else 'coin')
    return S
def coinobj(size,t0,t1,fn,R=16):
    """a coin: fn(t) -> (x,y,z, turn about z, tilt about x, scale)"""
    e=empty('coin'); S=coinS(R); ob=tomesh(facegen(S,size,(-size/2,)*3,nof),'coin',size,(-size/2,)*3)
    for o in ob: o.parent=e; show(o,t0,t1); o.visible_shadow=False
    for f in range(int(t0*FPS)-1,int(t1*FPS)+3): x,y,z,a,b,k=fn(f/FPS); e.location=(x,y,z); e.rotation_euler=(rad(b),0,rad(a)); e.scale=(max(.001,k),)*3; [e.keyframe_insert(q,frame=f) for q in('location','rotation_euler','scale')]
    return e
def kurtaS():
    """a child's kurta as big as a house front: 0.16 m cells, top edge at z=0, hangs down"""
    S={}
    for z in range(0,-31,-1):
        hw=9 if z>-3 else 9+int(-z*.10)
        for x in range(-hw,hw+1):
            if z>-3 and abs(x)<3: continue                             # neck
            for y in(0,1): S[(x,y,z)]='kurt' if (x+z)%7 or y==0 else 'kurtd'
            if z<=-28 or (z>-13 and abs(x)<=2 and z<=-3): S[(x,1,z)]='kurte'
    for sg in(-1,1):
        for k in range(12):
            for q in range(6): x=sg*(9+k); z=-q-int(k*.75); [S.__setitem__((x,y,z),'kurte' if k>=10 else 'kurt') for y in(0,1)]
    for x in range(3,9): 
        for z in range(-23,-15): S[(x,2,z)]='kurte' if z==-16 or x in(3,8) or z==-23 else 'kurtd'   # the pocket
    for z in (-5,-8,-11): S[(0,2,z)]='coinl'
    return S
def tankS():
    S={}
    for z in range(0,20):
        q=8.4 if z<15 else 8.4-(z-14)*1.5
        for a,b in cellround(max(1.5,q)): 
            d=math.hypot(a,b)
            if d>q-1.6 or z in(0,14,19): S[(a,b,z)]='inkb' if z%5 else 'navy_wool'
    for a,b in cellround(2.2): S[(a,b,20)]='navy_wool'
    for x in(-6,6):
        for y in(-6,6): [S.__setitem__((x,y,-k),'metal') for k in range(1,9)]
    return S
def charpai():
    S={}
    for x in range(-7,8):
        for y in range(-12,13):
            S[(x,y,5)]='waln' if abs(x)==7 or abs(y)==12 else ('sailw' if (x//2+y//2)%2 else 'coralb')
    for x in(-7,7):
        for y in(-12,12): [S.__setitem__((x,y,z),'waln') for z in range(0,7)]
    for x in range(-5,6): [S.__setitem__((x,y,6),'lemonb') for y in(8,9,10)]; [S.__setitem__((x,y,7),'lemonb') for y in(9,)]
    return S
def rooftop(w,tm):
    """flat roof with patterned tiles over an old town at golden hour: washing, kites, water tank, pigeons' house. tm: second when the big kurta slides away"""
    r=random.Random(33); S={}; X0,X1,Y0,Y1=-15,17,-20,16
    for x in range(X0,X1):
        for y in range(Y0,Y1):
            e=x in(X0,X1-1) or y in(Y0,Y1-1); S[(x,y,-1)]='tilcoy' if (x//2+y//2)%2 and 2<min(x-X0,X1-1-x,y-Y0,Y1-1-y) else 'sandcarv' if min(x-X0,X1-1-x,y-Y0,Y1-1-y)==2 else 'plazab'
            if e and y<Y1-1: S[(x,y,0)]='wcream'; S[(x,y,1)]='sandjali'; S[(x,y,2)]='giltcarv' if (x+y)%6==0 else 'sandcarv'
            if e: [S.__setitem__((x,y,-k),'wmust' if k%7 else 'sandcarv') for k in range(2,24)]
    CB_(w,S); M_={}                                                   # stair room with the water tank on it
    for x in range(0,11):
        for y in range(0,9):
            for z in range(0,10):
                if x in(0,10) or y in(0,8) or z==9: M_[(x,y,z)]='sandcarv' if z in(0,9) else 'wrose'
        for y in(-1,9): M_[(x,y,9)]='wcream'
    for z in range(0,7): [M_.__setitem__((x,8,z),'dor2') for x in(3,4,5)]
    for x in(7,8,9): [M_.__setitem__((x,8,z),'daywin') for z in(4,5)]
    emit(w,M_,.5,(PX-6.3,-9.2,0),near=nof,nm='mumty'); tk=tankS(); prop(w,tk,.17,(PX-2.2,-7.0,6.3),nm='tank'); q=Word(MARK,.075,(PX-2.2,-7.0+.17*8.6+.03,6.3+.17*4.6),(0,0,180),front='shine',back='shine',em=.5,depth=0,style='slab'); q.times(w.tin-1,w.tout+2,'pop',wob=0,exit='stay')
    for _,obs in q.L:
        for o in obs: showcut(o,w)
    prop(w,charpai(),.085,(PX+3.6,-5.4,0),24); prop(w,cartS('tea'),.001,(0,0,-60)); prop(w,rockhorse(),.07,(PX-3.6,-3.0,0),200); prop(w,lattu(),.08,(PX+2.3,.4,0),0); prop(w,naav(),.06,(PX-2.2,.2,0),40)
    for i in range(16):
        side_=i%2; x=(X0*.5+1.1) if side_ else (X1*.5-1.4); y=-9+i*1.05; c=r.choice(('terracotta','dor2','dor4','dor3')); prop(w,potS(c,'white',4),.09,(x,y,0)); Q={}
        for a,b in cellround(3.2):
            for z in range(0,5): 
                if math.hypot(a,b)+z*.5<3.6: Q[(a,b,z)]=r.choice(('hedge','hedge','lawn','bougp' if i%3 else 'lemonb'))
        prop(w,Q,.11,(x,y,.75))
    K_=kurtaS(); ZL=6.3; kx=[PX]; KE_=empty('kurta'); ob=tomesh(facegen(K_,.16,(-.08,-.08,-.16),nof),'kurta',.16,(-.08,-.08,-.16)); [showcut(o,w) for o in ob]; kid(ob,KE_)
    for f in range(int(w.tin*FPS)-1,int(w.tout*FPS)+2):
        t=f/FPS; u=sm(t,tm,tm+.52); KE_.location=(PX+9.5*u,-1.5,ZL-.05); KE_.rotation_euler=(rad(5*sin(t*1.9)+3*sin(t*3.3)-14*math.exp(-((t-tm-.1)/.25)**2)),rad(2*sin(t*1.4)-26*math.exp(-((t-tm-.22)/.22)**2)),rad(2.5*sin(t*1.1))); [KE_.keyframe_insert(q_,frame=f) for q_ in('location','rotation_euler')]
    for sg in(-1,1): cubes([((PX+sg*(7.3 if sg<0 else 7.0),-1.5,3.3),(.2,.2,6.6)),((PX+sg*(7.3 if sg<0 else 7.0),-1.5,6.5),(.5,.2,.12))],plainmat('pole','#6a4a2c'),w,'pole')
    cubes([((PX,-1.5,ZL+.02),(14.4,.05,.05))],plainmat('wire','#2a2030'),w,'wire').visible_shadow=False; cubes([((PX+q,-1.5,ZL+.05),(.10,.18,.34)) for q in(-1.2,1.2)],plainmat('peg','#e8b84a',.3),w,'peg')
    cl=('#ff8a5c','#fff0d8','#5ac0c8','#ffd05a','#e85a7a','#8a7ae0','#ffffff')
    for j,(yy,zz) in enumerate(((-5.2,4.4),(-7.4,5.2))): cloth_line(w,PX-(3.0 if j else 1.2),PX+6.6,yy,zz,[(cl[(i+j*3)%7],r.uniform(.9,1.5),r.uniform(1.4,2.4)) for i in range(6)])
    # the town
    for i,(x,y,z,W_,fl) in enumerate(((-34,-46,-13,26,4),(-4,-62,-14,30,5),(26,-50,-13,26,4),(-62,-20,-13,24,4),(48,-18,-13,24,4),(-70,-70,-15,30,6),(54,-84,-15,30,6),(8,-100,-16,34,6))):
        H={}; k='+y' if abs(x)<46 or y<-40 else '+x' if x<0 else '-x'; haveli(H,side(x,y,k,z*2),W_,fl,(SANDY,PINKY,LANE[i%5])[i%3],r,8,0); emit(w,H,.5,(PX,0,0),near=nof,nm='hv%d'%i)
    D={}; [tower(D,sx,-150,-30,5,66,MARB) for sx in(-26,26)]; [D.__setitem__((x,y,z),'mhl' if z%9 else 'mhcarv') for x in range(-20,21) for y in(-150,-149) for z in range(-30,14)]; dome(D,0,-156,14,14,'whitedome',rib='gilt'); dome(D,-18,-152,12,6,'whitedome'); dome(D,18,-152,12,6,'whitedome'); emit(w,D,.5,(PX+7,0,0),near=nof,nm='masjid')
    for i in range(24):                                              # far roofs
        x,y=r.uniform(-90,90),r.uniform(-130,-60); h=r.uniform(-9,-2); cubes([((x,y,h-12),(r.uniform(9,16),r.uniform(9,14),24))],plainmat('fr%d'%(i%5),('#e8a878','#d88a78','#f0c890','#c89ab0','#e8b89a')[i%5]),w,'froof')
    glowball(w,'rsun',12,1.5,'#fff0b8',3.0,(PX-26,-190,30),'y',None,'#ffb050'); halo(w,[((PX-26,-186,30),120)],'#ff9a50',.7,1.6,.03,near_=9)
    for i in range(10): puffs(w,[(PX+(-78,40,-20,84,-50,14,66,-96,30,2)[i],-(150,160,178,140,120,172,130,165,140,178)[i],(44,56,72,34,26,88,70,24,30,46)[i],1.7,i,1.4)],('cnA','cnA','cnB'))
    KT=[]                                                            # other kites in the sky
    for i in range(16):
        x,y,z=r.uniform(-26,28),r.uniform(-60,-18),r.uniform(9,34); c=r.choice((('dor1','lemonb'),('dor2','white'),('dor4','coralb'),('dor5','lemonb'),('dor3','dor1'))); ob=noshadow(prop(w,kiteS(*c),.16,(x,y,z)))
        drift(w,ob,(PX+x,y,z),lambda t,i=i:(1.6*sin(t*.9+i),0,1.2*sin(t*1.3+i*2),8*sin(t*2+i),20*sin(t*1.4+i),180+14*sin(t+i)),3)
    flags(w,(PX-7,-9,6.6),(PX+8,-9.5,5.4),.8,('#ff6a5a','#ffd05a','#4ac0b0','#ffffff','#8a7ae0')); lampstring(w,(PX-7,1,5.6),(PX+8,-2.4,6.8),.9,('#ffd070','#ff9a60'),18,.15,'#ffb050')
    fall(w,('#ffb84a','#ff7a5a','#fff0d0'),200,(PX-8,PX+9,-9,5,0,10),(1.1,.2,-.5),.15,.7,2.4,'petal',.45,81,1.6); orbs(w,('#ffe6a0',),30,(PX-6,PX+7,-7,2,.3,7),.05,.8,.2,7,.45,82); butterflies(w,(('#fff6e0','#e8a050'),),12,(PX-5,PX+6,-6,1,1,5),.34,83,1.2,1.8)
    bd=[paperbird(.0001)] if False else None
    lamp(w,(PX+2,3.0,3.2),'#ffd8a0',130,1.0); lamp(w,(PX-3,-3.4,3.6),'#ffb070',160,.8); return KE_,ZL
# ----------------------------------------------------------------- 5. the lake and the lotus
def petalS(L,wd,seed=0):
    """one lotus petal of 0.2 m cells: base at z=0, grows up, hollow side to +y (towards the middle)"""
    S={}
    for k in range(L):
        u=k/(L-1); hw=wd*(sin(pi*min(1,.16+u*.86))**.75)*(1 if u<.75 else 1-.25*(u-.75)/.25)
        for a in range(-int(hw)-1,int(hw)+2):
            if abs(a)>hw: continue
            y=-int(round((a/wd)**2*-3.2))-int(round(2.4*sin(u*pi*.9))); c='lotc' if u<.22 else 'lotb' if u<.62 else 'lota'
            if abs(a)>hw-1.1: c='lota'
            if a==0 and u>.2: c='lotc'
            for q in(0,-1): S[(a,y+q,k)]=c
    return S
def houseboat(c,seed=1):
    """long carved houseboat, 0.25 m cells, front to +y"""
    r=random.Random(seed); S={}; L=26
    for x in range(-L,L+1):
        e=max(0,abs(x)-L+7); 
        for y in range(-6,7):
            for z in range(-3+e//2,1):
                if abs(y)<7-e//2: S[(x,y,z)]='walnd' if z<0 else 'hbwood'
    for x in range(-L+7,L-6):
        for y in range(-5,6):
            for z in range(1,11):
                if x in(-L+7,L-7) or y in(-5,5): S[(x,y,z)]='hbcarv' if z in(1,2,9,10) else ('timwin' if (x+L)%6 in(2,3,4) and 3<z<8 else 'hbwood')
            S[(x,y,11)]='hbcarv'
        S[(x,6,10)]='gilt' if x%2 else 'hbcarv'; S[(x,6,9)]='gilt' if x%4==0 else S.get((x,6,9),'hbcarv')
    for x in range(-L+5,L-4):
        for y in range(-7,8): z=12+int(3.2*(1-(abs(y)/7.6)**2)); S[(x,y,z)]=c if (x//2)%2 else 'sailw'
        S[(x,7,11)]=c if x%2 else 'gilt'
    for sg in(-1,1):
        for x in range(L-6,L-1): 
            S[(sg*x,5,4)]=S[(sg*x,-5,4)]='gilt'; S[(sg*x,5,1)]='hbcarv'
        for y in(-5,5): [S.__setitem__((sg*(L-2),y,z),'hbcarv') for z in range(1,12)]
    for x in range(-L+6,L-5,5): S[(x,7,8)]=S[(x,7,9)]='lampbox'
    return S
def shikara(c):
    S={}
    for x in range(-15,16):
        lift=int((abs(x)/15)**3*5)
        for y in range(-3,4):
            if abs(y)<=3-(abs(x)>11)*2: S[(x,y,lift)]='lemonb' if abs(y)==3 or abs(x)>12 else 'hbwood'
            if abs(y)==3 and abs(x)<=11: S[(x,y,lift+1)]='coralb' if x%2 else 'lemonb'
    for x in(-6,6):
        for y in(-3,3): [S.__setitem__((x,y,z),'gilt') for z in range(1,10)]
    for x in range(-8,9):
        for y in range(-5,6): S[(x,y,10+int(2.2*(1-(y/5.4)**2)))]=c if (x//2)%2 else 'sailw'; (S.__setitem__((x,y,9),'gilt' if x%2 else c) if abs(y)==5 else None)
    for x in range(-5,6): S[(x,-1,1)]=S[(x,0,1)]='curt'
    S[(0,5,8)]=S[(0,5,7)]='lampbox'; S[(-14,0,8)]=S[(-14,0,9)]='lampbox'; return S
def lotuslake(w,oc):
    """night lake under snow mountains. oc(t): how closed the lotus is, 0..1. Middle at (PX,0)"""
    r=random.Random(44); zw=-.55; water(w,zw,-170,170,-190,120,'#14284e',1,.05,.10,10); probe(w,zw,PX,-10,60,60)
    pod={}
    for z in range(-8,1):
        q=7.2-(-z)*.42
        for a,b in cellround(q): d=math.hypot(a,b); pod[(a,b,z-1)]='podg' if z==0 and d<6.2 else 'podd' if z==0 else 'podg' if (a+b)%2 else 'podd'
    for i in range(7): a=i/7*tau; pod[(int(4.6*cos(a)),int(4.6*sin(a)),-1)]='coinl'
    prop(w,pod,.33,(PX,0,0),nm='pod')
    fr={(a,b,z):'thrg' if z>3 else 'lemonb' for i in range(26) if sin(i/26*tau)<.25 for a,b in [(int(round(7.6*cos(i/26*tau))),int(round(7.6*sin(i/26*tau))))] for z in range(-2,5+i%2)}; noshadow(prop(w,fr,.31,(PX,0,-.25),nm='stamen'))
    PT=[petalS(27,7.5),petalS(24,6.6),petalS(17,6.0)]; EM=[]
    for ring,(n,k,R,base,shut) in enumerate(((8,0,2.75,76,2),(8,1,2.55,60,-6),(9,2,3.0,88,46))):
        for i in range(n):
            a=(i+(.5 if ring==1 else .25 if ring==2 else 0))/n*tau+.0; ob=noshadow(multi('ptl%d'%ring,[(PT[k],.31,Matrix.Identity(4))],w)); e=empty('petal'); kid(ob,e); EM.append((e,a,R,base,shut,i,ring))
    for f in range(int(w.tin*FPS)-1,int(w.tout*FPS)+2):
        t=f/FPS
        for e,a,R,base,shut,i,ring in EM:
            u=oc(t-(i%3)*.03-ring*.05); d=lerp(base,shut,u)+2.2*sin(t*1.7+i*1.3)*(1-u*.7); M=TR(PX+R*cos(a),R*sin(a),-.35)@RZ(a+pi/2)@RX(rad(d)); e.location=M.translation; e.rotation_euler=M.to_euler('XYZ',e.rotation_euler); e.keyframe_insert('location',frame=f); e.keyframe_insert('rotation_euler',frame=f)
    pads=[]; LPAD={(a,b,0):('lpad' if (a*2+b)%5 else 'shgrass') for a,b in cellround(5.4) if not(b>0 and abs(a)<b*.35)}; LF={}
    for q,h in ((3.6,0),(2.6,1),(1.6,2)):
        for a,b in cellround(q):
            if math.hypot(a,b)>q-1.4: LF[(a,b,h+1)]='lota' if h==0 else 'lotb' if h==1 else 'lotc'
    LF[(0,0,1)]=LF[(0,0,2)]='sunf'; fl=[]; DY={(a,b,0):'lota' if (a+b)%2 else 'lotb' for a,b in cellround(2.2)}
    for i in range(170):
        a=r.random()*tau; d=r.uniform(11.5,50); x,y=PX+d*cos(a),d*sin(a)
        if any(math.hypot(x-p[0],y-p[1])<2.2 for p in pads): continue
        pads.append((x,y)); k=r.random()
        if k<.42: pads_=TR(x,y,zw+.03)@RZ(r.random()*6); w.__dict__.setdefault('_p',[]).append((LPAD,.22,pads_)); (w._p.append((LF,.2,pads_@TR(0,0,.05))) if k<.24 else None)
        else: w.__dict__.setdefault('_p',[]).append((DY,.13,TR(x,y,zw+.03))); fl.append(((x,y,zw+.16),.42))
    noshadow(multi('pads',w._p,w)); flames(w,fl,91,hk=.6)
    for i,(x,y,rz,c) in enumerate(((-17,-20,14,'coralb'),(15,-27,-10,'dor2'),(-4,-46,3,'dor3'),(27,-12,-34,'dor4'),(-30,-6,50,'dor5'))): 
        ob=prop(w,houseboat(c,i),.25,(PX+x,y,zw+.55),rz,nm='hb'); halo(w,[((PX+x,y+2,zw+2.6),13)],'#ffb050',.35,1.7,.06)
    for i,(x,y,rz,c,v) in enumerate(((-11,-9.5,20,'coralb',.5),(11.4,-11.5,200,'dor2',-.5),(12.4,2.6,150,'dor3',-.4),(-13,1.6,-24,'dor4',.4),(1,-19,0,'dor5',.6))):
        ob=prop(w,shikara(c),.17,(0,0,-50),0,nm='shk')
        drift(w,ob,(PX+x,y,zw+.25),lambda t,v=v,rz=rz,i=i:(v*(t-31.4)*cos(rad(rz)),v*(t-31.4)*sin(rad(rz)),.05*sin(t*2+i),2*sin(t*1.7+i),1.5*sin(t*2.1+i),rz),2)
    MT={}                                                            # snow mountains, 3 m cells
    for x in range(-46,47):
        for y in range(-14,1):
            h=int(15*max(0,1-abs(y+5)/9)*(.45+.9*abs(noise.noise(V3((x*.085,y*.06,3.3)))+.42*noise.noise(V3((x*.26,y*.2,7))))+.18*sin(x*.21)))
            for z in range(max(0,h-3),h+1): MT[(x,y,z)]='snowm' if z>4+3*noise.noise(V3((x*.3,y*.3,1))) else 'rockm' if (x+z)%3 else 'rockn'
    emit(w,MT,3.4,(PX,-128,zw-3),near=nof,nm='mount'); TR_=[]; rr=random.Random(3); CT=[chinar(q,9,9,rr,'walnd') for q in (('autA','autB','autA'),('autC','autA','autC'),('autD','autB','autD'))]
    for i in range(30): x=-66+i*4.6; TR_.append((CT[i%3],rr.uniform(.34,.5),TR(PX+x+rr.uniform(-1,1),-70-10*sin(i*.7)+rr.uniform(-4,4),zw)@RZ(rr.random()*6)))
    TR_.append((ziarat(r),.55,TR(PX+20,-72,zw+.5))); SH={(x,y,0):('stlaw','stlawb','stlaw','autD','stlaw','autB')[int((nz(x,y,.31,5)+1)*2.99)] for x in range(-40,41) for y in range(-6,4)}; TR_.append((SH,2.2,TR(PX,-76,zw-1.9))); multi('shore',TR_,w,0,False)
    stars(w,480,(PX,0,0),170,230,.9,9,3.4); skypic(w,'neb_violet.png',(PX+50,-190,95),130,(PX,0,0),.8); skypic(w,'galaxy.png',(PX-60,-180,110),80,(PX,0,0),1.0); aurora(w,[(-130,130,-176,34,52,'#40d8c0','#a070ff',2.0)],.45)
    orbs(w,('#ffe6a0','#ffb0d0'),70,(PX-8,PX+9,-9,5,-.2,7),.05,.9,.25,7,.5,92); fall(w,('#ff9ec4','#ffd0e4'),130,(PX-8,PX+9,-9,5,-.4,9),(.4,.2,-.6),.16,.7,2.2,'petal',.5,93,1.6)
    lamp(w,(PX,0,.5),'#ffb0c8',150,.8); lamp(w,(PX+1.6,2.6,2.6),'#ffd8b0',90,.8); lamp(w,(PX,-3.2,2.6),'#ff70a8',160,.8); return zw
# ----------------------------------------------------------------- 6. the shrine with the wish threads
def threads(w,items,seed=1,cols=('thr','thrg')):
    """hanging threads with small bells that swing: (place of the top, length, block name colour hex, thickness)"""
    rr=random.Random(seed); g=NT('thr%s%d'%(w.name,seed)); ce=g.at('c','FLOAT_VECTOR'); r=g.sep(g.at('r','FLOAT_VECTOR')); l=g.sep(g.P); u=g.mul(l[2],-1); sw=g.mul(g.mul(u,.075),g.sin(g.add(g.mul(g.T,2.1),g.add(g.mul(r[0],6),g.mul(u,.6))))); sy=g.mul(g.mul(u,.05),g.cos(g.add(g.mul(g.T,1.7),g.mul(r[1],6)))); G_=g.end(g.v('ADD',ce,g.xyz(g.add(l[0],sw),g.add(l[1],sy),l[2]))); by={}
    for p,L,c,th in items:
        n=max(3,int(L/.5)); q=[]
        for k in range(n): q+=[([(a,b,z-L*(k+.5)/n) for a,b,z in f],0) for f,_ in boxq(th,L/n*1.01)]
        q+=[([(a,b,z-L-.05) for a,b,z in f],1) for f,_ in boxq(th*2.6,.12)]; by.setdefault(c,[]).append((p,(rr.random(),rr.random(),0),q))
    for c,it in by.items(): mod(fxmesh('threads',it,[plainmat('th'+c,c,.35),plainmat('bell','#ffd060',1.0)],w),G_)
def dargah(w):
    """marble court of a shrine on a hill at blue hour, thousands of red threads, the lit town far below in front (+y). Middle at (PX,0), shrine to -y"""
    r=random.Random(55); S={}
    for x in range(-18,20):
        for y in range(-26,11): S[(x,y,-1)]='mhflr' if (x-1)%6<3 and (y%6)<3 else 'mhl'; (S.__setitem__((x,y,-2),'mhcarv') if y>8 or x in(-18,19) else None)
        for k in range(1,14): S[(x,10,-1-k)]='mhcarv' if k%5==0 else 'mhl'
        if abs(x-1)>4: S[(x,10,0)]='mhjali'; S[(x,10,1)]='gilt' if x%2 else 'mhcarv'
    for sg,k,x0 in ((-1,'+x',-18),(1,'-x',19)): arcade(S,side(x0,-26,k),4,MARB)
    P=side(-14,-26,'+y'); 
    for x in range(-14,16):                                          # front of the shrine
        for z in range(0,17):
            op=abs(x-.5)<4 and z<8+int(math.sqrt(max(0,16-(x-.5)**2))); S[(x,-26,z)]=('giltcarv' if x%3==0 or z%3==0 else 'waxglow') if op else 'mhcarv' if z in(0,15,16) or 4<=abs(x-.5)<5.5 else 'mhjalil' if (x//4)%2 and 4<z<10 else 'inlay' if z in(12,13) else 'mhl'
        S[(x,-25,17)]='mhcarv'; S[(x,-25,18)]='gilt' if x%2 else 'mhl'
    dome(S,1,-36,17,11,'rooft' if False else 'whitedome',rib='gilt'); [chhatri(S,x,-28,17,2,5,MARB) for x in(-11,12)]; [tower(S,x,-32,0,3,34,MARB) for x in(-18,20)]
    CB_(w,S); it=[]                                                  # threads from strings across the court
    for j,y in enumerate((-9.5,-7.0,-4.6,-2.6)):
        z=5.6-.1*j; cubes([((PX,y,z),(15,.06,.06))],plainmat('wire','#2a2030'),w,'wire').visible_shadow=False
        for i in range(64):
            x=PX-7+i*.222
            if abs(x-PX)<(1.4 if j<3 else 2.1): L=r.uniform(.4,1.3)
            else: L=r.uniform(1.2,3.4)
            it.append(((x,y+r.uniform(-.05,.05),z),L,r.choice(('#e02438','#e02438','#ff5a3a','#ffb42c','#c81a3c','#2f9a6a')),.035))
    threads(w,it,3); T_=[]; r2=random.Random(8)
    for sg in(-1,1): Q={}; oldtree(Q,0,0,0,11,9,'walnd',('autA','autB','autC'),r2,5); T_.append((Q,.32,TR(PX+sg*6.2,-7.4,0)))
    multi('dtree',T_,w); dy=[]
    for i in range(30): a=i/30*tau; dy.append(((PX+2.5*cos(a),2.0*sin(a)-.2,.12),.30))
    DY={(a,b,0):'terracotta' for a,b in cellround(1.6)}; multi('dys',[(DY,.10,TR(p[0],p[1],0)) for p,_ in dy],w); flames(w,dy,57,hk=.5)
    fl=[]; Q={}; chandelier(w,Q,0,0,0,9,'brass',10,3,.12,fl); 
    TW=[]; hl=[]                                                     # the town in front, far below
    KO=[kothi(a,b,r) for a,b in (('hcream','roofc'),('hlem','rooft'),('hpink','roofv'),('hsky','roofo'))]; KO+=[ziarat(r)]
    for i in range(150):
        x,y=r.uniform(-70,70),r.uniform(26,120); z=-17-(y-26)*.02+3*sin(x*.05); s_=r.uniform(.7,1.05)*(1+y*.004); TW.append((KO[4 if i%19==0 else i%4],s_,TR(PX+x,y,z)@RZ(pi+r.uniform(-.4,.4)))); hl.append(((PX+x,y-4*s_,z+4*s_),9*s_)) if i%3==0 else None
    multi('dtown',TW,w,0,False); halo(w,hl,'#ffb050',.35,1.7,.1); cubes([((PX,80,-19),(260,140,2))],plainmat('dgr','#2a3a5a'),w,'dgr')
    MT={}
    for x in range(-46,47):
        for y in range(0,12):
            h=int(12*max(0,1-abs(y-5)/8)*(.45+.9*abs(noise.noise(V3((x*.085,y*.06,13.3)))+.42*noise.noise(V3((x*.26,y*.2,7))))))
            for z in range(max(0,h-3),h+1): MT[(x,y,z)]='snowm' if z>3+3*noise.noise(V3((x*.3,y*.3,1))) else 'rockm' if (x+z)%3 else 'rockn'
    emit(w,MT,3.6,(PX,140,-20),near=nof,nm='dmount'); stars(w,520,(PX,0,0),170,240,.9,19,3.6); skypic(w,'galaxy.png',(PX-46,170,120),90,(PX,0,0),1.2); skypic(w,'neb_violet.png',(PX+52,180,100),130,(PX,0,0),.9)
    fall(w,('#ff5a6a','#ffd0e4','#ffffff'),170,(PX-6,PX+7,-9,5,0,8),(.2,.4,-.7),.14,.6,2.2,'petal',.5,95,1.4); orbs(w,('#ffe6a0','#ffc060'),60,(PX-6,PX+7,-8,8,.2,8),.05,.7,.5,7,.5,96)
    lamp(w,(PX,-11.2,3.6),'#ffb858',420,.9); lamp(w,(PX+1.8,2.6,2.6),'#ffd8b0',80,.8); lamp(w,(PX-3.5,-3.4,3.4),'#ff8a60',130,.7); lamp(w,(PX,.2,.5),'#ffb050',45,.6)
