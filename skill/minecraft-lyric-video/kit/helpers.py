# helpers.py: what every song file needs and used to carry along itself. Load after acts.py (they use names that the song sets later: PX, T1.., cam, girl, boy)
# places, lists, hidden changes
HF=.5/FPS
def S_(n,fn):          # builds one set and prints how long it took: S_("lake",lambda:mylake(WD[0]))
    a=time.time(); r=fn(); print('SET',n,round(time.time()-a,1)); return r
def coll(n,obs):          # puts things into one collection, to show many copies with inst()
    c=bpy.data.collections.new(n)
    for o in obs:
        for k in list(o.users_collection): k.objects.unlink(o)
        c.objects.link(o)
    return c
def inst(c,M,a,b):          # a copy of a collection at matrix M, seen from a to b
    e=link(bpy.data.objects.new('inst'+c.name,None)); e.instance_type='COLLECTION'; e.instance_collection=c; e.empty_display_size=.1; e.matrix_world=M; show(e,a,b); return e
W3=lambda x,y,z:At((PX+x,y,z))
def hold_cuts(acts,cuts):
    """the half pictures just before a hard change keep the old state (no mixed picture)"""
    keys_done(); n=0
    for a in acts:
        for l in a.layers:
            for s_ in l.strips:
                for cb in s_.channelbags:
                    for fc in cb.fcurves:
                        for k in fc.keyframe_points:
                            if any(c*FPS-1.02<=k.co[0]<c*FPS-.02 for c in cuts): k.interpolation='CONSTANT'; n+=1
    print('HOLD',n)
def snapcuts(cuts):
    """what starts or ends at a hidden change does so exactly between two pictures, so no picture shows old and new at once"""
    keys_done(); n=0
    for ac in bpy.data.actions:
        for ly in ac.layers:
            for st in ly.strips:
                for cb in st.channelbags:
                    for fc in cb.fcurves:
                        if not fc.data_path.startswith('hide_'): continue
                        for kp in fc.keyframe_points:
                            for T_ in cuts:
                                if .01<abs(kp.co[0]-T_*FPS)<.62: kp.co[0]=T_*FPS; n+=1
    print('SNAPPED',n)
def scr(p,t):                                                         # where a place is in the picture at t: right, up (for a distance of 1), distance
    A,R_3,l=campose(t); v=R_3.transposed()@(V3(p)-V3(A)); return v.x/-v.z,v.y/-v.z,-v.z
def flatang(t):                                                       # how the picture is turned when the lens looks straight down
    A_,R_6,l=campose(t); d=R_6@V3((1,0,0)); return math.degrees(math.atan2(d.y,d.x))
# poses
STD=dict(legL=(-3,4,0),legR=(4,-4,0),kneL=(2,0,0),kneR=(6,0,0))
bump=lambda t,c,w=.20:max(0,1-abs(t-c)/w)**.6 if abs(t-c)<w else 0
HOP=lambda t,a,b:sin(pi*min(1,max(0,(t-a)/(b-a))))
def mixp(a,b,u):          # mixes two poses; single numbers (hipz, turn) too
    r={}
    for q in set(a)|set(b):
        x,y=a.get(q),b.get(q)
        if isinstance(x if x is not None else y,(int,float)): r[q]=lerp(x or 0.0,y or 0.0,u)
        else: r[q]=tuple(lerp(i,j,u) for i,j in zip(x or (0,0,0),y or (0,0,0)))
    return r
def inhand(P,side,t0,t1,tilt=0,at_=(0,-.04,-.33)):          # an empty in the hand R or L, to hold things
    e=empty('hnd'); e.parent=P.J['elb'+side]; e.location=at_; e.rotation_euler=(rad(tilt),0,0); return e
def onbody(P,S,size,t0,t1,loc,rot):          # hangs blocks on the chest or back
    e=empty('onb'); e.parent=P.J['body']; e.location=loc; e.rotation_euler=[rad(q) for q in rot]; kid(noshadow(solo(S,size,(-size/2,-size/2,-size/2),.10,'gtr',t0,t1)),e); return e
