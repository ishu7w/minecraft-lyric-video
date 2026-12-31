# ================= made for Perfume: flower forest with a giant perfume bottle, enchanted classroom, night bazaar, ice spikes, night room, dream sky, geode, badlands railway, deep dark, snow village, jungle, palace yard. Load after worlds29.py =================
PFC=('#f0287c','#ff4f9e','#ff7cbc','#ffb4da')
def ball30(S,cx,cy,cz,R,cols,r,sq=1.0):
    I=int(R)+1
    for a in range(-I,I+1):
        for b in range(-I,I+1):
            for c in range(-I,I+1):
                if a*a+b*b+(c/sq)**2<=R*R+.4: S[(int(cx)+a,int(cy)+b,int(round(cz))+c)]=cols[0] if r.random()<.6 else r.choice(cols)
def blossom30(S,h,R,cols,r,wood='dkbark',n=6):
    dx,dy=r.uniform(-.14,.14),r.uniform(-.1,.1)
    for k in range(-1,h):
        for a,b in cellround(max(.6,1.7-k*.07)+(1.1 if k<1 else 0)): S[(a+int(dx*k),b+int(dy*k),k)]=wood
    tx,ty=int(dx*h),int(dy*h); ball30(S,tx,ty,h+int(R*.4),R,cols,r,.78)
    for i in range(n): a=i/n*tau+r.random(); ball30(S,tx+int(R*.95*cos(a)),ty+int(R*.95*sin(a)),h+r.randint(-1,2),R*.62,cols,r,.8)
def pbottle(e,s,t0,t1,em=1.35,nm='pb',a='gilt',b='giltcarv',w=None):
    """square perfume bottle with moving pink light in it. s = width in metres; foot at the empty e"""
    S={}
    for x in range(-8,8):
        for y in range(-4,4):
            for z in range(16):
                if (x in(-8,7))+(y in(-4,3))+(z in(0,15))>=2: S[(x,y,z)]=a
    put3(S,-3,2,-2,1,16,17,a); put3(S,-5,4,-4,3,18,18,a); put3(S,-5,4,-4,3,19,22,b); put3(S,-5,4,-4,3,23,23,a); put3(S,-2,1,-2,1,24,24,a); put3(S,-1,0,-1,0,25,26,'hrt')
    kid(solo(S,s/16,(0,0,0),.12,nm,t0,t1),e)
    li=ns(cubes([((0,0,.42*s),(.90*s,.42*s,.76*s))],flowmat(nm+'l',PFC,em,px=15/s,sc=2.4/s,sp=1.6,flow=(0,0,-.10*s)),None,nm+'l')); gl=ns(cubes([((0,0,.5*s),(.965*s,.475*s,.965*s))],glassy('pfg','#ffe0f0',.8,.03,2.8,.50),None,nm+'g'))
    for o in(li,gl): o.parent=e; show(o,t0,t1)
    return e
def scent(P,t0,t1,w,th=.030,tail=.6,k=.55,hs=1.3,n=30,c='#ff62ae'):
    """her perfume: a pink ribbon of light with a thin white one round it. P(u) -> place, u from 0 to 1"""
    A=[V3(P(i/n)) for i in range(n+1)]; B=[p+V3((th*3.2*sin(i*1.1),th*2*cos(i*.7),th*3.2*cos(i*1.1))) for i,p in enumerate(A)]; trail(A,c,t0,t1,th,5.5,tail); trail(B,'#ffe6f2',t0+.02,t1+.02,th*.42,6,tail*.8)
    movehalo(w,lambda t:P(min(1,max(0,(t-t0)/(t1-t0)))),hs,c,k,t0,t1+.06); movehalo(w,lambda t:P(min(1,max(0,(t-t0)/(t1-t0)-.10))),hs*1.7,c,k*.45,t0,t1+.06)
def rework(o,a,b): o.animation_data_clear(); show(o,a,b); return o
def isle30(S,x,y,z,R,r,top='grass',b='stone'):
    for a,c in cellround(R):
        d=math.hypot(a,c); S[(x+a,y+c,z)]=top
        for k in range(1,int((R-d)*1.25+r.uniform(.4,1.6))+1): S[(x+a,y+c,z-k)]='dirt' if k<2 else b
# ---- 1. flower forest
BY=6.5; BS=5.4
def pgarden(w,t1):
    W=w.W; r=random.Random(3); FL=('tulip','daisy','poppy','lavender','cornflower','tulip')
    for x in range(-34,36):
        for y in range(-13,60):
            d=max(abs(x)-9-3*nz(x,y,.08,1),y-17-4*nz(x,y,.07,2)); h=int(min(10,d*.40+1.4*nz(x,y,.15,3))) if d>0 else 0; h=max(0,h); X=abs(x)
            if X<=4 and 3<=y<=10: W[(x,y,-2)]='mhl' if (x+y)%2 else 'tealdome'; continue
            path=X<=1 and y<2; rim=X<=5 and 2<=y<=11; b='whpave' if path else 'mhcarv' if rim else 'grass'
            for z in range(max(-2,h-3),h or 0) if h else range(-2,0): W[(x,y,z)]=b if z==(h-1 if h else -1) else 'dirt'
            if b=='grass' and r.random()<(.68 if X<14 else .30): W[(x,y,h)]=FL[int((math.hypot(x,y-3)+2.5*nz(x,y,.2,9))/2.1)%6] if r.random()<.86 else 'tall_grass'
    for x,y,h,R in((-9,8,5,4),(10,9,5,4),(-11,-1,5,4),(12,1,5,4),(-7,17,6,5),(9,19,6,5),(-17,19,6,5),(18,24,6,5),(1,27,7,6)): cherryT(W,x,y,max(0,h-5),h,r,R)
    emit(w,near=nof); S={}
    for x in range(-15,16):                                              # the heart of roses behind the bottle
        for z in range(-14,18):
            i=heart2(x/12.0,(z+1)/12.0); q=heart2(x/9.6,(z+1.2)/9.6)
            if i and not q and z>-12: [S.__setitem__((x,y,z+13),r.choice(('blos3','blos1','sblm','blos3','blos4','rosedome'))) for y in(0,1)]
    for sg in(-1,1):                                                      # rose balls and lamps beside the path
        for y in(-13,-5,3): ball30(S,sg*7,y*1.0-21,1.6,1.7,('blos3','blos1','sblm','hedge'),r)
    emit(w,S,.5,(PX-.25,10.2,0),near=nof,nm='rosehrt'); P=[]
    for sg in(-1,1):
        for y in(-6.2,-2.4,1.6): P+=[({(0,0,k):'cherry_planks' for k in range(9)},.11,TR(PX+sg*2.15,y,0)),(lantS('gbry'),.055,TR(PX+sg*2.15,y,.99))]
    multiw('plant',P,w); halo(w,[((PX+sg*2.15,y,1.2),1.5) for sg in(-1,1) for y in(-6.2,-2.4,1.6)],'#ffc060',.32)
    water(w,-.16,-4,5,3,11,'#3a9aa8',.90,.03,.02,1,mir=.60); probe(w,-.16,.5,7,6,5); o=wet(w,.004,-1,2,-13,2,.08,.62,'#fff0f6')
    e=empty('bigb'); e.location=(PX,BY,-.1); pbottle(e,BS,-1,t1,1.15,'bigb'); halo(w,[((PX,BY-1.6,2.4),11)],'#ff5aa6',.30,1.7); lamp(w,(PX,BY-3.6,2.6),'#ff70b4',300,1.2).data.specular_factor=0
    rr=random.Random(8); scatter(w,[(rr.uniform(-1.4,2.4),rr.uniform(-8,2.4),.012,rr.choice((.06,.09,.11))) for _ in range(170)]+[(rr.uniform(-4,5),rr.uniform(3,11),-.145,rr.choice((.09,.12))) for _ in range(90)],('#ffb4d6','#ffd0e6','#f4608e','#ffffff'),.16)
    fall(w,('#ffb4d6','#ffe0ee','#f4608e'),420,(PX-8,PX+8,1.2,14,-.2,11),(.5,.1,-.8),.12,.5,2.4,'petal',.30,511,1.3); fall(w,('#ffb4d6','#ffe0ee','#ff8ab8'),80,(PX-5,PX+5,-6,-2,-.2,6),(.5,.05,-.8),.075,.3,2.4,'petal',.30,521,1.6)
    butterflies(w,(('#ffd24a','#ff9a4a'),('#8ad0ff','#f0fbff'),('#ff9ad0','#fff0fa')),16,(PX-4,PX+4,-1.5,7,.8,4.5),.20,2,1.0,1.6); raybeam(w,[((PX-9,17,15),(PX-3,1,0),3.4),((PX+9,18,16),(PX+4,2,0),3.0)],'#ffe0b0',.07)
