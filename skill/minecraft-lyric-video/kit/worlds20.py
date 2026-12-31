# worlds20.py: Rakhlo Tum Chupaake. Glasshouse, giant envelope, sky post, giant desk, library tower, cafe the name (rain / morning), splitting island, desert, snow, cherry road
def put3(S,x0,x1,y0,y1,z0,z1,b): [S.__setitem__((x,y,z),b) for x in range(x0,x1+1) for y in range(y0,y1+1) for z in range(z0,z1+1)]
def ballS(S,cx,cy,cz,R,cols,r,sq=1.0,k=.35):
    """round leafy ball, hollow"""
    q=int(R)+2
    for x in range(-q,q+1):
        for y in range(-q,q+1):
            for z in range(-q,q+1):
                d=math.sqrt(x*x+y*y+(z/sq)**2)+1.1*nz(cx+x,cy+y,k,cz+z*.35)
                if R-2.0<d<=R and r.random()<.95: S[(cx+x,cy+y,cz+z)]=cols[int(abs(nz(cx+x,cz+z,.3,cy+y))*9+r.random()*1.6)%len(cols)]
def blossom(S,x,y,z,h,R,cols,r,wood='dkbark',n=5):
    """tree with several round crowns and a bent trunk"""
    dx,dy=r.uniform(-.14,.14),r.uniform(-.1,.1)
    for k in range(-1,h):
        for a,b in cellround(max(.6,1.7-k*.07)+(1.1 if k<1 else 0)): S[(x+a+int(dx*k),y+b+int(dy*k),z+k)]=wood
    tx,ty,tz=x+int(dx*h),y+int(dy*h),z+h
    ballS(S,tx,ty,tz+int(R*.4),R,cols,r,.78)
    for i in range(n): a=i/n*tau+r.random(); ballS(S,tx+int(R*.95*cos(a)),ty+int(R*.95*sin(a)),tz+r.randint(-1,2),R*.62,cols,r,.8)
def heart2(x,z): return (x*x+z*z-1)**3-x*x*z**3<0
def sealS(R=8,c='curt',d='waxr'):
    """red wax heart seal: wavy edge, heart on it. Faces +y, middle at 0"""
    S={}
    for x in range(-R-2,R+3):
        for z in range(-R-2,R+3):
            q=math.hypot(x,z); a=math.atan2(z,x); e=R+.9*sin(a*7)
            if q<=e: S[(x,0,z)]=d if q>e-1.6 else 'curtd'; 
            if q<=e and q>e-1.6: S[(x,1,z)]=c
            if heart2(x/(R*.52),(z+.6)/(R*.52)): S[(x,1,z)]='hrt'
    return S
