# worlds21.py: Ranjha. Palace over a river, tree of tears, square of taunts with the globe, white palace that falls, giant peacock, sunset clouds, village on a giant throne, Takht Hazara
JHA=PL('nightst','nightcarv','nightjali','nightjalil','warmwin','teald','tealdome',('curt','mari','curt'),'gilt')
def palacewall(S,x0,x1,y,z0,z1,p,r,lit=.7,gap=None,bw=12,bh=14):
    """long palace front that looks to +y: rows of arched lattice windows, carved bands, slim pillars. gap=(x0,x1,z1): great arch in the middle"""
    for x in range(x0,x1+1):
        for z in range(z0,z1+1):
            i=(x-x0)%bw; j=(z-z0)%bh; a=abs(i-(bw-1)/2)
            if gap and gap[0]<=x<=gap[1]:
                m=(gap[0]+gap[1])/2; h=(gap[1]-gap[0])/2+.5; top=gap[2]-max(0,(abs(x-m)/h)**2.2)*h*.9
                if z<=top: continue
                if z<=top+1.6: S[(x,y+1,z)]=p['trim']; S[(x,y,z)]=p['trim']; continue
            b=p['wall']
            if j in(0,1) : b=p['carve']
            elif j==2: b=p['trim'] if i%2 else p['carve']
            elif i in(0,bw-1): b=p['carve']; S[(x,y+1,z)]=p['wall']
            elif a<3.4 and 4<=j<=11-(1 if a>1.6 else 0)-(1 if a>2.6 else 0): b=(p['win'] if ((x-x0)//bw*7+(z-z0)//bh*5)%10<lit*10 else p['jalit']) if a<2.4 or j>4 else p['trim']
            elif a<4.6 and 3<=j<=12: b=p['jal']
            S[(x,y,z)]=b
            if j==1 and i%3==0: S[(x,y+1,z)]=p['trim']
        S[(x,y+1,z1+1)]=p['trim']; S[(x,y,z1+2)]=p['carve']
        if x%3!=0: S[(x,y,z1+3)]=p['carve']
def dropS(k=1.0,c=('tear','cryb','shine')):
    """a glass tear, point up. About 7 x 7 x 13 cells"""
    S={}
    for z in range(0,14):
        R=3.4*math.sqrt(max(0,1-((z-3.4)/3.6)**2)) if z<4 else 3.4*max(0,1-(z-3.6)/10.0)**1.15
        for a,b in cellround(max(.4,R)): S[(a,b,z)]=c[2] if (a==-1 and b>0 and 3<z<8) else c[0] if (a+b+z)%4 else c[1]
    return S
def fluteS(): S={(x,0,0):('gilt' if x%6==0 else 'camel') for x in range(-9,14)}; S.update({(12,-1,-1):'curt',(12,-1,-2):'curt',(12,-1,-3):'curg'}); return S
def buffaloS():
    """a sleepy buffalo with a flower garland. 0.11 m cells, looks to +y"""
    S={}; put3(S,-4,3,-9,6,5,12,'wool'); [put3(S,x,x+1,y,y+1,0,4,'cowb' if False else 'pale') for x in(-4,2) for y in(-8,4)]; put3(S,-2,1,3,6,13,14,'wool'); put3(S,-3,2,6,11,7,13,'wool'); put3(S,-2,1,11,12,7,9,'sheepf'); put3(S,-4,3,-6,1,13,13,'curt'); put3(S,-5,-5,-6,1,9,13,'curt'); put3(S,4,4,-6,1,9,13,'curt')
    for sg in(-1,1):
        for k in range(6): S[(sg*(4+min(k,3)) - (1 if sg<0 else 1)*(sg>0),8-k//2,13+(k if k<3 else 3+(k-3)))]='mahog'
        S[(2 if sg>0 else -3,12,11)]='inkb'
    for x in range(-4,4): 
        for y in(6,7): S[(x,y,13 if abs(x+.5)<3 else 12)]=('mari','bougp','marid')[(x+y)%3]
    [S.__setitem__((x,6,z),('mari','bougp')[(x+z)%2]) for x in(-5,4) for z in range(5,13)]; return S
def hutS(r,wall='mudw',door='dor2'):
    """round thatched hut, 0.2 m cells"""
    S={}
    for a,b in cellround(9):
        d=math.hypot(a,b)
        if d>7.6:
            for z in range(10): S[(a,b,z)]=door if b>0 and abs(a)<2 and z<7 else 'warmwin' if b>0 and 3<abs(a)<6 and 3<z<7 else 'mudq' if z in(1,8) else wall
    for k in range(11):
        for a,b in cellround(12-k*1.1): 
            if math.hypot(a,b)>10-k*1.1: S[(a,b,9+k)]='thatch'
    return S
# ---------------------------------------------------------------- the soul
def soul(t0,t1,P,size=lambda t:1,cw=('#fff0c8','#ffb070')):
    """her soul: a glowing heart in rings of light with a tail of sparks. P(t) = place"""
    e=empty('soul'); H={}
    for x in range(-6,7):
        for z in range(-6,7):
            if heart2(x/4.4,z/4.4):
                for y in(-1,0,1): H[(x,y,z)]='shine' if abs(x)+abs(z)<4 else 'waxhot'
    o=cubes([((x*.016,y*.016,z*.016),(.016,)*3) for x,y,z in H],plainmat('soulc',cw[0],5.5,fog=False),None,'soulc'); o.parent=e; o.visible_shadow=False; show(o,t0,t1)
    for k,(R,n,sp) in enumerate(((.17,20,170),(.23,26,-120))):
        it=[((R*cos(i/n*tau),R*sin(i/n*tau)*.35,R*sin(i/n*tau)),(.013,)*3) for i in range(n)]; q=cubes(it,plainmat('soulr'+str(k),('#ffd890','#ff9ac8')[k],5,fog=False),None,'soulr'); e2=empty('sr'); q.parent=e2; q.visible_shadow=False; e2.parent=e; show(q,t0,t1); anim(e2,lambda t,sp=sp,k=k:((0,0,0),(0,t*sp,30*sin(t*2+k))),t0,t1,True,step=2)
    anim(e,lambda t:(tuple(P(t)),(0,0,0),size(t)),t0,t1,False,True); return e
def movehalo(w,P,s_,c,k,t0,t1,nm='mh',size=None,near_=.05):
    """soft light that follows a place. s_ = its size in metres"""
    o=halo(w,[((0,0,0),s_)],c,k,1.6,.06,near_=near_); show(o,t0,t1)
    for f in range(int(t0*FPS)-1,int(t1*FPS)+2):
        t=f/FPS; o.location=P(t); o.keyframe_insert('location',frame=f)
        if size: o.scale=(max(.001,size(t)),)*3; o.keyframe_insert('scale',frame=f)
    return o
def soultail(P,t0,t1,n=150,seed=3):
    """sparks that stay behind on the way of the soul"""
    r=random.Random(seed)
    for c in('#ffe0a0','#ff9ac8','#ffffff'):
        for j in range(3):
            it=[]; ds=[]
            for _ in range(n//9): u=t0+(t1-t0)*r.random(); q=V3(P(u))+V3((r.gauss(0,.16),r.gauss(0,.16),r.gauss(0,.16))); it.append((tuple(q),(r.uniform(.02,.055),)*3)); ds.append(u-t0)
            o=cubes(it,plainmat('stl'+c,c,4.5,fog=False),None,'stail',dl=lambda q,D={i[0]:d for i,d in zip(it,ds)}:D[tuple(q)]); o.visible_shadow=False; o.modifiers.new('W','NODES').node_group=wavegroup('stl%s%d'%(c,j),t0+.02,t0+.45); show(o,t0,t1+1.0)
# ---------------------------------------------------------------- A. her palace over the river, his bank
YH=-34.0; HZ=5.0
def mahalnadi(w):
    """she stands on the balcony at (PX,YH,HZ) and looks to +y; he sits on the other bank at (PX,0,0)"""
    r=random.Random(4); S={}; y=-71
    palacewall(S,-66,66,y,-2,44,JHA,r,.75,(-8,8,30))
    for x in range(-12,13):                                                      # lit room behind the great arch
        for z in range(9,31): S[(x,y-7,z)]='nightjalil' if (x%6 in(2,3,4) and z%10 in(2,3,4,5,6)) else 'gilt' if z%10==0 or x%6==0 else 'curt'
        for q in range(-7,0): S[(x,y+q,9)]='curt' if abs(x)<4 else 'nightfl'; S[(x,y+q,31)]='nightcarv'
    for sg in(-1,1):
        for z in range(10,29): [S.__setitem__((sg*(6+int(1.6*sin(z*.35))+k),y-2,z),('curt','curtd','mari')[k%3]) for k in range(3)]
        tower(S,sg*22,-69,-2,6,54,JHA); tower(S,sg*46,-69,-2,8,62,JHA)
        for x in(12,34): chhatri(S,sg*x,-73,47,3,7,JHA)
    dome(S,0,-80,46,13,'tealdome','gilt','peab'); dome(S,-32,-80,46,8,'rosedome','gilt'); dome(S,32,-80,46,8,'rosedome','gilt')
    for x in range(-9,10):                                                       # the balcony on carved brackets
        for q in range(-70,-63):
            S[(x,q,9)]='gilt' if x in(-9,9) or q==-64 else ('nightfl' if (x+q)%2 else 'inlay'); S[(x,q,8)]='nightcarv'
            for k in range(1,6):
                if q<-64-k and x%6==0 or (q==-65-k and abs(x)<9): S[(x,q,8-k)]='nightcarv'
            if (q==-64 or x in(-9,9)): S[(x,q,10)]='gilt' if (x+q)%3==0 else 'nightjali'
    for sg in(-1,1):
        for z in range(10,24): S[(sg*8,-65,z)]='gilt' if z in(10,11,22,23) else 'whst'
    dome(S,0,-66,25,9,'tealdome','gilt','peab'); [S.__setitem__((x,q,24),'gilt') for x in range(-9,10) for q in range(-71,-64)]
    emit(w,S,.5,(PX-.25,0,0),near=nof,nm='mah'); B={}
    def edge(x): return -9+2.2*nz(x,1,.08,3)
    for x in range(-90,91):
        for q in range(-14,110):
            if q<edge(x): continue
            h=0 if abs(x)<16 or q<6 else int(max(0,(q-10)*.10+2*nz(x,q,.07,5))) if abs(x)<30 else int(max(0,(abs(x)-26)*.2+3*nz(x,q,.06,5)))
            pth=abs(x+3*sin(q*.12))<2.4
            B[(x,q,h-1)]='brickh' if (q<edge(x)+2 and abs(x)<12) else ('mudq' if (x+q)%2 else 'terracotta') if pth else 'medB' if nz(x,q,.2,7)>.05 else 'medA'
            if q<edge(x)+1: [B.__setitem__((x,q,k),'crystone') for k in(-3,-2)]
            elif not pth and h>=0 and math.hypot(x,q)>4 and r.random()<.24: B[(x,q,h)]=r.choice(('tall_grass','tall_grass','lavender','daisy','poppy','cornflower'))
    emit(w,B,.5,(PX-.25,0,0),near=nof,nm='bank'); T_={}
    oldtree(T_,-17,14,0,17,15,'dkbark',('lfb','hedge','lfa','teald'),random.Random(6),8,('lfa','olive')); oldtree(T_,24,34,1,14,11,'dkbark',('lfb','lfa','dkgrass'),random.Random(7),6,('lfa','olive'))
    for x,q in((-52,40),(56,46),(-40,84),(40,90),(4,104),(-70,70),(72,74)): blossom(T_,x,q,2,9,7,('lfa','dkgrass','lfb'),r,n=4)
    emit(w,T_,.5,(PX,0,0),near=nof,nm='bany'); H_=[]; hs=[hutS(r,'mudw','dor2'),hutS(r,'mudy','dor1')]
    for i,(x,q,rz) in enumerate(((7.5,17,160),(-3.5,25,190),(12.5,24,150),(-13,27,205),(3,33,180))): H_.append((hs[i%2],.24,TR(PX+x,q,.4)@RZ(rad(rz))))
    multiw('huts',H_,w,.03); bf=buffaloS(); multiw('buff',[(bf,.11,TR(PX+4.4,4.4,0)@RZ(rad(140))),(bf,.12,TR(PX+6.6,7.0,0)@RZ(rad(200)))],w)
    water(w,-.62,-66,66,-36,-4,'#16306a',1,.06,.20,2); slabg(w,-240,240,-60,-34,-1.4,'#101c48',.03); slabg(w,-240,240,-6,260,-.9,'#1e4a50',.03)
    D=[]; r2=random.Random(9)
    for i in range(90): D.append((PX+r2.uniform(-20,20)*(1 if i%3 else .3),r2.uniform(-31,-5.5),-.58))
    multiw('diy',[(DIYA,.075,TR(*p)) for p in D],w); flames(w,[((p[0],p[1],p[2]+.16),.30) for p in D[:70]],5,hk=.55); lot=[]
    for i in range(16): x,q=r2.uniform(-9,9),r2.uniform(-28,-7); lot.append(((PX+x,q,-.52),.045,('pink','white','rose')[i%3],-1,.9))
    blooms(w,lot,0,em=.4)
    halo(w,[((PX+x,-34.8+.4,z),3.6) for x in(-14,14,-26,26) for z in(4,11,18)],'#ffb060',.42,1.7,.06); halo(w,[((PX,-37,9.5),9)],'#ffb870',.40,1.7,.05)
    lampstring(w,(PX-4.4,-32.6,11.4),(PX-14,-33.6,10.5),1.4,('#ffd070','#ff9ab8'),12,.2,'#ffb860'); lampstring(w,(PX+4.4,-32.6,11.4),(PX+14,-33.6,10.5),1.4,('#ffd070','#ff9ab8'),12,.2,'#ffb860')
    glowball(w,'rmoon',15,3.0,MOONC,2.0,(PX+6,178,58),'y',None,'#c8b8ff'); halo(w,[((PX+6,172,58),270)],'#a8a0ff',.42,1.5,.03,near_=20); stars(w,560,(0,0,10),175,245,.9,61,3.4); shootstars(w,[(1.5,(50,170,130),(-10,175,88),.7),(2.0,(-50,170,120),(10,175,80),.6)])
    puffs(w,[(PX-50,160,40,3,1,1),(PX+58,165,50,3,2,-1),(PX+10,170,26,3.4,3,.6),(PX-60,-150,60,3,4,1),(PX+60,-150,70,3,5,-1)],('nuffa','nuffb','nuffc'),em=.12)
    lamp(w,(PX+1.1,YH+1.4,HZ+1.2),'#ffd8a8',36,.5); lamp(w,(PX,YH-2.5,HZ+3),'#ffb060',160,.8); lamp(w,(PX-2.4,-1.6,2.6),'#ffc890',90,.8); lamp(w,(PX+7,14,3),'#ffb060',260,.8)
    prop(w,charpai(),.075,(PX+.0,.95,0),90); orbs(w,('#ffe08a','#a8ffd8'),130,(PX-9,PX+9,-30,14,.2,5),.07,1.0,.2,8,.55,601); fall(w,('#ffc4dc','#ffffff','#d8c0ff'),150,(PX-5,PX+5,YH-1,YH+7,HZ-2,HZ+5),(.3,.4,-.5),.09,.6,2.2,'petal',.4,602,.8)
# ---------------------------------------------------------------- B. the tree of tears
def dardpool(w,tk,tb):
    """a banyan hung with glass tears on a still lake. tk: seconds when the two tears fall; tb: when the big one starts to fall. Gives the place of the big tear at the change"""
    r=random.Random(14); S={}
    for x in range(-13,14):
        for y in range(-15,12):
            q=math.hypot(x,y*1.05)+1.0*nz(x,y,.3,2)
            if q<11.5: S[(x,y,-1)]='gilt' if abs(q-9.6)<.5 else ('tilsea' if (x+y)%2 else 'inlay') if q<9 else 'crystone'; S[(x,y,-2)]='clfC'
    oldtree(S,-3,-19,-1,20,17,'dkbark',('peag','lfb','teald','tealdome'),random.Random(3),9,('lfb','tealg','olive'))
    for i in range(26): a=r.random()*tau; q=r.uniform(8.5,11); (S.__setitem__((int(q*cos(a)),int(q*sin(a)),0),r.choice(('lavender','cornflower','tall_grass','daisy'))) if sin(a)<.3 else None)
    emit(w,S,.5,(PX-.25,0,0),near=nof,nm='isl'); water(w,-.50,-90,90,-150,30,'#0e3a5c',1,.04,.10,3); dr=dropS(); it=[]; ln=[]; hl=[]
    for i in range(150):
        x=r.uniform(-7.5,7.5); y=r.uniform(-11,-.9); zt=r.uniform(6.0,9.0); zb=r.uniform(2.25,5.6) if y<-2.2 else r.uniform(2.9,5.0); s_=r.uniform(.026,.050)
        if abs(x)<1.5 and y>-4.5 and zb<4.0: zb=r.uniform(4.0,5.4)
        it.append((dr,s_,TR(PX+x,y,zb)@RZ(r.random()*6))); ln.append(((PX+x,y,(zt+zb+13*s_)/2),(.012,.012,zt-zb-13*s_))); 
        if i%2==0: hl.append(((PX+x,y,zb+4*s_),s_*20))
    multiw('drops',it,w,.25); cubes(ln,plainmat('dlin','#cfe6ff',.7),w,'dlin').visible_shadow=False; halo(w,hl,'#8ad0ff',.34,1.7,.12)
    for i,(sg,t_) in enumerate(((1,tk[0]),(-1,tk[1]))):                          # one tear for each IK
        e=empty('ikd'); kid(noshadow(solo(dr,.030,(-.015,-.015,0),.9,'ikd',w.tin,t_+.42)),e); x=PX+sg*1.12
        anim(e,lambda t,x=x,t_=t_:((x,-.45,2.55-(2.55)*min(1,max(0,(t-t_)/.40))**2),(0,0,t*40),1+.35*sm(t,t_-.35,t_)),w.tin,t_+.42,True,True)
        burst(t_+.40,(x,-.45,.10),['#8ad8ff','#ffffff','#ffe0a0'],70,1.3,.05,1.4,.8,3.0,620+i); halo(w,[((x,-.45,.2),2.4)],'#8ad8ff',.6,1.6,.1,t0=t_+.36)
    BT=V3((PX-.06,.62,1.52)); e=empty('bigd'); kid(noshadow(solo(dr,.036,(-.018,-.018,-.15),.7,'bigd',tb-.1,w.tout)),e); anim(e,lambda t:((BT.x,BT.y,BT.z+3.2*(1-sm(t,tb,w.tout-.12)**.8)),(0,0,0)),tb-.1,w.tout)
    namesign(w,(PX+.10,-3.4,3.25),.052); cubes([((PX+.10+sx,-3.4,5.2),(.03,.03,3.3)) for sx in(-.62,.62)],plainmat('rope_','#c8a468',.1),w,'srope')
    D=[(PX+r.uniform(-26,26),-r.uniform(9,60),-.46) for _ in range(120)]+[(PX+5.6*cos(a),5.0*sin(a)-.6,.02) for a in np.linspace(pi*.95,pi*2.05,15)]; multiw('dpd',[(DIYA,.09 if p[2]<0 else .05,TR(*p)) for p in D],w); flames(w,[((p[0],p[1],p[2]+(.2 if p[2]<0 else .11)),.42 if p[2]<0 else .18) for p in D],6,hk=.5)
    lot=[((PX+r.uniform(-15,15),-r.uniform(9,26),-.40),r.uniform(.05,.09),('pink','violet','white','rose')[i%4],-1,.9) for i in range(22)]; blooms(w,lot,8,em=.45)
    C_={}
    for i,x in enumerate((-78,-52,-24,8,34,62)): H=(14,20,17,24,16,13)[i]; tower(C_,x,-150,-1,4,H,JHA) ; dome(C_,x+12,-154,H//2,7,'tealdome','gilt'); put3(C_,x+4,x+20,-154,-154,-1,H//2,'nightst'); [C_.__setitem__((q,-153,z),'warmwin') for q in range(x+5,x+20,3) for z in range(2,H//2-1,4)]
    emit(w,C_,1,(PX,0,0),near=nof,nm='far'); glowball(w,'dmoon',14,3.0,'#d8e8ff',2.0,(PX-30,-185,52),'y',None,'#8ab8ff'); halo(w,[((PX-30,-180,52),280)],'#7ab0ff',.45,1.5,.03,near_=20); stars(w,480,(0,0,10),175,245,.9,62,3.4); aurora(w,[(-120,120,-165,10,56,'#40e0d0','#8070ff',4.0)],.7)
    lamp(w,(PX+.4,2.4,2.5),'#ffe0c0',44,.8); lamp(w,(PX-1.9,-.9,1.0),'#ffa858',60,.4); lamp(w,(PX+2.1,-.9,1.0),'#ffa858',60,.4); lamp(w,(PX,-6,5),'#50c8ff',260,1.6)
    orbs(w,('#a8e8ff','#ffe0a0'),110,(PX-7,PX+7,-12,2.5,.2,6),.06,.9,.25,8,.55,603); fall(w,('#a8dcff','#e8f6ff'),110,(PX-6,PX+6,-10,.0,.2,6),(.1,.1,-.6),.08,.5,2,'petal',.6,604,1.2); return BT
# ---------------------------------------------------------------- C. the whole world taunts her
def villagerS(robe,hat,skin='skin_',kind=0):
    """a village figure whose arm points straight ahead (+y). Cells of one skin pixel"""
    S={}; put3(S,-4,3,-2,1,0,11,robe); put3(S,-4,3,-2,1,12,23,robe); [S.__setitem__((x,y,z),hat) for x in range(-5,5) for y in range(-3,3) for z in(0,1) if x in(-5,4) or y in(-3,2)]; put3(S,-4,3,-4,3,24,31,skin)
    put3(S,4,6,-1,1,12,23,robe); put3(S,-7,-5,-1,8,19,22,robe); put3(S,-7,-5,9,12,19,22,skin); put3(S,-6,-6,13,15,21,21,skin)
    if kind%2==0: put3(S,-5,4,-5,4,29,33,hat); put3(S,-4,3,-4,3,34,35,hat)
    else: [S.__setitem__((x,y,z),hat) for x in range(-5,5) for y in range(-5,4) for z in range(16,33) if x in(-5,4) or y==-5 or z==32]
    for x in(-3,-2,1,2): S[(x,4,27)]='inkb'; S[(x,4,29)]='inkb'
    for x in(-2,-1,0,1): S[(x,4,25)]='curtd'
    return S
def handS(c='cobwet',d='nightst',n='curt'):
    """giant pointing hand, finger to +y. 0.3 m cells, wrist at y<0"""
    S={}; put3(S,-5,4,-2,7,-3,3,c); put3(S,-4,3,-16,-3,-3,3,d); put3(S,-6,5,-17,-14,-4,4,'gilt'); put3(S,-6,5,-20,-18,-4,4,n); put3(S,-5,-3,8,20,-1,2,c); put3(S,-5,-3,19,20,2,2,'pale')
    for k in range(3): put3(S,-2+k*3-1+(1 if k==0 else 0),-2+k*3+1-(0),8,10,-3,2,c); put3(S,-2+k*3-1,-2+k*3+1,5,8,-5,-4,c)
    put3(S,-7,-6,0,7,0,3,c); return S
def crooked(S,cx,cy,W_,D,H,lean,r,k):
    """crooked house, half-metre cells: leans over the square"""
    wl,tr=(('burgst','burgcarv'),('nightst','nightcarv'),('mahog','brickh'))[k%3]; L=math.hypot(cx,cy) or 1; ux,uy=-cx/L,-cy/L
    for z in range(H):
        q=lean*(z/H)**1.6; ox,oy=int(cx+ux*q),int(cy+uy*q); g=1 if z%11>8 else 0
        for a in range(-W_-g,W_+g+1):
            for b in range(-D-g,D+g+1):
                if abs(a)<W_+g and abs(b)<D+g: continue
                win=z%11 in(3,4,5,6) and ((a+30)%5 in(1,2) if abs(b)>=D else (b+30)%5 in(1,2)); S[(ox+a,oy+b,z)]='redlamp' if win and (a*3+b+z//11)%4==0 else 'warmwin' if win else tr if z%11 in(8,9,10) else wl
    for z in range(12):
        q=lean*1.02; ox,oy=int(cx+ux*q),int(cy+uy*q); R=(1-z/12)*(W_+2.5)
        for a in range(-int(R),int(R)+1):
            for b in range(-int(R),int(R)+1): 
                if max(abs(a),abs(b))>R-2: S[(ox+a,oy+b,H+z)]='curtd' if z%3 else 'darkdome'
def spearS(): S={(0,y,0):'mahog' for y in range(-14,8)}; S.update({(a,y,b):'iron' for y in range(8,13) for a in(-1,0,1) for b in(-1,0,1) if abs(a)+abs(b)<=(1 if y<11 else 0)}); S.update({(a,y,b):'curt' for y in(-14,-13,-12,-11) for a,b in((1,0),(-1,0),(0,1),(0,-1))}); return S
GLB=V3((PX,-8.8,6.6)); GR=4.35
def taanesquare(w,ti,tm,tf):
    """ti: seconds when hands and crowd jab; tm: the arrows come from tm[0] to tm[1]; tf: the change. Gives the front of the globe's sea"""
    r=random.Random(23); S={}
    for x in range(-44,45):
        for y in range(-52,44):
            d=math.hypot(x,y); a=int((math.atan2(y,x)+pi)/tau*24); S[(x,y,-1)]=('redlamp' if abs(d-4.2)<.5 else 'curt' if a%2 else 'nightst') if d<4.8 else 'gilt' if abs(d-5.4)<.6 else ('burgst' if (x//2+y//2)%2 else 'nightst') if d<26 else 'mahog'
    emit(w,S,.5,(PX-.25,0,0),near=nof,nm='sq'); C_={}; k=0
    for R,n,H0 in((25,9,26),(37,12,40)):
        for i in range(n):
            a=pi*1.5+(i-(n-1)/2)*(pi*1.72/n)
            if R==25 and abs(a-pi*1.5)<.55: continue
            crooked(C_,int(R*cos(a)),int(R*sin(a)),r.randint(4,6),r.randint(4,6),H0+r.randint(-4,8),r.choice((5,7,9)),r,k); k+=1
    emit(w,C_,.5,(PX-.25,0,0),near=nof,nm='cro'); slabk(w,-220,220,-240,120,-.6,'#3a1426',.03); VS=[villagerS(a,b,s_,i) for i,(a,b,s_) in enumerate((('mahog','curt','skin_'),('nightst','mari','camel'),('burgst','teald','skin_'),('dkbark','sadcd','camel'),('navy_wool','curtd','skin_'),('waln','olive','camel')))]
    for ri,(R,n,a0,a1) in enumerate(((3.5,13,122,418),(4.9,19,116,424),(6.4,24,112,428))):
        P_=[]
        for i in range(n): a=rad(a0+(a1-a0)*i/(n-1)); q=R+r.uniform(-.25,.25); P_.append((VS[(i*5+ri)%6],PXS*r.uniform(.94,1.08),TR(q*cos(a),q*sin(a),0)@RZ(math.atan2(cos(a),-sin(a)))))
        e=empty('ring%d'%ri); obs=multi('vil%d'%ri,P_,None,.05); [show(o,w.tin,tf+.30) for o in obs]; kid(obs,e)
        anim(e,lambda t,ri=ri:((PX,0,.10*sum(max(0,1-abs(t-q-.05*ri-.06)/.12) for q in ti)),(0,0,2.5*sin(t*2.2+ri*2)),(1-.05*sum(max(0,1-abs(t-q-.05*ri-.06)/.12) for q in ti),)*2+(1-.99*sm(t,tf,tf+.28),)),w.tin,tf+.30,True,True)
    hs_=handS(); hs2=handS('burgst','mahog','mari')
    for i,(x,y,z,s_) in enumerate(((-5.6,-3.2,4.6,.20),(5.8,-2.6,4.3,.20),(-6.6,1.4,3.6,.18),(6.6,1.8,3.7,.18),(-3.4,-6.8,8.2,.22),(3.8,-6.6,8.6,.22))):       # giant hands point at her
        e=empty('hand'); kid(solo(hs_ if i%2 else hs2,s_,(-s_/2,-s_/2,-s_/2),.10,'ghand',w.tin,tf+.3),e); d=(V3((0,0,1.0))-V3((x,y,z))).normalized(); eu=d.to_track_quat('Y','Z').to_euler(); eu=[math.degrees(v) for v in eu]; t0=w.tin+.10+.07*i
        def hp(t,x=x,y=y,z=z,d=d,eu=eu,t0=t0,i=i):
            j=sum(max(0,1-abs(t-q-.03*(i%3)-.05)/.13) for q in ti); return (tuple(V3((PX,0,0))+V3((x,y,z))-d*(7*(1-back((t-t0)/.4)))+d*.75*j),(eu[0]+2*sin(t*3+i),eu[1],eu[2]),(1-.98*sm(t,tf-.02,tf+.26)))
        anim(e,hp,w.tin,tf+.3,True,True)
    sp=spearS()
    for i in range(46):                                                          # arrows of words stick in the ground round her
        a=r.random()*tau; q=r.uniform(.85,2.7); p=V3((PX+q*cos(a),q*sin(a),.18)); d=V3((-.25*cos(a)+r.uniform(-.25,.25),-.25*sin(a)+r.uniform(-.25,.25),-1)).normalized(); t_=tm[0]+(tm[1]-tm[0])*i/46; e=empty('spear')
        kid(solo(sp,.045,(-.0225,-.0225,-.0225),.12,'spear',t_-.22,tf+.26),e); eu=[math.degrees(v) for v in d.to_track_quat('Y','Z').to_euler()]
        anim(e,lambda t,p=p,d=d,t_=t_,eu=eu:(tuple(p-d*.35-d*11*max(0,(t_-t)/.22)),(eu[0]+7*math.exp(-max(0,t-t_)*9)*sin((t-t_)*60)*(t>t_),eu[1],eu[2]),1-.98*sm(t,tf,tf+.24)),t_-.22,min(t_+.4,tf),True,True)
        e.keyframe_insert('scale',frame=tf*FPS); e.scale=(.02,)*3; e.keyframe_insert('scale',frame=(tf+.24)*FPS)
        if i%5==0: burst(t_,(p.x,p.y,.05),['#ff5a4a','#ffb060'],20,.8,.05,.8,.5,2.2,640+i)
    G_={}; Rg=15; c=GR/Rg                                                       # the globe: sea, land, little crooked houses and towers all over it
    for x in range(-Rg-1,Rg+1):
        for y in range(-Rg-1,Rg+1):
            for z in range(-Rg-1,Rg+1):
                d=math.sqrt((x+.5)**2+(y+.5)**2+(z+.5)**2)
                if Rg-1.6<d<=Rg: lnd=nz(x,y,.17,z*.17+4)>.02 and not(y>8 and math.hypot(x,z)<8); G_[(x,y,z)]='cryb' if y>8 and math.hypot(x,z)<8 else ('medA','curt','autB')[int(abs(nz(x,z,.1,y*.1))*9)%3] if lnd else ('seaa' if (x+y+z)%3 else 'seab')
    e=empty('globe'); kid(solo(G_,c,(0,0,0),.35,'globe',w.tin,tf+.32),e); HS=[]; tw={}; put3(tw,-1,1,-1,1,0,5,'burgst'); put3(tw,-1,1,-1,1,3,3,'warmwin'); put3(tw,-2,2,-2,2,6,6,'curt'); put3(tw,-1,1,-1,1,7,7,'curt'); tw[(0,0,8)]='gilt'; t2={}; put3(t2,-1,1,-1,1,0,10,'nightst'); put3(t2,-1,1,-1,1,5,6,'redlamp'); put3(t2,-1,1,-1,1,11,12,'mari'); t2[(0,0,13)]='gilt'
    for i in range(64):
        v=V3((r.gauss(0,1),r.gauss(0,1),r.gauss(0,1))).normalized()
        if v.y>.72: continue
        HS.append(((tw,t2)[i%2],.11+.05*r.random(),Matrix.Translation(v*GR*.97)@v.to_track_quat('Z','Y').to_matrix().to_4x4()))
    obs=multi('ghouse',HS,None,.12); [show(o,w.tin,tf+.32) for o in obs]; kid(obs,e)
    anim(e,lambda t:(tuple(GLB+V3((0,0,.12*sin(t*2)))),(0,8*sin((t-w.tin)*1.0),(t-w.tin)*-30),1-.98*sm(t,tf,tf+.30)),w.tin,tf+.32,True,True); rg=[]
    for i in range(150): a=i/150*tau; rg.append(((6.2*cos(a),6.2*sin(a),0),(.16,.16,.16)))
    o=cubes(rg,plainmat('gring','#ff7a50',3.4,fog=False),None,'gring'); o.visible_shadow=False; e=empty('gring'); o.parent=e; show(o,w.tin,tf+.3); anim(e,lambda t:(tuple(GLB),(24,14,t*50),1-.98*sm(t,tf,tf+.28)),w.tin,tf+.3,True,True)
    SU=(PX+10,-190,40); glowball(w,'tsun',20,3.0,'#ff5a3a',2.4,SU,'y',None,'#ff9a50'); halo(w,[((SU[0],-184,SU[2]),330)],'#ff4a50',.62,1.5,.04,near_=20); puffs(w,[(PX-60,-150,60,4,1,3),(PX+50,-155,72,4,2,-3),(PX-10,-160,88,4,3,2),(PX+80,-150,40,4,4,-2)],('curtd','mahog','shadow'),em=.10)
    for x,y in((-3.2,-2.6),(3.4,-2.4),(-2.8,2.6),(3.0,2.5)): lamp(w,(PX+x,y,2.0),'#ff6a40',90,.6)
    lamp(w,(PX+.5,2.8,2.8),'#ffe0c8',70,.8); lamp(w,(PX,-6,3),'#ff50a0',300,1.6); fall(w,('#ff7a3a','#ffc060','#ff4a5a'),320,(PX-8,PX+8,-12,6,.2,10),(.5,.3,1.2),.06,.7,1,'box',3.2,605,1.1); return GLB+V3((0,GR+.02,0))
# ---------------------------------------------------------------- D. the white palace that falls
def safedmahal(w,ye,falls,tsink):
    """white and gold palace above the clouds, a causeway with red carpet to its broken edge at ye. falls: seconds when the minarets go"""
    r=random.Random(33); S={}; W_=PL('whst','whcarv','whjali','whjalil','warmwin','bluedoor','whitedome',('curt','mari','curt'),'gilt'); a0=set(bpy.data.objects)
    palacewall(S,-42,42,-34,0,37,W_,r,.5,(-9,9,29)); 
    for x in range(-10,11):
        for z in range(0,31): S[(x,-42,z)]='gilt' if x%5==0 or z%8==0 else 'whjalil'
    dome(S,0,-46,40,15,'whitedome','gilt','cordome'); [dome(S,sg*24,-44,40,8,'whitedome','gilt') for sg in(-1,1)]; [chhatri(S,x,-36,40,3,6,W_) for x in(-34,-14,14,34)]
    emit(w,S,.5,(PX-.25,0,0),near=nof,nm='pal'); pal=[o for o in bpy.data.objects if o not in a0]
    for o in pal:
        for f in range(int(tsink*FPS)-1,int((w.tout+1.0)*FPS)): t=f/FPS; o.location=(0,0,-11*sm(t,tsink,tsink+1.0)**1.4+.10*sin(t*50)*sm(t,tsink-.2,tsink)); o.keyframe_insert('location',frame=f)
    F_={}; Y1=int(ye*2)
    for x in range(-46,47):
        for y in range(-46,Y1+1):
            wd=46 if y<-6 else 15+int(3*nz(1,y,.2,3)); lim=Y1-int(1.5+2.0*abs(nz(x,2,.45,4)))
            if abs(x)>wd or y>lim: continue
            F_[(x,y,-1)]='curt' if abs(x)<3 else 'gilt' if abs(x)==3 else ('marble' if (x//2+y//2)%2 else 'marbleb') if abs(x)<11 else 'medA' if abs(x)>12 else 'whcarv'; e_=min(wd-abs(x),lim-y)
            if e_<9:
                for k in range(2,2+int(9-e_)): F_[(x,y,-k)]='clfA' if k%3 else 'whst'
            if abs(x)>12 and r.random()<.4: F_[(x,y,0)]=r.choice(('tulip','daisy','poppy','lavender'))
    emit(w,F_,.5,(PX-.25,0,0),near=nof,nm='flo'); mt={}; tower(mt,0,0,0,3,36,W_)
    for i,(sg,y) in enumerate(((-1,-9.5),(1,-9.5),(-1,-3.6),(1,-3.0),(-1,2.4),(1,3.2))):               # six minarets topple outwards
        e=empty('minar'); kid(solo(mt,.36,(-.18,-.18,0),.05,'minar',w.tin+.02,w.tout+.5),e); tf=falls[(5-i)//2]+.07*(i%2)
        def mp(t,sg=sg,y=y,tf=tf): u=min(1,max(0,(t-tf)/.75)); u=u*u; return ((PX+sg*(6.3+1.6*u),y,-3.0*u-22*max(0,t-tf-.6)**2),(24*u*(-1 if y>0 else 1)*.4,sg*88*u,0),max(.01,back((t-w.tin-.08-.04*(y+10)/3)/.4)))
        anim(e,mp,w.tin,w.tout+.5,True,True); burst(tf+.42,(PX+sg*7.5,y,1.4),['#ffffff','#ffd890','#ff9ab8'],90,4.2,.16,2.4,1.1,.7,660+i)
    for sg in(-1,1):
        FB_={}; flowerbank(FB_,sg*8 if sg>0 else -13,13 if sg>0 else -8,-22,0,0,r,('bougp','blos1','white','mari','blos3'),5,'whcarv'); emit(w,FB_,.25,(PX,-1,0),near=nof,nm='fb%d'%sg)
    glowball(w,'psun',15,2.6,'#fff0b8',3.2,(PX-26,-190,62),'y',None,'#ffb060'); halo(w,[((PX-26,-184,62),310)],'#ffc880',.6,1.5,.03,near_=20); puffs(w,[(PX+r.uniform(-50,50),r.uniform(-90,60),r.uniform(-20,-12),r.uniform(1.6,2.8),i,r.uniform(-1,1)) for i in range(30)]+[(PX-70,-160,70,3.4,31,1),(PX+60,-165,80,3.4,32,-1)],('white','puffb','puffc'),em=.25)
    fall(w,('#ffb0c8','#ffffff','#ffd070'),320,(PX-7,PX+7,-9,ye+6,.2,8),(.4,.6,-1.0),.12,.6,2.4,'petal',.4,606,1.6); lamp(w,(PX+1.5,5,3.4),'#fff0dc',60,1.0); burst(tsink+.25,(PX,-16,7),['#ffffff','#ffd890'],160,12,.5,4,1.3,.5,667)
def tajS():
    """her crown, one skin pixel per cell"""
    S={}
    for x in range(-5,5):
        for y in range(-5,5):
            if x in(-5,4) or y in(-5,4):
                for z in range(5 if (x+y)%3==0 else 2): S[(x,y,z)]='shine' if z==4 else 'curt' if z==1 and (x+y)%4==0 else 'gilt'
    for z in range(5,8): S[(-1,4,z)]=S[(0,4,z)]='gilt' if z<7 else 'hrt'
    return S
# ---------------------------------------------------------------- the giant peacock
def featherS(L=42,R=6):
    """one tail feather: bottom at z=0, eye at the top, front to +y"""
    S={}
    for z in range(L-2): 
        S[(0,0,z)]='gilt' if z%4==0 else 'peag'; q=min(2,z//9)
        if z%2==0: [S.__setitem__((sg*k,0,z+(k if k<3 else 2)),'tealg' if (z//2+k)%2 else 'peag') for k in range(1,q+1) for sg in(-1,1)]
    for x in range(-R,R+1):
        for z in range(-R-1,R+3):
            d=math.hypot(x,(z-.5)*.86); b=None
            if d<=R*.98: b='sunh' if d>R*.80 else 'tealg' if d>R*.56 else 'gilt' if d>R*.46 else 'peab' if d>R*.22 or (z<0 and x==0) else 'cryb'
            if b: S[(x,0,L+z)]=b; (S.__setitem__((x,1,L+z),b) if d<R*.46 else None)
    return S
MC=.12; TAIL=V3((0,-1.75,-.42)); NF=17
def morS():
    """body, neck and head. 0.12 m cells; the top of its back is z=0, it looks to +y"""
    S={}
    for x in range(-9,10):
        for y in range(-19,16):
            for z in range(-15,1):
                d=(x/8.2)**2+((y+2)/16.0)**2+((z+7)/7.4)**2
                if .70<d<=1: S[(x,y,z)]='gilt' if (y%6==0 and (x+z)%3==0) else ('peab' if (x+y+z)%5 else 'lapis') if y>-6 else ('peag' if (x+z)%3 else 'tealg')
    for k in range(27):                                                          # neck
        u=k/26; cy_=9+11*u+2.2*sin(u*pi); cz=-7+26*u; R=5.0*(1-u)+2.7*u
        for a in range(-6,7):
            for b in range(-6,7):
                q=math.hypot(a,b)
                if R-1.8<q<=R: S[(a,int(cy_)+b,int(cz))]=S[(a,int(cy_)+b,int(cz)+1)]='gilt' if k%7==3 and (a+b)%2 else 'peab' if (a+k)%3 else 'cryb' if k>12 else 'lapis'
    hx,hy,hz=0,21,22
    for x in range(-4,5):
        for y in range(-4,5):
            for z in range(-4,5):
                if math.sqrt(x*x+y*y+z*z)<=3.9: S[(x,hy+y,hz+z)]='peab' if z<2 else 'lapis'
    for k in range(5): put3(S,-1 if k<3 else 0,1 if k<3 else 0,hy+4+k,hy+4+k,hz-1-k//3,hz+(0 if k>2 else 1)-k//3,'gilt')
    for sg in(-1,1):
        for y,z,b in((1,1,'white'),(0,1,'white'),(2,1,'white'),(1,2,'white'),(1,0,'white'),(2,2,'white'),(0,0,'white')): S[(sg*4,hy+y,hz+z)]=b
        S[(sg*4,hy+1,hz+1)]='inkb'; S[(sg*4,hy+2,hz+1)]='inkb'
    for i in range(-2,3):                                                        # crest
        for k in range(1,8): S[(int(round(i*.56*k)),hy-1-(k//3),hz+3+k-abs(i)//2*(k//4))]='gilt'
        q=int(round(i*.56*8)); [S.__setitem__((q+a,hy-3,hz+11+b-abs(i)),'sunh' if a==0 and b==0 else 'peab' if a and b else 'cryb') for a in(-1,0,1) for b in(-1,0,1)]
    for x in range(-5,6):                                                        # saddle cloth
        for y in range(-9,7):
            b='gilt' if abs(x)==5 or y in(-9,6) else 'curt' if (x+y)%4 else 'mari'; S[(x,y,1)]=b
        for z in(0,-1,-2): [S.__setitem__((sg*6,y,z),'gilt' if z==-2 and y%2 else 'curt') for sg in(-1,1) for y in range(-9,7)]
    for a in range(-6,7):                                                        # garland on the breast
        S[(a,int(15+2*math.sqrt(max(0,1-(a/7)**2))),int(-1-3.2*math.sqrt(max(0,1-(a/7)**2))))]=('mari','bougp','marid')[a%3]
    for sg in(-1,1): put3(S,sg*3-1,sg*3,-1,0,-20,-14,'gilt'); put3(S,sg*3-2,sg*3+1,-1,3,-21,-21,'gilt')
    return S
def mwingS():
    S={}
    for i in range(27):
        n=int(7+7*sin(min(1,i/18)*pi*.62)); tip=1 if i%3==0 else 0
        for k in range(-n-tip,4): 
            if i>22 and k>1-(i-22): continue
            S[(i,k-int(i*.22),0)]='gilt' if k==3 or k==-3 else 'sunh' if k<=-n else 'peab' if k>-3 else ('tealg','peag','tealg')[i%3] if k>-n*.7 else 'coralb'
    return S
def mor(t0,t1,P,flap,topen,yaw=lambda t:(0,0,0)):
    """the giant peacock that belongs to no world. P(t): place of the top of its back. flap(t): 1 = wings beat, 0 = folded. topen: second when the tail opens"""
    E=empty('mor'); kid(solo(morS(),MC,(-MC/2,-MC/2,-MC),.10,'mor',t0,t1),E); anim(E,lambda t:(tuple(P(t)),yaw(t)),t0,t1,True)
    wg_=mwingS()
    for sg in(-1,1):
        e=empty('mwing'); kid(solo(wg_ if sg>0 else {(-x-1,y,z):b for (x,y,z),b in wg_.items()},MC,(0,-MC/2,-MC/2),.22,'mwing',t0,t1),e); e.parent=E
        anim(e,lambda t,sg=sg:((sg*.80,.25,-.35),(0,-sg*lerp(-68,8+34*sin(t*13.5),flap(t)),-sg*lerp(62,6,flap(t)))),t0,t1,True)
    f1,f2=featherS(),featherS(27,5); from mathutils import Quaternion
    def frame(d,n): d=d.normalized(); x=n.cross(d).normalized(); n=d.cross(x); return Matrix((x,n,d)).transposed().to_quaternion()
    for row,(S,n,sz) in enumerate(((f1,NF,.108),(f2,NF-3,.108))):
        for i in range(n):
            u=(i-(n-1)/2)/((n-1)/2); a=rad(88*u); e=empty('mfea'); kid(solo(S,sz,(-sz/2,-sz/2,0),.42,'mfea',t0,t1),e); e.parent=E; e.rotation_mode='QUATERNION'; e.location=TAIL+V3((.12*u,.07*row+.012*(i%2),0))
            q0=frame(V3((.20*u,-1,-.10+.03*(i%3))),V3((.10*u,0,1))); q1=frame(V3((sin(a),-.16,cos(a))),V3((0,1,.16))); tk=topen+.16*abs(u)+.05*row; pq=None
            for f in range(int(t0*FPS)-1,int(t1*FPS)+2):
                t=f/FPS; k=back((t-tk)/.42,1.4); q=q0.slerp(q1,max(0,min(1,k)))@Quaternion((1,0,0),.05*sin(t*5+i*.7)*(1 if t<tk else .4)); 
                if pq and pq.dot(q)<0: q.negate()
                pq=q.copy(); e.rotation_quaternion=q; e.keyframe_insert('rotation_quaternion',frame=f); kk=1+.55*max(0,min(1.08,k)); e.scale=(kk,)*3; e.keyframe_insert('scale',frame=f)
    return E
# ---------------------------------------------------------------- E. sunset clouds
def shaambadal(w,y0,y1):
    r=random.Random(44); S={}
    for i,(x,y,z,n) in enumerate(((-24,-22,-3,8),(26,-30,2,9),(-34,12,5,9),(30,22,-6,8),(-16,-52,-8,10),(18,-60,8,11),(-50,-50,12,12),(52,-46,-2,12))):
        a,b,c=int(x*2),int((y0+y)*2),int(z*2); isl(S,a,b,c,n,('medB','blos2','medA')[i%3],('clfB','clfC')[i%2],.3,1,1,1.6,i); blossom(S,a-2,b+1,c,7,5,(('blos1','blos3','blos2'),('mari','autD','coralb'),('wist1','wist2','nuffa'))[i%3],r,n=4); wfall(w,PX+x+n*.42,y0+y+.5,z-.3,16,1.6,i)
    emit(w,S,.5,(PX,0,0),near=nof,nm='isl'); puffs(w,[(PX+r.uniform(-85,85),y0+r.uniform(-150,50),r.uniform(-34,-24),r.uniform(1.4,2.4),i,r.uniform(-1.2,1.2)) for i in range(34)]+[(PX-52,y0-150,26,2.6,70,1),(PX+62,y0-155,44,2.8,71,-1),(PX-20,y0-160,66,2.6,72,1)],('cnA','cnB','cnC'),em=.06)
    SU=(PX+8,y0-185,30); glowball(w,'bsun',20,3.0,'#ffb050',2.0,SU,'y',None,'#ff7a6a'); halo(w,[((SU[0],SU[1]+5,SU[2]),330)],'#ff9a60',.62,1.5,.03,near_=20); stars(w,300,(0,y0,20),170,240,.8,63,3); shootstars(w,[(10.4,(60,y0-160,120),(-10,y0-165,80),.8),(11.0,(-60,y0-160,130),(0,y0-165,90),.7)])
    K_=[(PX+r.uniform(-32,32),y0-r.uniform(8,70),r.uniform(-7,22)) for _ in range(60)]; o=cubes([(p,(.6,.6,.85)) for p in K_],plainmat('plant','#ffb050',3.2,fog=False),w,'lan'); o.visible_shadow=False; halo(w,[(p,3) for p in K_],'#ff9a40',.42,1.7,.12)
    for k in range(10):
        b=paperbird(.30+.05*(k%3),('#7af0c0','#fff0c0','#ff9ac0')[k%3],1.0); flypath(b,lambda t,k=k:V3((PX+(-1 if k%2 else 1)*(2.6+.55*k)+.5*sin(t*2+k),y0-3-1.1*k+(t-w.tin)*7.2,1.6+.8*sin(t*2.4+k*1.7)+.35*(k%4)-.8)),w.tin,w.tout)
    lamp(w,(PX+2.4,y0+6,3.0),'#ffe0c8',120,1.0); fall(w,('#ffc4dc','#ffe0a0','#ffffff'),320,(PX-7,PX+7,y0-10,y1+10,-4,7),(.4,-6.0,-.4),.10,.6,2.4,'petal',.6,607,1.8); orbs(w,('#ffd890','#ff9ac8'),110,(PX-8,PX+8,y0-12,y1+8,-4,7),.07,1.0,.25,8,.5,608)
# ---------------------------------------------------------------- F. five rivers and the village on a throne
TBK=26.0
def takhtland(w,yf):
    """five rivers far below, ahead a golden throne as big as a hill with a village on its seat. Gives (front edge of the seat, front of the back rest)"""
    r=random.Random(55); G_={}; rv=lambda i,y:(-70+35*i)*(1-.72*sm(y,-60,90))+14*sin(y*.035+i*1.7)
    for x in range(-60,61):
        for y in range(-20,66):
            X,Y=x*4,y*4; d=min(abs(X-rv(i,Y)) for i in range(5)); q=int(nz(x//3,y//3,.9,3)*9+9)
            G_[(x,y,0)]='seab' if d<5 and (x+y)%3 else 'seaa' if d<7 else 'sand' if d<10 else ('medA','lawn','corA','medB','autA','lawnb','sunny','medA','corB')[q%9]
            if d>12 and r.random()<.16: G_[(x,y,1)]='lime_leaves' if r.random()<.6 else 'mari'
    emit(w,G_,4,(PX,yf-6,-46),near=nof,nm='land'); S={}; y0=int(TBK)
    for x in range(-17,18):                                                      # 1 m blocks: seat, legs, arms, back
        for y in range(0,27):
            for z in range(-9,0):
                if abs(x)==17 or y in(0,26) or z in(-1,-9): S[(x,y,z)]=('medA' if (x+y)%3 else 'lawn') if z==-1 and 0<y<26 and abs(x)<16 else 'giltcarv' if z in(-2,-8) or x%6==0 else 'curt' if -7<z<-3 and y==0 else 'gilt'
        for z in range(0,27):
            top=20+6*math.sqrt(max(0,1-(x/17.5)**2))+(1.5*abs(sin(x*.55)))
            if z<=top: S[(x,27,z)]='gilt' if z>top-1.5 or abs(x)>15 or z%9==0 else 'giltcarv' if abs(x)>13 or z<2 else ('curt' if (x+z)%4 else 'curtd'); S[(x,28,z)]='giltcarv'
    for sg in(-1,1):
        for y in range(0,27):
            for z in range(0,7): S[(sg*17,y,z)]='gilt' if z in(6,) or y in(0,26) else 'giltcarv' if (y+z)%4 else 'peab'
            for q in(18,): S[(sg*q,y,6)]='gilt'
        tower(S,sg*17,1,7,2,5,PL('gilt','giltcarv','giltjali','warmwin','warmwin','curt','peab',('curt','mari','curt'),'gilt')); [put3(S,sg*17-1,sg*17+1,y,y+2,-24,-10,'giltcarv') for y in(0,23)]; dome(S,sg*17,27,27 if False else 20,3,'peab','gilt')
    dome(S,0,28,27,3,'curt','gilt'); emit(w,S,1,(PX-.5,yf+y0,-7),near=nof,em=.06,nm='thr'); V_=[]; T_={}; hs=[kothi(a,b,random.Random(i)) for i,(a,b) in enumerate((('hcream','roofc'),('hpink','rooft'),('hsky','roofv'),('hlem','roofc'),('hmint','roofo')))]
    for i in range(38): x=r.uniform(-14.5,14.5); y=r.uniform(5,24); V_.append((hs[i%5],.34,TR(PX+x,yf+y0+y,-7)@RZ(rad(180+r.uniform(-30,30)))))
    multiw('thv',V_,w,.10)
    for i in range(20): blossom(T_,int(r.uniform(-14,14)*2),int((yf+y0+r.uniform(3,24))*2),-14,6,4,(('blos1','blos3','blos2'),('mari','lemonb','sunh'),('lime_leaves','lfb','hedge'))[i%3],r,n=3)
    emit(w,T_,.5,(PX,0,0),near=nof,em=.08,nm='tht'); [wfall(w,PX+x,yf+y0-.6,-7.6,26,2.4,int(x)+30) for x in(-13,-9.8,9.8,13)]
    puffs(w,[(PX+r.uniform(-90,90),yf+r.uniform(0,150),r.uniform(-42,-34),r.uniform(1.0,1.7),i,r.uniform(-1,1)) for i in range(16)]+[(PX-60,yf+160,40,3.6,42,1),(PX+56,yf+165,50,3.6,43,-1)],('white','puffb','puffc'),em=.12)
    SU=(PX,yf+200,44); glowball(w,'fsun',22,3.0,'#ffd870',2.0,SU,'y',None,'#ffc070'); halo(w,[((SU[0],SU[1]-6,SU[2]),360)],'#ffd080',.62,1.5,.03,near_=20); halo(w,[((PX,yf+y0+20,4),40)],'#ffd890',.35,1.6,.04,near_=6); lamp(w,(PX+1.6,yf-4,4),'#fff0d8',120,1)
    fall(w,('#ffc4dc','#ffffff','#ffe0a0'),220,(PX-8,PX+8,yf-8,yf+18,-5,8),(.3,-6,-.4),.10,.6,2.4,'petal',.5,609,2.2); return V3((PX,yf+y0-.9,-10.6)),V3((PX,yf+y0+26.2,9.0))
# ---------------------------------------------------------------- G. Takht Hazara
def hazara(w,yg,ti,tn):
    """the painted village court at sunrise. ti: ISHQ, first flowers; tn: the tail opens, everything blooms"""
    r=random.Random(66); S={}; Y=int(yg*2)
    for sg in(-1,1):
        for k,(y,wd,fl) in enumerate(((-62,24,2),(-37,16,3),(-20,24,2),(6,16,2))): haveli(S,side(-19 if sg<0 else 20,Y+y,'+x' if sg<0 else '-x'),wd,fl,VIL[(k+(sg>0))%3],r,9,.5,False,.5)
    emit(w,S,.5,(PX-.25,0,0),near=nof,nm='vil'); P_={}
    def fl(x,y): d=math.hypot(x,y-Y); a=int((math.atan2(y-Y,x)+pi)/tau*20); return 'gilt' if abs(d-6.4)<.5 or abs(d-12)<.5 else ('bougp' if a%2 else 'mari') if 5<d<6.4 else ('mudq' if (x+y)%2 else 'terracotta') if d<12 else 'mudf' if (x//2+y//2)%2 else 'mudp'
    for x in range(-19,20):
        for y in range(Y-90,Y+24): P_[(x,y,-1)]=fl(x,y)
    emit(w,P_,.5,(PX-.25,0,0),near=nof,nm='court'); slabg(w,-240,240,yg-260,yg+80,-.30,'#7ab060',.05); mandala(w,PX,yg,2.4,.07,('#fff6e0','#ff3a7a','#ffc42a','#20c0b8','#ff7a2c'),.03,14,.35)
    T_={}
    for i,(x,y) in enumerate(((-14,-14),(15,-16),(-16,-44),(17,-46),(-24,-80),(24,-82),(-40,-100),(40,-104),(-16,10),(17,12))): blossom(T_,x,Y+y,0,11,7,(('blos1','blos2','blos3'),('mari','lemonb','sunh'),('blos2','wist1','blos1'))[i%3],r,'dkbark',5)
    emit(w,T_,.5,(PX,0,0),near=nof,em=.10,nm='tre'); bf=buffaloS(); multiw('bufs',[(bf,.11,TR(PX-4.6,yg-4.2,0)@RZ(rad(-40))),(bf,.12,TR(PX+5.0,yg-6.0,0)@RZ(rad(30)))],w)
    prop(w,charpai(),.075,(PX+4.2,yg-1.6,0),70); [prop(w,potS(c,('white','sunh')[i%2]),.08,(PX+x,yg+y,0)) for i,(x,y,c) in enumerate(((-3.2,-1.4,'terracotta'),(-3.7,-.8,'mesa1'),(3.4,-.2,'teal_wool'),(3.9,.6,'terracotta')))]
    for i,yy in enumerate((-3.5,-9,-15,-22)): garland(w,(PX-8.6,yg+yy,7.8+.5*(i%2)),(PX+8.6,yg+yy-.6,8.2),1.6,MARI,.2); flags(w,(PX-8.6,yg+yy-2,9.4),(PX+8.6,yg+yy-2.6,9.6),1.4,('#ff4a78','#ffc83c','#2ab0a4','#fff4e0','#6a7af0'),.42)
    B0=[]; r3=random.Random(5)
    for i in range(16): sg=-1 if i%2 else 1; B0.append(((PX+sg*r3.uniform(2.3,5.4),yg+r3.uniform(-5.5,2.2),r3.uniform(.5,1.7)),r3.uniform(.075,.13),('pink','gold','rose','fire','violet','white')[i%6],(ti if i<8 else tn)+.05*(i%8),1.0))
    blooms(w,B0,44); stems(w,B0,0)
    for i,(x,y,z,s_,c,d) in enumerate(((-7,-34,16,.13,'bougp','sunh'),(8,-38,19,.13,'teald','white'),(-2,-52,25,.16,'curt','sunh'),(12,-60,28,.16,'mari','bougp'),(-14,-58,24,.16,'cryb','white'))):
        e=empty('kite'); kid(noshadow(solo(kiteS(c,d),s_,None,.35,'kite',w.tin+.1,99)),e); anim(e,lambda t,x=x,y=y,z=z,i=i:((PX+x+1.2*sin(t*1.7+i),yg+y,z+.8*sin(t*2.3+i)-14*(1-back((t-w.tin)/.6))),(8*sin(t*2+i),14*sin(t*1.6+i),10*sin(t*1.3+i))),w.tin,DUR,True,step=2)
    H_={}
    for x in range(-90,91):
        h=int(10+7*nz(x,1,.05,2)+6*nz(x,3,.13,2)); 
        for y in range(3): [H_.__setitem__((x,y,z),('medB','medA','lawn')[(x//4+z//3)%3]) for z in range(max(0,h-3-y*2),h-y*2)]
    emit(w,H_,2,(PX,yg-150,-4),near=nof,nm='hill'); SU=(PX,yg-190,34); glowball(w,'hsun',26,3.0,'#ffc860',1.7,SU,'y',None,'#ff9a6a'); halo(w,[((SU[0],SU[1]+6,SU[2]),380)],'#ffc070',.65,1.5,.03,near_=20); rays(w,None,[((PX+x*3,yg-60,30),(PX+x,yg+1,0),2.8) for x in(-4,-1.4,1.4,4)],'#ffe8b8',.6,.32,w.tin+.3)
    puffs(w,[(PX-60,yg-165,64,3.4,1,1.5),(PX+58,yg-165,74,3.4,2,-1),(PX-10,yg-170,96,3.4,3,1)],('white','cnA','cnB'),em=.2); lamp(w,(PX+1.6,yg+3.6,3.2),'#fff0dc',70,1.0); lamp(w,(PX-2,yg-3.6,3.6),'#ffd890',160,1.2)
    fall(w,('#ff9dc3','#ffd070','#ffffff'),420,(PX-7,PX+7,yg-11,yg+7,.2,9),(.3,.25,-1.0),.13,.6,2.4,'flower',.45,610,2.2); fall(w,('#ffc4dc','#ffffff'),260,(PX-7,PX+7,yg-11,yg+7,.2,9),(.4,.3,-.8),.12,.6,2.4,'petal',.45,611,2.0); orbs(w,('#fff0b0','#ffc0e0'),70,(PX-7,PX+7,yg-9,yg+4,.4,6),.06,.9,.25,8,.5,612); butterflies(w,(('#ffb03a','#fff0b0'),('#7ac8ff','#f0faff'),('#ff8ac0','#fff0fa')),18,(PX-4,PX+4,yg-5,yg+1,.5,1.4),.2,9,1.0,2.6)
