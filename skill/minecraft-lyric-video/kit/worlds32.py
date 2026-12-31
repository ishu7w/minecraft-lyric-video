# ================= made for Bulleya: tower prison with a beam of light, sunrise over the clouds, pale garden that gets its colour, night lake, old Punjabi town with a tiled gate (also upside down under the lake), night dance yard, mirror among the stars, road that builds itself through three lands, shrine of lights. Load after worlds31.py =================
PLANT|={'eyeb'}; SEE|={'eyeb'}; SHINY|={'stfA','stfB','dhfB','rdsA'}
GLOWB.update({'jbrk':.03,'jbrc':.03,'pale_leaves':.05,'pmos':.05,'eyeb':.5,'ksA':.10,'ksB':.12,'ksC':.12,'ksD':.10,'ochr':.05,'ochB':.06,'lkhA':.04,'dhfC':.12,'stfA':.12,'stfB':.35,'rdsA':.05,'rdsB':.06,'grdm':.10,'wshr':.10,'wshc':.14,'plog':.03,'pgrs':.03})
GOLDC='#ffbe50'                                                     # the light the film comes out of and goes into
def lightplane(x,y,z,wx,wz,t0,t1,k=1.35,c=GOLDC):
    o=ns(cubes([((x,y,z),(wx,.04,wz))],plainmat('lplane'+str(k),c,k,fog=False),None,'lplane')); show(o,t0,t1); return o
def scratch(w,text,x,y,z,s_,c='#b9cadf',em=.55,seed=3):
    """letters scratched into a wall by hand: thin, a little crooked. Middle of the word at x, z; faces -y"""
    r=random.Random(seed); W_=sum(len(F[ch][0])+1 for ch in text)-1; q=-W_/2; it=[]
    for ch in text:
        dz=r.uniform(-.5,.5)
        for r_,row in enumerate(F[ch]):
            for a,v in enumerate(row):
                if v=='1': it.append(((x+(q+a+.5+r.uniform(-.12,.12)+(3-r_)*.06)*s_,y,z+(3-r_+dz+r.uniform(-.10,.10))*s_),(s_*r.uniform(.66,.95),.03,s_*r.uniform(.80,1.12))))
        q+=len(F[ch][0])+1
    return on(ns(cubes(it,plainmat('scr32'+c,c,em),None,'scratch')),w)
def tally(w,items,c='#a9bbd2',em=.35):
    """groups of five strokes: (x,y,z,size)"""
    it=[]
    for x,y,z,s_ in items:
        for k in range(4): it.append(((x+k*s_*.30,y,z+.03*(k%2)),(s_*.09,.03,s_)))
        for k in range(9): it.append(((x-.12*s_+k*s_*.135,y-.004,z-.36*s_+k*.09*s_),(s_*.13,.03,s_*.10)))
    return on(ns(cubes(it,plainmat('scr32'+c,c,em),None,'tally')),w)
def tether(P0,hand,t0,t1,n=26,s_=.075):
    """a chain from a fixed ring to a moving hand. hand: {frame: place}"""
    a,b=SP2(t0,t1); e=empty('tether'); kid(solo(chainS(n),s_,(-s_/2,-s_/2,0),.10,'tether',t0,t1),e); L_=n*s_; P0=V3(P0)
    for f2 in range(int(t0*60)-1,int(t1*60)+2):
        f=f2/2; h=hand.get(f) or hand[min(hand,key=lambda q:abs(q-f))]; d=h-P0; e.location=P0; e.rotation_euler=d.to_track_quat('Z','Y').to_euler(); e.scale=(1,1,d.length/L_)
        for k in('location','rotation_euler','scale'): e.keyframe_insert(k,frame=f)
    return e
SP2=lambda a,b:(a,b)
def stamp32(t,x,y,c,R=3.4,life=.55,z=.03,n=72,th=.05):
    """a ring of light that runs out over the floor from a stamp"""
    o=ns(cubes([((cos(i/n*tau),sin(i/n*tau),0),(.045,.045,.02)) for i in range(n)],plainmat('stmp'+c,c,5,fog=False),None,'stamp'))
    for q in range(9): u=q/8; s_=max(.05,R*(1-(1-u)**2)); o.location=(x,y,z); o.scale=(s_,s_,max(.02,1.6*(1-u))); o.keyframe_insert('location',frame=(t+u*life)*FPS); o.keyframe_insert('scale',frame=(t+u*life)*FPS)
    show(o,t,t+life); return o
def goldbird(P,t0,t1,s_=.036,hz=3.4,ph=0):
    """the small bird of light that leads him through the film"""
    return flyer(P,t0,t1,s_,'waxglow','sunf',hz,ph,'mahog',1.5,6)
def flag32(w,x,y,z,L_,H_,cols,ph=0,ang=0,n=14,em=.22):
    """a long flag that waves: thin upright slices, each one keyed"""
    G=[plainmat('flg'+c,c,em) for c in cols]; dx,dy=cos(ang),sin(ang); a,b=SP(w); q=L_/n
    for i in range(n):
        o=None
        vs,fs,mi=[],[],[]; k=len(cols); hh=H_*(1-.35*i/n)
        for j in range(k): boxv(vs,fs,(0,0,(j+.5)/k*hh-hh/2),(q*1.05,.03,hh/k)); mi+=[j]*6
        o=meshob('flag',vs,fs,G,mi,False); ns(o); show(o,a,b)
        for f in range(int(a*FPS)-1,int(min(b,DUR)*FPS)+3,2):
            t=f/FPS; u=(i+.5)/n; s_=.30*u*sin(t*7-u*5.5+ph); o.location=(x+dx*L_*u-dy*s_,y+dy*L_*u+dx*s_,z-.35*u+.10*u*sin(t*5+ph)); o.rotation_euler=(0,0,ang+.42*cos(t*7-u*5.5+ph)*(.4+u)); o.keyframe_insert('location',frame=f); o.keyframe_insert('rotation_euler',frame=f)
def onion32(S,cx,cy,z,R,b,rib=None,fin='gilt',H=None):
    """pointed dome with a wide belly"""
    H=H or int(R*1.65)
    for k in range(H+1):
        u=k/H; q=R*(1.0+.16*sin(min(1,u*2.4)*pi))*(1-u**2.6)**.62*(1-.10*u)
        for a in range(-int(R*1.3)-1,int(R*1.3)+2):
            for c in range(-int(R*1.3)-1,int(R*1.3)+2):
                d=math.hypot(a,c)
                if d<=q+.3 and (d>q-1.6 or k>H-2): S[(cx+a,cy+c,z+k)]=rib if rib and int((math.atan2(c,a)/tau+1.0)*24)%3==0 else b
    for a,c in cellround(R+1): S[(cx+a,cy+c,z-1)]=fin
    for k in range(H+1,H+3+(R>4)*2): S[(cx,cy,z+k)]=fin
def archop(x,z,hw,h):
    """True inside a pointed arch of half width hw and height h"""
    if abs(x)>hw or z<0: return False
    sp=h-hw*1.15
    if z<=sp: return True
    u=(z-sp)/(hw*1.15); return abs(x)<=hw*(1-u**1.7)
# ---- 1. the tower prison
JR=6.0
CHUNK=lambda x,y:math.hypot(x,y+.5)<2.45
def chunk32(W,r,grow=False):
    for x in range(-3,4):
        for y in range(-4,4):
            if not CHUNK(x,y): continue
            d=math.hypot(x,y+.5); W[(x,y,-1)]='dscz' if d<1.3 else 'dslt' if (x+y)%2 else 'jbrk'
            if grow:
                for k in range(2,2+int((2.7-d)*1.3+r.random()*1.5)): W[(x,y,-k)]='jbrk' if r.random()<.6 else 'dsbr'
