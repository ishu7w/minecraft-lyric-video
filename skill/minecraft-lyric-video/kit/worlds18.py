# ================= eleventh set, made for I Think They Call This Love: a land that is a face, stone garden, desert diner, card kingdom, book tower, pop-up book. Load after worlds17.py =================
PX=.5; SEE.add("grey_leaves")
GLOWB.update({'skA':.10,'skB':.10,'skC':.14,'skD':.08,'skP':.22,'lipA':.14,'lipB':.2,'lipC':.3,'iriA':.5,'iriB':1.1,'iriC':1.7,'pupl':.05,'eywh':.62,'haA':.06,'haB':.08,'haC':.04,'haD':.12,'qlA':.08,'qlB':.08,'qlC':.08,'qlD':.08,'qlE':.08,'qlF':.08,
 'dinr':.10,'dinw':.12,'dinb':.12,'vinr':.12,'crdw':.18,'crde':.1,'crdr':.16,'crdb':.16,'brdr':.08,'brdw':.08,'bshA':.10,'bshB':.10,'bshC':.10,'bshD':.10,'ppw':.16,'ppk':.10,'ppp':.14,'ppr':.16,'ppb':.14,'ppt':.12,'ppy':.2,'ppg':.12,'ppn':.08,'ppo':.16,'ppv':.14})
FC=V3((PX,-7.0,-33.0))                         # middle of the face
EYL=lambda sg:V3((PX+sg*7.2,-10.4,-33.0)); GLINT=V3((PX+7.2+1.5,-10.4-1.5,-32.72)); PUP=V3((PX-7.2,-10.4,-32.86))
def anim(e,fn,t0,t1,rot=False,sc=False,step=1):
    """fn(t) -> (place, turn in degrees, scale) as far as asked for"""
    for f in range(int(t0*FPS)-1,int(t1*FPS)+2,step):
        r=fn(f/FPS); e.location=r[0]; e.keyframe_insert('location',frame=f)
        if rot: e.rotation_euler=[rad(q) for q in r[1]]; e.keyframe_insert('rotation_euler',frame=f)
        if sc: q=r[2] if hasattr(r[2],'__len__') else (r[2],)*3; e.scale=[max(.001,k) for k in q]; e.keyframe_insert('scale',frame=f)