# things
def disc33(R,n,c,em,nm='dsc'):          # round flat glowing disc of small squares (sun, coin, mirror)
    s_=2*R/n; return ns(cubes([((a*s_,b*s_,0),(s_*1.01,s_*1.01,s_*.3)) for a in range(-n//2-1,n//2+2) for b in range(-n//2-1,n//2+2) if math.hypot(a,b)*s_<=R],plainmat(nm,c,em,fog=False),None,nm))
def loupe(t0,t1,tilt):          # magnifying glass in her hand
    h_=inhand(girl,'R',t0,t1,tilt,(0,-.05,-.31)); g_=empty('lpc'); g_.parent=h_; g_.location=(0,0,.62); g_.rotation_euler=(0,0,rad(8)); loupe33(g_,t0,t1,.026,10); return g_
def umb33(P,t0,t1,c1='#ffd21e',c2='#fff4d8',p=.095,fold=None):          # umbrella held at place P(t); spins away and shrinks from second fold on
    A,B=[],[]; q0=t1-.26 if fold is None else fold
    for z,q in((0,9.6),(1,8.6),(2,7.0),(3,4.8),(4,2.2)):
        for x in range(-10,11):
            for y in range(-10,11):
                d=math.hypot(x,y)
                if d<=q and(d>q-2.6 or z==4): (A if int((math.atan2(y,x)+pi)/(pi/4))%2 else B).append(((x*p,y*p,z*p),(p*1.01,)*3))
    e=empty('umb33')
    for it,c,em in((A,c1,.35),(B,c2,.35),([((0,0,-.1*k),(.045,.045,.1)) for k in range(-4,11)],'#5a3a24',.05)): o=cubes(it,plainmat('um33'+c,c,em),None,'umb'); o.parent=e; show(o,t0,t1)
    anim(e,lambda t:(tuple(P(t)),(3*sin(t*2.6),4*sin(t*2.1),60*(t-t0)+500*max(0,t-q0)**1.0),1.0-.98*sm(t,q0+.02,q0+.24)),t0,t1,True,True); return e
def guitar33():          # blocks of a guitar, for onbody()
    S={}
    for z in range(-8,14):
        q=6.6*math.sqrt(max(0,1-(z/7.6)**2)) if z<5 else 4.9*math.sqrt(max(0,1-((z-8)/5.6)**2))
        for x in range(-8,9):
            if abs(x)<=q:
                for y in range(4): S[(x,y,z)]='oak_planks' if y==0 and abs(x)<q-1 else 'mahog'
    for x,z in cellround(2): S[(x,0,z+3)]='inkb'
    put3(S,-1,1,-1,0,9,30,'mahog'); [S.__setitem__((x,-1,z),'gilt') for z in range(12,31,3) for x in(-1,0,1)]; put3(S,-2,2,-1,0,31,36,'mahog'); [S.__setitem__((sg*3,0,z),'gilt') for sg in(-1,1) for z in(32,34,36)]; [S.__setitem__((0,-1,z),'shine') for z in range(-4,30)]; put3(S,-2,2,-1,-1,-5,-4,'mahog'); return S
def neontag(text,s_,c,c2,loc,t0,t1,em=3.2):          # neon sign with a frame, for the name in the background
    if text==MARK: s_*=min(1,24/wid(text,None))                 # a long name gets smaller letters
    it=[]; n=wid(text,None); x=-n/2
    for ch in text:
        g=F[ch]
        for a in range(len(g[0])):
            for b in range(7):
                if g[6-b][a]=='1': it.append(((loc[0]+(x+a+.5)*s_,loc[1],loc[2]+(b-3)*s_),(s_*.80,s_*.6,s_*.80)))
        x+=len(g[0])+1
    o=ns(cubes(it,plainmat('ntg'+c,c,em,fog=False),None,'ntg')); show(o,t0,t1); w2,h2=(n+5)*s_/2,5.6*s_; fr=[]; 
    for k in range(int(w2*2/s_)+1): fr+=[((loc[0]-w2+k*s_,loc[1],loc[2]+sg*h2),(s_*1.02,s_*.5,s_*.35)) for sg in(-1,1)]
    for k in range(int(h2*2/s_)+1): fr+=[((loc[0]+sg*w2,loc[1],loc[2]-h2+k*s_),(s_*.35,s_*.5,s_*1.02)) for sg in(-1,1)]
    o=ns(cubes(fr,plainmat('ntf'+c2,c2,em,fog=False),None,'ntg')); show(o,t0,t1); o=ns(cubes([((loc[0],loc[1]+s_*.6,loc[2]),(w2*2,s_*.3,h2*2))],plainmat('ntb','#120a24',.1),None,'ntg')); show(o,t0,t1)
def pageturn(tc,half=.24):
    """a page of the notebook that turns over the lens and hides the change"""
    e=empty('pgt'); W_,H_=1.9,2.5; c=.05; it=[]; bl=[]; rd=[]; n=int(W_/c); m=int(H_/c)
    for i in range(n):
        x=(i+.5)*c-W_/2; bend=.10*cos(x/W_*pi)
        it.append(((x,0,bend),(c*1.03,H_,.012)))
        for j in range(3,m,5): bl.append(((x,j*c-H_/2,bend+.007),(c*1.03,.012,.006)))
    rd=[((-W_/2+.34,0,.10*cos((-W_/2+.34)/W_*pi)+.009),(.012,H_,.006))]; ed=[((sg*W_/2,0,.0),(.03,H_,.02)) for sg in(-1,1)]
    for q,cc,em in((it,'#fff6e2',.80),(bl,'#7aa6ea',.8),(rd,'#ee5a5a',.8),(ed,'#1d2440',.2)): o=ns(cubes(q,plainmat('pgt'+cc,cc,em,fog=False),None,'pgt')); o.parent=e; show(o,tc-half,tc+half)
    e.parent=cam; f2=int((tc-half)*60)-1
    while f2<=(tc+half)*60+2:
        t=f2/60; s_=(t-tc)/half; s3=s_*abs(s_)**.5; e.location=(-2.0*s3,.05*s3,-.80-.25*abs(s3)); e.rotation_euler=(0,rad(-62*s3),rad(-5*s3)); [e.keyframe_insert(p,frame=f2/2) for p in('location','rotation_euler')]; f2+=1
# words
wid=lambda t,st='heavy':wwidth(t,st)
QK=lambda text,b,g_:(dict(exit='quick'),g_-.21-.012*len(text)) if b==99 else ({},b)
def FX(text,a,b,g_,vs,loc,rot,**k):          # one word at a fixed place in the world. g_ = gone exactly at this time (out=99)
    x_,b=QK(text,b,g_); st=dict(style='heavy',em=.9,gap=.025,**x_); st.update(k); w_=word(text,a,b,vs,loc,rot,**st); gone([w_],g_); return w_
def LINE(ws,b,g_,t,u,v,d,fr_,sp=3.4,on=None,**k):
    """words of one line next to each other, same block size, with a real gap"""
    n=[wid(w_) for w_,_ in ws]; T_=sum(n)+sp*(len(ws)-1); x=0; st=dict(style='heavy',em=1.05,gap=.025); st.update(k); r=[]
    for (w_,a),q in zip(ws,n): x_,b_=QK(w_,b,g_); z_=W(w_,a,b_,t,u+2*fr_*((x+q/2)/T_-.5),v,d,fr_*2*d*18/campose(t)[2]*ASP/T_,**st,**x_); (stick(z_,on,t) if on else None); gone([z_],g_); r.append(z_); x+=q+sp
    return r
def hung(ws,t0,t1,top,c='#c8a060',em=.35,th=.010):
    """thin cords from a word up to what it hangs on"""
    it=[]
    for w_ in ws:
        M=TR(*w_.loc)@w_.rot.to_4x4(); X=[l[0] for l in w_.L]
        for x in(min(X),max(X)): p=M@V3((x,.02,0)); it.append(((p.x,p.y,(p.z+top)/2),(th,th,abs(top-p.z))))
    o=cubes(it,plainmat('cord'+c,c,em),None,'cord'); o.visible_shadow=False; show(o,t0,t1); return o
def ROW(ws,g_,W_m,loc,sp=3.4,b=99,rot=(0,0,0),**k):
    """words of one line that stand (or lie) in the world, W_m metres wide"""
    n=[wid(w_) for w_,_ in ws]; vs=W_m/(sum(n)+sp*(len(ws)-1)); loc=(loc[0],loc[1],vs*3.5+.03) if loc[2] is None else loc; x=-(sum(n)+sp*(len(ws)-1))/2; r=[]
    for (w_,a),q in zip(ws,n): r.append(FX(w_,a,b,g_,vs,(loc[0]+(x+q/2)*vs,loc[1],loc[2]),rot,**k)); x+=q+sp
    return r
def FL(ws,g_,t,v,fr_,u=0,zf=.02,sp=3.4,**k):
    """words that stand on the floor: v = how low in the picture; the distance is worked out so that they never sink in"""
    A_,M_,l_=campose(t); n=sum(wid(w_) for w_,_ in ws)+sp*(len(ws)-1); f=18/l_; d=(zf+ZB(t)-A_.z)/(M_[2][1]*v*f-M_[2][2]-3.5*fr_*2*f*ASP/n); print('INFO_floor',ws[0][0],round(d,2)); d=d if .75<d<9 else 2.0; return LINE(ws,99,g_,t,u,v,d,fr_,sp,**k)
Z=lambda l,*it:tuple((LY[l][i],t) for i,t in it)
GD=dict(front='gd:gold',back='mahog')
IV=dict(front='white',back='nightcarv')
PKW=dict(front='white',back='curt')
def late_worlds():
    """worlds27 and newer need start() to have run: call this right after it"""
    import glob,re
    for q in sorted((q for q in glob.glob('worlds*.py') if re.search(r'\d+',q) and int(re.search(r'\d+',q)[0])>26),key=lambda q:int(re.search(r'\d+',q)[0])): exec(compile(open(q).read(),q,'exec'),globals())
    eng.BUSHY=True