# ---- 2. enchanted classroom: its walls are separate things that fall open
RYB=4.5
def pclass(w,tf,t1):
    """tf = the walls begin to fall. Returns the empty of the wall with the board"""
    W=w.W; r=random.Random(9); a0=w.tin; SH=('bshA','bshB','bshC','bshD')
    for x in range(-5,6):
        for y in range(-8,5): W[(x,y,-1)]='parqb' if (x+y)%2 else 'parq'
    B={}
    for x in range(-10,10):
        for z in range(12):
            b='walnc' if z in(2,11) else 'waln' if z<2 else 'hmint'
            if abs(x+.5)>8 and 3<=z<=9: b=SH[(x*3+z)%4]
            B[(x,0,z)]=b
    for x in range(-7,7):
        for z in range(3,10): B[(x,-1,z)]='chkf' if x in(-7,6) or z in(3,9) else 'chkb'
    put3(B,-6,5,-2,-2,3,3,'chkf'); EB_=fold(B,.5,(0,0,0),(PX,RYB,0),'X',-88,tf,t1,(0,.6,0),None,a0)
    for sg in(-1,1):
        S={}
        for y in range(-24,1):
            for z in range(12):
                win=(y%8) in(2,3,4,5) and 4<=z<=9; b='timwin' if win else 'walnc' if z in(2,11) else 'waln' if z<2 else 'hmint' if (y%8) not in(1,6) else 'walnd'
                S[(0,y,z)]=b
            if (y%8) in(0,7): [S.__setitem__((-sg,y,z),SH[(y+z)%4] if z<9 else 'walnd') for z in range(0,10)]
        fold(S,.5,(0 if sg>0 else -.5,0,0),(PX+sg*5,RYB,0),'Y',sg*86,tf+.03,t1+.03,(sg*.6,0,0),None,a0)
    C_={(x,y,0):'walnd' if x%5==0 or y%6==0 else 'hcream' for x in range(-10,10) for y in range(-24,1)}; ce=empty('ceil'); kid(solo(C_,.5,(0,0,0),.05,'ceil',a0,t1+.10),ce); anim(ce,lambda t:((PX,RYB+3*sm(t,tf,t1+.1),6+7*sm(t,tf-.04,t1+.1)**1.4),(-50*sm(t,tf,t1+.1),0,0)),a0,t1+.12,True)
    ce.children[0].visible_shadow=False
    D={}; put3(D,-7,6,-4,3,11,12,'desk'); [put3(D,a,a,b,b,0,10,'iron') for a in(-6,5) for b in(-3,2)]; put3(D,-6,5,2,2,5,8,'chkf'); K1={}; put3(K1,-3,2,-2,2,0,1,'curt'); put3(K1,-3,2,-2,2,2,3,'dor1'); put3(K1,-2,2,-2,2,4,4,'dor3'); P=[]
    for sg in(-1,1):
        for y in(-3.6,-1.5,.6): P+=[(D,.085,TR(PX+sg*2.65,y,0)),(K1,.05,TR(PX+sg*2.75,y,1.11)@RZ(.4*sg+y)),(chairS(),.075,TR(PX+sg*2.65,y-.75,0)@RZ(pi))]
    E_={}; put3(E_,-4,3,-4,3,0,4,'kobs'); put3(E_,-4,3,-4,3,5,5,'ench'); put3(E_,-3,2,-3,2,6,6,'curt'); P.append((E_,.115,TR(PX+2.35,2.8,0))); multiw('desks',P,w)
    bk={}; put3(bk,-7,-1,-5,4,0,0,'paper'); put3(bk,0,6,-5,4,0,0,'paper'); be=empty('ebook'); kid(solo(bk,.05,(-.025,-.025,0),.6,'ebook',a0,t1+.1),be); anim(be,lambda t:((PX+2.35,2.8,1.28+.08*sin(t*2.4)),(18,0,40*t)),a0,t1+.1,True); halo(w,[((PX+2.35,2.7,1.2),2.0)],'#c08aff',.45)
    for i in range(9):                                                   # books that fly round the room
        c=('dor1','dor2','dor3','dor4','dor5')[i%5]; S={}; put3(S,-3,2,-4,3,0,0,c); put3(S,-3,1,-4,2,1,2,'paper'); put3(S,-3,2,-4,3,3,3,c); q=empty('fbk'); kid(solo(S,.042,(0,0,0),.12,'fbk',a0,t1+.1),q); a_=i/9*tau; anim(q,lambda t,a_=a_,i=i:((PX+3.1*cos(a_+t*.7),-.2+2.9*sin(a_+t*.7),3.5+.5*sin(t*1.6+i*2)+.16*(i%3)),(20*sin(t*2+i),16*cos(t*1.7+i),60*t+40*i)),a0,t1+.1,True)
    HL=[]
    for sg in(-1,1):
        for y in(-2.4,.8): HL.append((PX+sg*1.75,y,4.4))
    multiw('clamp',[(lantS('gbry'),.075,TR(*p)) for p in HL]+[(chainS(16),.06,TR(p[0],p[1],p[2]+.65)) for p in HL],w); halo(w,[((p[0],p[1],p[2]+.25),2.2) for p in HL],'#ffc868',.42)
    for x,y,z,c,e_ in((PX,-1.6,4.2,'#ffd9a0',150),(PX+2.2,2.2,1.9,'#b47aff',60),(PX,2.6,4.6,'#fff0d8',120),(PX-3,-3,2.4,'#ffc080',90)): l=lamp(w,(x,y,z),c,0,1.2); l.data.specular_factor=0; l.data.animation_data_clear(); [(setattr(l.data,'energy',v),l.data.keyframe_insert('energy',frame=t*FPS)) for t,v in((a0-.02,0),(a0,e_),(tf,e_),(t1,0))]
    rework(wet(w,.004,-5,6,-8,5,.12,.72,'#ffe8cc'),a0,tf+.12); rework(probe(w,.004,.5,-1.5,6,7),a0,tf+.12)
    orbs(w,('#ffd070','#c89aff'),40,(PX-4,PX+4,-5,4,.5,5),.035,.4,.12,6,.4,31,1.0,4,1.0); raybeam(w,[((PX-5,1,4.2),(PX-1,-1.4,0),1.6),((PX-5,-2.8,4.2),(PX-1,-5,0),1.6)],'#ffd890',.16); return EB_