def back(u,k=1.9): u=min(max(u,0),1); return 1+(k+1)*(u-1)**3+k*(u-1)**2       # arrives with a little overshoot
# ----------------------------------------------------------------- 1 and 7. the flying bed over the face
def bedS():
    """brass bed, 7 cm blocks: patchwork quilt, carved head, four posts with lanterns. Foot end at y=0, head at y=-29"""
    S={}; q=('qlA','qlB','qlC','qlD','qlE','qlF'); X=12
    for x in range(-X,X+1):
        for y in range(-29,1):
            S[(x,y,3)]='mahog'; S[(x,y,4)]=S[(x,y,5)]='sailw'; S[(x,y,6)]='sailw'
            if y>-20: S[(x,y,7)]=q[((x+X)//3*2+(y+30)//3*3+((x+X)//3)*((y+30)//3))%6]
            elif y>-22: S[(x,y,7)]='ivory'
        for y in(0,1): [S.__setitem__((x,1,z),q[((x+X)//3*2+z//3*5)%6]) for z in range(1,8)]
    for sg in(-1,1):
        for y in range(-20,1): [S.__setitem__((sg*(X+1),y,z),q[((y+30)//3*2+z//3*5+(sg>0))%6]) for z in range(1,8)]
        for x in range(2,10):
            for y in range(-28,-23):
                for z in range(7,10-(x in(2,9) or y in(-28,-24))): S[(sg*x,y,z)]='ivory' if (x+y)%4 else 'sailw'
        for y in(-30,2):
            for z in range(0,33 if y<0 else 28): S[(sg*(X+1),y,z)]='gilt' if z%7 else 'brass'
            zt=33 if y<0 else 28
            for a in(-1,0,1):
                for b in(-1,0,1): [S.__setitem__((sg*(X+1)+a,y+b,zt+k),'gilt' if k in(0,4) else 'lampbox') for k in range(5)]
            S[(sg*(X+1),y,zt+5)]='gilt'
    for x in range(-X,X+1):
        h=int(24-7*(abs(x)/X)**2)
        for z in range(4,h+1): S[(x,-30,z)]='gilt' if z in(h,h-1,14) or x%6==0 else 'giltcarv' if z>14 and (x//3+z//3)%2 else 'mahog' if z>14 else 'waln'
    H=[(0,24),(-1,25),(0,25),(1,25),(-2,26),(-1,26),(0,26),(1,26),(2,26),(-2,27),(-1,27),(1,27),(2,27)]
    for a,b in H: S[(a,-29,b-3)]='hrt'; S[(a,-30,b-3)]='hrtd'
    return S
def bedbob(t): return .07*sin(t*1.25+.6)
def bed(w,t0,t1,flowers=False):
    """the bed on an empty that floats. Mattress top is .56 m above the empty"""
    t2=min(t1,DUR+.05); e=empty('bed'); kid(solo(bedS(),.07,(-.035,-.035,0),.05,'bed',t0,t1),e); r=random.Random(4)
    for o in e.children: o.visible_shadow=True
    LP=[(sg*.91,y,z) for sg in(-1,1) for y,z in((-2.1,2.48),(.14,2.13))]
    def strg(a,b,n=9,sag=.22): return [tuple(V3(a).lerp(V3(b),i/n)-V3((0,0,sag*4*(i/n)*(1-i/n)))) for i in range(1,n)]
    L=strg(LP[0],LP[1])+strg(LP[2],LP[3])+strg(LP[0],LP[2],8,.2)
    for k,c in enumerate(('#ffd070','#ff9ac0','#9ad8ff')): o=cubes([(q,(.075,.075,.1)) for q in L[k::3]],plainmat('bulb'+c,c,3.0),None,'bedlamp'); o.visible_shadow=False; show(o,t0,t1); o.parent=e
    if flowers:
        F_=[((r.uniform(-.8,.8),r.uniform(-2.0,-.6),.60),(.085,.085,.05)) for _ in range(46)]
        for k,c in enumerate(('#ff7aa8','#fff0f4','#ffc84a')): o=cubes(F_[k::3],plainmat('bedf'+c,c,.5),None,'bedfl'); o.visible_shadow=False; show(o,t0,t1); o.parent=e
    for sg in(-1,1):                                                                                                     # ribbons in the wind behind the posts
        scarf(lambda t,q,sg=sg:V3((PX+sg*(.91+.10*sin(q*6-t*5)*q),-2.15-1.9*q,2.3+bedbob(t)+.22*q*sin(q*7-t*6+sg)+.15*q)),t0,t2-1/FPS,26,.17,cols=('#ff7aa8','#ffd86a') if sg>0 else ('#8ab8ff','#fff0d8'))
    anim(e,lambda t:((PX,0,bedbob(t)),(1.0*sin(t*1.1),1.6*sin(t*.9+1),0)),t0,t2,True); return e
LKC=V3((PX,-9.0,-33.0)); GLINT=LKC+V3((0,0,.35))
def gardenland(w,dawn):
    """seen from above: a garden laid out like one huge open flower, a round lake with the moon in it at the heart"""
    r=random.Random(12); S={}; c=.5; o0=(LKC.x-c/2,LKC.y-c/2,LKC.z-c); IN=('lipA','lipB','blos3','blos1','white'); OUT=('wist2','wist1','bluef' if 'bluef' in IDX else 'wist1','blos1','white')
    def pr(th,n,off_,r0,r1): return r0+(r1-r0)*abs(cos(n/2*(th-off_)))**.62
    for a in range(-74,75):
        for b in range(-74,75):
            d=math.hypot(a,b); th=math.atan2(b,a)
            if d>72+4*nz(a,b,.12,2): continue
            if d<9.5: continue
            if d<12.5: S[(a,b,1)]='mhcarv' if d>11.6 or d<10.3 else 'gilt' if int((th+pi)/tau*48)%2 else 'mhl'; S[(a,b,0)]='mhl'; continue
            p1,p2=pr(th,8,0,14,36),pr(th,8,pi/8,20,56)
            if d<p1:
                u=(d-12.5)/(p1-12.5); k=IN[min(4,int(u*5))]; z=1+int((d-12)/8); 
                if p1-d<1.3: k='white'; z+=1
                elif abs(sin(4*th))<.05 : k='lemonb'
                elif r.random()<.10: k=IN[r.randint(0,4)]
            elif d<p2:
                u=(d-20)/(p2-20); k=OUT[max(0,min(4,int(u*5)))]; z=1+int((d-16)/9)
                if p2-d<1.3: k='white'; z+=1
                elif abs(cos(4*th))<.05: k='lemonb'
                elif r.random()<.10: k=OUT[r.randint(0,4)]
            else:
                q=d-46; k='lawn' if nz(a,b,.1,3)>-.1 else 'dkgrass'; z=0
                if d>64: z=1+int(2.5+2.5*nz(a,b,.09,5)+(d-64)*.25)
                elif r.random()<.10: S[(a,b,z+1)]=r.choice(('blos1','blos3','sunh','white','wist1'))
            for zz in range(max(0,z-1),z+1): S[(a,b,zz)]=k
    for i in range(16):                                                                                                  # trees in the gaps, small lit houses on the rim
        a=(i+.5)/16*tau; R_=58+3*(i%2); treeas(S,int(cos(a)*R_),int(sin(a)*R_),1,('cherry_leaves','lime_leaves','cherry_leaves')[i%3],'dkbark',6,r)
    for i in range(8):
        a=i/8*tau+pi/8; house(S,int(cos(a)*63)-3,int(sin(a)*63)-3,3,7,6,4,'plaster','dkbark',('ppr','ppt','ppo','ppv')[i%4],'cobble')
    emit(w,S,c,o0,near=nof,nm='gland'); L_={(a,b,0):'lapis' if dawn else 'iriA' for a,b in cellround(10.4)}; noshadow(emit(w,L_,c,(o0[0],o0[1],o0[2]+.10),near=nof,nm='lake'))
    MC='#fff0c0' if not dawn else '#ffe0a0'; m=cubes([((LKC.x+a*c,LKC.y+b*c,LKC.z+.22),(c*1.01,c*1.01,.2)) for a,b in cellround(5.3)],plainmat('lakemoon'+MC,MC,1.7,fog=False),w,'lakemoon'); m.visible_shadow=False
    rr=random.Random(8); rip=[]
    for R_ in(7.2,8.7): rip+=[((LKC.x+cos(q/40*tau)*R_*c,LKC.y+sin(q/40*tau)*R_*c,LKC.z+.16),(.45,.45,.08)) for q in range(40) if rr.random()<.7]
    cubes(rip,plainmat('ripple','#c8d8ff',.9),w,'ripple').visible_shadow=False
    kinds=('pink','gold','white','rose','violet'); fl=[]                                                                  # giant flowers on the petal tips
    for i in range(16): a=i/16*tau; R_=(19.0 if i%2==0 else 29.0)*1.0; fl.append(((LKC.x+cos(a)*R_,LKC.y+sin(a)*R_,LKC.z+3.4),.30 if i%2==0 else .36,kinds[i%5],w.tin-1+.01*i,.9))
    blooms(w,fl,0); hl=[((LKC.x+cos(i/16*tau)*6.1,LKC.y+sin(i/16*tau)*6.1,LKC.z+1.2),2.4) for i in range(16)]
    cubes([((x,y,z),(.36,.36,.5)) for (x,y,z),_ in hl],plainmat('glan','#ffd070',3),w,'glan').visible_shadow=False; halo(w,hl,'#ffc060',.5,1.7,.1,near_=5); halo(w,[(tuple(LKC+V3((0,0,1.0))),15)],'#fff0c8' if not dawn else '#ffd090',.42,1.5,.08,near_=6)
    orbs(w,('#ffd890','#c8b8ff') if not dawn else ('#fff0b0','#ffb8c8'),190,(PX-30,PX+30,-42,24,LKC.z+3,LKC.z+15),.16,1.4,.4,8,.5,401,near_=4)
    # sky round about: banks of cloud, islands with houses, strings of stars
    col=('puffa','puffb','puffc') if dawn else ('nuffa','nuffb','nuffc'); P=[]; rr=random.Random(6)
    for i in range(30): a=i/30*tau+rr.uniform(-.08,.08); R_=rr.uniform(44,74); P.append((PX+cos(a)*R_,-8+sin(a)*R_,rr.uniform(-30,-10)+(6 if i%5==0 else 0),rr.uniform(1.0,1.9),i,rr.uniform(-.5,.5)))
    for x,y,z,s_ in((-13,-22,-3.6,.42),(12,-24,-1.6,.40),(-9,14,-3,.40),(11,17,-2,.44),(-20,-34,7,.8),(23,-38,10,.9),(4,-46,-7,.9),(-17,28,8,.8),(16,32,5,.8)): P.append((PX+x,y,z,s_,int(abs(x*7)),.25))
    puffs(w,P,col,em=.12 if not dawn else .22); slabg(w,-240,240,-240,240,LKC.z-4,'#2a2c66' if not dawn else '#f0a8a0',.10)
    for i,(x,y,z,sd) in enumerate(((-17,-30,-4,1),(18,-33,-7,2),(-14,26,-5,3),(17,24,-8,4))):
        K={}; isl(K,0,0,0,11,'lawn' if dawn else 'dkgrass','rock',.2,1,1,1.1,sd); haveli(K,side(-5,-4,'+y' if y<0 else '-y',0) if y<0 else side(-5,4,'-y',0),12,1,VIL[i%3] if False else WHT if i%2 else LANE[i%5],r,7,0,True,.95)
        treeas(K,-9 if i%2 else 9,2,0,'cherry_leaves','dkbark',6,r); emit(w,K,.42,(PX+x,y,z),near=nof,nm='isle')
        for k in range(3): wfall(w,PX+x+1.5+k*.8,y+(4.2 if y<0 else -3),z-.4,7,.7,30+i*3+k) if False else None
    M=[]; hs=[]; ST=[starS(7,('sunh','sunf','sunc'),1),starS(5,('blos1','blos3','blos3'),1)]; CR={(a,0,b):'moonb' if (a+b)%6 else 'moond' for a,b in cellround(8) if math.hypot(a-3.4,b-1)>6.4}; wr=[]
    for i,(x,y,z,s_,k) in enumerate(((-2.3,-3.2,3.7,.055,0),(-1.35,-4.4,4.5,.05,1),(1.5,-4.0,4.3,.055,0),(2.5,-3.0,3.5,.05,1),(-3.4,-5.5,5.2,.07,2),(3.3,-5.6,5.4,.06,0),(.4,-6.2,5.6,.06,1),(-2.6,3.6,4.2,.06,0),(2.4,4.4,4.6,.06,1),(-1.2,-8.5,6.6,.08,0),(2.2,-9.0,7.0,.085,2))):
        M.append(((ST+[CR])[k],s_,TR(PX+x,y,z)@RZ(.5*sin(i*2.1)))); hs.append(((PX+x,y,z),s_*30)); wr.append(((PX+x,y,z+4.5),(.018,.018,9)))
    multi('mobile',M,w,.55,False); halo(w,hs,'#ffd890',.34,1.8,.15); cubes(wr,plainmat('mobw','#fff0d0',.6),w,'mobw').visible_shadow=False
    if not dawn: moonat(w,(PX-14,-120,34),10,2.3,1.7); moonat(w,(PX+30,150,60),8,2.3,1.2,.8); stars(w,420,(0,0,-10),150,240,.8,21,3.4); shootstars(w,[(1.2,(40,-110,60),(-10,-120,34),.5),(3.0,(-40,120,70),(20,120,40),.6)])
    fall(w,('#ff9ac0','#ffe0ec','#ffd070') if dawn else ('#b8a8ff','#ffc8e0','#fff0c0'),340,(-6,7,-9,6,-3,8),(.35,.25,-.5),.12,.6,2.0,'petal',.5,402,1.0); fall(w,('#ff8ab4','#ffffff') if dawn else ('#a89cff','#ffd8f0'),120,(-6,7,-9,6,-3,8),(.3,.2,-.55),.15,.6,2.0,'flower',.45,403,1.1)
MOON2=V3((PX,4.9,2.9)); SEAT=MOON2.z-4.5*.16
def crescent(w):
    """a paper moon on strings, a swing for her"""
    S={}
    for a in range(-15,16):
        for b in range(-15,16):
            if math.hypot(a,b)<=14.3 and math.hypot(a,b-7)>11.6:
                e=math.hypot(a,b)>13.0
                for y in(-1,0,1): S[(a,y,b)]='sunh' if e else 'moonb' if (a*3+b*5)%7 else 'moond'
    s_=.16; noshadow(emit(w,S,s_,(MOON2.x-s_/2,MOON2.y-s_/2,MOON2.z-s_/2),near=nof,em=.22,nm='crescent')); cubes([((MOON2.x+sg*1.95,MOON2.y,MOON2.z+1.3+4.5),(.02,.02,9)) for sg in(-1,1)],plainmat('mobw','#fff0d0',.6),w,'mobw').visible_shadow=False
    halo(w,[(tuple(MOON2+V3((0,1.0,-.4))),8.0)],'#ffe0a0',.26,1.6,.08); lamp(w,(MOON2.x+.8,MOON2.y-1.8,MOON2.z+.9),'#ffe4c8',11,.5)
    ST=starS(6,('sunh','sunf','sunc'),1); P=[]; hl=[]
    for i,(x,y,z,k) in enumerate(((-2.6,1.2,1.6,.05),(2.7,.8,1.2,.055),(-1.5,2.2,3.0,.06),(1.6,2.6,2.7,.05),(-3.4,2.8,-.3,.06),(3.5,2.2,-.6,.05),(.2,3.4,3.7,.05))): q=MOON2+V3((x,y,z)); P.append((ST,k,TR(*q)@RZ(.4*sin(i*3)))); hl.append((tuple(q),k*28))
    multi('mstars',P,w,.6,False); halo(w,hl,'#ffd890',.4,1.8,.15); blooms(w,[((MOON2.x+x,MOON2.y-.32,MOON2.z+z),.035,k,w.tin-1,.9) for x,z,k in((-1.55,-1.0,'pink'),(-1.2,-1.35,'white'),(1.5,-1.05,'rose'),(1.15,-1.4,'gold'),(-1.8,-.4,'violet'),(1.82,-.35,'pink'))],0) if False else None
# ----------------------------------------------------------------- 2. the garden of stone
def _grey(b):
    if b.endswith('leaves'): return 'grey_leaves'
    if any(q in b for q in('carv','jal','til','inl','inlay')): return 'gscarv'
    if b in('hedge','lawn','blos1','blos2','blos3','blos4','wist1','wist2','mari','marid','lipA','lipB','lipC'): return ('gsB','gsD','gsC')[len(b)%3] if b!='hedge' else 'gsE'
    return {'mhl':'gsA','gilt':'gsD','lapis':'gsE','rosedome':'gsC','tealdome':'gsB','pinkst':'gsB','whitedome':'gsD'}.get(b,('gsA','gsB','gsC','gsD')[sum(map(ord,b))%4])
def garden(wg,wc,tt):
    """a palace garden, once in grey stone and once in colour: the colour runs outwards from the two hands at tt"""
    r=random.Random(3); S={}; D={}
    for x in range(-34,37):                                                                                                # floor: a rose window
        for y in range(-60,16):
            a,b=x-1,y; d=math.hypot(a,b); th=math.atan2(b,a); p=abs(sin(th*6))
            if d<15: k='mhcarv' if 13.4<d else 'tilrose' if d<2.2 else 'pinkst' if d<4+5.5*p else 'mhl' if d<5.2+5.5*p else 'inlay' if (a+b)%2 else 'mhl'
            elif abs(a)<5: k='pinkst' if (a+b)%2 else 'mhl' if abs(a)<4 else 'mhcarv'
            elif abs(a)<21 or y<-44: k='lawn'
            else: k='lawn'
            S[(x,y,-1)]=k
    arcade(S,side(-31,-45,'+y'),7,MARB,14,9)
    for u in range(-31,33):
        for z in range(14,24): S[(u,-46,z)]='mhcarv' if z in(14,23) else 'mhjalil' if (u+31)%9 in(3,4,5,6) and 16<z<22 else 'mhl'
        for z in range(0,14): S[(u,-51,z)]='hedge' if r.random()<.86 else r.choice(('blos3','blos1','mari'))
    for x,R_ in((-31,4),(33,4),(1,7)):
        tower(S,x,-52,0,R_,30 if x!=1 else 34,MARB,False); dome(S,x,-52,(30 if x!=1 else 34)+1,R_+2,'rosedome' if x==1 else 'tealdome','gilt','whitedome')
    for y in(-9,-17,-26,-36):                                                                                              # rose arches over the path
        for sg in(-1,1):
            for z in range(0,9):
                for q in(0,1): S[(1+sg*(8+q)-(sg<0),y,z)]='hedge' if (z+q)%3 else r.choice(('blos3','blos1','lipB'))
        for a in range(-9,10):
            zt=9+int(6.5*math.sqrt(max(0,1-(a/9.6)**2)))
            for z in range(zt-2,zt+1):
                for yy in(y,y+1): S[(1+a,yy,z)]='hedge' if r.random()<.45 else r.choice(('blos1','blos3','lipB','blos4','white'))
            if a%3==0:
                for z in range(zt-3-r.randint(1,4),zt-2): S[(1+a,y,z)]=r.choice(('wist1','wist2','blos1'))
    for sg in(-1,1):
        tierfountain(S,1+sg*17,-13,0); 
        for y,lf in((4,'cherry_leaves'),(-24,'cherry_leaves'),(-34,'lime_leaves')): treeas(S,1+sg*(19 if y>0 else 18),y,0,lf,'dkbark',9,r)
        for y in(-5,-20,-29): [S.__setitem__((1+sg*13+a,y+b,z),'hedge') for z in range(0,10) for a,b in cellround(2.3*(1-z/11)+.3)]
        for y in range(-42,9):                                                                                              # low walls and beds of roses
            S[(1+sg*11,y,0)]='mhcarv' if y%4 else 'gilt'; 
            if abs(y+13)>9 or True:
                S[(1+sg*12,y,0)]='hedge'; (S.__setitem__((1+sg*12,y,1),r.choice(('blos3','blos1','lipB','mari','white'))) if r.random()<.75 else None)
    for sg in(-1,1):                                                                                                        # near, small blocks: urns with roses, a bench
        for (x,y) in((2.35,.55),(2.9,-1.6),(3.2,2.0)):
            cx,cy_=int((PX+sg*x)/.125),int(y/.125)
            for z,q in enumerate((3,3,2,2,3,4,5,5,5)): [D.__setitem__((cx+a,cy_+b,z),'mhcarv' if z in(4,) else 'mhl' if z!=8 else 'gilt') for a,b in cellround(q)]
            for _ in range(150):
                a,b,z=r.gauss(0,2.6),r.gauss(0,2.6),9+abs(r.gauss(0,2.6)); 
                if math.hypot(a,b)<6: D[(cx+int(a),cy_+int(b),int(z))]='hedge' if r.random()<.4 else r.choice(('lipA','lipB','lipB','lipC'))
    P_={(a,b,z):'mhcarv' if z==1 or z==0 and math.hypot(a,b)>5 else 'inlay' for a,b in cellround(6.4) for z in range(2)}; D.update({(int((PX+.80)/.125)+a,int(0)+b,z):k for (a,b,z),k in P_.items()})
    for w_,f in((wg,_grey),(wc,lambda b:b)): 
        g={k:f(b) for k,b in S.items()}; h={k:f(b) for k,b in D.items()}; w_.q=1.75; emit(w_,g,.5,(0,0,0),near=nof,nm='gard'); emit(w_,h,.125,(0,0,0),near=nof,nm='gardn')
    slabg(wg,-200,200,-240,60,-.55,'#5a6376',.02); slabg(wc,-200,200,-240,60,-.55,'#6cb85a',.05)
    # grey: dead leaves of stone dust.  colour: everything at once
    fall(wg,('#a8b0c0','#8c95a8'),200,(-5,6,-9,5,0,6),(.15,.1,-.28),.05,.4,1.2,'flake',.1,411,.8)
    fall(wc,('#ff7aa8','#ffc0d8','#fff4f8'),620,(-7,8,-14,6,0,9),(.35,.25,-.75),.13,.7,2.3,'petal',.5,412,.9); fall(wc,('#ff5a8c','#ffd24a','#ffffff'),240,(-7,8,-14,6,0,9),(.3,.2,-.7),.17,.6,2.3,'flower',.45,413,1.0)
    butterflies(wc,(('#5ac8ff','#2a4a9a'),('#ffb42c','#a8481c'),('#ff8ac0','#8a2a5a')),30,(-5,6,-8,1.5,.8,4.2),.24,414); orbs(wc,('#fff0a0','#ffc0d8'),70,(-6,7,-12,4,.3,5),.06,.8,.3,8,.5,415)
    fountain(wc,[((PX+sg*8.5,-6.3,8.3),1.4,1.6) for sg in(-1,1)]+[((PX+sg*8.5,-6.3,4.6),1.0,3.2) for sg in(-1,1)])
    puffs(wc,[(-26,-70,24,1.5,1,.8),(20,-80,30,1.9,2,-.6),(2,-90,20,1.6,3,.5),(-40,-60,34,1.4,4,.4),(38,-64,20,1.5,5,-.5)],em=.2); puffs(wg,[(-26,-70,24,1.5,1,.2),(20,-80,30,1.9,2,-.2),(2,-90,20,1.6,3,.2),(-40,-60,34,1.4,4,.1),(38,-64,20,1.5,5,-.2)],('gsD','gsA','gsB'))
def roseS():
    S={}
    for a in range(-5,6):
        for b in range(-5,6):
            for z in range(-3,5):
                d=math.sqrt(a*a+b*b+(z*1.2)**2); th=math.atan2(b,a)
                if d<=5.2 and not(z>1 and 2.0<d*1.0<3.0): S[(a,b,z)]='lipA' if int(d+th*1.3)%2 else 'curt' if d<4 else 'lipB'
    for z in range(-12,-3): S[(0,0,z)]='hedge'
    for a,b in((1,0),(2,0),(3,0),(2,1),(-1,0),(-2,0),(-3,0),(-2,1)): S[(a,0,-7+b+(a<0)*-2)]='hedge'
    return S
# ----------------------------------------------------------------- 3. the last little diner
def shakeS():
    """milkshake for two, 2 cm blocks. Cherry on top, two straws"""
    S={}
    for z in range(0,17):
        q=3.2 if z<1 else 1.2 if z<4 else 2.3+(z-4)*.12
        for a,b in cellround(q): S[(a,b,z)]='shine' if z<4 else 'blos1' if (z+a)%5 else 'blos3'
    for z,q in((17,4.2),(18,4.0),(19,3.0),(20,2.0)): [S.__setitem__((a,b,z),'shine' if (a*3+b*5+z)%7 else 'ppp') for a,b in cellround(q)]
    for k in range(13): S[(-2-k//3,0,18+k)]='curt' if k%2 else 'shine'; S[(2+k//3,0,18+k)]='curt' if k%2 else 'shine'
    return S
def jukeS():
    """jukebox, 5 cm blocks, looks to +y"""
    S={}
    for x in range(-8,9):
        for z in range(0,31):
            top=30-int(8*(1-math.sqrt(max(0,1-(x/8.6)**2)))); 
            if z>top: continue
            e=abs(x)>6 or z>top-3
            for y in range(-5,1): S[(x,y,z)]='mahog'
            S[(x,1,z)]=(('juA','juB','juC')[(z//3+(x>0))%3] if e and z>3 else 'gilt' if abs(x)==6 or z in(3,13) else 'crmA' if z<13 else 'vinyl' if math.hypot(x,(z-20))<4.6 and math.hypot(x,z-20)>1.4 else 'labelg' if math.hypot(x,z-20)<=1.4 else 'warmwin' if z>13 else 'mahog')
            if e and z>3: S[(x,2,z)]=S[(x,1,z)]
    return S
GLOWB.update({'juA':1.6,'juB':1.6,'juC':1.6})
def boothS(sg):
    """red seat, 6 cm blocks; its back is on the side sg"""
    S={}
    for a in range(0,9):
        for y in range(-9,9): S[(sg*a,y,6)]=S[(sg*a,y,7)]='vinr'; [S.__setitem__((sg*a,y,z),'crmA' if z<2 else 'dinw') for z in range(6)]
    for a in range(9,12):
        for y in range(-9,9): [S.__setitem__((sg*a,y,z),'crmA' if z in(0,1,22) else 'vinr' if z>6 or a>9 else 'dinw') for z in range(0,23)]
    return S
def tableD():
    S={(a,b,12):'dinb' if abs(a)<7 and abs(b)<8 else 'crmA' for a in range(-7,8) for b in range(-9,9)}; [S.__setitem__((a,b,z),'crmA') for a,b in cellround(1) for z in range(12)]; [S.__setitem__((a,b,0),'crmA') for a,b in cellround(4)]; return S
def neonbar(w,pts,c,th=.09,em=5):
    it=[]
    for a,b in zip(pts,pts[1:]): a,b=V3(a),V3(b); it.append((tuple((a+b)/2),tuple(max(th,abs(q)) for q in(b-a))))
    o=cubes(it,plainmat('neon'+c,c,em,fog=False),w,'neon'); o.visible_shadow=False; return o
def diner(w):
    """a tiny chrome diner in a huge desert. The front (+y) is one big window"""
    r=random.Random(8); S={}; X0,X1,Yb=-14,16,-19; F_=3                                     # .25 m cells: x -14..16 (7.5 m), back wall at -19, front at y=3
    def B(x,y,z,b): S[(x,y,z)]=b
    for x in range(X0-1,X1+1):
        for y in range(Yb,F_+1): B(x,y,-1,'dinr' if ((x//2)+(y//2))%2 else 'dinw'); B(x,y,13,'dinw')
        for z in range(0,13): B(x,Yb,z,'dinb' if z<4 else 'crmA' if z==4 else 'dinw' if z!=9 else 'dinr')
    for z in range(0,14):
        for y in range(Yb,F_+1):
            for x in(X0-1,X1): B(x,y,z,'dinb' if z<4 else 'crmA' if z==4 or y%7==0 else 'gwn' if False else 'dinw' if z>10 or z<6 else 'nightst' if False else 'daywin' if False else 'dinw')
    for x in range(X0-2,X1+2):                                                               # front: low chrome wall with a gap in the middle for the window, corner posts, round roof edge
        for z in range(0,2): (B(x,F_+1,z,'crmA') if abs(x-1)>8 else None)
        for z in range(11,16):
            for q in range(3): B(x,F_+q-1,z,'crmA' if z in(12,14) else 'dinr' if z==13 else 'crmA')
        if x in(X0-2,X0-1,X1,X1+1): [B(x,y,z,'crmA') for z in range(0,16) for y in(F_,F_+1)]
        for k in range(4):
            for y in range(Yb-1+k,F_+2-k): 
                if X0-2+k<=x<=X1+1-k: B(x,y,15+k,'crmA' if k<3 else 'gsD')
    for x in range(X0,X1):                                                                   # counter with stools, shelves with pies and bottles
        if x<X1-8:
            for y in(-13,-12): 
                for z in range(4): B(x,y,z,'crmA' if z in(0,3) else 'dinr' if (x//2)%2 else 'dinw')
                B(x,y,4,'shine' if y==-13 else 'crmA')
        for z in(7,10): B(x,Yb+1,z,'crmA')
        if x%2: B(x,Yb+1,8,r.choice(('ppp','ppy','ppg','ppb','ppo','ppv'))); (B(x,Yb+1,9,'shine') if x%4==1 else None)
        elif r.random()<.6: B(x,Yb+1,11,r.choice(('mahog','ppo','ppy','lipB')))
    for x in range(X0+2,X1-9,4): [B(x,-10,z,'crmA') for z in range(3)]; B(x,-10,3,'vinr')
    emit(w,S,.25,(0,0,0),near=nof,nm='diner')
    prop(w,boothS(-1),.06,(PX-.44,0,0)); prop(w,boothS(1),.06,(PX+.44,0,0)); prop(w,tableD(),.06,(PX,0,0)); prop(w,shakeS(),.021,(PX,.12,.78),0,.1); prop(w,jukeS(),.058,(PX+2.55,-3.6,0),-18,.05); prop(w,jukeS(),.05,(PX-2.95,-3.95,0),14,.05)
    CH=prop(w,{(a,b,z):'lipA' if not(a==-1 and z==1 and b>0) else 'lipC' for a,b in cellround(2.3) for z in range(-2,3) if a*a+b*b+z*z<6.4},.0165,(PX,.12,1.245),0,.25)
    for x,y in((PX-1.6,-2.3),(PX+1.7,-2.3),(PX,-.3)):                                                                                # hanging lamps
        L_={(a,b,z):'dinr' if z>0 else 'waxglow' for z in range(4) for a,b in cellround(4.2-z) if math.hypot(a,b)>(2.4-z if z else 0)}; [L_.__setitem__((0,0,z),'crmA') for z in range(4,16)]; prop(w,L_,.06,(x,y,2.3 if y<-1 else 2.45),0,.1)
    halo(w,[((PX-1.6,-2.3,2.3),1.9),((PX+1.7,-2.3,2.3),1.9),((PX,-.3,2.42),1.6)],'#ffd080',.42,1.8,.05)
    lamp(w,(PX,1.0,2.6),'#ffd8a8',46,.5); lamp(w,(PX,-2.6,2.5),'#ffc890',90,.5); lamp(w,(PX+2.3,-2.6,1.4),'#ff7ab8',40,.3); lamp(w,(PX-2.6,-2.8,1.4),'#6ad8ff',36,.3); lamp(w,(PX,5.5,3.6),'#ff86b0',160,.8); lamp(w,(PX-6,4,2.2),'#5ad0ff',120,.8)
    xa,xb=-14*.25-.6,16*.25+.6
    neonbar(w,[(xa,1.32,2.62),(xb,1.32,2.62)],'#ff5aa8'); neonbar(w,[(xa,1.32,4.05),(xb,1.32,4.05)],'#5ae0ff'); neonbar(w,[(xa-.05,1.3,0),(xa-.05,1.3,4.1)],'#5ae0ff'); neonbar(w,[(xb+.05,1.3,0),(xb+.05,1.3,4.1)],'#ff5aa8')
    halo(w,[((xa+i*(xb-xa)/8,1.5,2.62),2.0) for i in range(9)],'#ff5aa8',.32,1.6,.06); halo(w,[((xa+i*(xb-xa)/8,1.5,4.05),2.0) for i in range(9)],'#5ae0ff',.26,1.6,.06)
    # the name: the neon on the roof
    s_=.17; n=wwidth(MARK); T_={}; K={}; q=0
    for a in range(-3,n+3):
        for b in range(-2,9): K[(a,0,b)]='ppn' if 0<=b<=6 or True else 'crmA'
        for b in(-3,9): K[(a,0,b)]=K[(a,1,b)]='crmA'
    for a in(0,n-1): [K.__setitem__((a,0,b),'crmA') for b in range(-7,-3)]
    for ch in MARK:
        g=F[ch]
        for a in range(len(g[0])):
            for b in range(7):
                if g[6-b][a]=='1': T_[(n-1-q-a,0,b)]=1
        q+=len(g[0])+1
    x0=PX-n*s_/2; z0=5.55; emit(w,K,s_,(x0,.62,z0),near=nof,nm='isb'); o=cubes([((x0+(a+.5)*s_,.62+1.45*s_,z0+(b+.5)*s_),(s_*.98,s_*.8,s_*.98)) for a,_,b in T_],plainmat('neonW','#ff6ab4',4.2,fog=False),w,'name'); o.visible_shadow=False; halo(w,[((PX,1.4,z0+.6),5.5)],'#ff5aa8',.42,1.6,.05)
    SIGNS.append((MARK,w,x0,.9,z0,n*s_))
    # outside: road, car, sign posts, cactus, mesas, sky
    ZG=-.26
    def fl(x,y):
        d=y-13
        if 0<=d<11: return 'roadc' if d not in(0,10) else 'ppw'
        n_=nz(x,y,.12,4); return 'mesa3' if n_>.25 else 'dune' if n_>-.12 else 'mesa2'
    G_={(x,y,-1):fl(x,y) for x in range(-44,48) for y in range(-34,58)}
    for x in range(-44,48):
        if x%8<4: G_[(x,18,-1)]='ppy'
    emit(w,G_,.5,(0,0,ZG+.0),near=nof,nm='sand'); slabg(w,-260,260,-300,200,ZG-.06,'#b8704e',.02)
    prop(w,{(b,-a,z) if False else (a,b,z):k for (a,b,z),k in carS().items()},.11,(PX+7.6,3.2,ZG),90); 
    M_={}; 
    for x,y,rx,ry,h,sd in((-60,-150,20,12,26,1),(52,-170,26,14,34,2),(0,-210,30,14,22,3),(-110,-190,30,16,38,4),(112,-200,28,16,30,5)): mesa(M_,x//2,y//2,0,rx//2,ry//2,h//2,sd)
    noshadow(emit(w,M_,2,(0,0,ZG-1),near=nof,nm='mesas')); C_={}
    for x,y,h in((-15,-6,8),(-22,6,6),(19,-10,9),(26,4,6),(-12,38,7),(17,40,8),(-30,-20,9)): cactus(C_,x*2,y*2,0,h,r) if False else cactus(C_,x,y,0,h,r)
    emit(w,C_,.5,(0,0,ZG),near=nof,nm='cact')
    skypic(w,'galaxy.png',(PX+10,-210,96),190,(PX,0,0),1.5,24,.75); stars(w,620,(0,0,0),170,240,.8,31,4); moonat(w,(PX-34,-170,92),8,2.3,1.5); shootstars(w,[(13.3,(60,-150,120),(-10,-160,60),.7),(14.0,(-20,-150,120),(-70,-160,80),.6)])
    orbs(w,('#ffb0d0','#9ae8ff','#ffe0a0'),50,(PX-9,PX+9,3,14,0,5),.07,.8,.2,8,.5,421); lampstring(w,(PX-3.6,1.7,2.35),(PX+3.6,1.7,2.35),.16,('#ffd070','#ff8ab0','#8ae8ff'),15,.10,'#ffb060')
    fall(w,('#ff9ac0','#ffd890'),70,(PX-5,PX+5,-4,1,.2,3),(.05,.02,.12),.045,.3,.6,'box',1.4,422,.7)
# ----------------------------------------------------------------- 4. the kingdom of cards
PIP={'h':["0110110","1111111","1111111","0111110","0011100","0001000"],'d':["0001000","0011100","0111110","0111110","0011100","0001000"],'s':["0001000","0011100","0111110","1111111","1101011","0011100"],'c':["0011100","0011100","1111111","1101011","0001000","0011100"]}
def cardS(suit='h',back='crdr',W_=21,H=29,pic=None):
    """a playing card one block thick, front to +y. Middle at x=0, stands on z=0"""
    S={}; red=suit in'hd'; k='curt' if red else 'inkb'; h2=W_//2
    for a in range(-h2,h2+1):
        for z in range(H):
            if a in(-h2,h2) and z in(0,H-1): continue
            S[(a,0,z)]='crdw'; S[(a,-1,z)]='crde' if a in(-h2,h2) or z in(0,H-1) else back
    def pip(cx,cz,f=1):
        for j,row in enumerate(PIP[suit]):
            for i,v in enumerate(row):
                if v=='1': S[(cx+3-i,0,cz+(5-j if f>0 else j))]=k
    for i,j,f in((h2-5,H-9,1),(-h2+5,3,-1)): pip(i,j,f)
    if pic=='big':
        for j,row in enumerate(PIP[suit]):
            for i,v in enumerate(row):
                if v=='1': [S.__setitem__((3*0+(3-i)*2-1+u,0,H//2-6+(5-j)*2+q),k) for u in(0,1) for q in(0,1)]
    return S
def cardland(w):
    """on top of a tower of cards, high above a kingdom of cards"""
    r=random.Random(9); C=[cardS('h','crdr',21,29,'big'),cardS('s','crdb',21,29,'big'),cardS('d','crdr',21,29,'big'),cardS('c','crdb',21,29,'big')]; P=[]
    # the platform: one giant card lying flat, 10 cm blocks
    T_={(a,b,-1):'crde' if abs(a)==24 or abs(b)==17 else 'curt' if abs(a)==22 and abs(b)<16 or abs(b)==15 and abs(a)<23 else 'crdr' if abs(a)>17 or abs(b)>10 else 'crdw' for a in range(-24,25) for b in range(-17,18) if not(abs(a)==24 and abs(b)==17)}; T_.update({(a,b,-2):'crde' for a in range(-24,25) for b in range(-17,18)}); prop(w,T_,.1,(PX,-.35,0))
    mandala(w,PX,.2,.95,.06,('#ffffff','#e8344e','#ffc84a','#3a2a4a','#ff8aa0'),.02,8,.2)
    def house_(x,y,z,n,s_):                                                                                                  # card houses: rows of A shapes with flat cards between
        L=29*s_*.96; st=L*.72
        for lv in range(n):
            m=n-lv
            for i in range(m):
                cx=x+(i-(m-1)/2)*st*1.0
                for sg in(-1,1): P.append((C[(i+lv*2+(sg>0))%4],s_,TR(cx+sg*st*.44,y,z+lv*(L*.94+s_*2))@RZ(pi/2)@RX(0)@RY(0)@RX(rad(0))@Matrix.Rotation(rad(-sg*21),4,'X')))
            if lv<n-1:
                for i in range(m-1): P.append((C[(i+lv)%4],s_,TR(x+(i-(m-2)/2)*st-14*s_*0,y+14.5*s_*0,z+(lv+1)*(L*.94+s_*2)-s_)@RZ(pi/2)@RX(rad(90))@TR(0,0,-14.5*s_)))
    ZG=-17.5
    house_(PX,-.35,ZG,4,.155)
    for i,(x,y,n,s_) in enumerate(((-15,-14,4,.2),(16,-18,5,.2),(-9,-34,5,.26),(24,-44,6,.26),(-32,-40,6,.26),(5,-60,7,.30),(-20,8,3,.2),(20,6,4,.2),(-46,-70,7,.32),(46,-76,7,.32))): house_(PX+x,y,ZG,n,s_)
    for i in range(26):                                                                                                       # cards that hang in the air and turn
        a=i*2.4; R_=6+i*.62
        if (V3((PX+cos(a)*R_,-3+sin(a)*R_*.9-4,-9+((i*5.3)%20)))-V3((-3.2,2.5,1.0))).length<7.5: continue
        P.append((C[i%4],.052+.02*(i%3),TR(PX+cos(a)*R_,-3+sin(a)*R_*.9-4,-9+((i*5.3)%20))@RZ(a*1.7)@RX(.5*sin(i*3))@RY(.6*sin(i*5))))
    multi('cards',P,w,shadow=False)
    S={}                                                                                                                      # the board far below, hedges cut like hearts and spades, roses, castle
    for x in range(-60,62):
        for y in range(-104,40):
            a,b=x//5,y//5; S[(x,y,-1)]='brdr' if (a+b)%2 else 'brdw'
            if (a*7+b*13)%17==0 and x%5==2 and y%5==2:
                for z in range(0,7): [S.__setitem__((x+u,y+v,z),'hedge' if z>1 else 'waln' if (u,v)==(0,0) else 'hedge') for u,v in cellround(1.9 if 1<z<6 else .3)]
                for _ in range(9): S[(x+r.randint(-2,2),y+r.randint(-2,2),r.randint(3,6))]=r.choice(('lipA','lipB','white'))
    emit(w,S,1,(0,0,ZG),near=nof,nm='board'); slabg(w,-300,300,-360,120,ZG-1.2,'#e88a98',.12); K={}
    RQ=PL('ppw','ppr','burgjali','ppy','warmwin','dor2','rosedome',('ppr','ppw','ppr'),'gilt','ppp')
    for x,h,R_ in((-22,44,6),(22,44,6),(-10,62,7),(12,62,7),(1,84,9)): tower(K,x,-190,0,R_,h,RQ,False); dome(K,x,-190,h+1,R_+2,'rosedome','gilt','ppp')
    for u in range(-34,37):
        for z in range(0,34): K[(u,-184,z)]='ppr' if z%11==0 or u%12==0 else 'ppy' if u%12 in(5,6,7) and z%11 in(4,5,6,7) else 'ppw'
        if u%4<2: [K.__setitem__((u,-184,z),'ppr') for z in(34,35)]
    emit(w,K,.6,(PX-.6,0,ZG),near=nof,nm='castle')
    HB={(a,b,z):k for (a,b,z),k in heartcells().items()}; hp=[]; HP=[]
    for i,(x,y,z,s_) in enumerate(((-9,-16,3,.24),(10,-20,6,.28),(-4,-26,9,.3),(15,-8,-3,.2),(-14,-4,-4,.2),(5,-34,13,.34),(-18,-30,8,.3),(20,-32,2,.3))): HP.append((HB,s_,TR(PX+x,y,z)@RZ(pi+.4*sin(i*3)))); hp.append(((PX+x,y+.6,z),s_*15))
    multi('hearts',HP,w,.35,False); halo(w,hp,'#ff7a90',.30,1.6,.12,near_=2)
    puffs(w,[(PX-24,-60,4,1.2,1,.5),(PX+26,-70,10,1.5,2,-.5),(PX-40,-90,20,1.8,3,.5),(PX+6,-110,30,1.9,4,.3),(PX+44,-60,-3,1.2,5,-.4),(PX-14,-30,-11,.7,2,.4),(PX+15,-26,-12,.7,1,-.3)],('puffa','puffb','puffc'),em=.22)
    fall(w,('#fffaf0','#e8344e','#fff0dc'),260,(PX-9,PX+9,-15,6,-14,9),(.3,.2,-1.1),.34,.8,3.2,'petal',.3,431,1.7); fall(w,('#ff5a78','#ffd84a','#ffffff'),240,(PX-6,PX+6,-9,5,-3,7),(.2,.2,-.8),.10,.6,2.6,'petal',.6,432,.9)
    fall(w,('#ff4a68','#ff9ab0'),90,(PX-6,PX+6,-9,5,-3,7),(.1,.1,.4),.14,.5,1.4,'flower',.6,433,1.0)
def cardword(text,sung,out,vs,loc,rot,red=(),**k):
    """each letter is a playing card"""
    st={a:k.pop(a) for a in('gap','wob','exit') if a in k}; w_=Word(text,vs,loc,rot,front=['curt' if (red=='all' or i in red) else 'inkb' for i in range(len(text))],back='inkb',em=.35,depth=0,style='heavy'); wd=[FS['heavy']['g'][c][0]*7/FS['heavy']['cap'] for c in text]; ma=plainmat('cwA','#fffaf0',.42); mb=plainmat('cwB','#d82a44',.3)
    for i,(x,obs) in enumerate(w_.L):
        dz=(.45 if i%2 else -.45)*vs; W_=(wd[i]+1.5)*vs; H=11.4*vs; t_=vs*.35
        a=cubes([((0,vs*.72,dz),(W_,t_,H)),((0,vs*.72,dz),(W_+vs*.5,t_,H-vs*.9))],ma,None,'cwc'); b=cubes([((0,vs*1.10,dz),(W_-vs*.3,t_,H-vs*.6))]+[((sg*W_*.36,vs*.5,dz-sg*H*.42),(vs*.62,.02*vs,vs*.62)) for sg in(-1,1)],mb,None,'cwb')
        for o in(a,b): o.parent=w_.e; o.visible_shadow=False; obs.append(o)
        for o in obs: pass
    w_.times(sung,out,k.pop('ent','flip'),**st); WW.append((text,sung,out,w_)); return w_
def fallcards(w,t0,t1,c,n=34,seed=5,v=9):
    """cards that burst up when he slips and fly round him"""
    r=random.Random(seed); C=[cardS('h','crdr'),cardS('s','crdb'),cardS('d','crdr'),cardS('c','crdb')]; D=[tomesh(facegen(q,.022,(-.011,-.011,-.32),lambda z:True,.1),'fc%d'%i,.022,(-.011,-.011,-.32)) for i,q in enumerate(C)]
    for i in range(n):
        a=r.random()*tau; s1=r.uniform(.6,2.0); u0=r.uniform(-.05,.2); vz=r.uniform(1,5); p0=V3(c)+V3((r.uniform(-.4,.4),r.uniform(-.4,.4),r.uniform(0,1.2))); sp=[r.uniform(-500,500) for _ in range(3)]; e=empty('fc')
        for o in D[i%4]: q=link(bpy.data.objects.new('fcard',o.data)); q.parent=e; q.visible_shadow=False; show(q,max(t0,t0+u0),t1)
        anim(e,lambda t:(tuple(p0+V3((cos(a)*s1*max(0,t-t0-u0)*1.6,sin(a)*s1*max(0,t-t0-u0)*(1.6 if sin(a)<0 else .3),vz*max(0,t-t0-u0)-v*max(0,t-t0-u0)**2))),[k*(t-t0) for k in sp]),t0,t1,True)
    for q in D: [bpy.data.objects.remove(o) for o in q]
# ----------------------------------------------------------------- 5. the tower of books
def bookS(c='dor1',W_=9,H=13,T=3,em='gilt'):
    """closed book lying flat: W x H, T thick. 1 block each"""
    S={}
    for a in range(-(W_//2),W_//2+1):
        for b in range(-(H//2),H//2+1):
            S[(a,b,0)]=S[(a,b,T)]=c; 
            if a>-(W_//2)+0 and a<W_//2 and abs(b)<H//2: [S.__setitem__((a,b,z),'paper' if z%2 else 'paperb') for z in range(1,T)]
            if a==-(W_//2): [S.__setitem__((a,b,z),c) for z in range(T+1)]
            if abs(b)==H//2-1 and abs(a)<W_//2-1 or abs(a)==W_//2-2 and abs(b)<H//2-1: S[(a,b,T)]=em
    return S
BCOL=('dor1','dor2','dor3','dor4','trainr','bluedoor','teald','mahog','dor5')
def booktower(w):
    r=random.Random(14); S={}; R0=30; H=96; c=.25                                              # .25 m cells; radius 7.5 m
    for i in range(int(R0*tau*1.35)):
        a=i/int(R0*tau*1.35)*tau; k=int(a/tau*16+1e-6); f=a/tau*16-k
        for z in range(H):
            lv=z%9; post=f<.10 or f>.90; win_=k%4==1 and 20<z%54<44 and not post
            for rr_ in((R0,R0+1) if not win_ else (R0+1,)):
                p=(int(round(cos(a)*rr_)),int(round(sin(a)*rr_)),z)
                if p in S and rr_>R0: continue
                if post: S[p]='walnc' if z%9==0 else 'waln'
                elif win_: S[p]='nightjalil' if (z//2+int(f*20))%3 else 'waln'
                elif lv==0: S[p]='waln' if rr_==R0 else 'walnd'
                elif rr_==R0+1: S[p]=('bshA','bshB','bshC','bshD')[(k*5+z//9*3+int(f*7))%4]
            if post and lv==8: p=(int(round(cos(a)*(R0-1))),int(round(sin(a)*(R0-1))),z); S[p]='gilt'
    for lv in range(1,10):                                                                       # galleries with gold rails, each a part of the round
        z=lv*18; 
        if z>=H: break
        for i in range(int(R0*tau*1.4)):
            a=i/int(R0*tau*1.4)*tau
            for q in range(1,5): S[(int(round(cos(a)*(R0-q))),int(round(sin(a)*(R0-q))),z)]='walnd' if q<4 else 'waln'
            p=(int(round(cos(a)*(R0-4))),int(round(sin(a)*(R0-4)))); S[(*p,z+1)]='gilt' if i%5==0 else S.get((*p,z+1),None) or 'walnc'; S[(*p,z+3)]='gilt'
            if i%5==0: S[(*p,z+2)]='gilt'
    S={k:b for k,b in S.items() if b}; emit(w,S,c,(PX,0,0),near=nof,nm='btower')
    G_={(x,y,-1):('court' if (x//2+y//2)%2 else 'courtb') if math.hypot(x-1,y)>7 else 'parq' if (x+y)%2 else 'parqb' for x in range(-17,20) for y in range(-17,18)}; emit(w,G_,.5,(0,0,0),near=nof,nm='bfloor'); mandala(w,PX,0,2.9,.07,('#ffe8b0','#a82a3c','#e8a83c','#1f6a6a','#fff0d8'),.03,12,.2)
    B_=[bookS(q) for q in BCOL]; P=[]
    for i in range(170):                                                                          # the heap he lands in
        a=r.random()*tau; d=r.random()**.8*2.1; h=max(0,.52*(1-(d/2.1)**1.2))*r.uniform(.2,1); 
        if d<.5: h=min(h,.30)
        P.append((B_[i%9],r.choice((.030,.034,.038)),TR(PX+cos(a)*d,sin(a)*d*.75-.1,h)@RZ(r.random()*tau)@RX(r.uniform(-.35,.35))@RY(r.uniform(-.3,.3))))
    for i,(x,y,n) in enumerate(((-2.5,-1.4,22),(2.6,-1.2,17),(-3.1,.3,12),(3.2,.6,14),(-1.7,-3.1,30),(1.9,-3.4,26),(.3,-4.3,18),(-3.4,2.2,9),(3.3,2.4,8))):
        for k in range(n): P.append((B_[(i*3+k*5)%9],.042,TR(PX+x+.05*sin(k*2.1),y+.05*cos(k*1.7),k*.168)@RZ(.35*sin(k*3.7+i))))
    multi('books',P,w); fl=[]; K={}
    for i,(x,y,h) in enumerate(((-2.0,.9,8),(2.15,.95,6),(-2.35,.7,5),(-3.6,-2.4,14),(3.7,-2.6,16),(1.3,-2.2,5))): candle(K,int(x/.07),int(y/.07),0,2,h,'waxa',r); fl.append(((PX+x+.035,y+.035,h*.07+.02),.17))
    prop(w,K,.07,(PX,0,0)); flames(w,fl,6,hk=.5)
    for i in range(9):                                                                             # lanterns on long chains, a globe of gold rings
        a=i*2.35; R_=3.4+.8*(i%2); z=3.4+i*1.9; prop(w,{**{(a_,b_,z_):'gilt' if z_ in(0,6) or (abs(a_)==2 and abs(b_)==2) else 'waxglow' for a_ in range(-2,3) for b_ in range(-2,3) for z_ in range(7) if max(abs(a_),abs(b_))==2 or z_ in(0,6)},**{(0,0,z_):'gilt' for z_ in range(7,40)}},.08,(PX+cos(a)*R_,sin(a)*R_-1,z)); fl.append(((PX+cos(a)*R_,sin(a)*R_-1,z+.3),.0))
    halo(w,[((PX+cos(i*2.35)*(3.4+.8*(i%2)),sin(i*2.35)*(3.4+.8*(i%2))-1,3.7+i*1.9),3.0) for i in range(9)],'#ffb860',.5,1.8,.08); [lamp(w,(PX+cos(i*2.35)*2.6,sin(i*2.35)*2.6-1,3.6+i*1.9),'#ffc080',95,.4) for i in range(0,9,2)]; lamp(w,(PX,2.6,2.4),'#ffd8a8',60,.6)
    LD={}                                                                                          # two ladders
    for z in range(0,70): LD[(-4,0,z)]=LD[(4,0,z)]='walnc'; (([LD.__setitem__((a,0,z),'waln') for a in range(-3,4)]) if z%5==0 else None)
    for x,y,rz in((-3.9,-5.3,28),(4.2,-5.0,-32)):
        for o in prop(w,LD,.09,(PX+x,y,0),rz): o.rotation_euler=(rad(8),0,rad(rz))
    rays(w,'',[((PX+4,-9,25),(PX-.3,.2,0),5.0),((PX-3,-9,25),(PX-2.2,-1,0),3.5)],'#cfe0ff',.9,.20,w.tin); glowball(w,'oculus',9,.45,'#d8e4ff',1.5,(PX,0,25)) if False else None
    top={(a,b,0):'nightjalil' if (abs(a)%6<4 and abs(b)%6<4) else 'waln' for a,b in cellround(31)}; prop(w,top,.25,(PX,0,H*c)); halo(w,[((PX,0,H*c-1),15)],'#b8ccff',.5,1.5,.04,near_=3)
    orbs(w,('#ffd890','#ffc070'),90,(PX-5,PX+5,-6,4,.4,16),.05,.8,.25,8,.55,441); fall(w,('#fff2d0','#f4dcae','#ffffff'),130,(PX-5,PX+5,-6,4,0,14),(.1,.1,-1.1),.30,.7,3.0,'petal',.4,442,1.3)
def bookobj(c,size,t0,t1,fn,em=.08):
    e=empty('book'); kid(noshadow(solo(bookS(c),size,(-size/2,-size/2,-size*1.5),em,'book',t0,t1)),e); anim(e,fn,t0,t1,True); return e
def openbook(t0,t1,loc,to,size=.030):
    """the small red book that opens. loc(t) = middle of the spine; to = second when it opens. The pages glow"""
    E=empty('obook'); r=[]
    for sg in(-1,1):
        S={(sg*(a+1)-(sg<0)*0,b,0):'dor1' for a in range(9) for b in range(-6,7)}; S.update({(sg*(a+1),b,z):'paper' if z==1 else 'pgl' for a in range(8) for b in range(-5,6) for z in(1,2)})
        h=empty('hinge'); h.parent=E; kid(noshadow(solo(S,size,(-size/2,-size/2,-size),.1,'obook',t0,t1)),h); r.append(h)
        for f in range(int(t0*FPS)-1,int(t1*FPS)+2): u=back((f/FPS-to)/.32,1.2); h.rotation_euler=(0,rad(sg*lerp(-88,-6,u)),0); h.keyframe_insert('rotation_euler',frame=f)
    anim(E,lambda t:(loc(t)[0],loc(t)[1]),t0,t1,True); return E
GLOWB['pgl']=1.15
# ----------------------------------------------------------------- 6. the pop-up book
def sheet_(cells,size,loc,t0,t1,tu,dur=.6,rz=0,frm=-90,em=.12,edge='ppw',lean=0):
    """a cut-out of paper that lies on the page and folds up at tu. cells {(x,z): colour}; the bottom edge is the hinge"""
    S={}
    for (x,z),c in cells.items(): S[(x,0,z)]=c; S[(x,-1,z)]=edge
    h=empty('hinge'); obs=kid(solo(S,size,(-size/2,-size/2,0),em,'sheet',t0,t1),h)
    for f in [int(t0*FPS)-1]+list(range(int(tu*FPS)-1,int((tu+dur)*FPS)+3)): u=back((f/FPS-tu)/dur,1.6); h.location=loc; h.rotation_euler=(rad(lerp(-frm,lean,u)),0,rad(rz)); h.keyframe_insert('rotation_euler',frame=f)
    return h
def rows_(R_): return {(i-len(row)//2,len(R_)-1-j):ch for j,row in enumerate(R_) for i,ch in enumerate(row) if ch!='.'}
def rim_(C,c):
    """paper edge: a light outline round a cut-out"""
    o={}
    for x,z in C:
        for a in(-1,0,1):
            for b in(-1,0,1):
                if (x+a,z+b) not in C and z+b>=0: o[(x+a,z+b)]=c
    return {**o,**C}
def ptown(n,seed,base=0):
    r=random.Random(seed); C={}; x=-n; cols=('ppr','ppt','ppo','ppb','ppv','ppy','ppp')
    while x<n:
        W_=r.randint(8,13); h=r.randint(13,27); c=cols[r.randint(0,6)]; rf=r.choice(('ppn','ppr','ppk','ppt')); kind=r.randint(0,2)
        for a in range(W_):
            for z in range(h): C[(x+a,z)]=c
            t_=(W_//2-abs(a-W_//2)) if kind==0 else (int(2+3*sin(a/W_*pi)) if kind==1 else 2+2*((a//2)%2))
            for z in range(h,h+t_+1): C[(x+a,z)]=rf
        for a in range(2,W_-2,3):
            for z in range(4,h-3,5): [C.__setitem__((x+a+u,z+v),'warmp') for u in(0,1) for v in(0,1,2)]
        for z in range(0,4): C[(x+W_//2,z)]=C[(x+W_//2-1,z)]='ppn'
        x+=W_+r.choice((0,0,1))
    return rim_(C,'ppw')
GLOWB['warmp']=2.2; IDX['warmp']=IDX['waxglow']; IDX['pgl']=IDX['paper']; IDX['juA']=IDX['ppp']; IDX['juB']=IDX['ppy']; IDX['juC']=IDX['ppb']
def ptree(R_,h,c1,c2,seed):
    r=random.Random(seed); C={}
    for z in range(h): C[(0,z)]=C[(-1,z)]='ppk'
    for a,b in cellround(R_): d=math.hypot(a,b); C[(a,h+b+int(R_*.7))]=c2 if int(d+math.atan2(b,a)*1.6)%4==0 or d>R_-1 else c1
    return rim_(C,'ppw')
def popbook(w,t0,LZ):
    """an open book on a huge desk; paper scenery folds up from its pages. LZ = middle of the paper sun"""
    r=random.Random(5); t1=w.tout; S={}; c=.25; X,Y0,Y1=30,-34,14
    for x in range(-X,X+1):
        for y in range(Y0,Y1): 
            e=abs(x)==X or y in(Y0,Y1-1); g=abs(x)<=0
            S[(x,y,-1)]='ppw' if not e else 'crde'
            if abs(x) in(X-3,) and Y0+3<=y<=Y1-4 or y in(Y0+3,Y1-4) and abs(x)<=X-3: S[(x,y,-1)]='ppy'
        for z in range(2,6): S[(x,Y1-1,-z)]='crdw' if z%2 else 'crde'
    for x in range(-X-2,X+3):
        for y in range(Y0-2,Y1+2): S[(x,y,-7)]='dor1'
    emit(w,S,c,(PX-c/2,0,0),near=nof,nm='page'); n_=26
    PT={}                                                                                        # printed on the page: a round dance floor and a ribbon road
    for a in range(-n_,n_+1):
        for b in range(-n_,n_+1):
            d=math.hypot(a,b)/n_; th=math.atan2(b,a); 
            if d<=1: k='ppr' if d>.95 else 'ppw' if d>.88 else ('ppp' if int((th+pi)/tau*16)%2 else 'ppw') if d>.45 else 'ppy' if d>.40 else 'ppr' if abs(sin(th*3))*.34>d-.04 else 'ppw'; PT[(a,b,0)]=k
    prop(w,PT,.07,(PX,.0,-.055),0,.05)
    # layers from the back to the front
    SN={}; 
    for a in range(-74,75):
        for z in range(0,92):
            dx,dz=a,z-54; d=math.hypot(dx,dz); th=math.atan2(dz,dx)
            if (a/75)**2+((z-20)/72)**2>1 and z>20: continue
            SN[(a,z)]='ppo' if d<13 else ('ppy' if int((th+pi)/tau*28)%2 else 'ppo') if d<30 or True else 'ppb'
    for (a,z) in list(SN):
        d=math.hypot(a,z-54); SN[(a,z)]='ppw' if 13<=d<15 else SN[(a,z)] if d<15 else ('ppp' if int((math.atan2(z-54,a)+pi)/tau*28)%2 else 'ppb') if d>32 else ('ppy' if int((math.atan2(z-54,a)+pi)/tau*28)%2 else 'ppp')
    sheet_(rim_(SN,'ppw'),.11,(PX,-8.0,0),t0,t1,t0+.20,.75,em=.16)
    MT={}
    for a in range(-66,67):
        h=int(17+11*abs(sin(a*.062+.6))+5*sin(a*.21)); [MT.__setitem__((a,z),'ppv' if z<h-6 else 'ppw' if z>h-3 and h>24 else 'ppb') for z in range(h)]
    sheet_(rim_(MT,'ppw'),.12,(PX,-6.9,0),t0,t1,t0+.32,.65,em=.12)
    sheet_(ptown(56,3),.11,(PX,-5.8,0),t0,t1,t0+.42,.6,em=.10)
    HB_={}
    for a in range(-52,53): h=int(8+4*cos(a*.12)); [HB_.__setitem__((a,z),'ppg' if (a//4+z//3)%2 else 'ppt') for z in range(h)]
    sheet_(rim_(HB_,'ppw'),.11,(PX,-4.9,0),t0,t1,t0+.50,.55,em=.10)
    BR={}                                                                                        # the arch the word LOVE stands on
    for a in range(-34,35):
        zt=22; ar=int(18*math.sqrt(max(0,1-(a/27)**2)))
        for z in range(0,zt+3):
            if z>=ar or abs(a)>27: BR[(a,z)]='ppr' if z>=zt or z==ar or abs(a) in(28,34) else 'ppp' if (a//3+z//3)%2 else 'ppw'
    sheet_(rim_(BR,'ppw'),.105,(PX,-3.4,0),t0,t1,t0+.62,.55,em=.10)
    k=0
    for sg in(-1,1):
        for x,y,R_,h,c1,c2 in((3.0,-2.3,11,13,'ppp','ppr'),(4.4,-1.2,9,10,'ppg','ppt'),(3.3,-.2,7,8,'ppo','ppy'),(4.7,.6,8,9,'ppp','ppv')): sheet_(ptree(R_,h,c1,c2,k),.075,(PX+sg*x,y,0),t0,t1,t0+.55+.06*k,.5,rz=-sg*14,em=.10); k+=1
    RS={}
    for a in range(-20,21): h=int(4+3*abs(sin(a*.5))); [RS.__setitem__((a,z),'ppg') for z in range(h)]; (([RS.__setitem__((a+u,h+v),'ppr' if (u,v)!=(0,1) else 'ppp') for u in(-1,0,1) for v in(0,1,2)]) if a%6==0 else None)
    for sg in(-1,1): sheet_(rim_(RS,'ppw'),.05,(PX+sg*2.25,1.75,0),t0,t1,t0+.75,.45,rz=0,em=.10)
    # clouds, birds and hearts on strings
    CL=[{(a,0,b):'ppw' if b>-1 else 'ppb' for a,b in cellround(4.4)|set() if True} if False else {(a,y,b):'ppw' for cx,R_ in((-6,3.4),(0,5.2),(6,3.8)) for a0,b in cellround(R_) for a in(a0+cx,) for y in(0,) if b>-3} for _ in range(1)]; HT={(a,0,b):('ppr' if (a+b)%5 else 'ppp') for a,_,b in heartcells()}; M=[]; W_=[]
    for i,(x,y,z,s_,k) in enumerate(((-4.6,-6.2,7.6,.10,0),(4.9,-6.0,8.6,.11,0),(-2.4,-7.2,9.2,.08,0),(2.7,-7.3,7.0,.09,0),(-2.2,-1.6,4.2,.045,1),(2.3,-1.9,4.6,.05,1),(-3.3,-2.6,5.6,.06,1),(3.6,-3.0,5.9,.06,1),(-1.0,-2.8,6.2,.05,1),(1.3,-3.0,6.6,.05,1),(-5.2,-3,4.4,.06,1),(5.4,-2.6,4.0,.06,1))):
        M.append(((CL+[HT])[k],s_,TR(PX+x,y,z)@RZ(.4*sin(i*2)))); W_.append(((PX+x,y,z+5.2),(.016,.016,10)))
    WS=World('strg',t0+.75,t1,(PX,-3,8),(PX,-3,8),7,'drop','cut'); multi('pmob',M,None,.3,False); 
    for o in [q for q in bpy.data.objects if q.name.startswith('pmob')]: show(o,t0+.9,t1)
    q=cubes(W_,plainmat('mobw','#fff0d0',.6),None,'pstr'); q.visible_shadow=False; show(q,t0+.9,t1)
    # the desk round it: candles as high as towers, ink, pens, piles of books, warm lights
    D={(x,y,-1):'desk' for x in range(-40,42) for y in range(-60,24)}; emit(w,D,1,(0,0,-1.75),near=nof,nm='desk'); K={}; fl=[]
    for x,y,R_,h in((-26,-24,4,34),(-34,-30,5,50),(30,-26,5,42),(40,-34,4,28),(-38,-6,4,22),(36,2,3,16)): candle(K,x,y,0,R_,h,'waxa',r); fl.append(((PX+x*.45+.2,y*.45+.2,-1.75+h*.45+.1),2.2))
    prop(w,K,.45,(PX,0,-1.75)); flames(w,fl,9,hk=.6); P=[]
    for x,y,n,rz in((-15,-22,9,.2),(15,-24,13,-.2),(4,-31,7,.05),(-24,2,4,1.2),(23,-9,6,-1.1)):
        for k in range(n): P.append((bookS(BCOL[(k*4+int(abs(x)))%9]),.55,TR(PX+x+.3*sin(k*2),y,-1.75+k*2.2)@RZ(rz+.2*sin(k*3.1))))
    multi('dbooks',P,w); lamp(w,(PX,6,9),'#ffd8a8',900,1.0); lamp(w,(PX-8,-9,9),'#ffb070',700,.8); lamp(w,(PX+9,-9,9),'#ff9a90',600,.8)
    orbs(w,('#ffb860','#ff8a5a','#ffd890'),60,(-40,40,-60,-26,2,26),.5,1.4,.3,6,.45,451,near_=6); orbs(w,('#ffe8a0','#ffb8c8'),60,(PX-5,PX+5,-7,3,.4,7),.05,.8,.3,8,.55,452)
    fall(w,('#ff5a78','#ffb0c4','#fff4e0','#ffd45c'),520,(PX-6,PX+6,-7,4,0,9),(.15,.2,-.8),.11,.6,3.0,'petal',.45,453,.9)
    return V3((PX,-8.0,54*.11))
def sparkle(P,spans,stone_=()):
    """a prettier face for close shots, in pieces smaller than one skin pixel: glints, thin lashes, soft arched brows, a smile, blush"""
    H=P.J['head']; A,B,C_,D_=[],[],[],[]
    for sg in(-1,1):
        A+=[((sg*1.5-.20,-4.05,3.50),(.42,.06,.44)),((sg*1.5+.24,-4.05,2.40),(.24,.06,.26))]
        B+=[((sg*2.0,-4.04,4.0),(2.04,.08,.15)),((sg*3.10,-4.04,4.16),(.22,.08,.24)),((sg*3.30,-4.04,4.36),(.18,.08,.20))]
        D_+=[((sg*1.55,-4.03,4.68),(.8,.06,.17)),((sg*2.45,-4.03,4.80),(1.0,.06,.17)),((sg*3.1,-4.03,4.66),(.4,.06,.17))]
        C_+=[((sg*2.70,-4.02,1.62),(1.15,.05,.50))]
    M_=[((0,-4.04,1.02),(1.0,.08,.34)),((-.68,-4.04,1.22),(.40,.08,.34)),((.68,-4.04,1.22),(.40,.08,.34)),((-1.0,-4.04,1.48),(.28,.08,.28)),((1.0,-4.04,1.48),(.28,.08,.28))]
    def put(it,m,a,b): o=cubes([(tuple(k*PXS for k in p),tuple(k*PXS for k in s)) for p,s in it],m,None,'eyex'); o.parent=H; o.visible_shadow=False; show(o,a,b)
    for a,b in spans:
        for it,m in((A,plainmat('glint','#ffffff',2.0,fog=False)),(B,plainmat('lash','#3a1c20',.02)),(D_,plainmat('brow_','#8a4a2c',.05)),(C_,plainmat('blush','#ff9a98',.14)),(M_,plainmat('lip','#d8486c',.08))): put(it,m,a,b)
    for a,b in stone_: put(M_,plainmat('lipst','#6c7484',.02),a,b); put(B,plainmat('lashst','#5c6474',.02),a,b)