def envS(W=24,H=32):
    """airmail envelope, 48 x 32 cells. y=1: front with a stamp place (looks to +y); y=0: back with flap lines"""
    S={}
    for x in range(-W,W):
        for z in range(H):
            d=min(x+W,W-1-x,z,H-1-z); st=('trainr','ppw','trainb','ppw')[((x+z)//3)%4]
            S[(x,1,z)]=st if d<2 else 'ppw' if nz(x,z,.2,3)>-.25 else 'paper'
            fl=abs(abs(x+.5)-24*(z-11)/20.0)<.8 and z>11; S[(x,0,z)]=st if d<2 else 'paperb' if fl or abs(abs(x+.5)-24*(13-z)/13.0)<.7 and z<13 else 'ppw'
    for z,a,b in((9,0,17),(13,0,17),(17,3,17)):
        for x in range(a,b): 
            if (x*7+z)%9: S[(x,1,z+(1 if (x*5+z)%4==0 else 0))]='inkb'
    for a in np.linspace(0,tau,60): S[(int(-1+6*cos(a)),1,int(23+5*sin(a)))]='inkr'
    for k in range(3): [S.__setitem__((-x,1,21+k*2+(1 if (x//2)%2 else 0)),'inkr') for x in range(5,9)]
    for x in range(-21,-7):
        for z in range(12,30): S[(x,1,z)]=('ppw' if (x+z)%2 else 'paperb') if x in(-21,-8) or z in(12,29) else 'whitedome'
    for x in range(-6,7):
        for z in range(-6,7):
            if heart2(x/3.4,z/3.4): S[(x-15,1,z+6)]='hrt'
    return S
prop_=prop
def prop(w,S,size,loc,rz=0,em=0,nm='prop',shadow=True):
    """same as before, but it grows when its world comes and shrinks when its world goes"""
    a=set(bpy.data.objects); r=prop_(w,S,size,loc,rz,em,nm,shadow); d=min(.45,.02*(V3(loc)-w.oi).length)
    for o in [o for o in bpy.data.objects if o not in a]:
        K=([(w.tin,.01),(w.tin+.05+d,.01),(w.tin+.27+d,1.12),(w.tin+.38+d,1)] if w.enter!='cut' and w.tin>0 else [])+([(w.tout+.01,1),(w.tout+.33,.01)] if w.enter!='cut' and w.leave!='cut' and w.tout<90 else [])
        for t,q in K: o.scale=(q,)*3; o.keyframe_insert('scale',frame=t*FPS)
    return r
def multiw(nm,parts,w,em=0):
    """like multi, but the things come and go with the change of the world"""
    obs=multi(nm,parts,None,em)
    for o in obs:
        n=len(o.data.vertices); c=np.empty(n*3,'f'); o.data.attributes['c'].data.foreach_get('vector',c); o.data.attributes['d'].data.foreach_set('value',np.array([w.delay(q) for q in c.reshape(-1,3).tolist()],'f')); w.wave(o)
    return obs
def slabk(w,x0,x1,y0,y1,z,c,em=.03,t0=None,t1=None):
    """far ground that does not turn over with the blocks"""
    o=cubes([(((x0+x1)/2,(y0+y1)/2,z-.25),(x1-x0,y1-y0,.5))],plainmat('slabg'+c,c,em),None,'slabk'); show(o,w.tin if t0 is None else t0,w.tout if t1 is None else t1)
STW,STH=.20,.28
def stamppic(ex,loc,t0,t1):
    """the picture on the stamp: the end of our own film"""
    u=(STW/STH)/(4/3)/2; me=bpy.data.meshes.new('stp'); me.from_pydata([(STW/2,0,-STH/2),(-STW/2,0,-STH/2),(-STW/2,0,STH/2),(STW/2,0,STH/2)],[],[(0,1,2,3)]); q=me.uv_layers.new(); q.data.foreach_set('uv',[.5-u,0,.5+u,0,.5+u,1,.5-u,1]); me.materials.append(picmat('stp',ex)); o=link(bpy.data.objects.new('stp',me)); o.location=loc; o.visible_shadow=False; show(o,t0,t1); return o
def fold(S,size,org,pivot,axis,deg,t0,t1,far=(0,0,0),end=None,tin=-1):
    """a wall that falls open round its foot. S cells start at org (metres, seen from the pivot)"""
    e=empty('fold'); kid(solo(S,size,org,.06,'fold',tin,end or t1+.35),e); ax='XYZ'.index(axis)
    def f(t): u=sm(t,t0,t1); u=u*u; a=[0,0,0]; a[ax]=deg*u; return (tuple(V3(pivot)+V3(far)*u),a,1-.98*sm(t,t1+.12,t1+.35))
    anim(e,f,max(t0,0),(end or t1+.35),True,True); e.location=pivot; return e
def panes(W,H,r,top=True):
    """iron and glass wall of small blocks (x,z): slim bars, arches, a band of coloured glass"""
    S={}
    for x in range(W+1):
        for z in range(H+1):
            i,j=x%8,z%12
            if i==0 or z==0 or j==0 or z==H: S[(x,0,z)]='gilt' if (i==0 and j==0) else 'ivory' if z%12 or i==0 else 'whitedome'
            elif j>8 and abs(i-4)+(j-8)>5: S[(x,0,z)]='ivory'
            elif top and z>H-11 and (i+z)%2==0 and j>1: S[(x,0,z)]='rb%d'%((x//8*2+j)%7)
    return S
def flowerbank(S,x0,x1,y0,y1,z0,r,cols,h=4,box='waln'):
    """planter full of flowers"""
    for x in range(x0,x1+1):
        for y in range(y0,y1+1):
            e=x in(x0,x1) or y in(y0,y1)
            for z in range(z0,z0+3): 
                if e or z==z0+2: S[(x,y,z)]=(box if z<z0+2 else 'gilt' if (x+y)%6==0 else box) if e else 'hedge'
            k=int(h*(.5+.9*abs(nz(x,y,.35,2)))+r.random()*2)
            for z in range(z0+3,z0+3+k): S[(x,y,z)]='hedge' if r.random()<.6 else 'lime_leaves' if z%2 else 'lawn'
            if r.random()<.72: S[(x,y,z0+3+k)]=cols[int(abs(nz(x,y,.16,7))*10)%len(cols)]
FLW=('bougp','blos1','white','mari','blos3','wist1','coralb','lemonb')
# ---------------------------------------------------------------- A. the glasshouse
def glasshouse(w,tf):
    """she writes at night among flowers. tf = second when the walls start to fall open"""
    r=random.Random(3); S={}
    for x in range(-22,23):
        for y in range(-26,18):
            d=math.hypot(x,y); a=math.atan2(y,x); S[(x,y,-1)]=('gilt' if abs(d-7)<.6 or abs(d-3)<.5 else 'teald' if (int((a+pi)/tau*16)+int(d//3))%2 else 'ivory') if d<7.6 else ('ivory' if (x+y)%2 else 'tealg' if (x*3+y)%7==0 else 'teald')
    emit(w,S,.25,(PX-.125,-1,0),near=nof,nm='flr')
    S={}
    for sg in(-1,1):
        for k in range(4): flowerbank(S,*(sorted((sg*14,sg*19))),-26+k*11,-17+k*11,0,r,FLW[k:]+FLW[:k],5+k%2*2)
        ballS(S,sg*16,-21,16,6,('lfb','hedge','lime_leaves','bougp') if sg>0 else ('lfb','lime_leaves','mari','hedge'),r); put3(S,sg*16,sg*16+1,-21,-20,4,11,'dkbark'); ballS(S,sg*17,2,14,5,('hedge','blos1','blos2','lime_leaves'),r); put3(S,sg*17,sg*17,2,2,4,10,'dkbark')
    flowerbank(S,-12,12,-27,-22,0,r,('wist1','blos1','white','bougp','wist2'),8)
    emit(w,S,.25,(PX-.125,-1,0),near=nof,nm='plants')
    W_=[]                                                                       # hanging baskets and wisteria from the roof
    H_={}
    for x,y,z,c in((-9,-12,23,('wist1','wist2','blos1')),(9,-14,24,('blos1','blos3','white')),(-11,2,22,('mari','lemonb','coralb')),(11,0,22,('wist2','wist1','white')),(0,-19,25,('bougp','blos1','white'))):
        ballS(H_,x,y,z,3.4,('hedge','lfb')+c,r,.8)
        for i in range(16): a=r.random()*tau; q=r.uniform(1,3.4); n=r.randint(3,9); [H_.__setitem__((x+int(q*cos(a)),y+int(q*sin(a)),z-2-k),c[k%3]) for k in range(n)]
        W_.append((x,y))
    emit(w,H_,.25,(PX-.125,-1,0),near=nof,em=.12,nm='hang')
    # walls and roof: five parts that fall open
    c=.25; H=24; b=panes(40,H,r); fold({k:v for k,v in b.items()},c,(-20*c-c/2,-c/2,0),(PX,-7.6,0),'X',94,tf+.02,tf+.36,(0,-1.0,0))
    s_=panes(48,H,r)
    for sg in(-1,1): fold({(0,k[0],k[2]):v for k,v in s_.items()},c,(-c/2,-28*c,0),(PX+sg*5.1,0,0),'Y',sg*94,tf+.05,tf+.40,(sg*1.0,0,0))
    n=24
    for sg in(-1,1):                                                            # curved roof halves
        R_={}
        for i in range(n+1):
            a=i/n*pi/2; x=sg*(20.5*cos(a)); z=13*sin(a)
            for y in range(49):
                if y%8==0 or i%6==0: 
                    for f_ in(0,.5): a2=(i+f_)/n*pi/2; R_[(int(round(sg*20.5*cos(a2))),y,int(round(13*sin(a2))))]='gilt' if (y%8==0 and i%6==0) else 'ivory'
        fold(R_,c,(-sg*20.5*c-c/2,-28*c,0),(PX+sg*5.1,0,H*c),'Y',sg*118,tf-.02,tf+.36,(sg*3.0,0,3.0))
    lampstring(w,(PX-4.8,-6.8,5.4),(PX+4.8,-4.6,5.6),.9,('#ffd070','#ffe8b0'),16,.13,'#ffb860'); lampstring(w,(PX+4.8,-1.6,5.2),(PX-4.8,-3.2,5.5),.8,('#ffd070','#ff9ab8'),16,.13,'#ffb860')
    it=[((PX+x,y,z),.30,.21,t_) for x,y,z,t_ in((-2.6,-3.2,4.6,.3),(-1.5,-4.4,4.9,-.2),(1.9,-3.6,4.7,.25),(2.9,-2.4,4.3,-.35),(-3.4,-1.6,4.1,.4),(.9,-5.4,5.0,.1),(-.6,-5.8,4.7,-.1),(3.5,-5.0,4.9,.2),(-3.7,-5.2,5.0,.15))]; pages(w,it,.5,('#fff0cf','#ffdfe6'),.22,3)
    D={}                                                                        # the writing desk, 6 cm blocks
    put3(D,-19,18,-6,6,12,13,'walnc'); [D.__setitem__((x,y,13),'gilt') for x in range(-19,19) for y in(-6,6)]
    for x in(-18,16): [put3(D,x,x+1,y,y+1,0,11,'waln') for y in(-5,4)]
    put3(D,-19,-9,-5,5,6,11,'waln'); put3(D,9,18,-5,5,6,11,'waln'); [D.__setitem__((x,7,z),'gilt') for x in(-14,13) for z in(8,)]
    prop(w,D,.0625,(PX,.62,0)); P_={}
    put3(P_,-14,-8,-4,3,0,1,'ppw'); put3(P_,-13,-9,-3,4,2,2,'ppp'); put3(P_,20,25,-2,3,0,4,'inkb'); put3(P_,21,24,-1,2,5,6,'gilt'); [P_.__setitem__((22+k//2,0,6+k),'white' if k%3 else 'ppb') for k in range(12)]; [P_.__setitem__((23+k//2,0,6+k),'cryb') for k in range(4,12)]
    for i in range(26): a,b=r.randint(4,14),r.randint(-6,5); P_[(a,b,0)]=r.choice(FLW)
    prop(w,P_,.03,(PX,.62,.875),0,.1); cn=[]
    for x,h in((-.98,6),(-1.10,3),(1.12,5)): K={}; put3(K,-1,1,-1,1,0,h,'waxa'); prop(w,K,.045,(PX+x,.55+.1*h/6,.875),0,.3); cn.append(((PX+x,.55+.1*h/6,.875+.045*(h+1.4)),.17))
    flames(w,cn,4)
    glowball(w,'gmoon',12,3.0,MOONC,1.8,(PX-34,-170,74),'y',None,'#c8b8ff'); halo(w,[((PX-34,-165,74),230)],'#a890ff',.35,1.5,.04,near_=20); stars(w,420,(0,0,10),170,240,.85,51,3.4); puffs(w,[(PX+30,-150,36,3,1,1),(PX-60,-150,30,3,2,-1),(PX,-160,26,3,3,.6)],('nuffa','nuffb','nuffc'),em=.12)
    T_={}                                                                       # garden outside
    for i in range(18): x=r.choice((-1,1))*r.randint(16,46); blossom(T_,x,r.randint(-60,-18),0,r.randint(7,12),r.randint(5,8),r.choice((('wist1','nuffb','wist2'),('lfa','dkgrass','lfb'),('blos3','nuffb','blos1'))),r,n=3)
    emit(w,T_,.5,(PX,0,0),near=nof,nm='gard'); slabg(w,-220,220,-220,60,-.27,'#2a5a5a',.05)
    lamp(w,(PX-1.6,1.6,2.6),'#ffd0a0',70,.5); lamp(w,(PX+2.2,-2.6,3.6),'#c8a0ff',90,.8); lamp(w,(PX,-4,4.6),'#ffd8a8',120,.8)
    butterflies(w,(('#8ad8ff','#f0fbff'),('#ffb0e0','#fff0fa'),('#ffe08a','#ff9a4a')),16,(PX-3.4,PX+3.4,-4,2,1.0,4.0),.18,5,1.0); orbs(w,('#ffe08a','#a8ffd8'),60,(PX-4.4,PX+4.4,-6.5,3,.4,5),.05,.8,.15,8,.6,505); fall(w,('#ffc4dc','#ffffff','#d8c0ff'),90,(PX-4.6,PX+4.6,-6.5,4,.2,6),(.1,.05,-.4),.09,.5,2,'petal',.4,506,1.0)
# ---------------------------------------------------------------- B. the giant envelope
FEST=PL('nightst','nightcarv','nightjali','nightjalil','warmwin','teald','rosedome',('curt','mari','curt'),'gilt'); FEST2=PL('burgst','giltcarv','giltjali','burgjalil','warmwin','mahog','tealdome',('teald','mari','teald'),'gilt')
def festyard(w):
    r=random.Random(8); S={}
    for sg in(-1,1):
        for y,wd,fl,p in((-44,24,3,FEST),(-18,16,2,FEST2),(0,24,3,FEST)): haveli(S,side(-18 if sg<0 else 20,y,'+x' if sg<0 else '-x'),wd,fl,p,r,10,.7,True,.9)
        tower(S,1+sg*13,-50,0,4,34,FEST2)
    arcade(S,side(-26,-56,'+y'),6,FEST2,13,9)
    emit(w,S,.5,(0,0,0),near=nof,nm='yard')
    def fl(x,y): d=math.hypot(x-1,y); return 'gilt' if d%9<1 and d<30 else ('tilnight' if (x//2+y//2)%2 else 'tilstar') if d<18 else 'nightst' if (x+y)%2 else 'tilburg'
    paving(w,-18,20,-60,22,fl,'nightst'); mandala(w,PX,0,2.3,.07,('#fff6e0','#ff3a7a','#ffc42a','#20c0b8','#ff7a2c'),.03,12,.35)
    for i,(x,y,z) in enumerate(((-6.6,-3,6.2),(6.8,-2,6.4),(-7.0,-9,8.4),(7.2,-10,8.6),(-6.4,3,5.6),(6.6,3.4,5.6))):
        for c,k in((('#ffd070','#ff7a9c','#7ae0d0'),0),): lampstring(w,(PX+(-8.6 if x<0 else 8.8),y,z+.8),(PX+x*.32,y-1.2,z+2.4),.9,c,14,.17,'#ffb860')
    G=garland; [G(w,(PX-8.6,y,z),(PX+8.8,y,z),1.7,('#ff9e20','#ee581c','#fff0d0'),.2,64) for y,z in((-13.5,12.4),(4.4,8.8))]
    dy=[(PX+2.9*cos(a),2.9*sin(a),.02) for a in np.linspace(0,tau,17)[:-1]]+[(PX+sg*(3.6),-y,.02) for sg in(-1,1) for y in range(-2,14,1)]; diyas(w,dy,.045,.17,3)
    stars(w,380,(0,0,10),170,240,.8,52,3); puffs(w,[(PX-50,-150,60,3,1,1),(PX+44,-150,74,3,2,-1)],('nuffb','nuffc','cdC'),em=.10)
    paperL=[(PX+r.uniform(-26,26),-r.uniform(16,70),r.uniform(9,34)) for _ in range(70)]; P_=[((x,y,z),(.7,.7,.95)) for x,y,z in paperL]; o=cubes(P_,plainmat('plant','#ffb050',3.2,fog=False),w,'plan'); o.visible_shadow=False; halo(w,[(p,3.4) for p in paperL],'#ff9a40',.40,1.7,.12)
    for f in range(int(w.tin*FPS)-1,int(w.tout*FPS)+4): o.location=(0,0,(f/FPS-w.tin)*.9); o.keyframe_insert('location',frame=f)
    lamp(w,(PX,3.0,4.0),'#ffd8b0',160,1.0); lamp(w,(PX-5,-5,5),'#ff7ab0',220,1.0); lamp(w,(PX+5,-5,5),'#ffb860',220,1.0)
    fall(w,('#ff9ac0','#ffd070','#ffffff'),240,(PX-7,PX+7,-9,4,.3,9),(.1,.1,-1.1),.13,.6,2.4,'flower',.5,507,1.2); orbs(w,('#ffd070','#ff9ac8'),70,(PX-7,PX+7,-9,3,.4,7),.07,.9,.3,8,.6,508)
def giantenv(t0,t1,tl,tc,ts):
    """the giant envelope (back side): opens, takes the letter at tl, shuts at tc, wax heart slams on at ts. Gives the middle of the heart"""
    c=.25; W=22; H=30; E=empty('genv'); B={}; Fr={}; Fl={}; Ca={}
    inV=lambda x,z:z>12 and abs(x+.5)<=W*(z-12)/18.0
    for x in range(-W,W):
        for z in range(H):
            d=min(x+W,W-1-x,z,H-1-z); st=('trainr','ppw','trainb','ppw')[((x+z)//3)%4]; B[(x,0,z)]='crdr' if inV(x,z) else 'ppw'
            if not inV(x,z): Fr[(x,2,z)]=st if d<2 else 'gilt' if abs(abs(x+.5)-W*(z-12)/18.0)<1.6 and z>12 else 'paperb' if abs(abs(x+.5)-W*(12-z)/12.0)<.7 and z<12 else 'ppw' if nz(x,z,.2,5)>-.3 else 'paper'
            if inV(x,z): Fl[(x,3,z-H)]='gilt' if abs(abs(x+.5)-W*(z-12)/18.0)<1.7 or z==H-1 else 'paper' if (x+z)%5==0 else 'ppw'
    for x in range(-17,17):
        for z in range(24): Ca[(x,1,z)]='ppp' if min(x+17,16-x,z,23-z)<1 else 'inkb' if z%4==1 and 3<z<20 and abs(x)<13 and (x*5+z)%7 else 'sailw'
    kid(solo(B,c,(0,-c*2,0),.12,'gb',t0,t1),E); kid(solo(Fr,c,(0,-c*2,0),.12,'gf',t0,t1),E)
    e2=empty('gflap'); kid(solo(Fl,c,(0,-c*2,0),.12,'gfl',t0,t1),e2); e2.parent=E
    e3=empty('gcard'); kid(solo(Ca,c,(0,-c*2,0),.30,'gc',t0,tc+.1),e3); e3.parent=E; pos=V3((PX,-9,3.7))
    anim(E,lambda t:(tuple(V3((PX,-3.5,4.5)).lerp(pos,sm(t,t0,t0+.45))+V3((0,0,.10*sin(t*2)))),(0,0,14*(1-sm(t,t0,t0+.5))),max(.05,back((t-t0)/.5,1.3))*(1+.05*max(0,1-abs(t-ts-.05)/.09))),t0,t1,True,True)
    anim(e2,lambda t:((0,0,H*c),(168*(1-back((t-tc+.18)/.26,1.0)) if t>tc-.18 else 168,0,0)),t0,t1,True)
    anim(e3,lambda t:((0,0,.6+8.5*(1-sm(t,tl-.35,tl))),(0,0,0)),t0,t1)
    e4=empty('gseal'); so=solo(sealS(),.21,(-.105,0,-.105),.45,'gs',ts-.16,t1); kid(so,e4); e4.parent=E; q=(0,.42,14.2*c)
    anim(e4,lambda t:((q[0],q[1]+5.0*(1-sm(t,ts-.16,ts)),q[2]),(0,0,0),1+1.3*(1-sm(t,ts-.16,ts))),ts-.16,t1,False,True)
    return pos+V3((0,.42+.30,14.2*c)),E
# ---------------------------------------------------------------- C. the sky post
def letterboxS():
    """old round letterbox"""
    S={}
    for z in range(0,20):
        for a,b in cellround(4.6 if z in(0,1) else 5.0 if z in(16,17) else 4.2 if z<16 else 3.4 if z==18 else 2): S[(a,b,z)]='inkb' if z<2 else 'gilt' if z in(2,16) else 'trainr' if z>16 else 'carred'
    for x in range(-2,3): S[(x,4,13)]='inkb'; S[(x,4,14)]='trainr'
    for x in(-2,-1,0,1,2): [S.__setitem__((x,4,z),'ppw') for z in range(7,11)]
    return S
def skypost(w):
    r=random.Random(12); S={}; T_=[]; HA=[]; LB=letterboxS(); lb=[]
    isl(S,-1,-3,0,15,'medA','clfB',.22,1,.9,1.2,2)
    for x in range(-3,4):
        for y in range(-10,12):
            if (x,y,-1) in S and abs(x+1.2*sin(y*.4))<2.4: S[(x,y,-1)]='crystone' if (x+y)%3 else 'cobble'
    r2=random.Random(5)
    for (x,y,z) in [k for k in S if k[2]==-1 and S[k]=='medA']:
        q=r2.random()
        if q<.16: S[(x,y,0)]=('daisy','tulip','poppy','lavender')[int(q*100)%4]
        elif q<.40: S[(x,y,0)]='tall_grass'
    lb.append((LB,.13,TR(PX+1.75,-2.2,0)@RZ(rad(-12)))); T2={}
    blossom(T2,-15,-15,0,9,6,('blos1','blos2','wist1','blos3'),r); 
    spots_=[(-6.5,14,1.0,5),(7,18,2.2,6),(-13,2,2.5,6),(13,6,3.5,7),(-7,25,4.2,5),(7.5,30,5.0,6),(-20,-16,5,9),(21,-18,3,9),(-26,16,8,8),(27,20,-2,8),(-9,-30,7,7),(12,-34,9,8),(0,-52,3,10)]
    for i,(x,y,z,n) in enumerate(spots_):
        a,b,c=int(x*2),int(y*2),int(z*2); isl(S,a,b,c,n,('medB','medA','blos2')[i%3],('clfB','clfA','clfC')[i%3],.3,1,1,1.5,i)
        lb.append((LB,.15,TR(PX+x+.6*(1 if x<0 else -1),y,z)@RZ(rad(r.uniform(-20,20)))))
        if i%2==0: blossom(T2,a+(-3 if x<0 else 3),b-2,c,7,5,(('blos1','blos3','blos2'),('wist1','wist2','nuffa'),('mari','lemonb','coralb'))[i%3],r,n=4)
        else: prop(w,kothi(('hcream','hpink','hsky')[i%3],('roofc','roofv','rooft')[i%3],r),.22,(PX+x+(1.4 if x>0 else -1.4),y-1,z),0,.05)
        prop(w,bridgelamp(),.12,(PX+x+(-1.6 if x>0 else 1.6),y+1.2,z)); HA.append((PX+x+(-1.6 if x>0 else 1.6),y+1.2,z+1.5))
    prop(w,bridgelamp(),.14,(PX-1.9,-1.6,0)); HA.append((PX-1.9,-1.6,1.75)); emit(w,S,.5,(PX,0,0),near=nof,nm='isl'); emit(w,T2,.5,(PX,0,0),near=nof,em=.08,nm='tre'); multiw('boxes',lb,w,.10); halo(w,[(p,3.2) for p in HA],'#ffc070',.65,1.7,.08)
    for a,b in list(zip(spots_[:-1:2],spots_[1::2]))[3:]: lampstring(w,(PX+a[0],a[1],a[2]+2),(PX+b[0],b[1],b[2]+2),1.6,('#ffd070','#ff9ac8','#8ae8ff'),18,.2,'#ffb060')
    glowball(w,'cmoon',17,3.0,MOONC,2.0,(PX,-170,62),'y',None,'#ffd8f0'); halo(w,[((PX,-164,62),300)],'#c8a0ff',.45,1.5,.03,near_=20); stars(w,560,(0,0,10),170,240,.9,53,3.4); skypic(w,'neb_violet.png',(PX+70,-190,110),130,(0,0,0),.9); aurora(w,[(-120,120,-150,6,60,'#50d8f0','#a070ff',3.0)],.6)
    puffs(w,[(PX+r.uniform(-60,60),r.uniform(-110,36),r.uniform(-34,-19),r.uniform(1.3,2.1),i,r.uniform(-1,1)) for i in range(26)],('nuffa','nuffb','nuffc'),em=.16); shootstars(w,[(4.7,(50,-150,120),(-20,-160,80),.7),(5.5,(-40,-150,130),(10,-160,84),.6)])
    lamp(w,(PX-1.9,-1.4,1.9),'#ffc080',60,.4); lamp(w,(PX+1.2,2.6,2.8),'#ffd8c0',46,.8); orbs(w,('#ffe0a0','#ffb0e0','#a0e8ff'),120,(PX-9,PX+9,-10,34,.2,9),.09,1.2,.3,8,.6,509); fall(w,('#ffc4dc','#fff0f6'),120,(PX-6,PX+6,-7,12,.2,7),(.4,.5,-.5),.11,.6,2.2,'petal',.4,510,1.0)
    for k in range(9):
        b=paperbird(.34+.06*(k%3),'#fff6ea',1.0); flypath(b,lambda t,k=k:V3((PX+(-1 if k%2 else 1)*(2.4+.5*k)+.6*sin(t*2+k),24-(t-w.tin)*17+k*2.2-8*(k%3),6.5-3.6*sm(t,w.tin,w.tout)+.8*sin(t*2.4+k*1.7)+.4*k)),w.tin,w.tout)
def wingenv(t0,t1,P,size,face):
    """the letter with paper wings. P(t) place of the middle, size(t) scale, face(t) turn. The wax heart is on its back"""
    E=empty('wenv'); S=envS(); kid(noshadow(solo(S,.02,(0,-.02,-.32),.30,'we',t0,t1)),E); kid(noshadow(solo({(-x,-y,z):b for (x,y,z),b in sealS().items()},.0125,(-.00625,-.02-.0125,-.10),.6,'ws',t0,t1)),E)
    for sg in(-1,1):
        w_={}
        for i in range(26):
            for k in range(-int(10-i*.33),int(5-abs(i-9)*.10)+1): w_[(sg*i if sg>0 else -i-1,0,k+int(6*sin(i/26*2.0)))]='white' if (i+k)%4 else 'ppb' if k<-4 else 'cryb'
        e=empty('wing'); kid(noshadow(solo(w_,.024,(0,-.012,0),.35,'wg',t0,t1)),e); e.parent=E
        anim(e,lambda t,sg=sg:((sg*.46,0,.10),(0,sg*(8+38*sin(t*17)),sg*14),1-.98*sm(t,t1-.62,t1-.40)),t0,t1,True,True)
    anim(E,lambda t:(tuple(P(t)),face(t),size(t)),t0,t1,True,True); return E
def stamperS():
    """the giant rubber stamp, quarter blocks, foot at z=0, 30 x 14 cells"""
    S={}
    put3(S,-15,14,-7,6,0,1,'curt'); put3(S,-16,15,-8,7,2,6,'waln'); [S.__setitem__((x,y,z),'gilt') for x in range(-16,16) for y in range(-8,8) for z in(3,) if x in(-16,15) or y in(-8,7)]; put3(S,-13,12,-6,5,7,8,'walnc')
    for z in range(9,32):
        R=3.4+(2.2 if z<11 else 0)+(3.6*math.sqrt(max(0,1-((z-26)/5.5)**2)) if z>20 else 0)
        for a,b in cellround(R): S[(a,b,z)]='gilt' if z in(11,12,20) else 'carred' if z>20 else 'waln'
    return S
def stamper(t0,ti,tu,t1,y):
    """falls from the sky, hits at ti, goes up again at tu"""
    e=empty('stamper'); kid(solo(stamperS(),.25,None,.05,'stmp',t0,t1),e)
    anim(e,lambda t:((PX,y-4*sm(t,tu,t1),46*(1-min(1,(t-t0)/(ti-t0))**1.0) if t<ti else 30*sm(t,tu,t1)**1.5),(0,0,0),(1+.06*max(0,1-abs(t-ti-.03)/.05),)*2+(1-.12*max(0,1-abs(t-ti-.03)/.06),)),t0,t1,True,True)
# ---------------------------------------------------------------- D. tiny on a giant desk
def giantdesk(w,yS):
    r=random.Random(21); S={}
    for x in range(-28,28):
        for y in range(-40,28):
            e=min(x+28,27-x,y+40,27-y); S[(x,y,-1)]='paperb' if e<1 else 'ppr' if x==19 else 'ppb' if y%5==0 else 'ppw' if nz(x,y,.12,4)>-.25 else 'paper'
    emit(w,S,.5,(PX,0,0),near=nof,nm='page'); D={}
    for x in range(-46,46):
        for y in range(-44,34):
            if not(-14<=x<14 and -20<=y<14): D[(x,y,-1)]='desk' if (x//3)%2 or y%11 else 'waln'
    emit(w,D,1,(PX,0,-.02),near=nof,nm='dtop'); I_=[]
    for y in range(-38,26,5):                                                    # handwriting
        if abs(y*.5-yS)<3.2 or abs(y*.5)<3: rng=[(-13,-8),(6,9)]
        else: rng=[(-13,r.choice((4,6,8)))]
        for a,b in rng:
            x=a
            while x<b:
                n=r.randint(3,7)
                for k in range(n): zz=y*.5+.3+.3*abs(sin(k*1.9+x*3)); I_.append(((PX+x,zz,.03),(.16,.22 if k%2 else .5,.06))); x+=.2
                x+=.4
    o=cubes(I_,plainmat('inkm','#2a2a7a',.05),w,'ink'); o.visible_shadow=False
    K={}                                                                          # ink bottle
    for z in range(0,17):
        for a,b in cellround(12 if z<13 else 7): 
            if math.hypot(a,b)>(10 if z<13 else 5) or z in(0,12,16): K[(a,b,z)]='trainb' if z<12 else 'cryb' if z==12 else 'gilt'
    for x in range(-7,8):
        for z in range(3,10): K[(x,int(math.sqrt(144-x*x))+0,z)]='gilt' if x in(-7,7) or z in(3,9) else 'ppw'
    prop(w,K,.25,(PX+8.5,-13.5,0)); Q={}
    for k in range(64):                                                           # the quill
        x=int(-k*.42-7*(k/64)**2); 
        for a in range(2): Q[(x+a,0,k+10)]='ivory'
        if k>14:
            L=int(9*math.sin((k-14)/50*pi)**.6)+1
            for q in range(1,L+1): Q[(x+1+q,(q//4),k+10-q//2)]='white' if (k+q)%5 else 'cryb'; Q[(x-q,(q//4),k+10-q//2)]='cryv' if (k+q)%4==0 else 'ppb' if q>L-2 else 'white'
    prop(w,Q,.25,(PX+8.5,-13.5,0),12)
    for i,(x,y,rz,c,z) in enumerate(((-10,-16,8,'dor1',0),(-9.6,-16.4,-6,'dor2',4),(-10.4,-16,12,'dor3',8),(-9.8,-16.2,2,'dor4',12))): prop(w,bookS(c,18,24,4),.5 if False else .55,(PX+x,y,z*.55),90+rz)
    C_={}; w0=candle(C_,0,0,0,5,34,'waxa',r); prop(w,C_,.25,(PX-1.0,-22,0),0,.25); flames(w,[((PX-1.0,-22,9.4),4.2)],7); lamp(w,(PX-1.0,-19.5,11),'#ffb060',1500,2.0,True); C2={}; candle(C2,0,0,0,4,18,'waxr',r,'curt'); prop(w,C2,.25,(PX+3.2,-24,0),0,.2); flames(w,[((PX+3.2,-24,5.4),3.2)],9); lamp(w,(PX+3.0,-21,7),'#ff8a60',500,1.6)
    B_={}
    for x in range(-44,45):
        for z in range(0,64): B_[(x,-42,z)]='waln' if x%11==0 or z%6==0 else ('bshA','bshB','bshC','bshD')[(x//2*7+z//6*5)%4]
    emit(w,B_,1,(PX,0,0),near=nof,nm='shelf'); lampstring(w,(PX-22,-30,22),(PX+22,-30,22),5,('#ffd070','#ffe8b0'),26,.8,'#ffb860'); halo(w,[((PX+10,-38,20),30),((PX-14,-38,16),26)],'#ffb060',.4,1.6,.08); W_={}; put3(W_,-14,-9,-4,4,0,5,'waxr'); put3(W_,-8,9,-2,2,1,4,'waxr'); prop(w,W_,.22,(PX-10.5,-1,0),70)
    lamp(w,(PX+3,6,9),'#ffe0c0',700,2.5); lamp(w,(PX+9,-6,8),'#8aa8ff',420,2); fall(w,('#ffd890','#fff4d0'),160,(PX-9,PX+9,-14,6,.4,10),(.1,.1,.25),.05,.7,.6,'box',2.6,511,.9); orbs(w,('#ffd890','#ffb070'),40,(PX-9,PX+9,-14,4,1,9),.08,.9,.2,8,.5,512)
# ---------------------------------------------------------------- E. the library tower
def booktower20(w):
    r=random.Random(31); S={}; R=17
    for x in range(-R-3,R+4):
        for y in range(-R-3,R+4):
            d=math.hypot(x,y); a=math.atan2(y,x); k=(a+pi)/tau*20
            if d<R+1: S[(x,y,-1)]='gilt' if abs(d-6)<.5 or abs(d-13)<.5 else 'curt' if d<6 and int(k)%2 else 'curtd' if d<6 else ('parq' if (x+y)%2 else 'parqb') if d<13 else 'nightfl'
            if R-.5<=d<R+1.2:
                fr=k%1
                for z in range(0,56): S[(x,y,z)]=('gilt' if z%14 in(0,13) else 'waln') if fr<.16 or fr>.90 else 'walnc' if z%7==0 else 'gilt' if z%14==13 else ('bshA','bshB','bshC','bshD')[(int(k)*3+z//7*5+int(d))%4]
            if R-3<=d<R-.5:
                for z in(14,28,42): S[(x,y,z)]='walnc'; (S.__setitem__((x,y,z+1),'gilt') if d<R-2 and int(k*6)%2 else None); (S.__setitem__((x,y,z+2),'waln') if d<R-2 else None)
    for zc,rr in((25,7),):                                                        # round window of coloured glass, behind him
        for x in range(-8,9):
            for z in range(-8,9):
                q=math.hypot(x,z)
                if q<=8:
                    for y in range(-R-2,-R+4): S.pop((x,y,zc+z),None)
                    S[(x,-R,zc+z)]='gilt' if q>6.9 or x==0 or z==0 or abs(q-3.6)<.5 else 'rb%d'%(int((math.atan2(z,x)+pi)/tau*14)%7)
    emit(w,S,.5,(PX-.25,-.25,0),near=nof,nm='tow'); halo(w,[((PX,-7.6,12.6),15)],'#ffb0e0',.45,1.6,.06); rays(w,None,[((PX,-8,12.4),(PX+x,0,0),2.0) for x in(-2.4,0,2.4)],'#ffd8f0',.5,.30,w.tin+.2)
    L_={}
    for z in range(0,30):
        for x in(-3,2): L_[(x,0,z)]='waln'
        if z%3==1: put3(L_,-2,1,0,0,z,z,'walnc')
    prop(w,L_,.22,(PX+5.0,-5.6,0),-42); prop(w,L_,.22,(PX-6.2,-4.2,0),55); B=[]; cs=('dor1','dor2','dor3','dor4','dor5'); BK=[bookS(c,9,13,3) for c in cs]
    for i in range(34):                                                          # books in piles
        a=r.uniform(pi*.95,pi*2.05); d=r.uniform(3.0,6.6); n=r.randint(2,7); [B.append((BK[(i+k)%5],.07,TR(PX+d*cos(a),d*sin(a),k*.21)@RZ(r.uniform(0,3)))) for k in range(n)]
    multiw('piles',B,w,.04); cn=[]
    for i in range(20): a=r.uniform(pi*.98,pi*2.02); d=r.uniform(2.6,6.2); K={}; h=r.randint(3,9); put3(K,-1,1,-1,1,0,h,'waxa'); prop(w,K,.06,(PX+d*cos(a),d*sin(a),0),0,.35); cn.append(((PX+d*cos(a),d*sin(a),.06*(h+1.4)),.22))
    flames(w,cn,8); FB=[]
    for k,(q,z,n,sp) in enumerate(((3.6,3.2,7,26),(4.6,5.6,9,-20),(5.4,8.4,11,15),(3.8,11.5,8,-24))):        # books that fly in rings
        e=empty('ring'); obs=multi('fly%d'%k,[(BK[(i+k)%5],.055,TR(q*cos(i/n*tau),q*sin(i/n*tau),.35*sin(i*2.3))@RZ(i/n*tau)@RX(rad(20*sin(i*1.7)))@RY(rad(16*cos(i*2.1)))) for i in range(n)],None,.10,False)
        for o in obs: show(o,w.tin+.1,w.tout)
        kid(obs,e); anim(e,lambda t,z=z,sp=sp,k=k:((PX,0,z+.25*sin(t*1.6+k)),(0,0,t*sp),max(.02,back((t-w.tin-.12*k)/.6))),w.tin,w.tout,True,True)
    lampstring(w,(PX-7.5,-2,7.0),(PX+7.5,-3,7.4),1.6,('#ffd070','#ffe8b0'),20,.18,'#ffb860'); lampstring(w,(PX-7.0,-3.6,13),(PX+7.0,-1,13.6),1.8,('#ffd070','#ff9ab8'),20,.2,'#ffb860')
    lamp(w,(PX,-3,6),'#ffc080',260,1.2); lamp(w,(PX+1.4,2.6,2.2),'#ffe4c8',95,1.0); lamp(w,(PX-3,-5,11),'#ff9ad0',300,1.6); fall(w,('#ffd890','#fff4d0'),160,(PX-5,PX+5,-6,4,.2,8),(.05,.05,.35),.045,.6,.6,'box',2.8,513,.7); stars(w,200,(0,0,20),150,200,.8,54,3)
def glyphs(t0,t1,n=34,seed=3):
    """letters of the song lift off the page and wind up round him"""
    r=random.Random(seed)
    for i in range(n):
        ch='ABCDEFGHI'[i%9]; g=F[ch]; W_=len(g[0]); K={(a-W_//2,0,b-3):1 for a in range(W_) for b in range(7) if g[6-b][a]=='1'}; c=('#ffd060','#ff9a5a','#fff0c0','#ff7a9c')[i%4]
        o=cubes([((-a,0,b),(1.0,1.0,1.0)) for a,_,b in K],plainmat('gly'+c,c,3.2,fog=False),None,'gly'); o.visible_shadow=False; show(o,t0+.02*i,t1); R=.75+.55*(i%4)/3+r.random()*.3; ph=i/n*tau*3; v=r.uniform(.18,.42); z0=r.uniform(-.5,.45); s_=r.uniform(.011,.020)
        anim(o,lambda t,R=R,ph=ph,v=v,z0=z0,s_=s_,i=i:((PX+R*cos(ph+t*1.7),-.15+R*sin(ph+t*1.7)*.8-(.35 if sin(ph+t*1.7)>0 else 0),1.0+z0+((t-t0)*v)),(0,0,20*sin(t*2+i)),s_*max(.01,sm(t,t0+.02*i,t0+.02*i+.3))),t0,t1,True,True)
# ---------------------------------------------------------------- F / G. cafe the name, rain and morning
CN=dict(wall='sadcd',wall2='cobwet',trim='sadcl',win='daywin',lit='warmwin',aA='trainb',aB='sadcl',roof='navy_wool',door='teald',box='waln',leaf=('grey_leaves','lfa','dkgrass'),fl=('sadcl','grey_leaves','nuffb'),p1='wetroad',p2='slatefloor',p3='wetline',side=(('ruinst','ruincarv'),('cobwet','sadcd'),('nightst','nightcarv')),tree=('grey_leaves','sadcd','gsA'))
CD=dict(wall='hpink',wall2='hcream',trim='white',win='daywin',lit='hsky',aA='coralb',aB='white',roof='rooft',door='tealg',box='waln',leaf=('hedge','lime_leaves','lfb'),fl=('bougp','blos1','mari','white'),p1='whpave',p2='whpaveb',p3='plazac',side=(('hlem','white'),('hmint','white'),('hsky','white')),tree=('blos1','blos2','blos3','blos4'))
def facade(S,P,W,H,c,r,dep=10,shop=False,skip=None):
    """town house, quarter blocks: P(u,d,z), looks to +d"""
    wl,wl2=c['wall'],c['wall2']
    for u in range(W):
        for z in range(H):
            f=(z-14)//13; i=u%11; j=(z-14)%13; b=wl if (u*3+z)%17 else wl2
            if u in(0,W-1) or z%13==1 and z>13: b=c['trim']
            if z>=14 and 3<=i<=7 and 3<=j<=10 and u<W-3:
                b=c['trim'] if i in(3,7) or j in(3,10) or i==5 else (c['lit'] if (u//11*5+f*3)%3 else c['win'])
                if j==3: S[P(u,1,z)]=c['box']; S[P(u,1,z+1)]=c['leaf'][(u+z)%len(c['leaf'])]; (S.__setitem__(P(u,2,z+1),c['fl'][(u*3+z)%len(c['fl'])]) if u%2 else None)
            elif z>=14 and i in(2,8) and 3<=j<=10 and u<W-3: b=c['door']
            if shop and z<13 and 2<=u<W-2:
                k=(u-2)%13; b=c['box'] if k in(0,1) or z<3 or z==12 else c['trim'] if k in(2,12) or z in(3,11) or (k==7) else c['lit']
            elif z<13 and not shop: b=wl2 if z<4 else (c['door'] if 4<=u%14<=9 and z<10 else wl)
            S[P(u,0,z)]=b
        for d in range(-dep,0):
            if u in(0,W-1): [S.__setitem__(P(u,d,z),wl) for z in range(H)]
        for d in range(-dep,3): S[P(u,d,H)]=c['trim']
        for k in range(1,9):
            for d in(1-k,): S[P(u,d,H+k)]=c['roof'] if (u+k)%4 else wl2
        [S.__setitem__(P(u,d,H+8),c['roof']) for d in range(-dep,-6)]
def clockS():
    S={}
    for z in range(0,26): [S.__setitem__((a,b,z),'inkb' if z%9 else 'gilt') for a,b in cellround(2.2 if z<3 else 1)]
    for a in range(-9,10):
        for b in range(-9,10):
            q=math.hypot(a,b)
            if q<=8.6:
                for y in(-2,-1,0,1,2): S[(a,y,b+34)]='gilt' if q>7.2 else 'dial' if abs(y)==2 else 'inkb'
    for k in range(12): a=k/12*tau; S[(int(round(6*sin(a))),2,34+int(round(6*cos(a))))]='inkb'
    S[(0,0,43)]=S[(0,0,44)]='gilt'; return S
CLK=(-3.0,-1.7)
def tableset():
    T_={}; 
    for a,b in cellround(9): T_[(a,b,14)]='white' if math.hypot(a,b)<8 else 'gilt'
    put3(T_,0,0,0,0,2,13,'inkb'); [T_.__setitem__((a,b,q),'inkb') for a,b in cellround(4) for q in(0,1)]; return T_
def chairS():
    C_={}
    for x in(-4,3):
        for y in(-4,3): put3(C_,x,x,y,y,0,8,'inkb')
    put3(C_,-4,3,-4,3,9,9,'curt'); put3(C_,-4,3,-4,-4,10,19,'inkb')
    for x in range(-3,3):
        for z in range(11,18): 
            if (x+z)%2: C_.pop((x,-4,z),None)
    return C_
CUP=V3((PX-.33,.20,.80))
def cafe(w,day,th):
    """the same corner twice: night rain, spring morning. th(t) = turn of the long clock hand"""
    c=CD if day else CN; r=random.Random(41); S={}
    facade(S,lambda u,d,z:(u-9,-19+d,z),44,41,c,r,12,True)                       # the cafe: x from -2.2 to 8.8 m
    for u in range(44):                                                          # awning
        for k in range(8): S[(u-9,-18+k,14-k//3)]=c['aA'] if (u//3)%2 else c['aB']
        S[(u-9,-10,11)]=c['aB'] if (u//3)%2 else c['aA']
    for u in range(3,42,3): ballS(S,u-9,-17,1,2.4,c['leaf']+c['fl'],r) if u%2 else None
    for i,(y,W_,H) in enumerate(((-16,34,46),(18,34,40))): facade(S,(lambda y:lambda u,d,z:(40-d,y+u,z))(y),W_,H,dict(c,wall=c['side'][i][0],wall2=c['side'][i][1]),r,10,True)
    for i,(y,W_,H) in enumerate(((-150,44,44),(-104,34,54),(-68,34,46),(-32,30,40),(0,44,48))): facade(S,(lambda y:lambda u,d,z:(-40+d,y+u,z))(y),W_,H,dict(c,wall=c['side'][i%3][0],wall2=c['side'][i%3][1]),r,10,i%2==0)
    for i,(y,W_,H) in enumerate(((-150,60,50),(-88,44,40))): facade(S,(lambda y:lambda u,d,z:(6-d,y+u,z))(y),W_,H,dict(c,wall=c['side'][(i+1)%3][0],wall2=c['side'][(i+1)%3][1]),r,10,False)
    emit(w,S,.25,(PX,0,0),near=nof,nm='town'); P_={}
    for x in range(-22,24):
        for y in range(-84,24):
            d=math.hypot(x,y); road=-14<x<-4 and False
            P_[(x,y,-1)]=c['p3'] if abs(d-6.5)<.5 or abs(d-3)<.5 else c['p1'] if (x//2+y//2)%2 else c['p2']
    emit(w,P_,.5,(PX,0,0),near=nof,nm='pave'); slabk(w,-160,160,-240,60,-.56 if day else -.52,'#9ab8a8' if day else '#26304e',.03,w.tin,w.tout+(.5 if not day else .3))
    namesign(w,(PX+2.6,-4.05,4.05),.12)
    for x,y,rz in((1.25,-.9,0),): pass
    prop_(w,tableset(),.054,(PX,0,0)); ch=chairS(); prop_(w,ch,.054,(PX,-.80,0),0); prop_(w,ch,.054,(PX-1.0,.10,0),-80 if not day else -105); pr=[]
    K={}; put3(K,-2,2,-2,2,0,4,'whitedome'); put3(K,-1,1,-1,1,4,4,'mahog'); [K.__setitem__((3,0,q),'whitedome') for q in(1,3)]; K[(4,0,2)]='whitedome'; [K.__setitem__((a,b,0),'white') for a,b in cellround(4)]
    for x,y in((.24,-.22),): prop_(w,K,.018,(PX+x,y,.81),40)
    K={}; put3(K,-3,3,-3,3,0,5,'whitedome'); put3(K,-3,3,-3,3,6,6,'ivory'); [K.__setitem__((4,0,q),'whitedome') for q in(2,4)]; K[(5,0,3)]='whitedome'; prop_(w,K,.030,tuple(CUP),0,.25)       # the cup the camera comes out of
    V={}; put3(V,-1,1,-1,1,0,4,'cryb'); 
    for k in range(8): V[(0 if day or k<6 else 1,0,5+k)]='hedge'
    if day: ballS(V,0,0,14,2.6,('carred','hrt','curt'),r)
    else: [V.__setitem__((2,0,q),'curtd') for q in(8,9,10)]; V[(3,0,8)]='curtd'; V[(3,0,7)]='mahog'
    prop_(w,V,.024,(PX+.33,-.02,.81),0,.1); K={}; put3(K,-1,1,-1,1,0,3 if not day else 5,'waxa'); prop_(w,K,.026,(PX-.02,.22,.81),0,.1)
    prop_(w,clockS(),.095,(PX+CLK[0],CLK[1],0)); hc=V3((PX+CLK[0],CLK[1]+.30,34.5*.095))
    for L,wd,sp in((6.4,1.0,1),(4.2,1.4,1/12)):
        h=solo({(0,0,k):'inkb' if k<L else 'curt' for k in range(int(L)+1)},.095*wd,(-.0475*wd,0,0),.05,'hand',w.tin,w.tout+.12); e=empty('hand'); kid(h,e); anim(e,lambda t,sp=sp:(tuple(hc),(0,-th(t)*sp,0)),w.tin,min(w.tout+.12,DUR),True)
    LP=[(PX+x,y) for x,y in((-5.4,-3.2),(-5.4,-14),(-5.4,-25),(3.0,-3.9+.4),(7.8,3.4),(-6.0,5.0),(.6,-22),(.6,-32))]
    for x,y in LP: prop_(w,bridgelamp('gilt' if day else 'inkb'),.24,(x,y,0),0,0)
    halo(w,[((x,y,3.0),4.4 if not day else 1.8) for x,y in LP],'#ffc070' if not day else '#fff0c0',.62,1.7,.05); T_={}
    for x,y in((-15,-13),(-15,-36),(-15,-58),(-15,-82),(17,4),(-16,9)): blossom(T_,x,y,0,8,6,c['tree'],r,'dkbark',5)
    emit(w,T_,.5,(PX,0,0),near=nof,em=.08 if day else 0,nm='trees')
    if day:
        lampstring(w,(PX-9.6,-6,9.0),(PX+2,-4.6,8.0),1.4,('#ffe0a0','#ff9ab8','#9ae0ff'),18,.18,'#ffd8a0'); flags(w,(PX-9.6,-12,10),(PX+1.6,-13,9.6),1.8,('#ff7a6a','#ffdc5a','#5ab4f4','#ffffff')); flags(w,(PX-9.6,-24,11),(PX+1.0,-25,10.6),1.8,('#ff9ac0','#ffffff','#9ae0c8','#ffd070'))
        SU=(PX-24,-190,46); glowball(w,'gsun',15,2.6,'#ffd878',3.2,SU,'y',None,'#ff9a6a'); 
        halo(w,[((SU[0],-184,SU[2]),300)],'#ffc080',.65,1.5,.03,near_=20); rays(w,None,[((PX-14,-60,22),(PX+x,2,0),2.6) for x in(-4,-1,2.5)],'#ffe8b8',.7,.36,w.tin+.5)
        puffs(w,[(PX-60,-160,56,3,1,1.5),(PX+10,-170,70,3,2,-1),(PX-20,-165,90,3,3,1)],('white','cnA','cnB'),em=.2); fall(w,('#ffc4dc','#ffffff','#ff9dc3'),260,(PX-6,PX+6,-9,5,.2,7),(.3,.25,-.7),.12,.6,2.4,'petal',.35,514,2.4); butterflies(w,(('#ffb03a','#fff0b0'),('#7ac8ff','#f0faff'),('#ff8ac0','#fff0fa')),22,(PX-4,PX+4,-6,1.2,.6,1.9),.22,6,1.0,2.6)
        lamp(w,(PX+1.5,3.4,3.4),'#fff0dc',60,1.0)
    else:
        for x,y in LP[:5]: lamp(w,(x+.3,y+.4,2.8),'#ffb060',150,.4)
        lamp(w,(PX+3.4,-3.6,2.0),'#ffb870',260,.8); lamp(w,(PX+.6,2.4,2.8),'#a8c4ff',70,.9); splash(w,150,(PX-6,PX+6,-8,5),.02,'#cfe0ff',.05,7); puffs(w,[(PX-50,-140,52,4,1,2),(PX+10,-150,60,4,2,2),(PX-14,-150,44,4,4,2)],('cdB','cdC','navy_wool'),em=.05)
# ---------------------------------------------------------------- I. the island that breaks
def halfisle(r,sg,R=15):
    """half of a round island, half blocks. sg=-1: his side (y<0), +1: hers. The break is a zigzag at y=0"""
    S={}; cut=lambda x:int(round(1.6*sin(x*.9)+1.1*sin(x*2.1)))
    for x in range(-R-1,R+2):
        for y in range(-R-1,R+2):
            if (y>=cut(x))!=(sg>0): continue
            q=math.hypot(x,y)+1.4*nz(x,y,.3,4)
            if q>=R: continue
            dp=int((R-q)*1.0+3+2*nz(x,y,.5,8)); d0=abs(x)<2.3
            for z in range(-dp,0): S[(x,y,z)]=('stpT' if (x+y)%2 else 'crystone') if d0 and z==-1 else ('medA' if nz(x,y,.3,1)>0 else 'medB') if z==-1 else ('ember' if abs(y-cut(x))<1 and (x+z)%5==0 else 'clfA' if (z//2)%3==0 else 'clfB' if z>-9 else 'clfC')
            if not d0 and r.random()<.42: S[(x,y,0)]=r.choice(('tall_grass','tall_grass','daisy','tulip','poppy','lavender','dandelion'))
    return S
def splitisle(w,ts,D):
    """violet dusk above the clouds. At ts it breaks, her half moves away by D(t) metres (+y)"""
    r=random.Random(51); A,B=halfisle(r,-1),halfisle(r,1); T_={}
    blossom(A,-7,-11,0,8,5,('mari','coralb','autD','lemonb'),r); blossom(B,-7,12,0,8,5,('blos1','blos3','bougl','wist2'),r); put3(A,8,8,-8,-8,0,7,'waln'); put3(A,8,8,-7,-6,7,7,'waln'); A[(8,-6,6)]='lampbox'
    for x in range(-4,5):                                                        # small gate of flowers on her side
        z=int(9+2.5*math.sqrt(max(0,1-(x/4.6)**2))); B[(x,11,z)]=B[(x,11,z+1)]=FLW[abs(x)%8]
        if abs(x)==4: put3(B,x,x,11,11,0,9,'whitedome'); [B.__setitem__((x,10,q),FLW[q%8]) for q in range(0,10,2)]
    emit(w,A,.5,(PX,0,0),near=nof,nm='isa'); HB=[*emit(w,B,.5,(PX,0,0),near=nof,nm='isb')]
    for o in HB:
        for f in range(int(ts*FPS)-1,int((w.tout+.6)*FPS)): t=f/FPS; o.location=(0,D(t),-.5*sm(t,ts,ts+1.5)+.10*sin(t*2.2)*sm(t,ts,ts+.6)); o.keyframe_insert('location',frame=f)
    burst(ts,(PX,0,.1),['#ffb060','#fff0c0','#c89a70'],150,4.6,.13,2.2,1.2,1.4,81); burst(ts+.05,(PX,0,-1),['#b89068','#8a6a50'],90,4,.32,5.0,1.4,.1,82)
    halo(w,[((PX+x,0,-.6),3.6) for x in(-6,-4,-2,0,2,4,6)],'#ff9a50',.75,1.6,.1,t0=ts); halo(w,[((PX+4.2,-3.2,3.2),4)],'#ffc070',.6,1.7,.06)
    # backdrop to -x: a giant ringed moon, islands with waterfalls, sea of clouds
    M_=(PX-170,2,52); glowball(w,'imoon',17,3.0,'#ffd8b0',1.7,M_,'x',None,'#ff9ac8'); rg=[]
    for k in range(300): a=k/300*tau; q=r.uniform(78,96); rg.append(((M_[0]+22*sin(a),M_[1]+q*cos(a),M_[2]+q*sin(a)*.20+q*cos(a)*.22),(1.7,1.7,1.7)))
    o=cubes(rg,plainmat('mring','#ffd0e8',1.6,fog=False),w,'mring'); o.visible_shadow=False; halo(w,[((PX-164,2,52),320)],'#ff9ab8',.50,1.5,.03,near_=20); S={}
    for i,(x,y,z,n) in enumerate(((-30,-15,3,9),(-36,17,6,11),(-52,2,-2,14),(-24,30,-4,8),(-22,-30,8,8),(-64,-34,12,13),(-66,36,16,14),(9,-34,3,9),(-12,-44,10,10),(18,-52,-2,13),(20,-22,-6,7))):
        a,b,c=int(x*2),int(y*2),int(z*2); isl(S,a,b,c,n,('medB','blos2','medA')[i%3],('clfB','clfC')[i%2],.3,1,1,1.6,i); blossom(S,a-2,b+1,c,7,5,(('blos1','blos3','blos2'),('mari','autD','coralb'),('wist1','wist2','nuffa'))[i%3],r,n=4)
        if i<7: wfall(w,PX+x+n*.42,y+.5,z-.3,16,1.6,i)
    emit(w,S,.5,(PX,0,0),near=nof,nm='far'); puffs(w,[(PX+r.uniform(-110,26),r.uniform(-70,70),r.uniform(-24,-12),r.uniform(1.8,3.2),i,r.uniform(-1.2,1.2)) for i in range(34)],('cnA','cnB','cnC'),em=.18)
    stars(w,380,(0,0,20),170,240,.85,55,3); shootstars(w,[(15.9,(-150,60,120),(-160,-20,84),.7),(17.0,(-150,-60,130),(-160,20,90),.6),(18.2,(-150,50,130),(-160,-30,80),.7)])
    lanL=[(PX+r.uniform(-44,-8),r.uniform(-26,30),r.uniform(-3,22)) for _ in range(46)]; o=cubes([(p,(.5,.5,.7)) for p in lanL],plainmat('plant','#ffb050',3.2,fog=False),w,'lan'); o.visible_shadow=False; halo(w,[(p,2.6) for p in lanL],'#ff9a40',.42,1.7,.12)
    lamp(w,(PX+3.6,-1,3.2),'#ffd8c0',90,1.0); fall(w,('#ffc4dc','#ffd890','#ffffff'),200,(PX-7,PX+4,-8,9,.2,7),(.5,.5,-.5),.12,.6,2.4,'petal',.45,515,1.0); orbs(w,('#ffd890','#ff9ac8','#c8a0ff'),110,(PX-9,PX+3,-9,16,.3,7),.08,1.0,.25,8,.6,516)
def lettersteps(ys,t0s,t1):
    """envelopes that fly up and become a path"""
    S=envS()
    for i,(y,t0) in enumerate(zip(ys,t0s)):
        e=empty('step'); kid(solo(S,.030,(0,-.03,-.48),.30,'step',t0-.35,t1),e); x=.10*(1 if i%2 else -1)
        anim(e,lambda t,y=y,t0=t0,x=x,i=i:((PX+x+(1-sm(t,t0-.35,t0))*(3.4 if i%2 else -3.4),y+(1-sm(t,t0-.35,t0))*2.5,-.03-5*(1-sm(t,t0-.35,t0))-.18*max(0,1-abs(t-t0-.16)/.10)),(-90+200*(1-sm(t,t0-.35,t0)),0,90*(1-sm(t,t0-.35,t0)))),t0-.35,t1,True)
        burst(t0+.10,(PX+x,y,.05),['#ffe0a0','#ffffff'],26,.9,.06,.6,.5,2.0,90+i)
# ---------------------------------------------------------------- K. the long way: desert, snow, cherry road
def milestone(w,yc,ys):
    K={}; put3(K,-4,3,-2,1,0,8,'white'); [K.__setitem__((x,y,9),'lemonb') for x in range(-4,4) for y in range(-2,2)]; put3(K,-3,2,-2,1,10,10,'lemonb')
    for x in range(-3,4):
        for z in range(-3,4):
            if heart2(x/2.4,z/2.4): K[(x,2,z+5)]='hrt'
    for i,y in enumerate(ys): prop(w,K,.10,(PX+(1.9 if i%2 else -1.9),yc+y,0),0)
def desert(w,yc):
    r=random.Random(61); S={}; Y=int(yc*2)
    for x in range(-46,47):
        for y in range(-70,26):
            h=int(max(0,(abs(x)-7)*.30+2.2*nz(x,y,.09,2)+1.0)) if abs(x)>6 else 0
            for z in range(h-2 if h else -1,h): S[(x,Y+y,z)]='dune' if (x+y)%5 else 'duneb'
            S[(x,Y+y,h-1)]=('dustroad' if (x+y)%3 else 'mud') if abs(x)<4 else 'crystone' if abs(x)==4 and y%2 else 'duneb' if nz(x,y,.2,3)>.1 else 'dune'
    M_={}
    for x,y,rx,ry,h,sd in((-17,-16,7,9,20,1),(18,-20,8,10,26,2),(-22,-40,9,9,30,3),(24,-46,10,9,22,4),(-14,4,5,5,14,5),(17,2,6,6,16,6),(-4,-74,12,8,34,7),(16,-78,9,8,26,8)): mesa(M_,x,int(yc)+y,0,rx,ry,h,sd)
    for a in np.linspace(0,pi,60):                                               # rock arch over the road
        for q in(7,8,9): 
            for b in range(-2,2): M_[(int(round(q*cos(a))),int(yc)-13+b,int(round(q*1.15*sin(a))))]=('mesa1','mesa2','mesa3')[int(q+a*6)%3]
    emit(w,S,.5,(PX,0,0),near=nof,nm='sand'); emit(w,M_,1,(PX,0,0),near=nof,nm='mesas'); C_={}
    for i in range(22):
        x=r.choice((-1,1))*r.randint(7,18); y=Y+r.randint(-44,14); h=r.randint(5,10); z=int(max(0,(abs(x)-7)*.3)); put3(C_,x,x+1,y,y+1,z,z+h,'cactus'); sg=r.choice((-1,1)); put3(C_,x+sg*2,x+sg*3,y,y,z+3,z+3,'cactusb'); put3(C_,x+sg*3,x+sg*3,y,y,z+4,z+6,'cactusb'); C_[(x,y,z+h+1)]=C_[(x+sg*3,y,z+7)]='bougp'
    emit(w,C_,.5,(PX,0,0),near=nof,nm='cact'); milestone(w,yc,(-2.5,1.2,4.4)); flags(w,(PX-7,yc-12,7.4),(PX+7,yc-12,7.4),1.6,('#e8483c','#ffc83c','#2a9a94','#fff4e0'))
    glowball(w,'ksun',14,2.8,'#fff0b0',3.6,(PX+16,yc-190,62),'y',None,'#ffb050'); halo(w,[((PX+16,yc-184,62),300)],'#ffc060',.6,1.5,.03,near_=20); lamp(w,(PX+1,yc+5,3),'#fff0d8',60,1); fall(w,('#ffe0a0','#fff0c8'),140,(PX-6,PX+6,yc-8,yc+7,.1,4),(3.5,1,.1),.05,.4,1,'box',.8,517,.8)
def snowroad(w,yc):
    r=random.Random(71); S={}; Y=int(yc*2)
    for x in range(-50,51):
        for y in range(-80,26):
            h=int(max(0,(abs(x)-7)*.22+2.0*nz(x,y,.10,6)+1.0)) if abs(x)>6 else 0; S[(x,Y+y,h-1)]=('iceflb' if (x+y)%2 else 'icefl') if abs(x)<4 else 'crystone' if abs(x)==4 else 'snow' if nz(x,y,.2,3)>-.2 else 'packed_snow'; S[(x,Y+y,h-2)]='packed_snow'
    for i in range(30): x=r.choice((-1,1))*r.randint(10,40); fpine(S,x,Y+r.randint(-72,16),int(max(0,(abs(x)-7)*.2)),r.randint(18,32),r.randint(6,9),r,('lampbox','lampbox_pink','cryc') if i%3==0 else None)
    for sg,y,k in((-1,-20,0),(1,-34,1),(-1,-46,2),(1,-8,3)): chalet(S,side(-13 if sg<0 else 14,Y+y,'+x' if sg<0 else '-x'),15,2,r,11,1,k)
    emit(w,S,.5,(PX,0,0),near=nof,nm='sno'); prop(w,snowmanS(),.09,(PX-2.9,yc-1.4,0),10); milestone(w,yc,(-2.2,1.6,4.6))
    aurora(w,[(-110,110,yc-140,14,70,'#50f0c8','#a070ff',2.0),(-120,100,yc-155,34,70,'#ff80c8','#6a7aff',5.0)],1.2); stars(w,400,(0,yc,10),170,240,.85,56,3.4); aurora_x=None
    for y in(-9,-4.5,0,4.5): [prop(w,bridgelamp(),.18,(PX+sg*2.7,yc+y,0)) for sg in(-1,1)]
    halo(w,[((PX+sg*2.7,yc+y,2.25),3.4) for sg in(-1,1) for y in(-9,-4.5,0,4.5)],'#ffc070',.7,1.7,.06); lamp(w,(PX+2.4,yc+1,2.4),'#ffc080',120,.5); lamp(w,(PX-2.4,yc-3,2.4),'#ffc080',120,.5); lamp(w,(PX+1.6,yc+4,3),'#cfe0ff',70,1)
    fall(w,('#ffffff','#e8f4ff'),420,(PX-8,PX+8,yc-10,yc+8,.1,7),(.6,.3,-1.8),.08,.5,1.5,'box',.6,518,2.2)
def cherryroad(w,ye):
    """the road to her glasshouse. ye = where they meet"""
    r=random.Random(81); S={}; Y=int(ye*2); T_={}
    for x in range(-60,40):
        for y in range(-70,60):
            S[(x,Y+y,-1)]=('whpave' if (x+y)%2 else 'whpaveb') if abs(x)<4 else 'gilt' if abs(x)==4 and y%4==0 else 'white' if abs(x)==4 else 'medA' if nz(x,y,.15,3)>0 else 'medB'
            if abs(x)>5 and r.random()<.30 and abs(x)<26 : S[(x,Y+y,0)]=r.choice(('tulip','daisy','poppy','tall_grass','lavender','dandelion'))
    for x in range(-3,4):
        for y in range(-4,5): 
            if math.hypot(x,y)<4.4: S[(x,Y+y,-1)]='gilt' if 3.4<math.hypot(x,y) else 'blos2' if (x+y)%2 else 'white'
    emit(w,S,.5,(PX,0,0),near=nof,nm='road')
    for i,y in enumerate((-66,-52,-39,-27,-15)):
        for sg in(-1,1): blossom(T_,sg*(11+i%2*2),Y+y,0,10,8,(('blos1','blos2','blos4','blos3') if (i+sg)%2 else ('blos2','wist2','blos1','blos4')),r,'dkbark',5)
    for x,y in((-30,-26),(-46,10),(-38,34),(-16,34),(-54,26),(22,30),(26,-6),(-16,-17),(12,48)): blossom(T_,x,Y+y,0,11,8,('blos1','blos2','blos3','blos4') if y%3 else ('wist1','wist2','blos1'),r,'dkbark',5)
    emit(w,T_,.5,(PX,0,0),near=nof,em=.10,nm='cher'); milestone(w,ye,(-7,-3.6))
    G_={}; cx,cy_,R=-23,Y+5,13                                                    # her round glasshouse, seen from outside
    for x in range(-R-1,R+2):
        for y in range(-R-1,R+2):
            d=math.hypot(x,y); a=math.atan2(y,x); k=(a+pi)/tau*20%1
            if d<R+.6: G_[(cx+x,cy_+y,0)]='ivory' if d>R-1 else 'teald' if (x+y)%2 else 'ivory'
            if R-.6<=d<R+.6:
                for z in range(1,15): 
                    if k<.14 or k>.86 or z in(1,2,8,14): G_[(cx+x,cy_+y,z)]='gilt' if z in(8,14) else 'ivory'
                    elif z>9: G_[(cx+x,cy_+y,z)]='rb%d'%(int((a+pi)/tau*20)%7) if (x+z)%2 else 'lampbox'
            for z in range(0,R+1):
                q=math.sqrt(d*d+z*z)
                if abs(q-R)<.55 and (k<.16 or k>.84 or z%5==0): G_[(cx+x,cy_+y,z+14)]='gilt' if z%5==0 else 'ivory'
    for z in range(4): G_[(cx,cy_,27+z)]='gilt'
    for i in range(16): a=r.random()*tau; q=r.uniform(2,10); ballS(G_,cx+int(q*cos(a)),cy_+int(q*sin(a)),r.randint(2,6),3.2,('hedge','lime_leaves')+FLW[i%4:i%4+3],r)
    for a in np.linspace(0,tau,34): ballS(G_,cx+int(15.5*cos(a)),cy_+int(15.5*sin(a)),1,2.4,('hedge',)+FLW[int(a*3)%6:int(a*3)%6+3],r)
    emit(w,G_,.5,(PX,0,0),near=nof,em=.06,nm='gh'); halo(w,[((PX+cx*.5,cy_*.5,4.5),17)],'#ffd890',.55,1.6,.05); lamp(w,(PX+cx*.5,cy_*.5,4.0),'#ffd090',500,2)
    for sg,a,b in((1,(3.4,-10,5),(3.4,2,5)),(-1,(-3.4,-10,5),(-3.4,1,5))): lampstring(w,(PX+a[0],ye+a[1],a[2]),(PX+b[0],ye+b[1],b[2]),1.0,('#ffe0a0','#ffb0c8'),18,.15,'#ffd8a0')
    for y in(-9.5,-5.0,1.6): [prop(w,bridgelamp(),.18,(PX+sg*2.75,ye+y,0)) for sg in(-1,1) if not(sg>0 and y>0)]
    SU=(PX-170,ye-34,66); glowball(w,'lsun',16,2.8,'#ffe8a8',3.0,SU,'x',None,'#ffb080'); halo(w,[((SU[0]+4,SU[1]-4,SU[2]),320)],'#ffc890',.6,1.5,.03,near_=20)
    puffs(w,[(PX-90,ye+120,40,3.4,1,1),(PX-140,ye+70,52,3.6,2,1),(PX-150,ye-60,50,3.2,3,-1),(PX+30,ye-160,50,3.4,4,1),(PX-40,ye-170,64,3.4,5,-1)],('white','puffb','puffc'),em=.25); R_=[]
    for k in range(7):                                                              # rainbow
        for a in np.linspace(.12,pi-.12,90): q=96-k*2.6; R_.append((k,((PX-150,ye+14+q*.72*cos(a),q*.86*sin(a)-6),(2.7,)*3)))
    for k,c in enumerate(('#ff6a7a','#ffa04a','#ffe05a','#6ad87a','#5ac0f0','#6a7af0','#b07af0')): o=cubes([p for kk,p in R_ if kk==k],plainmat('rbw'+c,c,.9,fog=False),w,'rbw'); o.visible_shadow=False
    lamp(w,(PX+2.6,ye-2.4,3.2),'#fff0e0',80,1); fall(w,('#ffc4dc','#ffffff','#ff9dc3'),380,(PX-7,PX+6,ye-10,ye+8,.2,8),(.5,.5,-.9),.13,.7,2.4,'petal',.4,519,2.4); butterflies(w,(('#ffb03a','#fff0b0'),('#7ac8ff','#f0faff'),('#ff8ac0','#fff0fa')),20,(PX-6,PX-1.4,ye-3,ye+5,.5,1.5),.2,8,1.0,2.6); orbs(w,('#fff0b0','#ffc0e0'),60,(PX-6,PX+5,ye-5,ye+7,.4,5),.06,.9,.2,8,.5,520)