# ---- 3. night bazaar
def pmarket(w):
    W=w.W; r=random.Random(21); z0=-.03
    for x in range(-14,16):
        for y in range(-12,34): W[(x,y,-1)]='cobwet' if (x*3+y*5+x*y)%7 else 'nsB' if (x+y)%2 else 'wetstone'
    emit(w,None,1,(0,0,z0),near=nof); S={}
    for sg in(-1,1):
        y=-22; k=0
        while y<58: wd=16; haveli(S,side(-10 if sg<0 else 12,y,'+x' if sg<0 else '-x'),wd,(3,2,3,3,2)[k%5],NSP[(k+(sg>0))%4],random.Random(70+k*3+sg),8,.9,True,.75); y+=wd+(k%2); k+=1
    haveli(S,side(-22,62,'-y'),46,4,NSP[1],random.Random(5),10,.4,True,.8); emit(w,S,.5,(0,0,z0),near=nof,nm='baz')
    LC=('#ffb040','#ff5a8a','#40e0d0','#ffe08a','#b070ff')
    for y,z in((-2.0,5.6),(1.6,6.4),(5.0,6.0),(9.0,6.8),(13,6.4),(18,7)): lampstring(w,(PX-5,y,z),(PX+5,y+1.2,z+.3),.9,LC[(int(y)%3):][:3],15,.15)
    P=[]; HL=[]
    for i in range(16):
        x,y,z=PX+r.uniform(-3.6,3.6),r.uniform(1.5,17),r.uniform(3.6,6.4); c=('shrm','gbry','lampbox_pink')[i%3]; P+=[(lantS(c),.07,TR(x,y,z)),(chainS(30),.05,TR(x,y,z+.6))]; HL.append(((x,y,z+.2),1.8))
    ST_=((-2.9,3.6,'awning3'),(3.1,2.4,'awning2'),(-3.0,-1.2,'awning'),(3.2,-1.9,'awning3'),(-3.1,8.2,'awning2'),(3.2,7.2,'awning'))
    for x,y,aw in ST_:                                                    # stalls with bottles, fruit and flowers
        S={}; put3(S,-8,7,-5,4,0,7,'waln'); put3(S,-9,8,-6,5,8,8,'cthA'); [put3(S,a,a,b,b,8,20,'mahog') for a in(-8,7) for b in(-5,4)]
        for a in range(-10,10):
            for b in range(-8,7): S[(a,b,21-(b+8)//5+(1 if b>2 else 0))]=aw
        for a in range(-7,7,2):
            for b in(-4,-1,2): c=r.choice(('sblm','gbry','cryc','crym','cryv','blos3','shrm')); [S.__setitem__((a,b,9+k),c if k<2 else 'gilt') for k in range(3)]
        P.append((S,.115,TR(PX+x,y,z0)@RZ(rad(90 if x<0 else -90)))); HL.append(((PX+x,y,1.5),2.4))
    multiw('stalls',P,w,.05); halo(w,HL,'#ffb050',.34)
    for sh,x,y,z,s_,c,c2 in(('heart',-3.9,5.4,4.4,.62,'#ff3a78','#ffb0c8'),('star',4.6,4.2,4.8,.6,'#ffd040','#fff0b0'),('fish',4.6,9.6,5.0,.7,'#40e0ff','#c0f8ff'),('moon',-3.9,11,5.4,.7,'#b07aff','#e8d8ff'),('bowl',-3.9,-.6,4.3,.55,'#40ffc8','#ffd070')): neonsign(w,SHP[sh],(PX+x,y,z),s_,c,c2,True)
    CR=[]
    for y in(4.4,5.6,6.6,8.4,10,12.4,15):
        for sg in(-1,1): CR.append((PX+sg*r.uniform(.9,2.3),y+r.uniform(-.4,.4),z0,r.uniform(-60,60),False))
    smallcrowd(w,CR,r,'mcrowd'); rework(wet(w,.002,-6,7,-12,30,.16,.86,'#ffe8f4',.02),w.tin,w.tout+.25)
    for x,y,z,c,e_ in((PX-3,-1.4,2.6,'#ff9a40',170),(PX+3,1.6,2.8,'#ff4a90',190),(PX-2.6,5,3,'#ffc060',240),(PX+2.8,9,3.4,'#40d0e0',300),(PX,-3.4,3.6,'#ffd8b0',110)): lamp(w,(x,y,z),c,e_,1.2).data.specular_factor=0
    fall(w,('#ff9a2a','#ffc84a','#ff5a8a'),200,(PX-5,PX+5,-1,12,-.1,7),(.2,.05,-.6),.07,.4,2.4,'petal',.5,531,1.4)
# ---- 4. ice spikes
def picelake(w,HP):
    W=w.W; r=random.Random(31)
    for x in range(-44,46):
        for y in range(-22,58):
            d=math.hypot(x-.5,y-3)+3*nz(x,y,.12,4)
            if d<15: W[(x,y,-1)]='lakeice' if nz(x,y,.33,5)<.16 else 'icefl' if r.random()<.6 else 'iceflb'; continue
            h=int(min(7,(d-15)*.22+1.4*nz(x,y,.16,6))); h=max(0,h)
            for z in range(max(-1,h-2),h+1): W[(x,y,z-1)]='snow'
    SPK=[(-8,9,2.2,11),(9,8,2.0,9),(-4,17,2.6,15),(6,19,3.0,20),(-14,14,3.0,17),(16,15,3.0,18),(0,30,4.0,27),(-20,27,4,24),(21,29,4,25),(-10,34,4,22),(11,38,4.4,30),(-9,-2,1.6,6),(10,-1,1.6,7),(-13,5,2,10),(14,4,2,11),(4.5,10,1.2,5),(-5.5,6.5,1.1,4),(-30,20,4,20),(32,20,4,21)]
    for sx,sy,R,h in SPK:
        lx,ly=r.uniform(-.09,.09),r.uniform(-.07,.07)
        for z in range(-1,h+1):
            q=R*(1-(z/h))**.85*(1+.10*sin(z*1.7+sx)); cx,c2=sx+lx*z,sy+ly*z
            for a in range(int(cx-q)-1,int(cx+q)+2):
                for b in range(int(c2-q)-1,int(c2+q)+2):
                    if math.hypot(a-cx,b-c2)<=q+.2: W[(a,b,z)]='bice' if (a*3+b*5+z*2)%7==0 else 'packed_snow' if z>h*.86 else 'pice'
    emit(w,near=lambda q:False); rework(wet(w,.004,-16,17,-13,19,.22,.90,'#d8f0ff',.015),w.tin+.16,w.tout-.5/FPS); rework(probe(w,.004,.5,2,15,14),w.tin+.16,w.tout-.5/FPS)
    aurora(w,((-46,48,46,8,30,'#38ffb0','#6a5cff',3.0),(-60,40,58,16,36,'#40d8ff','#c050ff',8.0),(-10,70,52,12,30,'#ff70c8','#5a6cff',5.0)),1.25,w.tin)
    fall(w,('#ffffff','#e4f4ff'),520,(PX-9,PX+9,-1.5,15,-.1,10),(.5,.1,-1.1),.055,.4,2,'box',.7,541,1.2); fall(w,('#ffffff',),70,(PX-5,PX+5,-5,-1.6,-.1,5),(.5,.1,-1.1),.040,.3,2,'box',.7,543,1.3)
    halo(w,[((-8,9,5),9),((9,8,4),8),((6,19,9),16),((-4,17,7),13)],'#6ab4ff',.22,1.8)
    for x,y,z,c,e_ in((PX-3.5,-2,3,'#a8d8ff',150),(PX+4,3,3,'#58ffc8',170),(PX-4,6,4,'#9a7aff',260),(PX,-3.6,2.4,'#dcecff',80)): lamp(w,(x,y,z),c,e_,1.2).data.specular_factor=0
def iceheart(p,s,t0,tc,seed,rz=0):
    """a red heart shut in a block of ice; it breaks at tc"""
    e=empty('ich'); e.location=p; e.rotation_euler=(rad(4*sin(seed)),rad(5*cos(seed)),rad(rz)); bx=ns(cubes([((0,0,s/2),(s,s*.72,s))],glassy('ice30','#bfe6ff',.75,.10,1.8,.70),None,'ich')); ed=[]
    for a in(-1,1):
        for b in(-1,1): ed+=[((a*s/2,b*s*.36,s/2),(.05*s,.05*s,s)),((a*s/2,0,s/2+b*s/2),(.05*s,s*.72,.05*s)),((0,a*s*.36,s/2+b*s/2),(s,.05*s,.05*s))]
    eo=ns(cubes(ed,plainmat('icedge','#e4f6ff',.9),None,'ich')); h=solo(heartS(5,('hrt','hrt')),s*.052,(-s*.026,-s*.026,s*.50),.40,'ichh',t0,tc)
    for o in(bx,eo): show(o,t0,tc)
    kid([bx,eo]+h,e); [o.__setattr__('visible_shadow',False) for o in h]
    burst(tc,(p[0],p[1],p[2]+s/2),['#dff4ff','#9cd4ff','#ffffff','#ff4a6a'],110,1.6*s,.075*s,1.6,.8,1.2,540+seed)
# ---- 5. her room at night
def proom(w):
    W=w.W; r=random.Random(41); X0,X1,Y0,Y1=-4,4,-5,5
    for x in range(X0-1,X1+2):
        for y in range(Y0-1,Y1+2):
            wall=x in(X0-1,X1+1) or y in(Y0-1,Y1+1); W[(x,y,-1)]='parq' if (x+y)%2 else 'parqb'
            if wall:
                for z in range(4): W[(x,y,z)]='walnc' if z==0 else 'nightcarv' if z==3 else 'wviol' if z==1 else 'nightst'
    for x in(-3,-2,2,3): W[(x,Y1+1,1)]=W[(x,Y1+1,2)]='daywin'
    for y in(-2,-1,2,3): W[(X0-1,y,1)]=W[(X0-1,y,2)]='daywin'
    [W.__setitem__((X1,y,z),('bshA','bshB','bshC','bshD')[(y+z)%4]) for y in range(1,5) for z in range(3)]; W[(X0,4,0)]=W[(X0,4,1)]='walnd'; W[(X0,Y1,0)]='walnd'; emit(w,near=lambda q:False); P=[]
    D={}; put3(D,-10,9,-5,4,8,9,'waln'); [put3(D,a,a,b,b,0,7,'walnd') for a in(-9,8) for b in(-4,3)]; put3(D,-9,-5,-3,2,10,11,'dor2'); put3(D,2,4,-2,0,10,14,'gilt'); put3(D,1,5,-3,1,15,19,'waxglow'); P.append((D,.10,TR(PX-3.0,-3.4,0)@RZ(pi/2))); N_={}; put3(N_,-4,3,-4,3,0,6,'waln'); put3(N_,-1,0,-1,0,7,9,'gilt'); put3(N_,-3,2,-3,2,10,13,'waxglow')
    for sg in(-1,1): P.append((N_,.075,TR(PX+sg*1.45,1.9,0)))
    for x,y in((3.8,-4.2),(-3.6,.4),(3.9,.1)):
        S={}; put3(S,-3,2,-3,2,0,4,'terracotta'); ball30(S,0,0,9,4.4,('hedge','jng_leaves','hedge'),r); P.append((S,.09,TR(PX+x-.4,y,0)))
    T_={}; ball30(T_,0,0,4,4,('camA','camB','camA'),r); ball30(T_,0,0,10,3.2,('camA','camA','camB'),r); [T_.__setitem__(q,'inkb') for q in((-1,-3,11),(1,-3,11),(0,-3,10))]; P.append((T_,.055,TR(PX+1.9,-2.6,0)@RZ(.4))); multiw('rprops',P,w)
    mandala(w,PX,-.9,2.75,.075,('#ffc85a','#c23a7a','#fff0dc','#3a7ab8'),.012,12,.30,'rrug'); FLp=[]
    for i in range(30): u=i/29; FLp+=[(PX-4.35+8.7*u,5.86,3.1-.32*abs(sin(u*pi*4))),(PX-4.36,-4.8+10.4*u,3.1-.32*abs(sin(u*pi*4))),(PX+4.36,-4.8+10.4*u,3.1-.32*abs(sin(u*pi*4)))]
    for k,c in enumerate(('#ffd070','#ff8ac0','#8ad8ff')): bulbs(w,FLp[k::3],c,.075,.6,.42,4)
    LP=[(PX+sg*1.45,1.9,.95) for sg in(-1,1)]+[(PX-2.65,-3.1,1.75)]; halo(w,[(p,2.4) for p in LP],'#ffc470',.46); [lamp(w,p,'#ffb060',48,.8).data.__setattr__('specular_factor',0) for p in LP]
    lamp(w,(PX-2.4,0,5.4),'#8aa8ff',190,1.4).data.specular_factor=0; lamp(w,(PX,-1.5,2.2),'#ff86c0',50,1.0).data.specular_factor=0
    rework(wet(w,.004,-4,5,-5,6,.05,.55,'#dcd8ff'),w.tin,w.tout+.05); orbs(w,('#ffd890','#ff9ad0'),26,(PX-3,PX+3,-3,4,.6,4),.035,.4,.15,6,.4,43,1.0,4,1.4)
# ---- 6. the dream sky
def bed30(t0,t1,rz=180):
    e=empty('bed'); kid(solo(bedS(),.07,(-.035,-.035,0),.06,'bed',t0,t1),e)
    for o in e.children: o.visible_shadow=True
    LP=[(sg*.91,y,z) for sg in(-1,1) for y,z in((-2.1,2.48),(.14,2.13))]; strg=lambda a,b,n=9,sag=.22:[tuple(V3(a).lerp(V3(b),i/n)-V3((0,0,sag*4*(i/n)*(1-i/n)))) for i in range(1,n)]; L=strg(LP[0],LP[1])+strg(LP[2],LP[3])+strg(LP[0],LP[2],8,.2)
    for k,c in enumerate(('#ffd070','#ff9ac0','#9ad8ff')): o=ns(cubes([(q,(.06,.06,.08)) for q in L[k::3]],plainmat('bulb'+c,c,3.0),None,'bedlamp')); show(o,t0,t1); o.parent=e
    return e
def psky(w,t0,t1):
    r=random.Random(51); S={}
    for x,y,z,R in((-13,24,3,5),(15,30,9,6),(-24,44,16,8),(27,52,1,8),(3,58,-4,9),(-9,10,-7,3),(10,12,-8,3)):
        isle30(S,x,y,z,R,r,'grass','stone')
        for k in range(int(R*2)): a,b=r.randint(-R+1,R-1),r.randint(-R+1,R-1); (S.setdefault((x+a,y+b,z+1),r.choice(('tulip','poppy','tall_grass','daisy'))) if math.hypot(a,b)<R-1 else None)
        if R>3: cherryT(S,x+1,y,z+1,3 if R<7 else 4,r,3 if R<7 else 4)
    w.W.update(S); emit(w,near=nof); wf=[(-13,24,3),(15,30,9)]
    puffs(w,[(PX+a,b,c,s_,i%6,v) for i,(a,b,c,s_,v) in enumerate(((-9,14,-8,.8,.4),(8,16,-9,.9,-.4),(-2,24,-11,1.3,.3),(16,26,-10,1.4,.4),(-20,30,-9,1.5,.4),(0,42,-13,2.0,.4),(-30,50,-10,2.2,.4),(32,54,-9,2.2,.3),(-16,66,4,2.0,.4),(24,72,14,2.2,.4),(-34,80,22,2.4,.4),(6,20,-14,1.6,.4),(-6,4,-10,1.0,.4),(7,3,-11,1.1,.3)))])
    o=stars(w,900,(PX,0,0),170,220,.8,51,3.0); o.animation_data_clear(); show(o,t0+.02,t1); [o.modifiers.remove(m) for m in list(o.modifiers)]
    whale(w,lambda t:(PX+15-4.2*(t-t0),30-2*(t-t0),12+1.2*sin(t*1.3),200,6*sin(t)),.42,t0,t1); shootstars(w,[(8.55,(-20,60,40),(4,58,24),.35),(8.95,(26,64,46),(6,60,30),.35),(9.2,(-6,60,44),(-24,56,28),.35)])
    aurora(w,((-60,60,90,4,46,'#ff7ac8','#7a5cff',6.0),),.8,t0); halo(w,[((-13,24,6),16),((15,30,12),16)],'#ff9ad8',.20,1.8); CL=[]
    for i,(x,z,ph,s_) in enumerate(((-3.4,-.9,.1,.17),(3.7,-.5,.45,.19),(-4.6,2.6,.7,.20),(5.0,3.4,.25,.22),(-2.6,-2.2,.85,.18),(2.8,-2.6,.6,.2),(-6.5,.6,.35,.28),(6.8,1.0,.9,.28))):   # clouds that rush past the bed
        P_=lump([(0,0,0,7,5,3.4),(-5,1,0,4.4,4,2.6),(5,-1,0,4.8,4,2.8),(1,0,2,4,3.4,2.4)]); q=empty('rcl'); kid(noshadow(solo({k:'puffa' if k[2]>0 else 'puffb' if k[2]>-2 else 'puffc' for k in P_},s_,None,.30,'rcl',t0+.04,t1)),q); anim(q,lambda t,x=x,z=z,ph=ph:((PX+x*(1+.25*0),-9+34*(((t-t0)*.62+ph)%1.0),z),(0,0,0),min(1,max(0,((t-t0)*.62+ph)%1.0*9))*min(1,(1-((t-t0)*.62+ph)%1.0)*6)),t0,t1,False,True)
    for x,y,z,c,e_ in((PX-3,-2.6,3,'#ffd0e8',150),(PX+3.5,1,4,'#a890ff',200),(PX,-3.4,1,'#fff0d0',70)): lamp(w,(x,y,z),c,e_,1.4).data.specular_factor=0
    fall(w,('#ffe08a','#ff9ad8','#ffffff'),240,(PX-7,PX+7,-1,12,-4,8),(.1,3.4,-.2),.05,.4,2,'box',2.4,551,1.3)
# ---- 7. the inside of a geode
def spk(S,p,d,L,R,c):
    p,d=V3(p),V3(d).normalized()
    for k in range(int(L*2)+1):
        u=k/(L*2); q=p+d*(k*.5); rr=R*(1-u*.88)
        for a in range(int(q.x-rr)-1,int(q.x+rr)+2):
            for b in range(int(q.y-rr)-1,int(q.y+rr)+2):
                for e in range(int(q.z-rr)-1,int(q.z+rr)+2):
                    if (V3((a,b,e))-q).length<=rr+.12: S[(a,b,e)]=c[(k//2)%len(c)]
def pgeode(w,t0,t1):
    """round cave of amethyst, half-metre blocks, with a bright crack at +y"""
    r=random.Random(61); S={}; R=17.5; cz=9
    for x in range(-22,23):
        for y in range(-22,23):
            for z in range(-2,31):
                d=math.sqrt(x*x+y*y+((z-cz)*1.0)**2)+1.1*noise.noise(V3((x*.22,y*.22,z*.22)))
                crack=y>8 and abs(x+.8*sin(z*.6))<2.4*max(0,1-abs(z-5.5)/8.5)+.2
                if R<=d<R+2.2 and not crack: S[(x,y,z)]='amth' if (x*5+y*3+z*7)%4 else 'cryv' if (x+z)%2 else 'mhl'
                if z in(-1,-2) and math.hypot(x,y)<17 and not crack: S[(x,y,z)]='mhl' if math.hypot(x,y)<5.4 else 'amth' if math.hypot(x,y)>11.5 else 'cryv' if z==-1 and False else 'amth'
    [S.pop((x,y,-1),None) for x in range(-12,13) for y in range(-12,13) if 5.4<=math.hypot(x,y)<=11.5]
    for i in range(64):
        a=r.uniform(0,tau); el=r.uniform(-.15,1.25); n=V3((cos(a)*cos(el),sin(a)*cos(el),sin(el)))
        if n.y>.72 and abs(n.x)<.42: continue
        p=n*R+V3((0,0,cz)); 
        if p.z<0: p.z=0
        spk(S,p,-n+V3((r.uniform(-.3,.3),r.uniform(-.3,.3),r.uniform(-.1,.3))),r.uniform(3,7.5),r.uniform(.8,1.5),(('cryv','cryv'),('cryb','cryv'),('sblm','cryc'),('cryv','amth'))[i%4])
    for a in range(12): th=a/12*tau+.2; (spk(S,(9.0*cos(th),9.0*sin(th),-1),(.25*cos(th),.25*sin(th),1),r.uniform(3,6),.9,('cryb','cryv')) if not(sin(th)>.80 or sin(th)<-.55) else None)
    spk(S,(0,0,-1),(0,0,1),.4,1.5,('cryv',)); put3(S,-1,1,0,1,-0,0,'cryv'); emit(w,S,.5,(PX-.25,-.25,0),near=nof,nm='geode')
    water(w,-.10,-6,7,-6,7,'#5a3ad0',.90,.02,.02,1,mir=.62); probe(w,-.10,.5,0,7,7); wet(w,.004,PX-2.6,PX+2.6,-2.6,2.6,.12,.7,'#e8d8ff')
    halo(w,[((PX+7.6*cos(a),7.6*sin(a),4+3*sin(a*3)),5) for a in(0,.7,2.4,3.1,3.9,5.4)],'#b070ff',.30); halo(w,[((PX,8.6,2.8),9)],'#ffa050',.75,1.6); g=plainmat('crk','#ffb060',2.6,fog=False); on(ns(cubes([((PX,12.2,3),(9,.2,12))],g,None,'crk')),w)
    for x,y,z,c,e_ in((PX-3,-2.6,3,'#e0b8ff',170),(PX+3.4,1.5,3,'#ff80d8',170),(PX-2,3,6,'#7a8aff',300),(PX,6.4,2.6,'#ff9a48',260),(PX,-3,1.6,'#ffe8ff',46)): lamp(w,(x,y,z),c,e_,1.2).data.specular_factor=0
    orbs(w,('#d8a0ff','#ff9ae0','#a8c8ff'),70,(PX-5,PX+5,-5,6,.2,7),.05,.5,.3,6,.45,63,1.0,5,1.2)
# ---- 8. badlands railway
def strata(z,k=0): return ('mesa1','mesa1','mesa2','mesa3','mesa1','camB','mesa2','mesa1','mesa1','mesa3')[(z+k)%10]
def pmesa(w,ya,yb,AR):
    """valley along y with a railway. AR: where the rock arches stand"""
    W=w.W; r=random.Random(71)
    for x in range(-40,42):
        for y in range(ya,yb):
            X=abs(x)-4.4-1.6*nz(x,y,.10,1)-1.2*sin(y*.23+(2 if x>0 else 0)); h=0
            if X>0: h=int(X*.75)//3*3+3+int(1.2*nz(x,y,.2,3)); h=min(h,int(17+5*nz(x,y,.05,7)))
            for z in range(max(-2,h-(7 if X>0 else 1)),h if h>0 else 0): W[(x,y,z)]=strata(z) if h>0 else 'mesa2'
            if h<=0: W[(x,y,-1)]='dustroad' if abs(x)<2 else 'mesa2' if nz(x,y,.4,8)<.1 else 'mesa1'
            if h<=0 and abs(x)>2 and r.random()<.03: W[(x,y,0)]='cactus' if r.random()<.5 else 'tall_grass'; (W.__setitem__((x,y,1),'cactus') if W[(x,y,0)]=='cactus' else None)
    for x,y,h,R in((-13,yb+6,24,4),(12,yb+10,28,5),(-26,yb-4,20,5),(27,yb-2,22,5)):
        for a,b in cellround(R):
            for z in range(-1,h-int(math.hypot(a,b)*.4)): W[(x+a,y+b,z)]=strata(z,3)
    emit(w,near=nof); S={}
    for y in AR:
        for x in range(-13,14):
            for d in(0,1,2):
                top=13+int(1.4*sin(x*.6+y)); arc=11.0*math.sqrt(max(0,1-(x/10.2)**2))
                for z in range(-1,top+1):
                    if z>=arc or abs(x)>10: S[(x,int(y*2)+d,z)]=strata(z,int(y))
    emit(w,S,.5,(PX-.25,0,0),near=nof,nm='arches'); n=int(yb-ya); it=[((PX,ya+i*.8,.03),(1.5,.26,.10)) for i in range(int(n/.8))]
    w.wave(cubes(it,plainmat('slp','#6a4024',.05),None,'slp')) if False else on(cubes(it,plainmat('slp','#6a4024',.05),None,'slp'),w); on(cubes([((PX+sg*.48,(ya+yb)/2,.13),(.07,n,.10)) for sg in(-1,1)],plainmat('rls','#ffe0b8',.35,.25),None,'rls'),w)
    P=[]; HL=[]
    for i,y in enumerate(range(ya+2,yb,7)):
        for sg in(-1,1): S={(0,0,k):'waln' for k in range(11)}; P+=[(S,.12,TR(PX+sg*1.9,y,0)),(lantS('gbry'),.06,TR(PX+sg*1.9,y,1.32))]; HL.append(((PX+sg*1.9,y,1.5),1.5))
    multiw('mlamps',P,w); halo(w,HL,'#ffc050',.34)
def mcart():
    S={}
    for x in range(-6,6):
        for y in range(-8,8):
            for z in range(0,6):
                if z<1 or x in(-6,5) or y in(-8,7): S[(x,y,z)]='gilt' if z==5 or (z<1 and (x+y)%2) else 'ironc' if x in(-6,5) and y in(-8,7) else 'curt' if z in(2,3) else 'iron'
    for y in(-5,4):
        for x in(-7,6): [S.__setitem__((x,y+a,-1+b),'inkb') for a in(-1,0,1) for b in(-1,0,1) if abs(a)+abs(b)<2]
    return S
def bub30(P,R,v,t0,t1,i=0):
    """a see-through soap bubble with a rim of small bright blocks"""
    fn=P if callable(P) else (lambda t:(P[0]+.12*sin(t*1.7+i),P[1],P[2]+v*(t-t0))); c=('#a8dcff','#ffb0e8','#b8ffe0')[i%3]; e=empty('bu30'); vs,fs,_=ringmesh(SPH(R,14),28); o=ns(meshob('bu30',vs,fs,[glassy('bu30'+c,c,1.1,.05,2.6,.85)])); s_=R*.075
    ri=[((R*1.0*cos(a),0,R*1.0*sin(a)),(s_,s_,s_)) for a in [k/40*tau for k in range(40)]]; hi=[((-R*.70*cos(a),-R*.35,R*.70*sin(a)),(s_*1.5,)*3) for a in(.55,.75,.95,1.15)]+[((R*.62,-R*.35,-R*.42),(s_*1.3,)*3)]
    a=ns(cubes(ri,plainmat('bur'+c,c,1.5),None,'bu30')); b=ns(cubes(hi,plainmat('buh','#ffffff',2.6),None,'bu30')); [show(q,t0,t1) for q in(o,a,b)]; kid([o,a,b],e)
    anim(e,lambda t:(fn(t),(0,8*sin(t*1.3+i),0),min(1,max(.01,(t-t0)/.22))),t0,t1,True,True)
# ---- 9. deep dark
def pdeep(w):
    W=w.W; r=random.Random(81)
    for x in range(-24,26):
        for y in range(-14,34):
            q=nz(x,y,.18,1); path=abs(x)<=2; h=0 if abs(x)<6 and y<14 else int(max(0,(max(abs(x)-7,y-22))*.5+2.4*q)); b='dsbr' if path and (x*7+y*3)%5 else 'dscz' if path else 'sclv' if nz(x,y,.45,2)>.12 else 'sclk'
            for z in range(max(-2,h-3),h+1): W[(x,y,z-1)]=b if z==h else 'dslt'
            if abs(x)>4 and r.random()<.012: [W.__setitem__((x,y,h+k),'dslt') for k in range(r.randint(2,7))]
    FY=9
    for x in range(-7,9):                                                  # the great frame of the ancient city
        for z in range(0,13):
            if x<-4 or x>5 or z>9: b='dscz' if (x in(-6,7) and z%4==1) or (z==11 and x%3==0) else 'dsbr'; [W.__setitem__((x,FY+d,z),b) for d in(0,1)]
    for x in(-10,11):
        for z in range(9): [W.__setitem__((x+a,FY-2+b,z),'dscz' if z in(0,8) else 'dsbr') for a in(0,1) for b in(0,1)]
    for x in range(-24,26):                                               # roof of the cave
        for y in range(-2,34):
            if nz(x,y,.2,9)>-.45: [W.__setitem__((x,y,17-k),'dslt' if k else 'sclk') for k in range(int(1+4*max(0,nz(x,y,.33,10))))]
    emit(w,near=lambda q:False); pm=flowmat('soulgate',('#021418','#06303a','#0e8c98','#7afff0'),1.5,px=2,sc=.35,sp=2.0,fog=True); sheet_('soulgate',[(-4,FY+1.2,0),(6,FY+1.2,0),(6,FY+1.2,10),(-4,FY+1.2,10)],pm,w); P=[]; HL=[]
    for sg in(-1,1):
        for y in(-6,-2,2,6): S={(0,0,k):'dslt' for k in range(12)}; put3(S,-2,2,-2,2,12,12,'dslt'); put3(S,-1,1,-1,1,13,15,'soulL'); put3(S,-2,2,-2,2,16,16,'dslt'); P.append((S,.12,TR(PX+sg*3.3,y,0))); HL.append(((PX+sg*3.3,y,1.75),2.6))
    multiw('souls',P,w); halo(w,HL,'#3af0e8',.50); halo(w,[((PX,FY-.5,5),16)],'#20c8d0',.34,1.7); probe(w,.004,.5,0,7,10); wet(w,.004,-4,5,-12,8,.18,.80,'#c8ffff',.03)
    for x,y,z,c,e_ in((PX-3.4,-1,3,'#40f0e8',170),(PX+3.4,2,3,'#30c0ff',190),(PX,6,4,'#30e0d8',300),(PX,-3.4,1.2,'#ff8a90',50)): lamp(w,(x,y,z),c,e_,1.2).data.specular_factor=0
    orbs(w,('#40f0e8','#a0fff8'),90,(PX-6,PX+6,-4,9,.1,8),.045,.5,.9,6,.5,83,1.0,5,1.2)
# ---- 10. snow village  11. jungle: he walks through both in one go
def psnow(w):
    W=w.W; r=random.Random(91)
    for x in range(-22,24):
        for y in range(-16,26):
            h=int(max(0,(max(abs(x)-10,y-14))*.4+1.2*nz(x,y,.15,1))); [W.__setitem__((x,y,z-1),'snow' if z==h else 'dirt') for z in range(max(-1,h-2),h+1)]
            if abs(x)<=1: W[(x,y,-1)]='path' if (x*5+y*3)%4 else 'packed_snow'
    for x,y,fc in((-9,3,'y'),(6,5,'y'),(-10,11,'y'),(7,13,'y')): house(W,x,y,0,6,5,4,'plaster','spruce_log','spruce_planks','cobble',True)
    for x,y in((-5,0),(6,-2),(-6,9),(5,10),(-12,-3),(12,1),(0,20),(-7,18),(9,19)): tree(W,x,y,0,'spruce',7,r,True)
    emit(w,near=lambda q:abs(q[0]-.5)<9 and -10<q[1]<12); P=[]; HL=[]
    for sg in(-1,1):
        for y in(-7,-3.4,.4): S={(0,0,k):'spruce_planks' for k in range(14)}; P+=[(S,.12,TR(PX+sg*1.9,y,0)),(lantS('gbry'),.07,TR(PX+sg*1.9,y,1.68))]; HL.append(((PX+sg*1.9,y,1.9),2.0))
    G={}; [put3(G,a,a+1,0,1,0,40,'spruce_log') for a in(-24,22)]; put3(G,-27,26,-1,2,41,44,'spruce_planks'); put3(G,-29,28,-2,3,45,46,'snow'); P.append((G,.11,TR(PX,2.2,0))); multiw('sprops',P,w); halo(w,HL,'#ffb850',.42)
    for x,y,z,c,e_ in((PX-3,-3,3,'#ffc070',150),(PX+3,0,3,'#ffb060',150),(PX,-7,2.4,'#dce8ff',90)): lamp(w,(x,y,z),c,e_,1.2).data.specular_factor=0
    fall(w,('#ffffff','#e8f2ff'),420,(PX-7,PX+7,-4,9,-.1,8),(.6,.2,-1.3),.065,.4,2,'box',.6,561,1.2)
def pjungle(w):
    W=w.W; r=random.Random(101)
    for x in range(-22,24):
        for y in range(-16,26):
            h=int(max(0,(max(abs(x)-8,y-12))*.5+1.4*nz(x,y,.18,1))); [W.__setitem__((x,y,z-1),('grass' if nz(x,y,.3,4)<.2 else 'moss') if z==h else 'dirt') for z in range(max(-1,h-2),h+1)]
            if abs(x)<=1: W[(x,y,-1)]='mossy' if (x*5+y*3)%3 else 'cobble'
            elif r.random()<.30: W[(x,y,h)]=r.choice(('tall_grass','tall_grass','poppy','tulip','lavender'))
    for x,y,h in((-5,-3,11),(6,-6,12),(-6,4,13),(6,3,12),(-9,-9,12),(10,8,14),(-10,10,14),(3,14,13),(-3,19,14),(13,-3,13),(-14,2,13)):
        for z in range(h): [W.__setitem__((x+a,y+b,z),'jlog') for a in(0,1) for b in(0,1)]
        for dz,R in((h-1,4.6),(h,4.2),(h+1,3.0)):
            for a,b in cellround(R): (W.setdefault((x+a,y+b,dz),'jng_leaves') if r.random()<.93 else None)
        for a,b in((-1,0),(2,1),(0,-1),(1,2)):
            for k in range(r.randint(3,8)): W.setdefault((x+a,y+b,h-2-k),'cvib' if r.random()<.3 else 'cvin')
    emit(w,near=lambda q:abs(q[0]-.5)<9 and -10<q[1]<12); G={}
    for sg in(-1,1): put3(G,-24 if sg<0 else 18,-19 if sg<0 else 23,-2,3,0,42,'mossy')
    put3(G,-27,26,-3,4,43,50,'stone_bricks'); [G.__setitem__(k,r.choice(('mossy','mossst','stone_bricks','moss'))) for k in list(G) if r.random()<.45]; [put3(G,a,a,-4,-4,30-r.randint(0,12),44,'jng_leaves') for a in range(-26,27,3)]; multiw('jgate',[(G,.11,TR(PX,.2,0))],w)
    orbs(w,('#ffe070','#a0ff8a'),60,(PX-5,PX+5,-7,6,.2,6),.05,.5,.2,6,.5,103,1.0,5,1.2); raybeam(w,[((PX-5,6,13),(PX-1,-4,0),2.6),((PX+6,7,13),(PX+2,-2,0),2.4)],'#f0ffb0',.13)
    for x,y,z,c,e_ in((PX-3,-4,3,'#e8ffb0',150),(PX+3,-1,3,'#ffe090',150),(PX,-9,2.4,'#f0ffd8',90)): lamp(w,(x,y,z),c,e_,1.2).data.specular_factor=0
# ---- 12. the palace yard
PLP=PL('nightst','nightcarv','mhjali','mhjalil','warmwin','mahog','brass',('curt','mari','curt'),'gilt','nightcarv')
def bulbname(w,text,c0,s_,col,k=.40):
    """a name in light bulbs, readable from -y"""
    W_=sum(len(F[ch][0])+1 for ch in text)-1; x=-W_/2; Q=[]
    for ch in text:
        for r_,row in enumerate(F[ch]):
            for a,v in enumerate(row):
                if v=='1': Q.append((c0[0]+(x+a+.5)*s_,c0[1],c0[2]+(3-r_)*s_))
        x+=len(F[ch][0])+1
    bulbs(w,Q,col,s_*.62,s_*2.4,k,4.5); return W_*s_
def ppalace(w):
    W=w.W; r=random.Random(111)
    for x in range(-20,22):
        for y in range(-12,34): d=math.hypot(x,y); W[(x,y,-1)]='inlay' if x%4==0 and y%4==0 else 'nightfl' if (x+y)%2 else 'burgfl'
    emit(w,near=nof); S={}
    for sg in(-1,1): arcade(S,side(-17 if sg<0 else 19,-26,'+x' if sg<0 else '-x'),7,PLP,13,9)
    arcade(S,side(-17,34,'-y'),4,PLP,13,9)
    for x,y,R,h in((-14,48,5,30),(16,48,5,30),(1,56,9,24),(-26,40,4,24),(28,40,4,24)): tower(S,x,y,0,R,h,PLP)
    fnt={}; tierfountain(fnt,0,0,0); emit(w,S,.5,(0,0,0),near=nof,nm='pal'); emit(w,fnt,.34,(PX,6.4,0),near=nof,nm='foun30'); fountain(w,[((PX+.15,6.5,5.2),1.2,.8),((PX+.15,6.5,3.4),.7,1.5),((PX-1.9,5.2,.6),1.4,.3),((PX+2.2,5.2,.6),1.4,.3)],'#a8d8ff',1.1); T_=[]
    for x,y in((-6.0,9.6),(8.6,9.8)):                                     # trees full of lights
        D={}; blossom30(D,16,8,('blos1','blos3','blos4'),r); emit(w,D,.28,(PX+x,y,0),near=nof,nm='ptree'); T_+=[(PX+x+r.uniform(-2.2,2.2),y-2.2+r.uniform(-.4,.6),r.uniform(3.4,6.6)) for _ in range(26)]
    bulbs(w,T_,'#ffd070',.09,.8,.42,4.5); P=[]; HL=[]
    for i,(x,y,z) in enumerate(((-2.7,2.2,3.7),(2.9,1.8,3.9),(-1.6,4.2,4.9),(1.9,4.4,4.6),(-3.5,.2,4.7),(3.7,-.4,4.6),(0,4.6,8.4),(-2.4,-1.6,4.3),(2.5,-2.2,4.5))): P+=[(lantS(('gbry','shrm','lampbox_pink')[i%3]),.085,TR(PX+x,y,z)),(chainS(60),.05,TR(PX+x,y,z+.72))]; HL.append(((PX+x,y,z+.25),2.3))
    multiw('plant30',P,w); halo(w,HL,'#ffb050',.40); DY_=[(PX+3.1*cos(a),1.0+3.1*sin(a)*.9,.10) for a in np.linspace(0,tau,27)[:-1] if not(-2.2<a-1.5*pi<.6 and False)]; multiw('diy',[({**{(a,b,0):'terracotta' for a in(-1,0,1) for b in(-1,0,1)},(0,0,1):'waxhot'},.05,TR(p[0],p[1],0)) for p in DY_],w); flames(w,[((p[0],p[1],.09),.14) for p in DY_],113)
    mandala(w,PX,.5,2.6,.06,('#ffc84a','#e8306a','#fff0d8','#28a8a0'),.012,12,.34,'pran'); GC=('#ff8a1c','#ffc02a','#ff4a7a','#fff0d8')
    for a,b,sg in(((-4.8,3.4,6.2),(5.0,3.6,6.2),1.5),((-4.8,-.6,6.6),(5.0,-.4,6.6),1.4),((-4.6,8.0,7.6),(4.8,8.0,7.6),1.7)): garland(w,(PX+a[0],a[1],a[2]),(PX+b[0],b[1],b[2]),sg,GC,.13,None,'#ffb040')
    wet(w,.004,-10,11,-12,17,.16,.84,'#ffe8f0',.02); probe(w,.004,.5,2,11,14); o=stars(w,700,(PX,0,0),170,220,.8,113,3.0)
    for x,y,z,c,e_ in((PX-3,-2.4,3.2,'#ffc080',120),(PX+3.2,-1.6,3.2,'#ff90b0',120),(PX-3,4,3.5,'#ffb050',300),(PX+3.2,4.4,3.5,'#ffb050',300),(PX,8,3,'#8ab8ff',300),(PX,-3.0,2.0,'#ffe4c8',36)): lamp(w,(x,y,z),c,e_,1.2).data.specular_factor=0
    fall(w,('#ff9a2a','#ffd24a','#ff6a9a','#ffd8e6'),300,(PX-6,PX+6,1.2,12,-.1,8),(.15,.05,-.7),.085,.4,2.4,'petal',.45,571,1.3); fall(w,('#ffd24a','#ff6a9a'),40,(PX-3,PX+3,-3.4,.2,-.1,5),(.1,.05,-.7),.045,.3,2.4,'petal',.45,573,1.2)
