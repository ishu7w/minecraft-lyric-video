# ================= detailed sets 3-8 for Chaar Kadam. Load after worlds10.py =================
def cellround(R): return [(a,b) for a in range(-int(R)-1,int(R)+2) for b in range(-int(R)-1,int(R)+2) if math.hypot(a,b)<=R]
def shroom(S,x,y,z,R,h,c,stem='ivory',dot='shine',seed=0):
    """big mushroom from half-size blocks: curved stem, wide cap with dots, glowing gills"""
    rr=random.Random(seed+x*7+y); sw=max(1,R//4)
    for k in range(h):
        dx=int(round(1.2*sin(k*.35+seed)))
        for a,b in cellround(sw+(.8 if k<2 else 0)): S[(x+a+dx,y+b,z+k)]=stem
    dx=int(round(1.2*sin((h-1)*.35+seed))); H=max(2,int(R*.72))
    for k in range(-1,H+1):
        q=R*math.sqrt(max(0,1-(max(0,k)/(H+.3))**2)) if k>=0 else R*1.02
        for a,b in cellround(q):
            d=math.hypot(a,b)
            if k==-1:
                if d>R-1.4: S[(x+dx+a,y+b,z+h+k)]=c
                elif (int(math.atan2(b,a)*8)+int(d))%2: S[(x+dx+a,y+b,z+h+k)]='ruinjalil' if c=='mushc' else 'wist2'
            elif d>q-1.7 or k>=H-1: S[(x+dx+a,y+b,z+h+k)]=dot if nz(x+a*1.1,y+b*1.1+k,.42,5)>.27 else c
    return (x+dx,y,z+h)
def oldtree(S,x,y,z,h,R,wood,leaf,r,roots=6,vines=None):
    """a very old tree: twisted thick trunk, spread roots, wide crown made of several balls, hanging strands. Half-size blocks"""
    dx=dy=0.0; vx,vy=r.uniform(-.22,.22),r.uniform(-.12,.12); top=[]
    for k in range(h):
        q=2.6*(1-k/h*.45)+(1.3 if k<2 else 0); dx+=vx+.12*sin(k*.5); dy+=vy
        for a,b in cellround(q): S[(int(x+dx)+a,int(y+dy)+b,z+k)]=wood
    for i in range(roots):
        a=i/roots*tau+r.random()
        for k in range(2,8): px,py=int(x+cos(a+.05*k)*k),int(y+sin(a+.05*k)*k); [S.__setitem__((px+u,py+v,z+w_),wood) for u in(0,1) for v in(0,1) for w_ in range(max(1,4-k//2))]
    cx,cy_=x+dx,y+dy
    for i in range(6):
        a=i/6*tau+r.random()*.7; L=R*r.uniform(.5,.85); zz=z+h-4+r.randint(-2,4)
        for k in range(int(L)): S[(int(cx+cos(a)*k),int(cy_+sin(a)*k),int(z+h-5+(zz-z-h+5)*k/L))]=wood; S[(int(cx+cos(a)*k),int(cy_+sin(a)*k),int(z+h-4+(zz-z-h+5)*k/L))]=wood
        top.append((cx+cos(a)*L,cy_+sin(a)*L,zz+2,R*r.uniform(.42,.6)))
    top.append((cx,cy_,z+h+3,R*.68)); lf=leaf if isinstance(leaf,(list,tuple)) else [leaf]
    for bx,by,bz,q in top:
        for a in range(-int(q)-1,int(q)+2):
            for b in range(-int(q)-1,int(q)+2):
                for c in range(-int(q*.6)-1,int(q*.7)+2):
                    d=math.sqrt(a*a+b*b+(c*1.45)**2)
                    if q-1.5<d<=q+.5*nz(bx+a,by+b,.5,c*.3) and r.random()<.93: S.setdefault((int(bx+a),int(by+b),int(bz+c)),lf[int((nz(bx+a,by+b,.16,c*.12+3)+.5)*len(lf))%len(lf)])
        if vines:
            for _ in range(5):
                a=r.random()*tau; q2=q*r.uniform(.5,.95); px,py=int(bx+cos(a)*q2),int(by+sin(a)*q2)
                for k in range(r.randint(4,11)): S.setdefault((px,py,int(bz-q*.4)-k),vines[k%len(vines)])
def stonehead(S,x,y,z,eye='ruinjalil',st='ruinst',cr='ruincarv'):
    """old guardian face of stone, looks to +y. 15 wide, 22 high half-size blocks"""
    for a in range(-7,8):
        for k in range(0,22):
            w_=7 if k<17 else 7-(k-17)
            if abs(a)>w_: continue
            for b in range(-6,2):
                if b<1 or abs(a)<6: S[(x+a,y+b,z+k)]=cr if k in(16,17) else st
    for sg in (-1,1):
        for a in range(2,6): S[(x+sg*a,y+2,z+13)]=st; S[(x+sg*a,y+2,z+12)]=st if a in(2,5) else cr; S[(x+sg*a,y+1,z+11)]=eye; S[(x+sg*a,y+1,z+10)]=eye; S[(x+sg*a,y+2,z+9)]=st
        for k in range(7,15): S[(x+sg*8,y-2,z+k)]=S[(x+sg*8,y-1,z+k)]=cr
        for k in range(3,7): S[(x+sg*8,y-1,z+k)]='gilt'
    for k in range(6,13): 
        for a in ((-1,0,1) if k<9 else (0,)): S[(x+a,y+2,z+k)]=st; S[(x+a,y+3,z+k)]=st if k<9 else S.get((x+a,y+3,z+k),st)
    for a in range(-4,5): S[(x+a,y+2,z+4)]=cr; S[(x+a,y+2,z+2)]=cr; S[(x+a,y+1,z+3)]='shadow'
    for a in range(-4,5):
        for k in range(18,18+5-abs(a)): S[(x+a,y+1,z+k)]='gilt' if (a+k)%3==0 else cr
def pop0(obs,w): return noshadow(obs)
# ----------------------------------------------------------------- 3. the dark: a lost temple in a glowing jungle
def andhera(w,yc):
    global NC
    r=w.r; W=w.W; NC=yc; Y0=int(yc); S={}; YY=Y0*2
    for x in range(-40,42):
        for y in range(Y0-70,Y0+20):
            a=abs(x-.5)
            if 4<a<9.5+1.2*sin(y*.3): W[(x,y,-3)]='lapis'; continue
            h=0 if a<11 else max(0,int(2.4*nz(x,y,.09,3)+(a-11)*.16))
            for z in range(h-2,h): W[(x,y,z)]='dkgrass' if z==h-1 else 'dkbark'
            if a>9 and r.random()<.13: W[(x,y,h)]=r.choice(('lavender','cornflower','tall_grass'))
    for y in range(Y0+9,Y0+18):                                                # the hollow log they come out of
        for x in range(-2,4):
            for z in range(0,6):
                if x in(-2,3) or z in(0,5) or y==Y0+17: W[(x,y,z)]='dkbark' if y==Y0+9 else 'shadow'
    emit(w,near=near); water(w,-.42,-12,13,Y0-68,Y0+20,'#18c8d8',.55,step=1,skip=lambda x,y:not 4<=abs(x+.0)<11)
    def fl(x,y):
        a=abs(x-1+.5)
        if a>6.4: return 'ruincarv'
        return 'ruinjalil' if (x%8==1 and y%8==0) else 'tilnight' if (x//2+y//2)%2 else 'ruinst' if nz(x,y,.3,2)<.12 else 'dkgrass'
    paving(w,-4,5,Y0-46,Y0+9,fl)
    for sd in (-1,1): arcade(S,side(-13 if sd<0 else 14,YY-86,'+x' if sd<0 else '-x'),11,RUIN,12,9,lambda b,sd=sd:(b*7+sd*3)%5==0 or b>8) if False else None
    fort(S,1,YY-62,0,RUIN,wide=16)
    for sd in (-1,1):
        stonehead(S,1+sd*16,YY-27,-1); [S.__setitem__((1+sd*16+a,YY-27+b,k),'ruincarv') for a in range(-9,10) for b in range(-7,4) for k in (-2,)]
        for k,yy in enumerate((-8,-50)): chhatri(S,1+sd*17,YY+yy,-1,3,8,RUIN)
        for yy in (-14,-30,-46): 
            for k in range(7): [S.__setitem__((1+sd*8+a,YY+yy+b,k),'ruincarv' if k in(0,4) else 'ruinst') for a in(-1,0) for b in(-1,0)]
            for a in(-1,0):
                for b in(-1,0): S[(1+sd*8+a,YY+yy+b,7)]='mushc' if sd>0 else 'mushp'
    lv=('dkgrass','wist1','dark','nuffc'); lv=('hedge','dkgrass','nuffc','dkgrass')
    for x,y,h,R in ((-24,-12,30,17),(27,-20,32,18),(-31,-44,34,20),(34,-52,34,20),(-26,14,30,16),(29,12,30,16)): oldtree(S,x,YY+y,0,h,R,'dkbark',lv,r,7,('wist1','nuffb','ruinjalil'))
    HL={'mushc':[],'mushp':[]}
    for i,(x,y,R,h) in enumerate(((-19,-3,5,9),(21,-7,6,12),(-21,-24,7,16),(23,-30,8,18),(-10,-52,5,10),(14,-54,5,11),(-24,-38,8,22),(12,-12,2,4),(-10,-13,3,5),(19,4,3,6),(-14,6,3,5),(28,-42,9,24),(-13,-32,2,4),(13,-34,3,5))):
        c=('mushc','mushp')[i%2]; q=shroom(S,x,YY+y,-1,R,h,c,seed=i); HL[c].append((V3(((q[0]+.5)*.5,(q[1]+R)*.5,(q[2]+R*.3)*.5)),R*1.9)); 
        if R>4: lamp(w,(q[0]*.5,q[1]*.5+1.5,q[2]*.5-1),('#50f0e0','#c080ff')[i%2],220,.7)
    emit(w,S,.5,(0,0,0),near=lambda q:False,nm='temple'); halo(w,HL['mushc'],'#40e8e0',.42); halo(w,HL['mushp'],'#b070ff',.42)
    hl=[]; st={c:[] for c in ('#3ae0d0','#9a6cff','#5a48b0')}                                           # glowing strands from the dark above
    for i in range(46):
        x=r.choice((-1,1))*r.uniform(5.6,12)+.5; y=Y0+r.uniform(-24,1.5); z1=r.uniform(4.2,8.5); n=int((13-z1)/.22)
        for k in range(n): st['#5a48b0' if k>7 else '#9a6cff' if k%2 else '#3ae0d0'].append(((x+.12*sin(k*.5+i),y,z1+k*.22),(.09 if k>7 else .13,)*2+(.17,)))
        hl.append((V3((x,y,z1)),1.3))
    for c,q in st.items(): cubes(q,plainmat('strand'+c,c,.35 if c=='#5a48b0' else 1.8),w,'strand').visible_shadow=False
    halo(w,hl,'#50e8f0',.5); hl=[]
    for i in range(38): x=.5+r.choice((-1,1))*r.uniform(4.6,8.6); y=Y0+r.uniform(-26,6); cubes([((x,y,-.38),(.62,.62,.05)),((x,y,-.28),(.24,.24,.16))],plainmat('glily%d'%(i%2),('#2a8a80','#ff8ad8')[i%2],(.3,1.6)[i%2]),w,'lily').visible_shadow=False; hl.append((V3((x,y,-.2)),1.2)) if i%2 else None
    halo(w,hl,'#ff80d8',.45)
    cols=('#ffd84a','#ffe89a','#c08aff','#6af0ff','#ff7a6a')
    eyes(w,[(r.choice((-1,1))*r.uniform(3.8,15)+.5,Y0+r.uniform(-24,-7),r.uniform(1.6,11),r.uniform(.20,.55),cols[i%5],.2+r.random()*1.2) for i in range(30)])
    for sd,dl in ((-1,.25),(1,.5)):
        giant(w,'shade',4.9,lambda t,sd=sd:dict(pos=(PX+sd*4.7,YB-13.5+1.5*sm(t,w.tin,w.tout),-.6),yaw=180+sd*(-16),body=(20+10*sm(t,w.tin,w.tin+2.2)+2*sin(t*2+sd),0,4*sin(t*1.7+sd)),head=(4,0,10*sin(t*1.3+sd)),armL=(-96-14*sin(t*2.4+sd),22,0),armR=(-96+14*sin(t*2.1),-22,0),elbL=(-38,0,0),elbR=(-38,0,0)),'#ff3a5a',dl)
    for x,y in ((-6,-6),(7,-5)): lamp(w,(x,yc+y,7),'#7a6aff',800,2)
    halo(w,[(V3((PX,Y0-34,8)),44)],'#a050ff',.75,1.6,near_=5)
    orbs(w,('#ffe070','#7affea','#d09aff'),110,(-10,11,Y0-22,Y0+4,.3,7.5),.075,.9,.25,8,.6,31); fall(w,('#7af0ff','#d8a0ff','#ff9ae0'),260,(-9,10,Y0-20,Y0+5,0,10),(.25,.15,-.55),.13,.6,2.0,'petal',2.2,32)
    butterflies(w,(('#50e8ff','#2060d0'),('#d090ff','#6030b0')),14,(-6,7,Y0-9,Y0+1,1.2,5.5),.36,33)
# ----------------------------------------------------------------- 4. up to the moon: a round lamp-lit town, a cloud sea, a moon to decorate
def puffobj(w,sd,cols):
    if (sd%6,cols) not in _PM: puffs(w,[(0,0,-900,.01,sd,0)],cols)
    return [link(bpy.data.objects.new('pf',me)) for me in _PM[(sd%6,cols)]]
def falak(w,yc,tup):
    global NC
    r=w.r; NC=yc; Y0=int(yc); E={}; T_={}; YY=Y0*2; diya=[]; earth=[]
    riv=lambda y:26+9*sin((y-Y0)*.06)
    for x in range(-78,80):
        for y in range(Y0-78,Y0+80):
            d=math.hypot(x-.5,y-Y0); rv=abs(x-riv(y)); an=math.atan2(y-Y0,x-.5)
            if rv<4.5: E[(x,y,-1)]='lapis'; continue
            if rv<6: b='mhcarv'
            elif d<13: b='tilnight' if d<3 else 'tilrose' if 5<d<6.2 else 'mhcarv' if 11<d<13 else 'inlay' if int((an+pi)/tau*16)%2 else 'mhl'
            elif d<17 or 31<d<34 or (d<60 and abs(sin(an*2))<2.0/max(d,1)): b='path' if d>17 else 'cobble'
            elif d<62: b='shgrass'
            else: b=('meadow','shgrass','mustard_' if False else 'gold_leaves','lawnb','lime_leaves')[int((x//11)*3+(y//9)*5)%5]
            h=max(0,int((d-56)*.12*max(0,nz(x,y,.03,2)+.5))); E[(x,y,h-1)]=b
            if b=='shgrass' and r.random()<.05: E[(x,y,h)]=r.choice(('tulip','lavender','poppy'))
    for _ in range(330):
        a=r.random()*tau; d=r.uniform(35,76); x,y=int(.5+d*cos(a)),int(Y0+d*sin(a))
        if abs(x-riv(y))>8 and abs(sin(a*2))>.16: tree(E,x,y,0,'oak' if r.random()<.6 else 'cherry',r.randint(4,7),r)
    k=0
    for R_c,n in ((21.5,12),(41,16)):                                           # two rings of houses that look at the square
        for i in range(n):
            a=(i+.5)/n*tau; x,y=.5+R_c*cos(a),Y0+R_c*sin(a)
            if abs(x-riv(y))<11 or abs(sin(a*2))<.13: continue
            kd='+x' if cos(a)<-.72 else '-x' if cos(a)>.72 else '-y' if sin(a)>0 else '+y'; wd=16; ox,oy=(0,-8) if kd in('+x','-x') else (-8,0)
            haveli(T_,side(int(x*2)+ox,int(y*2)+oy,kd),wd,2 if R_c<30 else r.choice((1,2)),LANE[k%5],r,12,.4,k%2==0,.95); k+=1
    for a,b in ((-9,-9),(10,-9),(-9,9),(10,9)): chhatri(T_,2*a,YY+2*b,0,3,8,MARB)
    earth+=emit(w,E,1,(0,0,0),near=lambda q:False,nm='earth')+emit(w,T_,.5,(0,0,0),near=lambda q:False,nm='town')
    lt=[]; 
    for i in range(210): y=Y0+r.uniform(-70,70); diya.append(((riv(y)+r.uniform(-4,4),y,.1),(.5,.5,.4)))
    for ring,n in ((16,40),(32.5,80)):
        for i in range(n): a=i/n*tau; lt.append(((.5+ring*cos(a),Y0+ring*sin(a),2.6),(.55,.55,.7)))
    for i in range(48):
        a=(i%8)/8*tau; u=(i//8+1)/7; p=V3((.5+u*20*cos(a),Y0+u*20*sin(a),7-6*u*(1-u)*2)); lt.append((tuple(p),(.34,.34,.45)))
    earth+=[cubes(diya,plainmat('diya','#ffb040',3),None,'diya'),cubes(lt,plainmat('tlamp','#ffd070',3),None,'tlamp')]
    for o in earth[-2:]: o.visible_shadow=False; show(o,w.tin+.2,w.tout)
    fallz=lambda t:-3-165*(1-(1-min(1,max(0,(t-tup)/3.2)))**2.2)
    drift(w,earth,(0,0,0),lambda t:(0,0,fallz(t)),1)
    rr=random.Random(8); CL=('nuffa','nuffb','nuffc'); CP=('puffa','puffb','puffc')
    for i in range(30):                                                         # round clouds rush down past them
        a=rr.uniform(0,tau); d=rr.uniform(11,32); x,y=PX+d*cos(a),yc+d*sin(a)-3; t1=tup+.12+rr.random()*1.2; s_=rr.uniform(.28,.6)
        for o in puffobj(w,i,CP if i%3 else CL):
            o.visible_shadow=False; o.scale=(s_,)*3; o.rotation_euler=(0,0,rr.uniform(0,3)*0); show(o,t1-.05,min(12.74,t1+1.9))
            for f in range(int(t1*FPS)-2,int((t1+1.95)*FPS)+1,2): o.location=(x,y,34-52*(f/FPS-t1)*(1 if t1<tup+1.6 else .75)); o.keyframe_insert('location',frame=f)
    sea=[]
    for i in range(46):                                                         # a sea of clouds under the moon
        x,y=PX+rr.uniform(-60,60),yc+rr.uniform(10,85); s_=rr.uniform(.8,1.7)
        for o in puffobj(w,i,CP if i%2 else CL): o.visible_shadow=False; o.scale=(s_,)*3; o['p']=(x,y); show(o,11.4,w.tout); sea.append((o,x,y,-17-rr.uniform(0,7)+max(0,y-yc-50)*.12,rr.uniform(-1.2,1.2)))
    for o,x,y,z,v in sea:
        for f in range(int(11.3*FPS),int(w.tout*FPS)+3,3): t=f/FPS; o.location=(x+v*(t-12),y,z-70*(1-sm(t,11.3,12.8))); o.keyframe_insert('location',frame=f)
    M_={}                                                                       # moon gate: slim towers and floating pavilions round the moon
    for sg in (-1,1): tower(M_,1+sg*38,YY+70,-50,5,84,MARB); tower(M_,1+sg*56,YY+92,-50,4,64,MARB); 
    for a,b,c,R,h in ((-19,26,-9,4,8),(21,24,-7,4,8)):
        isl(M_,1+a,YY+b,c,R+3.5,'inlay','nuffb',.3,1,1,1.2,3); chhatri(M_,1+a,YY+b,c,R,h,MARB,'blos1')
        for q in range(16): an=q/16*tau; x,y=int(round(1+a+(R+2.4)*cos(an))),int(round(YY+b+(R+2.4)*sin(an))); M_[(x,y,c)]=('blos1','blos3','mari','hedge')[q%4]
    isl(M_,1,YY+54,-17,15,'inlay','nuffb',.2,1,1.4,1.0,5); fort(M_,1,YY+52,-17,MARB,wide=0) if False else None
    for sg in (-1,0,1): chhatri(M_,1+sg*9,YY+54,-17,3 if sg else 4,7 if sg else 10,MARB)
    mo=emit(w,M_,.5,(0,0,0),near=lambda q:False,nm='mgate'); drift(w,mo,(0,0,0),lambda t:(0,0,-60*(1-sm(t,11.5,12.8))+.25*sin(t*1.5)),1)
    moon(w,(PX,yc+33,17.5),1.0,13.85,1.35); halo(w,[(V3((PX,yc+36,17.5)),72)],'#ffe6b0',.75,1.5,.05,near_=9); halo(w,[(V3((PX,yc+37,17.5)),120)],'#c890ff',.35,1.4,.05,near_=9)
    for i,(a,b,sg_,t_) in enumerate((((-18.5,35,18),(-10,31,27),2,13.95),((19.5,35,18),(11,31,27),2,14.0),((-18.5,35,16),(-11,31,10),2.5,14.2),((19.5,35,16),(12,31,10),2.5,14.3),((-10,31,27),(-3,27,31),1,14.45),((11,31,27),(4,27,31),1,14.5),((-9,13,2.4),(-11,30,9),2.5,14.6),((11,12,3.2),(12,30,9),2.5,14.65))): lampstring(w,(a[0],yc+a[1],a[2]),(b[0],yc+b[1],b[2]),sg_,('#ffd070','#ff9ac8','#a8e0ff'),12,.42,'#ffc070',t_)
    orbs(w,('#ffb050','#ff9040','#ffd080'),150,(-26,27,Y0+6,Y0+44,-14,30),.42,.7,1.1,5,.5,41,shape=lanternq,em=2.2,near_=4); orbs(w,('#ffb050','#ffd080'),26,(-7,8,Y0+2,Y0+10,-6,9),.22,.5,.8,5,.5,46,shape=lanternq,em=2.2,near_=3)
    whale(w,lambda t:(PX-31+9.5*(t-12.6),yc+24-1.5*(t-12.6),-3.4+1.3*(t-12.6),-9+4*sin(t),6*sin(t*.9)),.42,12.5,w.tout)
    aurora(w,[(-90,95,Y0+120,18,60,'#50f0c8','#a070ff',2.0),(-110,70,Y0+135,34,64,'#ff80c8','#6a7aff',5.0)],.85)
    shootstars(w,[(12.9,(-40,Y0+110,95),(10,Y0+110,60),.6),(13.6,(50,Y0+110,100),(8,Y0+110,70),.6),(14.4,(-55,Y0+110,80),(-20,Y0+110,52),.6),(15.0,(20,Y0+110,105),(56,Y0+110,72),.6)])
    stars(w,560,(0,Y0,10),190,250,.95,6,3); skypic(w,'neb_violet.png',(-90,Y0+170,95),120,(0,Y0,0),.9); skypic(w,'galaxy.png',(95,Y0+160,110),66,(0,Y0,0),1.3); skypic(w,'neb_violet.png',(60,Y0-190,60),120,(0,Y0,0),.7)
    for k,(x,y,z,c) in enumerate(((-10,20,9,'#ffb060'),(11,20,9,'#ff9ad0'),(.5,17,22,'#fff0c0'))): lamp(w,(x,yc+y,z),c,1500,2)
    fall(w,('#ffc0e8','#ffe6a0','#c8e0ff'),300,(-10,11,Y0-9,Y0+20,-6,13),(.2,.1,-.8),.17,.6,2.2,'petal',.9,43); orbs(w,('#fff0b0',),60,(-9,10,Y0-8,Y0+16,-4,10),.05,.6,.1,8,.5,44)
# ----------------------------------------------------------------- 5. an old town square in the rain; colour comes back under the umbrella
def curvelamp(S,x,y,z,h=20):
    """iron street lamp with two curled arms and glass lanterns. Half-size... use 0.25 m blocks"""
    for a,b in cellround(2): S[(x+a,y+b,z)]=S[(x+a,y+b,z+1)]='metal'
    for k in range(2,h): S[(x,y,z+k)]='metal'; 
    for k in (4,h-6): [S.__setitem__((x+a,y+b,z+k),'gilt') for a,b in ((1,0),(-1,0),(0,1),(0,-1))]
    P=[]
    for sg in (-1,1):
        for q in range(1,7): S[(x+sg*q,y,z+h-1+int(2.2*sin(q/6*pi)))]='metal'
        for q in (2,3): S[(x+sg*q,y,z+h-4+q)]='metal'
        lx=x+sg*6
        for a in range(-1,2):
            for b in range(-1,2):
                for k in range(3): S[(lx+a,y+b,z+h-5+k)]='lampbox'
                S[(lx+a,y+b,z+h-2)]='metal'; S[(lx+a,y+b,z+h-6)]='gilt' if a==b==0 else 'metal'
        P.append((lx+.5,y+.5,z+h-3.5))
    S[(x,y,z+h)]=S[(x,y,z+h+1)]='gilt'; return P
def tierfountain(S,x,y,z,big=1):
    """stone fountain with three bowls, half-size blocks"""
    for a,b in cellround(9):
        d=math.hypot(a,b); S[(x+a,y+b,z)]='mhcarv' if d>7.4 else 'lapis'
        if d>7.6: S[(x+a,y+b,z+1)]='mhcarv'; S[(x+a,y+b,z+2)]='gilt' if int((math.atan2(b,a)+pi)/tau*24)%3==0 else 'mhl'
    for zz,R,h in ((1,5,7),(8,3.2,4),(12,1.6,3)):
        for k in range(h): [S.__setitem__((x+a,y+b,z+zz+k),'mhcarv' if k%3==0 else 'mhl') for a,b in cellround(1.2 if zz<12 else .5)]
        for a,b in cellround(R):
            S[(x+a,y+b,z+zz+h-1)]='lapis' if math.hypot(a,b)<R-1 else 'mhcarv'
            if math.hypot(a,b)>R-1: S[(x+a,y+b,z+zz+h)]='mhl'
    S[(x,y,z+15)]=S[(x,y,z+16)]='gilt'
def udaasi(w,yc,gx):
    global NC
    r=w.r; W=w.W; NC=yc; Y0=int(yc); YY=Y0*2; S={}; Q={}; HP=[]
    for x in range(-46,48):
        for y in range(Y0-66,Y0+24): W[(x,y,-1)]='cobwet'
    emit(w,near=near); bx,by=int(2*(PX+gx)),YY+2
    def fl(x,y):
        d=math.hypot(x-bx+.5,y-by); a=(math.atan2(y-by,x-bx)+pi)/tau
        if nz(x,y,.09,5)>.17 and d>7: return 'wetroad'
        if d<2.6: return 'tilblue'
        if d<9: return 'blpaveb' if int(a*20)%2 else 'tilnight' if int(d)%3==0 else 'blpave'
        if d<11: return 'mhcarv'
        if 19<d<21: return 'lapis'
        return 'cobwet' if (x//2+y//2)%5 else 'blpave'
    paving(w,-16,17,Y0-26,Y0+13,fl)
    k=0                                                                        # crooked old houses all round, warm windows
    for x in range(-56,58,18): haveli(S,side(x,YY-42-(abs(x)//14)*0,'+y'),16,r.choice((2,3,3)),LANE[k%5],r,12,.6,k%2==0,.75); k+=1
    for sd in (-1,1):
        for y in range(YY-40,YY+18,18): haveli(S,side(-29 if sd<0 else 31,y,'+x' if sd<0 else '-x'),16,r.choice((2,3)),LANE[k%5],r,12,.6,k%2==1,.75); k+=1
    tower(S,1,YY-58,0,6,54,LANE[4]); tierfountain(S,-9,YY-15,0); chhatri(S,18,YY-20,0,5,9,LANE[3])
    for x,y,h,R in ((37,-12,26,13),(-38,-10,26,13),(-26,-32,26,12),(33,-34,24,12)): oldtree(S,x,YY+y,0,h,R,'dkbark',('nuffc','sadcd','nuffc'),r,6,('nuffc','sadcl','nuffb'))
    emit(w,S,.5,(0,0,0),near=lambda q:False,nm='square'); fountain(w,[((-4.25,Y0-7.25,7.6),1.3,.8),((-4.25,Y0-7.25,3.9),.7,1.4)],'#a8d8ff',.8)
    for x,y in ((-11,-12),(24,-13),(-34,10),(38,8),(-2,-34),(8,-34)): HP+=curvelamp(Q,x,Y0*4+y,0)
    emit(w,Q,.25,(0,0,0),near=lambda q:False,nm='lamps'); LP=[V3(p)*.25 for p in HP]; halo(w,[(p,3.2) for p in LP],'#ffb050',.7); halo(w,[(V3((p.x,p.y,.05)),2.6) for p in LP],'#ff9a40',.18)
    for p in LP[::2]: lamp(w,(p.x+.7,p.y+.6,p.z),'#ffb050',200,.5)
    for x,yy,rz,kd in ((-6.6,.6,80,'tea'),(8.0,-3.2,-55,'flower')): prop(w,cartS(kd),.12,(x,Y0+yy,0),rz)
    for i,(x,yy) in enumerate(((-3.6,-3.2),(-5.2,-2.6),(4.6,-4.6),(5.4,2.6),(-4.8,4.6))): prop(w,potS(('teal_wool','navy_wool','terracotta')[i%3],'mhl',4),.12,(x,Y0+yy,0))
    B={}; n=18                                                                 # carved bench
    for a in range(-n,n):
        for b in range(0,5): B[(a,b,4)]='mahog' if b%2 else 'spruce_planks'
        for z in (7,8,10,11): B[(a,-1,z)]='mahog' if z%3 else 'spruce_planks'
        if a%4==0: B[(a,-1,9)]='gilt'; B[(a,-1,6)]='gilt'
        z=12+int(2.2*cos(a/n*pi/2)); B[(a,-1,z)]='gilt'; B[(a,-1,12)]='mahog'
    for a in (-n,n-1):
        for z in range(0,12): B[(a,-1,z)]='metal'
        for z in range(0,7): B[(a,4,z)]='metal'
        for b in range(-1,5): B[(a,b,7)]='gilt'
    emit(w,B,.115,(PX+gx,yc-.24,0),near=lambda q:True,nm='bench')
    c=noshadow(emit(w,facecloud(True),.34,(-.17,)*3,near=lambda q:True,nm='sadcloud')); drift(w,c,(PX+gx-.6,yc-6.5,7.6),lambda t:(.15*sin(t*2),0,.22*sin(t*2.6),0,2.5*sin(t*1.7),0),2)
    for sg in (-1,1):                                                          # streams of tears that hit the ground
        it=[((0,0,-k*.55),(.42,.42,.5)) for k in range(14)]; o=cubes(it,plainmat('tears','#6ad0ff',.8,.2),None,'tstream'); o.visible_shadow=False; showcut(o,w)
        for f in range(int(w.tin*FPS)-1,int(w.tout*FPS)+2): t=f/FPS; o.location=(PX+gx-.6+sg*1.7,yc-4.5,5.3-(t*7%.55)); o.keyframe_insert('location',frame=f)
    rr=random.Random(3)
    puffs(w,[(rr.uniform(-34,34),Y0-rr.uniform(6,44),rr.uniform(17,26),rr.uniform(.5,1.0),i,rr.uniform(-1,1)) for i in range(16)],('sadcl','sadcd','nuffc'))
    splash(w,230,(-9,10,Y0-9,Y0+7),.03,'#8ab4e8',.030); fall(w,('#6a8cf0','#9ab4ff','#c8d4ff'),260,(-8,9,Y0-12,Y0+7,0,10),(.4,.3,-1.1),.16,.6,2.4,'petal',.4,51)
    T_=17.42; F={}                                                             # joy comes back: a ring of flowers grows round the bench
    cols=('mari','sunh','blos3','curt','blos1','marid','rosedome')
    for i in range(150):
        a=rr.random()*tau; d=rr.uniform(2.3,4.4); x,y=int((PX+gx-.4+d*cos(a))/.16),int((yc+1.6+d*1.0*sin(a))/.16)
        if (PX-2.5)<x*.16<(PX+3.0) and yc+2.0<y*.16<yc+4.6: continue
        h=rr.choice((1,2,2,3)); c=cols[i%7]
        for k_ in range(h): F[(x,y,k_)]='hedge'
        for a_,b_ in ((1,0),(-1,0),(0,1),(0,-1)): F[(x+a_,y+b_,h)]=c
        F[(x,y,h)]='gilt'; F[(x+1,y,0)]='hedge'
    grown(w,F,.16,(0,0,0),T_-.1,lambda c_:.05+.10*math.hypot(c_[0]-PX-gx,c_[1]-yc),nm='happy',leave='cut')
    bl=[((PX+gx+x,yc+y,z),s_,k_,T_+d,1.0) for x,y,z,s_,k_,d in ((-3.4,1.0,.8,.10,'fire',0),(2.2,.6,1.0,.11,'gold',.08),(-3.3,3.4,.6,.09,'pink',.16),(2.3,3.3,.7,.095,'rose',.2),(-4.6,-1.4,1.4,.13,'gold',.12),(3.6,-1.6,1.5,.13,'pink',.1),(-1.9,-2.6,1.8,.12,'rose',.05),(1.9,-3.0,1.9,.12,'fire',.15))]; blooms(w,bl,50); stems(w,bl,0) if False else None
    butterflies(w,(('#ffb02c','#d8401c'),('#ff8ad0','#a02878')),12,(-2,4,Y0-1,Y0+4,.8,2.8),.24,52) if False else None
# ----------------------------------------------------------------- 6. a golden theatre; behind the curtain a flower wonderland
def carousel(w,loc,s_=.30):
    S={}; R=12
    for a,b in cellround(R): d=math.hypot(a,b); S[(a,b,0)]=S[(a,b,1)]='giltcarv' if d>R-1.2 else 'tilrose' if (a+b)%2 else 'mhl'
    for k in range(2,17): [S.__setitem__((a,b,k),('giltcarv','mhcarv','curt')[(k//2+int((math.atan2(b,a)+pi)/tau*8))%3]) for a,b in cellround(2.4)]
    for k in range(0,9):
        for a,b in cellround((R+1.2)*(1-k/9.5)**.8): d=math.hypot(a,b); (S.__setitem__((a,b,19+k),('curt','sunh','teal_wool','white')[int((math.atan2(b,a)+pi)/tau*16)%4]) if d>(R+1.2)*(1-k/9.5)**.8-2 else None)
    for i in range(48): a=i/48*tau; x,y=int(round((R+.7)*cos(a))),int(round((R+.7)*sin(a))); S[(x,y,18)]='giltcarv'; S[(x,y,17)]='lampbox' if i%2 else 'gilt'
    S[(0,0,28)]=S[(0,0,29)]=S[(0,0,30)]='gilt'
    for i in range(8):
        a=i/8*tau; x,y=int(round(8.6*cos(a))),int(round(8.6*sin(a)))
        for k in range(2,18): S[(x,y,k)]='gilt'
        tx,ty=-sin(a),cos(a); c=('white','blos1','wist1','mari')[i%4]; z=5+(i%2)*3
        for q in range(-3,4):
            for h in range(3): px,py=int(round(x+tx*q)),int(round(y+ty*q)); S[(px,py,z+h)]=('curt' if h==2 and abs(q)<2 else c)
        for h in range(2,6): S[(int(round(x+tx*4)),int(round(y+ty*4)),z+h)]=c
        S[(int(round(x+tx*5)),int(round(y+ty*5)),z+5)]=c
        for q in (-3,3): S[(int(round(x+tx*q)),int(round(y+ty*q)),z-1)]=S[(int(round(x+tx*q)),int(round(y+ty*q)),z-2)]=c
    o=emit(w,S,s_,(-s_/2,-s_/2,0),near=lambda q:False,nm='carousel'); drift(w,o,loc,lambda t:(0,0,0,0,0,70*t),1); halo(w,[(V3(loc)+V3((R*s_*cos(a),R*s_*sin(a),17.5*s_)),1.4) for a in np.linspace(0,tau,17)[:-1]],'#ffd070',.5)
def windmill(w,x,y,z,c,sg=1):
    S={}
    for k in range(26): [S.__setitem__((a,b,k),'giltcarv' if k in(0,13,25) else 'warmwin' if k in(7,8,18,19) and b>3 and abs(a)<2 else c) for a,b in cellround(6-k*.12)]
    dome(S,0,0,26,4,'rosedome'); emit(w,S,.4,(x,y,z),near=lambda q:False,nm='mill'); B={}
    for i in range(4):
        dx,dz=((1,0),(0,1),(-1,0),(0,-1))[i]
        for k in range(1,17):
            B[(dx*k,0,dz*k)]='mahog'
            if k>3:
                for q in (1,2,3): px,pz=(-dz,dx); B[(dx*k+px*q,0,dz*k+pz*q)]='white' if (k+q)%2 else 'blos1'
    B[(0,1,0)]='gilt'; spinner(w,B,.4,(x+.2,y+3.0,z+9.6),sg*80,nm='sails')
def latife(w,yc,top):
    global NC
    r=w.r; W=w.W; NC=yc; Y0=int(yc); YY=Y0*2; S={}; BU=[]; HB=[]
    def fl(x,y): d=math.hypot(x-1+.5,y-YY+1); return 'giltcarv' if int(d) in(15,) else 'tilrose' if d<3 else 'stagew' if (x//3)%2 else 'stagewb'
    paving(w,-13,15,Y0-10,Y0+5,fl)
    for x in range(-13,15):
        for y in range(Y0-8,Y0+5): W[(x,y,-2)]='spruce_planks'
        for y in range(Y0+5,Y0+32): W[(x,y,-5)]='curtd' if abs(x-.5)<1.6 else 'mahog' if (x+y)%2 else 'navy_wool'
    for x in range(-26,30):                                                    # front of the stage: carved panels and shell lamps
        for z in range(-8,0): S[(x,YY+10,z)]='giltcarv' if z in(-1,-8) or x%6==0 else 'giltjali' if z in(-4,-5) and x%6 in(2,3,4) else 'curt'
        if x%4==0: [S.__setitem__((x+a,YY+10,b),'gilt') for a,b in ((0,0),(1,0),(-1,0),(0,1))]; BU.append(((x+.5)*.5,Y0+4.75,.42)); HB.append((V3(((x+.5)*.5,Y0+4.9,.5)),1.5))
    for sd in (-1,1):                                                          # twisted gold columns, statues, three rows of boxes on each side
        cx=-22 if sd<0 else 24
        for k in range(-8,34):
            for a,b in cellround(2.6 if k%14 not in(12,13) else 3.6): an=(math.atan2(b,a)+pi)/tau*6; S[(cx+a,YY+6+b,k)]='giltcarv' if k%14 in(12,13) else 'gilt' if int(an+k*.35)%2 else 'curt'
        P=side(-27 if sd<0 else 29,YY+10,'+x' if sd<0 else '-x',-8)
        for lv in range(3):
            z0=lv*13
            for u in range(0,50):
                for d in range(-6,5): S[P(u,d,z0+3)]='curtd' if d<4 else 'giltcarv'
                S[P(u,4,z0+4)]='giltcarv' if u%2 else 'gilt'; S[P(u,4,z0+5)]='giltjali'; S[P(u,4,z0+6)]='gilt'; S[P(u,3,z0+2)]='giltcarv'
                for z in range(4,16): S[P(u,-6,z0+z)]='curt' if (u//2)%2 else 'curtd'
                if u%10 in(0,1):
                    for z in range(4,14): S[P(u,3,z0+z)]='giltcarv' if z in(4,13) else 'gilt'
                v=abs(u%10-5.5)/4.5
                for z in range(13-int((v**2)*4),16): S[P(u,3,z0+z)]='curt' if z<15 else 'giltcarv'
            for b_ in range(5): x,y,z=P(b_*10+5,5,z0+5); BU.append(((x+.5)*.5,(y+.5)*.5,(z+.5)*.5)); HB.append((V3(((x+.5)*.5,(y+.5)*.5,(z+.5)*.5)),1.7))
    for x in range(-22,25):                                                    # arch over the stage: swags and a crown
        v=(x-1)/23; 
        for z in range(29+int(4*(1-v*v)),40): [S.__setitem__((x,YY+4+b,z),'giltcarv' if z in(33,39) else 'curt' if z<33 else 'giltjali' if (x%6 in(2,3)) else 'curtd') for b in(0,1,2)]
        q=int(5*abs(sin((x-1)*.27))); [S.__setitem__((x,YY+7,z),'gilt' if z==24+q else 'curt' if x%2 else 'curtd') for z in range(24+q,33)]
        if x%2: BU.append(((x+.5)*.5,Y0+4.1,19.9))
    for a in range(-6,7):
        for z in range(40,40+7-abs(a)//2-(a%3!=0)*2): S[(1+a,YY+6,z)]='gilt' if z<45 else 'curt'
    emit(w,near=near); emit(w,S,.5,(0,0,0),near=lambda q:False,nm='theatre')
    cubes([(q,(.26,.26,.26)) for q in BU],plainmat('bulb','#ffd890',2.4),w,'bulbs').visible_shadow=False; halo(w,HB,'#ffb850',.5)
    kinds=['sheep','pig','cow','chick','pig','sheep','chick','cow']; k=0
    def seat(x,y,z,yaw=0,sc=.155):
        nonlocal k
        ph=k*1.7; o=noshadow(emit(w,critter(kinds[k%8]),sc,(0,0,0),near=lambda q:False,nm='crit')); k+=1; drift(w,o,(x,y,z),lambda t,ph=ph:(0,0,(.10+.35*sm(t,18.9,19.4)*(1+.8*sm(t,top-.1,top+.2)))*abs(sin(t*pi/.32+ph)),10*sin(t*9+ph)*sm(t,18.9,19.4),6*sin(t*7+ph),yaw+12*sin(t*1.7+ph)),2)
    C_={}
    for row_,y in enumerate((8,12,16,20)):
        for x in range(-11,13,3):
            if abs(x-.5)<2: continue
            z=-4+row_; X,Y,Z=x*4,(Y0+y)*4,z*4
            for a in range(-6,8):
                for q in range(0,10+(abs(a-.5)<4)*2): C_[(X+a,Y+5,Z+q)]=C_[(X+a,Y+6,Z+q)]='gilt' if q>=9+(abs(a-.5)<4)*2 or a in(-6,7) else 'curt'
                for b in range(-4,5): C_[(X+a,Y+b,Z+2)]=C_[(X+a,Y+b,Z+3)]='curtd'
                if a in(-6,7): [C_.__setitem__((X+a,Y+b,Z+q),'gilt' if q==6 else 'mahog') for b in range(-4,5) for q in range(-6,7)]
            seat(x+.5,Y0+y+.2,z+1.0)
    emit(w,C_,.25,(0,0,0),near=lambda q:False,nm='seats')
    for sd in (-1,1):
        for lv in range(1,3):
            for b_ in range(3): seat((-12.1 if sd<0 else 13.1),Y0+7.6+b_*5,-4+lv*6.5+2.05,-90*sd,.13)
    for x,y,z in ((-4.6,7.5,13.5),(5.6,7.5,13.5)):                              # chandeliers
        D={}; hl=[]
        for R,zz in ((7,0),(4.4,5),(2,9)):
            for i in range(int(R*7)): a=i/(R*7)*tau; D[(int(round(R*cos(a))),int(round(R*sin(a))),zz)]='gilt'
            for i in range(int(R*2)): a=i/int(R*2)*tau; px,py=int(round(R*cos(a))),int(round(R*sin(a))); D[(px,py,zz+1)]='ivory'; D[(px,py,zz+2)]='lampbox'; D[(px,py,zz-1)]='cryb'; D[(px,py,zz-2)]='cryb'; hl.append((V3((x+px*.22,Y0+y+py*.22,z+(zz+2)*.22)),1.0)) if i%2 else None
        for q in range(9,30): D[(0,0,q)]='gilt'
        for q in range(-6,0): [D.__setitem__((a,b,q),'cryb') for a,b in cellround((q+7)*.45)]
        o=noshadow(emit(w,D,.22,(0,0,0),near=lambda q:False,nm='chand')); drift(w,o,(x,Y0+y,z),lambda t,x=x:(0,0,0,2*sin(t*1.4+x),1.5*sin(t*1.1),0),3); halo(w,hl,'#ffc860',.5); halo(w,[(V3((x,Y0+y,z+.6)),8)],'#ffb850',.4)
    prop(w,tablaS(7,11),.12,(PX-4.4,Y0-1.8,0),10); prop(w,tablaS(5,9,'teal_wool'),.12,(PX-3.0,Y0-2.4,0),0); prop(w,gramS(),.085,(PX+4.4,Y0-1.6,0),18)
    prop(w,{**{(a,b,c):('curt' if (a//2)%2 else 'sunh') if c<7 else 'gilt' for a in range(-6,7) for b in range(-4,5) for c in range(0,8)},**{(a,0,c):'white' for a in range(-3,4) for c in range(8,15)},(0,1,11):'curt',(1,1,12):'curt',(-1,1,12):'curt',(0,1,10):'curt'},.10,(PX+3.2,Y0+1.6,0),-22)
    # the wonderland behind the curtain
    L={}
    for x in range(-60,62):
        for y in range(Y0-96,Y0-9):
            d=abs(x-.5-3*sin((y-Y0)*.09)); h=int(max(0,1+2.6*sin(x*.13)+2.2*sin((y-Y0)*.11+x*.05)+max(0,abs(x)-20)*.35+max(0,Y0-60-y)*.2)) if d>4 else 0
            for z in range(h-2,h): L[(x,y,z-1)]=('tilrose' if d<2 else 'inlay' if d<2.9 else 'lawn' if (x//5+y//5)%2 else 'lawnb') if z==h-1 else 'dirt'
            if d>3.4 and r.random()<.22 and y>Y0-60: L[(x,y,h-1)]=r.choice(('tulip','poppy','daisy','sunflower','cornflower','lavender','tulip'))
    emit(w,L,1,(0,0,0),near=lambda q:False,nm='joyland'); K={}
    for x,y,h,R,lf in ((-26,-36,20,14,('blos1','blos2','blos3')),(28,-40,22,15,('wist1','wist2','blos1')),(-34,-70,24,16,('sunh','mari','sunf')),(38,-74,24,16,('blos3','blos1','blos4'))): oldtree(K,x,YY+y,0,h,R,'mahog',lf,r,6,(lf[0],lf[1]))
    fort(K,1,YY-128,0,PINKY,wide=18); [chhatri(K,1+sd*17,YY-62,0,4,9,MARB,'blos1') for sd in(-1,1)]
    for sd in (-1,1):
        for q in range(5):                                                      # hedge spirals
            x,y=1+sd*(9+q%2*2),YY-28-q*13
            for k_ in range(16): [K.__setitem__((x+a,y+b,k_),'hedge' if int((math.atan2(b,a)+pi)/tau*4+k_*.45)%4 else 'blos3') for a,b in cellround(max(.5,3-k_*.18))]
            K[(x,y,16)]=K[(x,y,17)]='gilt'
    emit(w,K,.5,(0,0,0),near=lambda q:False,nm='joyset')
    carousel(w,(PX-8.2,yc-19,.1),.30); windmill(w,PX+9,Y0-34,1,'wcream'); windmill(w,PX-17,Y0-50,3,'wrose',-1); tierf={}; tierfountain(tierf,0,0,0); emit(w,tierf,.42,(PX+7.4,yc-17,0),near=lambda q:False,nm='foun'); fountain(w,[((PX+7.5,yc-16.9,6.4),2.0,1.2),((PX+7.5,yc-16.9,3.2),1.0,2.0)])
    B=[((PX+x,yc+y,z),s_,k_,top+.05+d,1.0) for x,y,z,s_,k_,d in ((-5.4,-9.5,2.6,.20,'rose',0),(5.6,-9.8,3.0,.22,'gold',.08),(-9.5,-12,5.2,.28,'violet',.18),(9.6,-13,5.6,.30,'pink',.25),(-3.6,-14,1.6,.16,'blue',.3),(3.8,-14.5,1.8,.16,'fire',.36),(-12,-22,9,.36,'gold',.42),(13,-26,10,.40,'rose',.5),(-6.5,-28,5,.3,'mint',.55),(5.5,-30,5.5,.3,'violet',.6))]
    blooms(w,B,48); stems(w,B,0)
    c=noshadow(emit(w,facecloud(False),.62,(-.31,)*3,near=lambda q:True,nm='joycloud')); drift(w,c,(PX,yc-24,6.4),lambda t:(.5*sin(t*4),0,1.0*abs(sin(t*pi/.479))-2*(1-sm(t,top,top+.5)),0,7*sin(t*pi/.479),0),1)
    grown(w,rainbowS(15),1.6,(PX-.8,yc-44,-3),top+.10,lambda c_:.8*(math.atan2(max(0,c_[2]+3),(c_[0]-PX))/pi),em=.15,nm='joybow')
    rr=random.Random(5); puffs(w,[(rr.uniform(-46,46),Y0-rr.uniform(46,90),rr.uniform(20,46),rr.uniform(1,2),i,rr.uniform(-1.5,1.5)) for i in range(12)])
    for i,(x,y,z,a,b,sc) in enumerate(((-13,-36,12,'curt','sunh',.6),(15,-44,17,'teal_wool','white',.7),(4,-60,26,'blos3','white',.7),(-24,-62,24,'wviol','mari',.8))): balloon(w,x,Y0+y,z-3,a,b,sc,i)
    for sg in (-1,1):                                                          # curtain halves with a golden pattern and tassels
        S={}
        for a in range(0,24):
            for z in range(0,48): S[(-sg*a if sg>0 else a,1 if a%4 in(1,2) else 0,z)]='gilt' if z in(0,4) else 'giltjali' if z in(1,2,3) else 'gilt' if (a%8 in(1,2) and z%8==6) or (a%8 in(5,6) and z%8==2) else 'curt' if a%4 in(1,2) else 'curtd'
        obs=emit(w,S,.5,(0,0,0),near=lambda q:True,nm='curtain')
        for o in obs:
            for f in range(int(w.tin*FPS)-2,int((w.tout+1)*FPS)+1): t=f/FPS; o.location=(PX+sg*11.6+(0 if sg<0 else -.5),yc-5.4,0); q=1-.86*sm(t,top-.12,top+.62); o.scale=(q*(1+.012*sin(t*3)),1,1); [o.keyframe_insert(p,frame=f) for p in('location','scale')]
    neon(w,MARK,PX-2.9,Y0+4.05,16.0,.215,'lampbox')
    spots(w,[((PX+x,yc+7,17.5),(PX+a,yc-1,0),(PX+b,yc-1,0),3.4,c_,p_) for x,a,b,c_,p_ in ((-8,-5,3,'#ffd890',2.6),(8,5,-3,'#ff90c0',2.2),(-3,4,-1,'#90d8ff',3.1),(4,-3,1.5,'#ffd890',1.9))],.42)
    fall(w,('#ff5a7a','#ffd23c','#4ac0f4','#8ae06a','#c890ff'),420,(-10,11,Y0-6,Y0+16,-3,15),(.2,.1,-1.2),.13,.7,4,'flake',.7,61); fall(w,('#ff9ec8','#ffd8ea','#ffe08a'),300,(-14,15,Y0-34,Y0-7,0,15),(.3,.2,-1.0),.24,.6,2.4,'flower',.6,62)
    butterflies(w,(('#ffb02c','#c8401c'),('#5ad0ff','#2448b0'),('#ff8ad0','#a02878')),18,(-6,7,Y0-14,Y0-7,1.5,8),.5,63)
    for x,y,z,c_,e in ((-7,6,7,'#ffd8a0',700),(8,6,7,'#ffb0d0',700),(.5,3,9,'#fff0d0',600),(.5,-14,12,'#fff4e0',2000)): lamp(w,(x,yc+y,z),c_,e,1.2)
# ----------------------------------------------------------------- 7. a piano road through music clouds
def noteq(s):
    q=[]; k=s*.34
    for a,_,z in notevox(True):
        for p,m in boxq(k*1.02,k*1.02): q.append(([(x+(a-4)*k,y,zz+(z-4)*k) for x,y,zz in p],0))
    return q
def recordS(R=13,c='curt'):
    S={}
    for a,b in cellround(R): d=math.hypot(a,b); S[(a,0,b)]='gilt' if d<1.2 else c if d<4.4 else 'giltcarv' if 4.4<=d<5.3 else ('vinyl' if int(d)%3 else 'vinylb') if not(abs(a-b)<1.6) else 'metal' if int(d)%3 else 'vinylb'
    return S
def sargam(w,ya,yb_):
    global NC
    r=w.r; NC=(ya+yb_)/2; Y0=int(ya); p=.80; n0=int((ya-60)/p); n1=int((yb_+1.7)/p); W=w.W
    path=[(k/60,cy(k/60)) for k in range(int(w.tin*60),int(min(w.tout+.5,DUR)*60))]; wt=[]; bk=[]; hot=[]
    for k in range(n0,n1):
        y=(k+.5)*p; hit=next((t for t,c in path if c+.15>=y),None) if ya-.2<y<yb_+.4 else None
        (hot if hit else wt).append((k,y,hit) if hit else ((-1.4,y,-.35),(11.0,p*.86,.7)))
        if k%7 in(0,1,3,4,5): bk.append(((3.2+1.5,y+p/2,.17),(5.4,p*.52,.62)))
    cubes([((-1.0,(n0+k*2+1)*p,-.62),(12.4,2*p,.3)) for k in range((n1-n0)//2)],plainmat('keybed','#2a1c40',.03),w,'keybed'); cubes(wt,plainmat('keyw','#fff8ea',.10,.18),w,'keysw'); cubes(bk,plainmat('keyb','#1a1a24',.02,.12),w,'keysb')
    for i,(k,y,hit) in enumerate(hot):
        c=('#ff5a6a','#ff9a3c','#ffdc4a','#5fd86a','#4ac0f4','#5a7af0','#b070f0')[i%7]
        for q,(m,dz,sc) in enumerate(((plainmat('keyw','#fff8ea',.10,.18),0,1),(plainmat('keyg'+c,c,.85,.3),.006,1.004))):
            o=cubes([((-1.4,y,-.35+dz),(11.0*sc,p*.86*sc,.7))],m,None,'key')
            if q==0: w.wave(o)
            else: show(o,hit-.03,99); o.visible_shadow=False; w.wave(o,False)
            for t,z in ((hit-.06,0),(hit+.03,-.13),(hit+.30,-.13),(hit+.55,0)): o.location=(0,0,z); o.keyframe_insert('location',frame=t*FPS)
    S={}                                                                       # carved gold frame of the piano
    for y in range(int(n0*p*2),int(n1*p*2)+1):
        for z in range(-4,6): S[(15,y,z)]='giltcarv' if z in(4,5) or y%16==0 else 'giltjali' if z in(0,1,2) and y%16 not in(1,15) else 'mahog'; S[(16,y,z)]='mahog'
        S[(14,y,5)]='gilt'
        for z in range(-6,1): S[(-16,y,z)]='giltcarv' if z==0 or y%16==0 else 'giltjali' if z in(-3,-2) else 'mahog'
        if y%16==0:
            for sx in (15,-16): [S.__setitem__((sx,y,(6 if sx>0 else 1)+k),'gilt' if k<3 else 'lampbox') for k in range(5)]
    fort(S,1,Y0*2-150,-6,PINKY,wide=20)
    emit(w,S,.5,(0,0,0),near=near,nm='frame'); halo(w,[(V3((x*.5+.25,y*.5+.25,z*.5)),2.6) for y in range(int(n0*p*2),int(n1*p*2)+1) if y%16==0 for x,z in ((15,10),(-16,5))],'#ffc060',.6)
    y1=yb_-3; fl_={c:[] for c in ('#ff9ec8','#ffd23c','#c8a0ff','#ffffff')}
    for i in range(420):                                                        # flowers that have fallen on the keys
        x,y=r.uniform(-6.7,3.9),r.uniform(ya-24,yb_+1.6); q=r.choice((.07,.09,.11)); c=list(fl_)[i%4]; fl_[c]+=[((x+a*q,y+b*q,.012+(0 if a or b else .01)),(q,q,.03)) for a,b in ((1,0),(-1,0),(0,1),(0,-1))]; fl_['#ffd23c'].append(((x,y,.03),(q,q,.03)))
    for c,q in fl_.items(): cubes(q,plainmat('fallen'+c,c,.3),w,'fallen').visible_shadow=False
    for i,(kd,x,y,z,s_,rz) in enumerate((('g',-13.5,y1-6,-2.4,.30,-22),('s',15.5,y1-5,-3,.30,14),('t',-14,y1-15,-3,.42,0),('g',15,y1-17,-2.4,.36,24),('s',-15.5,y1-25,-3,.36,-12),('t',15.5,y1-28,-3,.46,0),('g',-16,y1-38,-2,.42,-20),('s',17,y1-42,-3,.42,10),('t',13.5,y1+4,-3.2,.34,0),('s',-13,y1+5,-3.4,.26,-16))):
        o=prop(w,{'g':gramS,'s':sitarS}[kd]() if kd!='t' else tablaS(7,11,('drum','teal_wool')[i%2]),s_,(x,y,z),rz,shadow=False)
        for q in o:
            for f in range(int(w.tin*FPS)+18,int((w.tout+.2)*FPS),2): t=f/FPS; b=abs(sin(beat(t)*pi)); q.location=(x,y,z+.5*b); q.rotation_euler=(0,rad((3 if kd=='s' else 4)*sin(beat(t)*pi+i)),rad(rz)); [q.keyframe_insert(a,frame=f) for a in('location','rotation_euler')]
        puffs(w,[(x+(1 if x>0 else -1)*1.5,y,z-1.6,.36,i,.0)])
    for i,(x,y,z,s_,v) in enumerate(((-15,y1-26,19,.34,80),(16,y1-30,21,.36,-90),(-21,y1-44,12,.4,60),(20,y1-52,13,.42,-70))): spinner(w,recordS(13,('curt','teal_wool','mari','wviol')[i]),s_,(x,y,z),v,nm='record')
    G=[]
    for k in range(5):                                                         # note lines that wave over the road
        for x in np.arange(-26,27,.5): G.append(((x,yb_-22,STAFF(x,k)),(.52,.16,.13)))
    o=cubes(G,plainmat('staff','#fff4c8',1.5),w,'staff'); o.visible_shadow=False
    cols=('rose','gold','mint','violet','pink','blue','fire','white'); B=[]
    for i in range(16):                                                         # a flower opens on each beat, left and right
        sd=(-1,1)[i%2]; y=ya+1-(-(i//2)*2.5)-6.5; b=24.66+.32*(i//2)+.16*(i%2); B.append(((.5+sd*(8.6 if sd<0 else 8.9)+(-.6 if sd<0 else .4),y,2.0+(i%3)*.7),.20+.03*(i%3),cols[i%8],b,1.0))
    for i in range(8): sd=(-1,1)[i%2]; B.append(((.5+sd*(11+i%3),y1-11-i*4,5+i%3*1.5),.34,cols[(i+3)%8],24.8+.32*i,1.0))
    blooms(w,B,44); stems(w,B,-4)
    for q_,(xa,xb) in enumerate(((-15,-6),(7,16))): orbs(w,('#ff5a8a','#ffd23c','#4ac0f4','#8ae06a','#c890ff','#ff9a3c'),36,(xa,xb,yb_-36,yb_-4,1.5,14),.42,.8,.9,3.4,.45,71+q_*4,shape=noteq,em=1.5,near_=3)
    for i,(c,R,sd) in enumerate((('#ffd060',1.5,1),('#ff80c0',1.8,2),('#70e0ff',2.1,3))): comet(w,c,90,R,3.4,2.2,lambda t:C(t),24.7,w.tout-.05,.62,.06,sd)
    rr=random.Random(12); puffs(w,[(sd*(9+17*q+rr.uniform(0,22)),y1-rr.uniform(-8,74),rr.uniform(-9,-6),q,i,rr.uniform(-1,1)) for i in range(26) for sd in [(-1,1)[i%2]] for q in [rr.uniform(.5,1.1)]]+[(rr.choice((-1,1))*rr.uniform(6,34),y1-rr.uniform(40,64),rr.uniform(17,34),rr.uniform(.5,1.0),i,rr.uniform(-2,2)) for i in range(12)]+[(rr.uniform(-60,60),y1-rr.uniform(80,120),rr.uniform(14,48),rr.uniform(1.8,3),i,1) for i in range(9)]); clouds(w,-18,50,'#d8a8f0',.45,0,Y0-20,120,4)
    glowball(w,'eve',10,2.6,'#fff0b8',2.6,(-26,Y0-170,40),'y',None,'#ffb060'); halo(w,[(V3((-26,Y0-168,40)),150)],'#ffb060',.7,1.5,.04,near_=9)
    fall(w,('#ff9ec8','#ffe0a0','#ffffff','#c8a0ff'),420,(-10,11,yb_-30,yb_+8,-1,12),(.3,.9,-.9),.19,.6,2.4,'flower',.5,72); butterflies(w,(('#ffb02c','#c8401c'),('#5ad0ff','#2448b0'),('#ff8ad0','#a02878')),18,(-6,7,yb_-16,yb_-1,1.6,6),.36,73); orbs(w,('#fff0b0',),60,(-9,10,yb_-26,yb_+6,.5,9),.06,.8,.3,8,.5,74)
# ----------------------------------------------------------------- 8. four islands, four steps
def crystals(S,x,y,z,n,r,c=('cryb','cryv')):
    for i in range(n):
        a=r.random()*tau; d=r.uniform(0,3.5); h=r.randint(4,11); px,py=int(x+d*cos(a)),int(y+d*sin(a)); lx,ly=r.uniform(-.3,.3),r.uniform(-.3,.3)
        for k in range(h): q=1.3*(1-k/h); [S.__setitem__((int(px+lx*k)+u,int(py+ly*k)+v,z-k),c[i%2]) for u,v in cellround(q)]
def wfall(w,x,y,z,h,wd,seed):
    """a glowing waterfall from the edge of an island"""
    rr=random.Random(seed); it=[((x+rr.uniform(-wd/2,wd/2),y+rr.uniform(-.12,.12),z-h/2),(rr.uniform(.12,.3),.10,h)) for _ in range(int(wd*5))]; cubes(it,plainmat('wfall','#58c8f4',.8,.2),w,'wfall').visible_shadow=False
    fall(w,('#c8f4ff','#ffffff','#7ad8ff'),int(60*wd),(x-wd/2,x+wd/2,y-.15,y+.35,z-h,z+.3),(0,0,-6.5),.17,.06,1,'box',1.3,seed)
def heartgate(S,x,y,z,R=9):
    """gate in the shape of a heart, covered with roses"""
    for i in range(420):
        t=i/420*tau; hx_=16*sin(t)**3; hz=13*cos(t)-5*cos(2*t)-2*cos(3*t)-cos(4*t)
        px,pz=int(round(hx_*R/12)),int(round((hz+17)*R/12))
        for a,b,c in ((0,0,0),(1,0,0),(0,1,0),(0,0,1)): S[(x+px+a,y+b,z+pz+c)]=('blos3','curt','blos1','hedge','rosedome','curt','blos3')[(i//7+a+c)%7]
        if i%30==0: S[(x+px,y+2,z+pz)]='lampbox'
def kadam4(w,I,L):
    global NC
    r=w.r; NC=I[-1][0]; Y0=int(I[0][0]); A={}; s_=.25
    tops=['tilrose','sandst','lawn','tilnight','lawnb']; und=['nuffb','sandst','mahog','nuffc','wrose']
    for k,(y,z) in enumerate(I):
        if k==0: continue
        n=(3.0,4.3,4.5,4.5,6.8)[k]; yy=int(round(y*4)); zz=int(round(z*4)); H=isl(A,2,yy,zz,n*4,tops[k],und[k],.07,1,1,.85,k)
        for a,b in H:
            d=math.hypot(a-2,b-yy)
            if d<5: A[(a,b,zz-1)]='inlay' if k!=1 else 'tilsand'
            elif d<6.2: A[(a,b,zz-1)]='gilt'
            elif k==4 and d<27: A[(a,b,zz-1)]='gilt' if 13<=d<14.2 else 'tilrose' if d<13 or int((math.atan2(b-yy,a-2)+pi)/tau*8+.5)%1==0 and abs(sin((math.atan2(b-yy,a-2))*4))<.22 else ('lawn' if (a//3+b//3)%2 else 'lawnb')
            elif k==2 and d<13: A[(a,b,zz-1)]='tilrose' if (a+b)%2 else 'mhl'
            elif k in(1,3) and (a+b)%6==0: A[(a,b,zz-1)]='tilsand' if k==1 else 'ruinjalil'
            elif k in(2,4) and r.random()<.10: A[(a,b,zz)]=r.choice(('mari','blos3','blos4','wist1','sunh','hedge','hedge'))
            if (a,b+1) not in H or (a,b-1) not in H or (a+1,b) not in H or (a-1,b) not in H:
                if r.random()<.4: [A.__setitem__((a,b,zz-2-q),('hedge','wist1','hedge','blos1')[q%4]) for q in range(r.randint(3,14))]
        crystals(A,2,yy,zz-int(n*3.2)-3,7,r)
        for sd in (-1,1): wfall(w,PX+sd*(n-.75),y+.8,z-.15,13,.8,int(k*2+sd+90))
    emit(w,A,s_,(0,0,0),near=lambda q:False,nm='steps')
    def wake(k,S): zz=int(round(I[k][1]*4))/4; grown(w,S,s_,(0,0,zz),L[k-1]-.05,lambda c,y=I[k][0]:.04+.075*math.hypot(c[0]-PX,c[1]-y),nm='wake%d'%k,near_=lambda q:False)
    yy=int(round(I[1][0]*4)); S={}                                              # 1 desert palace
    for sd in (-1,1): chhatri(S,2+sd*11,yy-8,0,3,8,SANDY); chhatri(S,2+sd*13,yy+4,0,1,4,PINKY); [S.__setitem__((2+sd*7+a,yy-11+b,q),'cactus' if q%2 else 'cactusb') for q in range(9) for a in(0,1) for b in(0,1)]; [S.__setitem__((2+sd*7+(2 if sd>0 else -1)+a,yy-11,q),'cactus') for q in(4,5,6) for a in(0,)]
    for q in range(-7,8): S[(2+q,yy-13,0)]='mari' if q%2 else 'marid'; S[(2+q,yy-13,1)]='hedge' if q%3 else 'sunh'
    wake(1,S)
    yy=int(round(I[2][0]*4)); S={}                                              # 2 blossom shrine
    for sd in (-1,1):
        oldtree(S,2+sd*13,yy-7,0,19,11,'mahog',('blos1','blos2','blos3') if sd<0 else ('wist1','wist2','blos2'),r,5,('wist1','wist2')); [S.__setitem__((2+sd*8+a,yy+3+b,q),'mhcarv' if q in(0,4) else 'mhl') for a in(0,1) for b in(0,1) for q in range(5)]; [S.__setitem__((2+sd*8+a,yy+3+b,5+q),'lampbox') for a in(0,1) for b in(0,1) for q in(0,1)]
    for q in range(-9,10): S[(2+q,yy-13,0)]='hedge'; S[(2+q,yy-13,1)]=('blos3','sunh','blos4')[q%3]
    wake(2,S)
    yy=int(round(I[3][0]*4)); S={}                                              # 3 moon-lantern pavilion
    for sd in (-1,1):
        chhatri(S,2+sd*11,yy-8,0,3,9,MARB); shroom(S,2+sd*14,yy+3,0,3,6,('mushc','mushp')[sd>0]); shroom(S,2+sd*7,yy-13,0,2,4,('mushp','mushc')[sd>0])
        for q in range(9): S[(2+sd*8,yy+4,q)]='gilt'
        for a in(-1,0,1):
            for b in(-1,0,1):
                for q in(9,10,11): S[(2+sd*8+a,yy+4+b,q)]='lampbox' if (a and b)==0 else 'gilt'
    wake(3,S)
    yy=int(round(I[4][0]*4)); S={}                                              # 4 rose garden with a heart gate and fountain
    heartgate(S,2,yy-17,0,10); 
    for sd in (-1,1): oldtree(S,2+sd*21,yy-10,0,20,11,'mahog',('blos1','blos2','blos4') if sd<0 else ('blos3','blos1','sunh'),r,5,('blos1','blos2')); chhatri(S,2+sd*20,yy+8,0,2,6,MARB,'blos1')
    for i in range(170):
        a=r.random()*tau; d=r.uniform(9,24); x,y=int(2+d*cos(a)),int(yy+d*sin(a))
        if d<15 and y>yy-4: continue
        h=1 if y>yy else r.choice((1,1,2)); c=('mari','blos3','curt','sunh','wist1','blos1','rosedome')[i%7]; [S.setdefault((x,y,q),'hedge') for q in range(h)]; [S.setdefault((x+u,y+v,h),c) for u,v in ((1,0),(-1,0),(0,1),(0,-1))]; S[(x,y,h)]='gilt'
    wake(4,S)
    for k in range(1,5):
        y,z=I[k]; B=[((PX+x,y+b,z+q),sz,c,L[k-1]+.1+d,1.0) for x,b,q,sz,c,d in {1:((-2.9,-.2,.9,.09,'fire',0),(3.0,-.4,1.0,.10,'gold',.08)),2:((-3,.4,.9,.10,'pink',0),(3.1,.2,1.0,.10,'violet',.08)),3:((-3.1,.2,1.0,.10,'blue',0),(3.0,.4,.9,.10,'mint',.08)),4:((-3.4,-1.2,1.4,.14,'rose',.05),(3.5,-1.4,1.5,.15,'pink',.12),(-5.0,.8,1.1,.12,'gold',.18),(5.1,.6,1.2,.12,'violet',.22))}[k]]; blooms(w,B,46); stems(w,B,z)
        lamp(w,(PX,y-2,z+3.5),('#ffc070','#ffb0e0','#a0c8ff','#ffb0d8')[k-1],150,.8,delay=None); halo(w,[(V3((PX,y-3,z+1.5)),11)],('#ff9a40','#ff80c0','#60b0ff','#ff80b0')[k-1],.32,1.7,.1,t0=L[k-1],near_=2)
    D={}; hl=[]                                                                  # big islands around, each with its own building
    for i,(a,b,c,n,t_,kd) in enumerate(((-25,-24,-8,8,'lawn','m'),(26,-30,-3,9,'sandst','f'),(-42,-58,8,11,'lawnb','f2'),(44,-66,12,11,'tilrose','m2'),(-18,-4,-24,6,'lawn','c'),(20,2,-27,6,'sandst','c2'),(-17,18,-34,6,'tilnight','c'),(19,24,-40,7,'lawn','m'))):
        x,y,z=2*a,2*(Y0+b),2*c; isl(D,x,y,z,n*2,t_,'nuffb' if i%2 else 'wrose','.' and .12,1,1,1.0,i); crystals(D,x,y,z-n*2-2,8,r); pal=(MARB,SANDY,PINKY,MARB)[i%4]
        if kd[0]=='m': tower(D,x,y-2,z,4,26,pal); chhatri(D,x-9,y+4,z,3,7,pal); chhatri(D,x+9,y+4,z,3,7,pal,'blos1')
        elif kd[0]=='f': haveli(D,side(x-12,y-2,'+y',z),24,2,LANE[i%5],r,8,.2,True,.95); oldtree(D,x+(13 if a<0 else -13),y+6,z,16,9,'mahog',('blos1','blos3','blos2'),r,4,('blos1','blos2'))
        else: chhatri(D,x,y,z,4,8,pal); [shroom(D,x+q,y+5,z,3,6,('mushc','mushp')[q>0]) for q in(-7,7)]
        wfall(w,a+.5,Y0+b+n-.4,c-.2,24,1.6,200+i); hl.append((V3((a,Y0+b+2,c+5)),15))
    emit(w,D,.5,(0,0,0),near=lambda q:False,nm='isles'); halo(w,hl,'#ffb070',.35,1.7,.1,near_=5)
    moon(w,(PX,Y0-62,16),1.55,w.tin+.5,.9); halo(w,[(V3((PX,Y0-58,16)),108)],'#ffe0b0',.7,1.5,.05,near_=9); halo(w,[(V3((PX,Y0-57,16)),190)],'#d080ff',.38,1.4,.05,near_=9)
    stars(w,560,(0,Y0,0),180,250,.95,8,3); skypic(w,'neb_violet.png',(-110,Y0-190,90),130,(0,Y0,0),.9); skypic(w,'galaxy.png',(80,Y0-170,120),70,(0,Y0,0),1.3)
    aurora(w,[(-120,110,Y0-150,10,74,'#50f0c8','#a070ff',12.0),(-100,130,Y0-165,34,70,'#ff80c8','#6a7aff',15.0)],.9); shootstars(w,[(28.3,(50,Y0-140,95),(0,Y0-140,58),.8),(29.6,(-60,Y0-140,100),(-14,Y0-140,66),.8),(31.0,(66,Y0-140,90),(18,Y0-140,56),.8),(31.7,(-30,Y0-140,110),(14,Y0-140,78),.8),(33.0,(70,Y0-140,100),(22,Y0-140,66),.8),(33.7,(-70,Y0-140,96),(-24,Y0-140,60),.8)])
    ye,ze=I[-1]; whale(w,lambda t:(PX-52+8.2*(t-28.6),Y0-38,ze+9+1.2*sin(t*.7),4*sin(t*.8),6*sin(t*.9)),.8,28.2,DUR+.5)
    rr=random.Random(14); puffs(w,[(rr.uniform(-60,60),ye-rr.uniform(-22,110),ze-rr.uniform(10,20),rr.uniform(.8,1.9),i,rr.uniform(-1.5,1.5)) for i in range(40)],('nuffa','puffb','nuffb'))
    orbs(w,('#ffb050','#ff9040','#ffd080'),170,(-24,25,Y0-40,ye+4,ze-10,16),.42,.7,1.0,5,.5,81,shape=lanternq,em=2.2,near_=4)
    fall(w,('#ff9ec8','#ffd8ea','#ffffff','#ff6aa4'),520,(-10,11,Y0-6,ye+12,ze-6,10),(.3,.3,-1.0),.19,.6,2.4,'petal',.6,82); fall(w,('#ff8ac0','#fff0f8','#ffe08a'),200,(-8,9,ye-14,ye+10,ze-2,ze+12),(.3,.2,-.9),.2,.6,2.2,'flower',.6,83); orbs(w,('#fff0b0','#ffc0f0'),110,(-9,10,Y0-4,ye+10,ze-3,6),.06,.8,.4,8,.5,84)
    comet(w,'#ffd060',110,2.0,4.0,2.2,(PX,ye,ze),30.5,DUR+.4,.5,.07,5); comet(w,'#ff80c0',110,2.5,4.4,2.2,(PX,ye,ze),30.8,DUR+.4,.5,.07,6)