def bjail(w,hands_):
    W=w.W; r=random.Random(4); BR=('jbrk','jbrk','jbrk','jbrc','dsbr','jbrk')
    for x in range(-9,10):
        for y in range(-10,9):
            d=math.hypot(x,y+.5)
            if d<JR+1.6 and not CHUNK(x,y): W[(x,y,-1)]='jbrc' if r.random()<.2 else 'dslt' if (x+y)%2 else 'jbrk'
            if JR<=d<JR+1.5:
                for z in range(0,17):
                    if y>2 and abs(x)<=1 and 8<=z<=11: continue
                    W[(x,y,z)]='dscz' if z in(0,7,13) else r.choice(BR)
            elif JR-1.05<=d<JR and y<5.2 and False: pass
    for a in range(0,40):                                                 # stair that winds up along the wall
        th=rad(-150-a*7.2); q=JR-.72; x,y=int(round(q*cos(th))),int(round(q*sin(th)-.5)); z=a//3
        if z<8 and not(abs(x)<=2 and y>3): W[(x,y,z)]='dscz' if a%3 else 'dslt'
    for sg in(-1,1):
        for z in range(0,17): W[(sg*3,1,z)]='dscz' if z in(0,1,8,9) else 'dsbr'
        W[(sg*2,1,9)]=W[(sg*4,1,9)]='dscz'
    for x in(-1,0,1): W[(x,6,12)]='dscz'; W[(x,5,7)]='dscz'
    chunk32(W,r); emit(w,near=nof31); P=[]
    for i in range(5):                                                    # iron bars of the window
        P.append((({(0,0,z):'iron' for z in range(34)}),.12,TR(PX-1.2+.6*i,5.72,8.0))) if i!=2 else None
    [P.append((({(x,0,0):'iron' for x in range(-13,14)}),.12,TR(PX,5.72,z))) for z in(8.5,11.3)]
    for x,y,n in((-1.9,3.6,52),(2.2,4.1,62),(-4.3,.2,40),(4.4,-.6,46),(1.5,2.6,34),(-1.2,4.9,38)):
        P.append((chainS(n),.085,TR(PX+x,y,15.6-n*.085))); S={}; [S.__setitem__((a,0,b),'iron') for a,b in cellround(3) if math.hypot(a,b)>1.8]; P.append((S,.075,TR(PX+x,y,15.6-n*.085-.25)))
    for sg in(-1,1): S={}; [S.__setitem__((a,0,b),'chrome') for a,b in cellround(3) if math.hypot(a,b)>1.8]; P.append((S,.06,TR(PX+sg*2.45,1.5,3.0)))
    LN=[]
    for x,y,z in((-4.6,3.0,3.4),(4.6,3.0,4.6),(-5.2,-1.2,2.6),(5.2,-1.4,5.4)): P.append((lantS('soulL'),.06,TR(PX+x*.93,y*.93-.5,z))); LN.append(((PX+x*.92,y*.92-.55,z+.2),1.9))
    for x,y in((-1.9,2.2),(1.8,2.9),(-3.4,-1.6),(3.5,-2.1)): S={}; [put3(S,a,a+r.randint(0,2),b,b,0,0,'hay') for a in range(-5,5,2) for b in range(-4,4)]; P.append((S,.06,TR(PX+x,y,0)))
    multiw('jail',P,w,.03); halo(w,LN,'#58c8ff',.42); lightplane(PX,6.6,10.0,3.2,4.4,w.tin-1,w.tout+.02); o=halo(w,[((PX,6.2,10.0),6.5)],'#ffd080',.60,1.7,.03); o=halo(w,[((PX,1.4,.3),4.6)],'#ffc870',.22,1.7,.03)
    raybeam(w,[((PX,6.2,10.4),(PX,.2,0),2.7),((PX,6.2,10.4),(PX+.2,.3,0),1.5)],'#ffd890',.20); rework(wet(w,.004,-7,8,-8,7,.20,.86,'#eaf2ff',.03),w.tin,w.tout); rework(probe(w,.004,.5,0,7,7),w.tin,w.tout)
    tally(w,[(PX-1.95+.62*(i%2),5.96,2.35-.62*(i//2),.40) for i in range(4)]+[(PX+1.55+.62*(i%2),5.96,4.3-.62*(i//2),.40) for i in range(4)]); scratch(w,MARK,PX-.55,5.96,3.75,.118)
    orbs(w,('#ffe0a0','#ffd070'),70,(PX-1.6,PX+1.6,-1,5.4,.2,9),.024,.25,.10,6,.45,801,1.0,5,1.0)
    for x,y,z,c,e_ in((PX,4.4,8.6,'#ffd48a',520),(PX+.3,1.6,3.6,'#ffd9a0',150),(PX-2.2,-2.6,2.2,'#7ab0ff',62),(PX+2.6,-2.2,2.4,'#6aa0f0',50),(PX-4.2,2.6,3.6,'#58c8ff',80),(PX+4.3,2.7,4.8,'#58c8ff',80)): nospec(lamp(w,(x,y,z),c,e_,1.2))
# ---- 2. sunrise over the clouds
def bsky(w):
    W=w.W; r=random.Random(14); chunk32(W,r,True)
    for x,y,b in((-2,1,'daisy'),(2,1,'tulip'),(-2,-1,'daisy'),(1,2,'daisy'),(-1,2,'tulip'),(2,-1,'daisy')): W[(x,y,0)]=b
    emit(w,near=nof31); S={}
    for x,y,z,R in((-13,22,-1,5),(14,30,3,6),(-24,44,8,8),(26,52,-4,8),(7,62,13,7)):
        isle30(S,x,y,z,R,r,'grass','stone')
        for i in range(3): a=r.uniform(0,tau); cherryT(S,int(x+R*.45*cos(a)),int(y+R*.45*sin(a)),z+1,3,r,3,r.choice(('cherry_leaves','gold_leaves','cherry_leaves')))
        for k in range(1,18): S[(x-R+2,y-R+2,z-k)]='wfl' if False else 'packed_snow' if k%3 else 'ice'
    emit(w,S,1,(0,0,0),near=nof31,nm='isles'); P=[]
    for i in range(16):                                                   # broken pieces of the tower still drift away
        a,q=r.uniform(0,tau),r.uniform(9,24); B={}; [B.__setitem__((x,y,z),r.choice(('jbrk','jbrc','dsbr'))) for x in range(r.randint(1,3)) for y in range(r.randint(1,2)) for z in range(r.randint(1,3))]
        P.append((B,1.0,TR(PX+q*cos(a),q*sin(a)+8,r.uniform(-6,9))@RZ(r.random()*3)@RX(r.random()*2)))
    multiw('rubble',P,w); clouds(w,-13,70,'#fff0e4',.55,0,60,150,6); clouds(w,-19,60,'#ffd2c4',.45,0,60,170,9)
    puffs(w,[(PX+x,y,z,s_,i%6,.6) for i,(x,y,z,s_) in enumerate(((-7,9,-3.4,.30),(8,8,-4.6,.34),(-5,-7,-6.0,.34),(6,-6,-7.0,.36),(-12,16,1,.42),(13,18,5,.46),(-19,34,10,.7),(20,40,13,.8),(0,14,-7,.42),(-9,-1,-8,.36),(10,1,-9,.40)))],em=.30)
    raybeam(w,[((PX-14,60,34),(PX-4,4,-2),6),((PX+10,60,36),(PX+5,5,-2),5)],'#ffe4b0',.10); fall(w,('#ffffff','#ffe6c8'),150,(PX-6,PX+6,-3,9,-2,8),(.3,.1,.5),.10,.5,2.4,'petal',.6,811,1.6)
    for x,y,z,c,e_ in((PX-2.6,-2.6,2.6,'#ffe2c0',120),(PX+2.8,-1.6,2.2,'#ffd0c0',90)): nospec(lamp(w,(x,y,z),c,e_,1.2))
# ---- 3 and 4. one garden: first without colour, then with
GDTREE=((-6,6,4,4),(7,5,4,4),(-8,-1,4,4),(9,-1,4,4),(-4,13,5,5),(5,14,5,5),(-13,9,5,5),(14,10,5,5),(-11,20,6,5),(12,22,6,6),(0,24,6,6),(-19,17,6,5),(20,18,6,5),(-9,-8,4,4),(10,-9,4,4),(-20,30,7,6),(21,32,7,6))
def bgarden(w,col):
    W=w.W; r=random.Random(31); FL=('tulip','daisy','poppy','cornflower','tulip','lavender','poppy')
    for x in range(-28,30):
        for y in range(-20,42):
            d=max(abs(x)-8-3*nz(x,y,.08,1),y-17-4*nz(x,y,.07,2),-y-11); h=int(max(0,min(9,d*.42+1.4*nz(x,y,.15,3)))) if d>0 else 0; c2=math.hypot(x,y+.5)
            if 8<=y<=11 and abs(x)<=5 and (abs(x)<5 or 9<=y<=10): W[(x,y,-2)]='mhl' if col else 'pgrs'; continue
            b=('whpave' if (x+y)%2 else 'mhcarv') if c2<2.0 else ('quayb' if (x+y)%2 else 'quay') if abs(x)<=1 and -12<y<8 else 'stone_bricks' if 2.9<c2<3.9 and False else ('lawn' if (x*3+y*5)%7 else 'lawnb') if col else 'pgrs'
            if not col and b in('whpave','mhcarv','quayb','quay'): b='whpave' if (x+y)%2 else 'whst'
            for z in range(max(-2,h-3),h) if h else range(-2,0): W[(x,y,z)]=b if z==(h-1 if h else -1) else 'dirt' if col else 'stone'
            q=r.random(); dn=r.random()
            if b in('lawn','lawnb','pgrs') and c2>2.6:
                if col and q<(.66 if d<4 else .3): W[(x,y,h)]=FL[int((c2+2.5*nz(x,y,.2,9))/2.0)%7] if dn<.86 else 'tall_grass'
                elif not col and q<.10: W[(x,y,h)]='eyeb'
    for i_,(x,y,h,R) in enumerate(GDTREE): cherryT(W,x,y,0 if abs(x)<11 and y<16 and y>-6 else max(0,h-4),h,r,R,*(('cherry_leaves','cherry_log') if i_%4!=2 else ('azaf_leaves','dkbark')) if col else ('pale_leaves','plog'))
    emit(w,near=nof31); S={}
    for x in range(-13,14):                                               # round arch of roses behind the pool
        for z in range(0,27):
            q=math.hypot(x,z-13) if z>13 else abs(x)
            if 9.2<=q<=12.4: [S.__setitem__((x,y,z),(r.choice(('blos3','blos1','sblm','hedge','blos4','blos3')) if col else r.choice(('pmos','pmos','pale','stone_bricks','pgrs')))) for y in(0,1) if r.random()<.93]
            elif 8.2<=q<9.2: S[(x,0,z)]='gilt' if col else 'stone_bricks'
    emit(w,S,.5,(PX-.25,12.2,0),near=nof31,nm='rosearch'); MO=[]
    for x,y,h,R in GDTREE[:9]:                                            # long hanging strands
        for _ in range(12): a,q=r.uniform(0,tau),R*r.uniform(.4,.95); n=r.randint(5,17); MO.append(({(0,0,-k):(('blos1' if k%3 else 'sblm') if col else 'pmos') for k in range(n)},.11,TR(x+.5+q*cos(a),y+.5+q*sin(a),h+(0 if abs(x)<11 and y<16 and y>-6 else max(0,h-4))-.2)))
    multiw('strands',MO,w,.06); water(w,-.16,-5,6,8,12,'#58b8c8' if col else '#b4beba',.90,.03,.02,1,mir=.60); rework(wet(w,.004,-2,3,-12,8,.10,.66,'#fff4f6',.04),w.tin+.1,w.tout-.02) if col else None
    if col:
        rework(probe(w,-.16,.5,10,7,4),w.tin+.5,w.tout-.02); butterflies(w,(('#ff8ac0','#ffffff'),('#ffd24a','#ff7a3a'),('#8ad8ff','#f0fbff')),20,(PX-4,PX+4,-1.5,8,.5,4),.17,5,1.0,1.4); fall(w,('#ff8ab8','#ffd0e4','#ff5a94','#ffffff'),360,(PX-8,PX+8,.6,16,0,9),(.5,.05,-.8),.11,.5,2.4,'petal',.36,821,1.4); fall(w,('#ff8ab8','#ffd0e4'),70,(PX-4,PX+4,-5,-1.6,0,6),(.5,.05,-.8),.06,.3,2.2,'petal',.36,823,1.4)
        orbs(w,('#ffe070','#ffb0d8'),50,(PX-5,PX+5,-2,9,.2,5),.045,.5,.15,6,.5,825,1.0,5,1.2); raybeam(w,[((PX-9,18,17),(PX-2,2,0),3.0),((PX+10,20,18),(PX+3,3,0),2.8)],'#ffe8b8',.12)
    else: orbs(w,('#ffb060',),26,(PX-6,PX+6,0,12,.3,4),.035,.4,.10,6,.4,827,1.0,4,1.2); fall(w,('#e8ece8','#c8cec8'),120,(PX-7,PX+7,.6,12,0,8),(.15,.03,-.45),.075,.5,1.8,'petal',.12,829,1.4)
    for x,y,z,c,e_ in(((PX-2.6,-2.6,2.6,'#fff0dc',110),(PX+2.8,-1.8,2.3,'#ffd4e4',90),(PX,8,5,'#ffe0b0',260)) if col else ((PX-2.6,-2.6,2.6,'#eef4ff',90),(PX+2.8,-1.8,2.3,'#e8f0f4',70))): nospec(lamp(w,(x,y,z),c,e_,1.2))
def cage32(x,y,z,t0,t1,op,s_=.052,H=22,col=True):
    """a round birdcage of gold bars on a chain; z = its floor; op(t) = degrees the little door is open"""
    S={}; R=8; e=empty('cage'); e.location=(x,y,z)
    for a,b in cellround(R): S[(a,b,0)]='gilt' if math.hypot(a,b)>R-1.5 else 'giltcarv'
    A=[(round(R*cos(i/16*tau)),round(R*sin(i/16*tau)),i) for i in range(16)]
    for a,b,i in A:
        if i in(11,12,13): 
            for k in range(13,16): S[(a,b,k)]='gilt'
            continue
        for k in range(1,16): S[(a,b,k)]='gilt'
    for k in(6,15):
        for a,b in cellround(R):
            if math.hypot(a,b)>R-1.1 and not(k==6 and b<-5 and abs(a)<4): S[(a,b,k)]='gilt'
    for k in range(1,8):                                                  # rounded top
        q=R*math.sqrt(max(0,1-(k/7.6)**2))
        for i in range(8): S[(round(q*cos(i/8*tau)),round(q*sin(i/8*tau)),15+k)]='gilt'
    put3(S,-1,1,-1,1,22,23,'giltcarv'); S[(0,0,24)]='gilt'; kid(solo(S,s_,(-s_/2,-s_/2,0),.25,'cage',t0,t1),e); kid(solo(chainS(60),.05,(-.025,-.025,25*s_),.12,'cage',t0,t1),e)
    D={}; [D.__setitem__((a,0,k),'gilt') for a in range(0,7) for k in range(1,13) if a in(0,3,6) or k in(1,6,12)]; q=empty('cdoor'); q.parent=e; kid(solo(D,s_,(0,-s_/2,0),.25,'cage',t0,t1),q); anim(q,lambda t:((-3.2*s_,-7.4*s_,0),(0,0,-op(t))),t0,t1,True); return e
# ---- 5. night lake (the town under it is made by the song: the town set turned over)
def filmmat(nm,c,k,al):
    g=NTm(nm); mt,nt,mx=g; e_=[n for n in nt.nodes if n.type=='EMISSION'][0]; e_.inputs[0].default_value=(*lin(c)[:3],1); e_.inputs[1].default_value=k; n=nt.nodes.new; L=nt.links.new; lw=n('ShaderNodeLayerWeight'); lw.inputs[0].default_value=.5; mr=n('ShaderNodeMapRange'); mr.inputs[1].default_value=.55; mr.inputs[2].default_value=.985; mr.inputs[3].default_value=al; mr.inputs[4].default_value=.92; L(lw.outputs['Facing'],mr.inputs[0]); L(mr.outputs[0],mx.inputs[0]); return mt
def blake(w):
    r=random.Random(47); S={}
    for x in range(-90,92,2):                                             # dark hills at the far shore
        for y in range(52,100,2):
            d=min((y-52)*.5,30); h=int(max(0,min(24,d*.55+7*nz(x,y,.035,4)+3*nz(x,y,.12,6)+max(0,(abs(x)-26)*.20))))
            for z in range(max(0,h-5),h): S[(x//2,y//2,z//2)]='dkgrass' if z>h-3 else 'jbrk'
    emit(w,S,2,(0,0,-1),near=nof31,nm='hills'); o=rawmesh('film',[(-60,-14,0),(62,-14,0),(62,60,0),(-60,60,0)],[(0,1,2,3)],filmmat('film32','#16357a',.55,.10)); o.visible_shadow=False; on(o,w)
    P=[]; HL=[]; LP=[]; LO=[]
    for i in range(30):
        a,b=r.uniform(-9,9),r.uniform(1.8,22)
        if abs(a)<1.7 and b<4: continue
        L_={}; [L_.__setitem__((x,y,0),'lotc') for x,y in cellround(4)]; [L_.__setitem__((round(3*cos(k/8*tau)),round(3*sin(k/8*tau)),1),'lota') for k in range(8)]; [L_.__setitem__((round(3*cos(k/8*tau+.4)),round(3*sin(k/8*tau+.4)),2),'lotb') for k in range(8)]; put3(L_,-1,0,-1,0,1,3,'waxglow'); P.append((L_,.075,TR(PX+a,b,.0)@RZ(r.random()*3))); HL.append(((PX+a,b-.1,.28),1.9))
    for _ in range(70): a,b=r.uniform(-10,10),r.uniform(-3,18); LP.append(((PX+a,b,.012),(r.uniform(.3,.62),)*2+(.03,))) if abs(a)>1.9 else None
    on(ns(cubes(LP,plainmat('lpd32','#2f7a6a',.18),None,'lpd')),w)
    for sg in(-1,1):                                                      # reeds near the lens, stepping stones
        for i in range(16): x,y=PX+sg*r.uniform(2.6,5.2),r.uniform(-3.4,1.5); P.append(({(0,0,k):('hedge' if k<r.randint(9,13) else 'mahog') for k in range(r.randint(12,19))},.075,TR(x,y,0)))
    multiw('lotus',P,w,.08); halo(w,HL,'#ff9ac8',.42,1.8); orbs(w,('#8ad8ff','#ffe0a0'),70,(PX-6,PX+6,-2,12,.2,5),.040,.6,.12,6,.55,831,1.0,5,1.2); glints(w,90,(PX-14,PX+14,2,40),.03,'#dfe8ff',.14,5,833)
    for x,y,z,c,e_ in((PX-2.4,-2.6,2.6,'#b8ccff',110),(PX+2.6,-2.0,2.4,'#c8d4ff',90),(PX,-1.6,-1.4,'#ffc070',60)): nospec(lamp(w,(x,y,z),c,e_,1.2))
# ---- 6. the old town
def haveli32(S,sg,x0,y0,n,h,r,wall,seed=0):
    """a house front of .5 m cells along y, facing the street. sg: -1 left (faces +x), 1 right"""
    D=('dor1','dor2','dor3','dor4','bluedoor'); X=lambda d:x0+sg*(-d)     # d = cells out into the street
    for j in range(n):
        y=y0+j
        for z in range(h):
            b='lkhB' if z<2 else 'ochB' if z in(8,h-1) else wall; S[(X(0),y,z)]=b
            if z in(8,h-1): S[(X(1),y,z)]='ochB' if z==8 else ('ksD' if j%2 else 'ochB')
        if j%2==0: S[(X(0),y,h)]=S[(X(0),y,h+1)]='ochB'
        elif True: S[(X(0),y,h)]='lkhA'
    k=2
    while k+6<=n:
        y=y0+k; q=(k//7+seed)%3
        if q==0:                                                          # door under a pointed arch of tiles
            c=D[(k+seed)%5]
            for a in range(-3,4):
                for z in range(0,8):
                    if archop(a,z,2,6): S[(X(0),y+2+a,z)]=c
                    elif archop(a,z,3,7.4): S[(X(1),y+2+a,z)]='ksA' if (a+z)%2 else 'ksB'
        else:
            for a in range(-2,3):
                for z in range(2,8):
                    if archop(a,z-3,1,4): S[(X(0),y+2+a,z)]='warmwin'
                    elif archop(a,z-3,2,5.4) and z>2: S[(X(1),y+2+a,z)]='waln' if z>3 else 'ochB'
        if q!=2:                                                          # wooden bay on the first floor
            for a in range(-2,3):
                for d in(1,2,3): S[(X(d),y+2+a,9)]='walnd'; S[(X(d),y+2+a,15)]='ksB' if d<3 else 'waln'
                S[(X(3),y+2+a,10)]='sandjali'; S[(X(3),y+2+a,11)]='waln' if a in(-2,2) else 'warmwin'; S[(X(3),y+2+a,12)]=S[(X(3),y+2+a,13)]='waln' if a in(-2,0,2) else 'warmwin'; S[(X(3),y+2+a,14)]='waln'; S[(X(4),y+2+a,15)]='ksD'
            for d in(1,2): 
                for z in range(10,15): S[(X(d),y+0,z)]=S[(X(d),y+4,z)]='waln'
            for a in range(-1,2): S[(X(1),y+2+a,16)]=S[(X(2),y+2+a,16)]='ksB'
            for d in(1,2): S[(X(d),y+2,8)]=S[(X(1),y+2,7)]='waln'
        else:
            for a in range(-1,2):
                for z in range(10,15): S[(X(0),y+2+a,z)]='dor3' if a==0 and False else 'warmwin' if archop(a,z-10,1,4) else 'waln'
        k+=7
def btown(w):
    r=random.Random(61); S={}
    for sg in(-1,1):
        haveli32(S,sg,sg*9,-14,14,17,r,'ochr',0 if sg<0 else 1); haveli32(S,sg,sg*9,0,14,20,r,'lkhA' if sg<0 else 'ochr',1 if sg<0 else 2); haveli32(S,sg,sg*10,14,11,16,r,'ochr' if sg<0 else 'lkhA',2 if sg<0 else 0)
    GY=20                                                                 # the gate: tiles, pointed arch, two towers with domes
    for x in range(-11,12):
        for z in range(0,24):
            if archop(x,z,5,13): continue
            e_=archop(x,z,6.2,14.8); b='ksB' if e_ and (x+z)%2 else 'ksA' if e_ else 'ksD' if z in(15,22) or x in(-7,7) and z<16 else 'lkhA' if z<2 else ('ksC' if (x+z)%4 else 'ksB') if z<15 else ('ksA' if False else 'nightst') if z<22 else 'ochB'
            for y in range(3): S[(x,GY+y,z)]=b if y==0 else 'lkhA'
            if e_ or z in(15,22): S[(x,GY-1,z)]=b
        if x%2==0: S[(x,GY,24)]='ochB'; S[(x,GY,25)]='ksB'
    for x in(-11,11):
        for a,b in cellround(2):
            for z in range(0,28): S[(x+a,GY+1+b,z)]='ksB' if z in(6,7,16,17,26) else 'ochB' if z in(5,8,15,18,25,27) else 'lkhA' if (a+b)%2 else 'ochr'
        onion32(S,x,GY+1,29,3,'ksB','ksC')
    for x in range(-6,7,3): onion32(S,x,GY+1,25,1,'ksB','ksC',H=2)
    emit(w,S,.5,(PX-.25,-1.0,0),near=nof31,nm='town'); P=[]; T2_={}
    for x,y,h,R in((-15,62,40,4),(17,72,48,5),(-30,84,34,5),(34,90,38,5)): [T2_.__setitem__((x+a,y+b,z),'ochB' if z%9==0 else 'ksB' if z%9==1 else 'lkhA') for a,b in cellround(R-1) for z in range(h)]; onion32(T2_,x,y,h+1,R,'ksB','ksC')
    emit(w,T2_,.5,(PX-.25,-1.0,0),near=nof31,nm='mins')
    for sg in(-1,1):                                                      # pots, a charpai, sacks of colour, plants
        for i,(y,c) in enumerate(((-2.4,'terracotta'),(-1.9,'ksA'),(1.2,'terracotta'),(2.0,'ksB'),(5.2,'terracotta'),(5.9,'ochr'))):
            Q={}; [Q.__setitem__((a,b,z),c) for z,q in enumerate((2,3,3.6,3.6,3,2,1.6,2.4)) for a,b in cellround(q)]; P.append((Q,.062,TR(PX+sg*(3.62-.12*(i%2)),y,0)))
            if i%2==0: ball30(Q,0,0,11,3.4,('hedge','lime_leaves' if False else 'hedge','blos3'),r)
        for i,(c) in enumerate(('mari','curt','ksA','sunf')): Q={}; [Q.__setitem__((a,b,z),'bask' if z<4 else c) for z,q in enumerate((3,3.4,3.6,3.6,3.2,2.4,1.2)) for a,b in cellround(q)]; P.append((Q,.07,TR(PX+sg*(3.3+.05*(i%2)),6.9+.62*i,0)))
    multiw('bits',P,w,.05)
    for x,y,z,c,e_ in((PX-2.6,-2.6,2.6,'#ffe0b0',150),(PX+2.8,-2.0,2.4,'#ffd8a0',130),(PX,5,4.2,'#ffc878',420),(PX-3,1.5,3.2,'#ffb868',170),(PX+3,2.6,3.6,'#ffb868',170)): lamp(w,(x,y,z),c,e_,1.2).data.specular_factor=0
    return (PX,-1.0+(GY-1)*.5-.10,-0+18.5*.5+.0)                          # middle of the dark blue sign over the arch
def btownfloor(w):
    W=w.W; S={}
    for x in range(-10,11):
        for y in range(-26,60): S[(x,y,-1)]=('lkhB' if (x+y//2)%2 else 'lkhA') if abs(x)<=5 else 'ochB' if abs(x)==6 else 'lkhB'
        for y in range(60,170,2): pass
    for x in range(-3,4):
        for y in range(-3,5): S[(x,y+2,-1)]='ksB' if abs(x)+abs(y-1)==4 else 'ksA' if abs(x)+abs(y-1)<4 and (x+y)%2 else 'ksC' if abs(x)+abs(y-1)<4 else S[(x,y+2,-1)]
    emit(w,S,.5,(PX-.25,-1.0,0),near=nof31,nm='tfloor')
def btownair(w,kites,t6):
    """what flies and glows: kites, flags of paper, dust, pigeons, sun beams"""
    r=random.Random(63); C5=('#ff4a3a','#ffc82a','#2aa8e0','#3ac070','#ff6ab0','#ffffff')
    for i,(ya,za,yb,zb) in enumerate(((.5,7.8,3.0,8.2),(3.4,10.2,5.4,10.0),(-2.6,7.6,-.4,8.2))): garland(w,(PX-4.3,ya,za),(PX+4.3,yb,zb),1.0,C5,.17,30)
    garland(w,(PX-4.2,-1.0,5.9),(PX+4.2,-1.6,6.1),.8,('#ffd070','#ffb040'),.09,26,'#ffb850')
    orbs(w,('#ffe0a0','#ffc870'),60,(PX-3.6,PX+3.6,-3,8,.2,6),.028,.5,.15,6,.45,841,1.0,5,1.2); fall(w,('#ff5a3a','#ffc83a','#ff8ac0'),190,(PX-4,PX+4,-1.2,9,0,9),(.4,-.1,-.9),.075,.5,2.4,'petal',.45,843,1.4)
    raybeam(w,[((PX-5,16,20),(PX-1.6,1,0),2.6),((PX+6,18,20),(PX+2.2,2,0),2.2)],'#ffdc98',.13); rework(wet(w,.004,-4,5,-12,28,.10,.74,'#fff0d8',.05),w.tin,w.tout); rework(probe(w,.004,.5,2,6,9),w.tin,w.tout)
    puffs(w,[(PX-9,60,34,.8,1,.8),(PX+14,74,46,1.0,3,.7),(PX+2,90,64,1.2,2,.6),(PX-20,80,60,1.1,4,.7)],em=.35)
    for i,(x,y,z,s_,a,b) in enumerate(kites):
        e=empty('kite'); K={}; R=8
        for p in range(-R,R+1):
            for q in range(-R,R+1):
                if abs(p)+abs(q)<=R: K[(p,0,q)]='gilt' if abs(p)+abs(q)==R else (a if (p*q>=0) else b) if abs(p)>0 and abs(q)>0 else 'waln'
        for q in range(1,5): [K.__setitem__((p,0,-R-q),b if q%2 else a) for p in range(-q,q+1)]
        kid(noshadow(solo(K,s_,(-s_/2,-s_/2,0),.32,'kite',w.tin,w.tout)),e); ph=i*1.3
        anim(e,lambda t,x=x,y=y,z=z,ph=ph:((x+.9*sin(t*1.5+ph),y+.5*cos(t*1.2+ph),z+.7*sin(t*1.9+ph)),(18+8*sin(t*2+ph),16*sin(t*1.5+ph),20*sin(t*1.7+ph))),w.tin,w.tout,True)
        ln=[(x+(PX+(1 if x>PX else -1)*4-x)*u,y+(y*.4+2-y)*u,z-s_*9+(8-z+s_*9)*u-1.4*u*(1-u)) for u in[k/24 for k in range(25)]]; on(ns(cubes([(p,(.018,.018,.10)) for p in ln],plainmat('kln','#fff4e0',.6),None,'kln')),w)
    for i in range(9): flyer(lambda t,i=i:(PX-13+8*(t-w.tin)+1.3*(i%3),9+3*sin(i*2)+(i//3)*2.4,13+.9*(i%4)+.5*sin(t*3+i)),w.tin,w.tout,.055,'white','puffc',4.2,i*.8,em=.3)
def bigkite(tc,c1,c2,t0,edge='gilt'):
    """a kite that falls out of the sky straight onto the lens and hides the change at tc"""
    e=empty('bkite'); R=16; K={}; cell=.075
    for p in range(-R,R+1):
        for q in range(-R,R+1):
            if abs(p)+abs(q)<=R+7: K[(p,0,q)]=edge if abs(p)+abs(q)>R+5 else ('waln' if p==0 or q==0 else c1 if p*q>0 else c2)
    kid(noshadow(solo(K,cell,(-cell/2,-cell/2,0),.35,'bkite',t0,tc+.10)),e)
    def pos(t):
        u=min(1,(t-t0)/(tc-t0)); v=min(1,max(0,(t-tc)/.10)); return ((.9*(1-u)**1.2*cos(u*5),2.6*(1-u)**1.4+1.9*v*v,.78+11*(1-u)**2.0),(1-u)*70*sin(u*7+1),1.0)
    def fn(t): p,a,_=pos(t); return (p,a,1.0)
    for f2 in range(int(t0*60)-1,int((tc+.10)*60)+2):
        t=f2/60; p,a,_=pos(t); A,R_3,l=campose(t); M=TR(*A)@R_3.to_4x4()@TR(p[0],p[1],-p[2])@Matrix.Rotation(rad(a),4,'Z')@RX(-pi/2); e.location=M.translation; q=M.to_euler(); e.rotation_euler=q; e.keyframe_insert('location',frame=f2/2); e.keyframe_insert('rotation_euler',frame=f2/2)
    return e
# ---- 7. the night dance yard
RING32=3.35                                                           # ring of lamps, the same here and among the stars
def dhol32(s1='mahog'):
    S={}
    for y in range(-9,10):
        q=5.2+1.2*(1-(y/9)**2)
        for a,b in cellround(q):
            if math.hypot(a,b)>q-1.4 or abs(y)==9: S[(a,y,b+7)]='ivory' if abs(y)==9 and math.hypot(a,b)<q-1.2 else 'gilt' if abs(y)>=8 else 'curt' if (int(math.atan2(b,a)/tau*16)+y)%5==0 else s1
    return S
def bdham(w):
    r=random.Random(71); S={}; R=19
    for x in range(-34,35):
        for y in range(-34,35):
            d=math.hypot(x,y); th=math.atan2(y,x)/tau; k=(th*12)%1; q=abs(k-.5)*2; k2=(th*24)%1; q2=abs(k2-.5)*2
            b='dhfC' if d<1.4 or abs(d-(3.0+1.7*q))<.55 or abs(d-(8.6+2.6*q2))<.65 or abs(d-R)<.8 else 'dhfA' if d<3+1.7*q else 'dhfB' if d<8.6+2.6*q2 else 'dhfA' if d<13 else 'dhfC' if abs(d-13.5)<.5 else 'dhfB' if (x+y)%2 else 'dhfA'
            S[(x,y,-1)]=b
    AR=24
    for i in range(20):                                                   # arches round the yard
        t_=i/20*tau+tau/40; cx,cy_=AR*cos(t_),AR*sin(t_)
        if cy_<-9: continue
        for z in range(0,15): [S.__setitem__((cell2(cx+a),cell2(cy_+b),z),'gilt' if z in(1,13) else 'burgst' if False else 'dhfA' if z in(0,14) else 'lkhB') for a,b in cellround(1.2)]
        for j in range(0,15):
            t2=t_+j/14*tau/20; u=j/14*2-1; z0=13+int(5*(1-abs(u)**1.6)); x_,y_=cell2(AR*cos(t2)),cell2(AR*sin(t2))
            for z in range(z0,22): S[(x_,y_,z)]='dhfC' if z==z0 else 'gilt' if z in(20,) else 'lkhB' if z%2 else 'dhfA'
            if j%2: S[(x_,y_,22)]='gilt'
            for z in range(0,z0): S.setdefault((cell2((AR+4)*cos(t2)),cell2((AR+4)*sin(t2)),z),'warmwin' if z in(4,5,6,7) and j in(5,6,7,8,9) else 'burgfl')
    for x,y,Rr in((-22,40,7),(0,52,10),(24,42,7)): 
        for a,b in cellround(Rr): [S.__setitem__((x+a,y+b,z),'gilt' if z in(22,28) else 'lkhB') for z in range(18,30) if math.hypot(a,b)>Rr-1.6]
        onion32(S,x,y,31,Rr,'dhfA','gilt')
    emit(w,S,.5,(PX-.25,-.25,0),near=nof31,nm='yard'); P=[]; TG=[]; HL=[]
    for i in range(24): t_=(i+.5)/24*tau; P.append(({(a,b,0):'gilt' for a,b in cellround(2)}|{(a,b,1):'brass' for a,b in cellround(2) if math.hypot(a,b)>1},.055,TR(PX+RING32*cos(t_),RING32*sin(t_),0)))
    for sg in(-1,1):
        for x,y in((2.9,3.6),(4.9,1.5)): Q=dhol32('mahog' if x<4 else 'burgst'); P.append((Q,.115 if x<4 else .135,TR(PX+sg*x,y,0)@RZ(sg*.55)))
        for x,y in((2.2,5.4),(5.6,4.0),(6.4,.2)):
            B={}; [B.__setitem__((a,b,z),'iron' if z<9 else 'gilt') for z in range(12) for a,b in cellround(.8 if z<8 else 1.6+(z-8)*.8)]; P.append((B,.09,TR(PX+sg*x,y,0))); TG.append(((PX+sg*x,y,1.02),.95,.17)); HL.append(((PX+sg*x,y,1.5),3.4))
    multiw('dhols',P,w,.06); tongues(w,TG,7); halo(w,HL,'#ff8a30',.42); 
    CR=[]
    for ri,(q,n) in enumerate(((4.9,20),(5.6,24),(6.3,28),(7.1,32),(7.9,36))):
        for i in range(n):
            t_=(i+.5*(ri%2))/n*tau; x,y=q*cos(t_),q*sin(t_)
            if y<-2.6 and abs(x)<3.4: continue
            CR.append((PX+x,y,0,math.degrees(math.atan2(-x,y))))
    fans(w,CR,('#c81e2a','#f0a020','#1c9a6a','#e8407a','#f4e8d0','#6a2a9a'),.42,11,True,.12,1.62)
    for i,(x,y,z,a,c) in enumerate(((-3.6,6.6,5.6,pi*.96,('#d8202c','#ffc83a','#d8202c')),(3.8,6.8,6.2,.08,('#1c9a5a','#ffffff','#1c9a5a')),(-6.0,3.2,4.9,pi*.9,('#ffb020','#d8202c','#ffb020')),(6.2,3.6,5.2,.2,('#ffb020','#1c9a5a','#ffb020')))): flag32(w,PX+x,y,z,2.6,1.0,c,i*1.4,a); on(ns(cubes([((PX+x,y,z/2+.4),(.09,.09,z+1.2)),((PX+x,y,z+1.05),(.2,.2,.2))],metal('fpole','#d8a848',.3,.15),None,'fpole')),w)
    for i in range(10): a=i/10*tau; garland(w,(PX,0.0,8.6),(PX+11.4*cos(a),11.4*sin(a),7.4),1.3,('#ffd070','#ff9a40','#ff5a50'),.12,34,'#ffb050')
    fall(w,('#ff5a28','#ffb040','#ffe0a0'),330,(PX-8,PX+8,-3,9,.1,9),(.3,.1,1.5),.050,.6,4,'box',1.9,851,1.5); fall(w,('#e0203a','#ffb02a'),220,(PX-7,PX+7,-.5,9,0,9),(.3,.1,-1.0),.09,.5,2.6,'petal',.5,853,1.5)
    rework(wet(w,.004,-9,10,-9,10,.20,.88,'#ffe8d8',.03),w.tin,w.tout); rework(probe(w,.004,.5,1,9,9),w.tin,w.tout)
    for x,y,z,c,e_ in((PX-3,-2.8,3,'#ffc890',190),(PX+3,-2.2,3,'#ff9a60',170),(PX,5,4,'#ff7a30',420),(PX-6,2,3.4,'#ff5a28',260),(PX+6,2,3.4,'#ff5a28',260),(PX,.4,7.4,'#ffd8a0',240)): nospec(lamp(w,(x,y,z),c,e_,1.4))
def ringlamps(w,t0,t1,fl=lambda t:0):
    """the ring of small flames that stays when every other light goes out"""
    e=empty('rlamps'); P_=[]; HL=[]
    for i in range(24): t_=(i+.5)/24*tau; P_.append(((RING32*cos(t_),RING32*sin(t_),.20),(.075,.075,.15))); 
    o=ns(cubes(P_,plainmat('rflame','#ffd070',6,fog=False),None,'rlamps')); o.parent=e; show(o,t0,t1); q=halo(w,[((PX+p[0][0],p[0][1],.22),1.35) for p in P_],'#ffa040',.62); q.animation_data_clear(); show(q,t0,t1); e.location=(PX,0,0); return e
# ---- 8. the mirror among the stars
def bstars(w):
    r=random.Random(83); S={}
    for x in range(-8,9):
        for y in range(-8,9):
            d=math.hypot(x,y)
            if d<8.2: S[(x,y,-1)]='stfB' if d>7.0 or abs(d-3.0)<.5 else 'stfA'
            if d<8.0: [S.__setitem__((x,y,-k),'obsid' if r.random()<.7 else 'crim' if False else 'nightst') for k in range(2,2+int((8.4-d)*1.1+r.random()*2))]
    emit(w,S,.5,(PX-.25,-.25,0),near=nof31,nm='disc'); stars(w,1500,(PX,0,0),120,190,.62,85,3.2); stars(w,260,(PX,0,0),60,110,.42,86,4.2)
    halo(w,[((PX-70,150,52),110),((PX-20,160,-34),90)],'#7a3af0',.30,1.6,.05); halo(w,[((PX+72,150,24),110),((PX+20,150,80),90)],'#2a6ae8',.28,1.6,.05); halo(w,[((PX+30,-10,-120),130),((PX-40,20,-130),110)],'#8a3ae0',.30,1.6,.05); halo(w,[((PX+46,150,-24),70)],'#ff5aa8',.22,1.6,.05)
    G=[]
    for i in range(520):                                                  # a river of stars behind and below
        u=i/520; a=u*tau*1.6; q=34+34*u+r.gauss(0,3); G.append(((PX+q*cos(a),60+q*sin(a)*.5+r.gauss(0,4),-26+52*u+q*.45*sin(a+.6)+r.gauss(0,2.4)),(r.choice((.16,.24,.36)),)*3))
    on(ns(cubes(G[::2],plainmat('gal1','#ffe0b8',3.2,fog=False),None,'gal')),w); on(ns(cubes(G[1::2],plainmat('gal2','#a8b8ff',3.2,fog=False),None,'gal')),w)
    ringfloat=[]; 
    for i in range(34): a,q=r.uniform(0,tau),r.uniform(5.2,12); z=r.uniform(-2.5,6); ringfloat.append((PX+q*cos(a),q*sin(a)+2,z)) if not(q*sin(a)+2<0 and abs(q*cos(a))<4) else None
    diyas(w,ringfloat,.045,.22,87); halo(w,[((x,y,z+.2),1.3) for x,y,z in ringfloat],'#ffb050',.40)
    fall(w,('#ffffff','#dfe6ff','#ffe6c8'),260,(PX-6,PX+6,-1.4,8,-3,9),(.1,.05,.55),.060,.5,2.4,'petal',.9,861,1.4); orbs(w,('#ffffff','#ffd890'),60,(PX-5,PX+5,-2,7,-1,6),.040,.5,.25,6,.55,863,1.0,5,1.2)
    rework(wet(w,.004,-4,5,-4,4.5,.30,.95,'#f0f4ff',.02),w.tin,w.tout); rework(probe(w,.004,.5,0,4.6,4.6),w.tin,w.tout); shootstars(w,[]) if False else None
    for x,y,z,c,e_ in((PX-2.6,-2.6,2.6,'#fff0e0',105),(PX+2.6,-2.2,2.4,'#dfe4ff',95),(PX,2.6,3.4,'#a0b0ff',160)): nospec(lamp(w,(x,y,z),c,e_,1.3))
# ---- 9, 10, 11. the road through three lands
RW=5                                                                  # half width of the road in .5 m cells
SHY=33.0                                                              # where the shrine stands
def broad32(w,fn,t1):
    """the road builds itself: fn(centre) = seconds after the start of w"""
    S={}
    for x in range(-RW,RW+1):
        for y in range(-60,int((SHY-3.4)*2)):
            X=abs(x); k=(y%12); S[(x,y,-1)]='rdsB' if X==RW else 'ksB' if X+abs(k-6)==3 else 'ksA' if X+abs(k-6)<3 and (x+k)%2 else 'ksC' if X+abs(k-6)<3 else 'rdsA'; S[(x,y,-2)]='rdsB' if X==RW else 'ochB'
    for y in range(-54,int((SHY-4)*2),9):
        for x in(-RW-1,RW+1): put3(S,x,x,y,y,-2,1,'rdsB'); S[(x,y,2)]='waxglow'; S[(x,y,3)]='gilt'
    return grown(w,S,.5,(PX-.25,0,0),w.tin,fn,t1,0,'road32')
def bland(w,kind):
    """one land beside the road: gold (wheat), snow (peaks) or rose (blossom)"""
    W=w.W; r=random.Random({'gold':91,'snow':92,'rose':93}[kind]); top={'gold':'grass','snow':'packed_snow','rose':'lawnb'}[kind]
    for x in range(-34,36):
        for y in range(-52,60):
            X=abs(x); 
            if X<=2: W[(x,y,-1)]='path' if kind!='snow' else 'packed_snow'; continue
            d=X-10; h=int(max(0,min(18 if kind=='snow' else 9,d*(.80 if kind=='snow' else .30)+(5.5 if kind=='snow' else 2.0)*nz(x,y,.11,5)))) if d>0 else 0
            for z in range(max(-1,h-3),h) if h else range(-1,0): W[(x,y,z)]=(top if kind!='snow' or h<9 or z==h-1 else 'stone') if z>=h-1 else 'dirt' if kind!='snow' else 'stone'
            if X>=4 and h<7:
                if kind=='gold' and r.random()<.86: W[(x,y,h)]='wheat' if r.random()<.94 else 'poppy'
                if kind=='rose' and r.random()<.66: W[(x,y,h)]=('lavender','tulip','lavender','daisy')[int(abs(4*nz(x,y,.16,8)))%4]
    TR_={'gold':(('gold_leaves','oak_log'),16),'snow':(('spruce_leaves','spruce_log'),22),'rose':(('cherry_leaves','cherry_log'),26)}[kind]
    for i in range(TR_[1]):
        sg=-1 if i%2 else 1; x=sg*(r.randint(5,9 if i<14 else 20) if kind!='snow' else r.randint(10,14 if i<12 else 24)); y=-44+int(i*(96/TR_[1]))+r.randint(-2,2); h=max(0,int((abs(x)-10)*(.8 if kind=='snow' else .3)))
        if kind=='snow': tree(W,x,y,h,'spruce',r.randint(6,9),r,True)
        else: cherryT(W,x,y,h,r.choice((4,5,5)),r,r.choice((3,4,4)),*TR_[0])
    emit(w,None,1,(0,0,-.30),near=nof31)
    if kind=='gold': fall(w,('#ffe08a','#ffc040','#fff4c8'),260,(PX-9,PX+9,-14,14,0,7),(1.0,-.6,-.4),.080,.5,3,'petal',.6,871,1.4); halo(w,[((PX,-46,9),52)],'#ffc060',.42,1.6,.05); [flyer(lambda t,i=i:(PX-10+9*(t-w.tin)+i*1.1,-10-i*1.3+4*(t-w.tin),6.5+.6*(i%3)+.4*sin(t*4+i)),w.tin,w.tout+.3,.07,'white','ivory',3.6,i*.8,em=.4) for i in range(5)]
    if kind=='snow': fall(w,('#ffffff','#e4f2ff'),520,(PX-9,PX+9,-9,18,0,8),(-1.2,-.8,-2.0),.060,.5,2,'box',.7,873,1.3)
    if kind=='rose': fall(w,('#ff9ac8','#ffd4e6','#ffffff'),520,(PX-9,PX+9,-4,26,0,8),(-.9,-.8,-1.2),.095,.5,3,'petal',.45,875,1.3)
# ---- 12. the shrine of lights
def bshrine(w):
    r=random.Random(97); W=w.W; S={}
    for x in range(-44,46):
        for y in range(-24,78):
            X=abs(x); pool=4<=X<=8 and y<SHY-6
            if X<=2 and y<SHY-3: W[(x,y,-1)]='path'; continue
            if pool: W[(x,y,-3)]='nightfl'; continue
            d=max(X-17,y-52); h=int(max(0,min(16,d*.5+3*nz(x,y,.09,4)))) if d>0 else 0
            for z in range(max(-1,h-3),h) if h else range(-1,0): W[(x,y,z)]=('mhcarv' if X in(3,9) and y<SHY-5 else 'whpave' if X<=12 and y>SHY-7 else 'dkgrass' if h else 'lawn') if z>=h-1 else 'dirt'
            if X>9 and h<6 and y<SHY-7 and r.random()<.22: W[(x,y,h)]=r.choice(('daisy','tulip','daisy','tall_grass'))
    for x,y,h,R in((-13,8,5,4),(14,9,5,4),(-14,19,5,5),(15,20,5,5),(-18,31,6,6),(19,32,6,6)): cherryT(W,x,y,0,h,r,R,'cherry_leaves' if y!=9 and y!=19 else 'azaf_leaves','dkbark')
    emit(w,None,1,(0,0,-.30),near=nof31); Y0=int(SHY*2)
    for k in range(6):                                                    # steps
        for x in range(-22+k,23-k):
            for y in range(Y0-6+k,Y0+1): S[(x,y,k-1)]='wshr' if k<5 else 'wshc'
    z0=5; HX=18; HZ=19
    for x in range(-HX,HX+1):
        for z in range(0,HZ+1):
            if archop(x,z,5,13): continue
            e_=archop(x,z,6.3,15); sm_=any(archop(x-c,z-1,2.2,7) for c in(-13,13)); se=any(archop(x-c,z-1,3.2,8.6) for c in(-13,13)); up_=any(archop(x-c,z-11,1.4,4.4) for c in(-15,-11,11,15))
            b='gilt' if e_ and abs(x)>0 and (x+z)%3 else 'ksB' if e_ else 'waxglow' if sm_ and (x+z)%3==0 else 'mhjalil' if sm_ else 'gilt' if se else 'mhjalil' if up_ else 'wshc' if z in(0,10,HZ-1) or abs(x) in(HX,7) else 'gilt' if z==HZ else 'inlay' if z==HZ-2 else 'wshr'
            S[(x,Y0,z0+z)]=b; S[(x,Y0+1,z0+z)]='wshr'
            if e_ or se or z in(0,10,HZ): S[(x,Y0-1,z0+z)]=b if b!='wshr' else 'wshc'
        if x%2==0: S[(x,Y0,z0+HZ+1)]='wshc'; S[(x,Y0,z0+HZ+2)]='gilt'
    for x in range(-HX,HX+1):
        for y in range(Y0+2,Y0+30,1): S[(x,y,z0+HZ)]='wshr'
    for a,b in cellround(12):                                             # drum and big dome
        if math.hypot(a,b)>10.6: [S.__setitem__((a,Y0+15+b,z0+HZ+k),'gilt' if k in(1,9) else 'mhjalil' if k in(4,5,6) and int(math.atan2(b,a)/tau*48)%3 else 'wshr') for k in range(1,10)]
    onion32(S,0,Y0+15,z0+HZ+11,12,'grdm','gilt')
    for x in(-15,15):
        for a,b in cellround(3): [S.__setitem__((x+a,Y0+4+b,z0+HZ+k),'gilt' if k in(1,6) else 'wshr' if (abs(a)+abs(b))%2 else 'mhjalil') for k in range(1,7) if math.hypot(a,b)>1.8]
        onion32(S,x,Y0+4,z0+HZ+8,4,'grdm','gilt')
    for x in(-24,24):                                                     # tall slim towers
        for z in range(0,52):
            for a,b in cellround(2 if z<34 else 1.5): S[(x+a,Y0+2+b,z)]='gilt' if z in(12,13,24,25,35) else 'wshc' if z in(11,23,34) else 'wshr'
            if z in(24,35): [S.__setitem__((x+a,Y0+2+b,z),'wshc') for a,b in cellround(3.2)]
        onion32(S,x,Y0+2,53,2,'grdm','gilt')
    emit(w,S,.5,(PX-.25,0,-.3),near=nof31,nm='shrine'); lightplane(PX,SHY+.7,z0*.5-.3+3.4,6.4,7.4,w.tin+.24,99); DZ=z0*.5-.3
    water(w,-.42,-8,-3,-24,int(SHY)-6,'#0c2a5a',.95,.02,.015,1,mir=.72); water(w,-.42,4,9,-24,int(SHY)-6,'#0c2a5a',.95,.02,.015,1,mir=.72); rework(probe(w,-.42,.5,14,11,18),w.tin+.25,99)
    D_=[]
    for sg in(-1,1):
        for y in range(0,52): D_.append((PX+sg*3.35,y*.5,-.0)) if y%2==0 else None; D_.append((PX+sg*8.9,y*.5,-.0)) if y%2 else None
        for k in range(6):
            for x in range(3,11): D_.append((PX+sg*x*1.0,SHY-3.0+k*.5+.1,k*.5-.28))
        for x in range(1,17): D_.append((PX+sg*x*.55,SHY-.1,z0*.5-.3+HZ*.5+1.1))
    multi('dy32',[({(a,b,0):'terracotta' for a,b in cellround(1.6)},.06,TR(*p)) for p in D_],w,shadow=False); flames(w,[((p[0],p[1],p[2]+.08),.20) for p in D_],98,hk=.42); halo(w,[((p[0],p[1],p[2]+.2),1.1) for p in D_[::2]],'#ffa840',.34)
    halo(w,[((PX,SHY-1.6,DZ+3.4),13)],'#ffc060',.50,1.7,.03); halo(w,[((PX,SHY+7,24),34)],'#38e0b0',.16,1.7,.05); raybeam(w,[((PX,SHY+.4,DZ+4.5),(PX,SHY-13,.0),5.2)],'#ffd080',.20)
    G=[]
    for i in range(12):                                                   # strings of lights from the dome to the ground
        a=rad(-8-i*15); garland(w,(PX,SHY+4,20.5),(PX+19*cos(a),SHY+2+13*sin(a) if False else SHY+1.5+8*sin(a),6.6),1.6,('#ffd070','#fff0c0'),.12,40,'#ffc060') if i%2==0 else None
    fall(w,('#ffb050','#ffd890','#ff9040'),150,(PX-15,PX+15,2,46,.5,26),(.15,.05,.9),.36,.5,.4,'box',1.7,881,3.0); fall(w,('#ff9ac8','#ffffff','#ffd0e4'),420,(PX-9,PX+9,9,32,0,12),(.5,-.1,-.9),.11,.5,2.6,'petal',.5,883,1.5)
    stars(w,420,(PX,20,0),150,190,.55,99,2.6); orbs(w,('#ffe090','#ffffff'),70,(PX-6,PX+6,6,30,.2,7),.045,.5,.3,6,.5,885,1.0,5,1.3)
    for x,y,z,c,e_ in((PX,SHY-3.2,4.5,'#ffc070',900),(PX-7,SHY-3,5,'#ffcf90',420),(PX+7,SHY-3,5,'#ffcf90',420),(PX,SHY+2,16,'#9affd8',700),(PX-3,12.5,3.0,'#ffd8a8',150),(PX+3,13.0,3.0,'#ffd8b0',130),(PX-3,8,3,'#a8c0ff',120),(PX+3,17.5,3.4,'#ffc890',180)): nospec(lamp(w,(x,y,z),c,e_,1.4))
    return DZ
