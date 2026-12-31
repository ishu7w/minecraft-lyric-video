# ================= tenth set, made for Noormahal: Punjab lane, wedding hall, the great gate, mustard fields, stepwell, rooftop. Load after worlds16.py =================
GLOWB.update({'nrjalil':1.1,'nrst':.10,'nrcarv':.12,'nrflo':.12,'nrinl':.16,'stpA':.16,'stpB':.12,'stpC':.16,'stpT':.20,'phulk':.26,'phA':.2,'phB':.3,'phC':.3,'phD':.36,'phE':.4,'phulg':.28,'phulp':.26,'horw':.22,'horg':.14,'horh':.18,'tumbs':.8,'tumba':.2,'curg':.22,'mudw':.08,'mudp':.12,'mudq':.12,'mudt':.1,'mudr':.1,'mudy':.12,'thatch':.08,'sehra':.3})
NOOR=PL('nrst','nrcarv','nrjali','nrjalil','nrjalil','mahog','nrinl',('mari','curt','teal_wool'),'nrinl','nrflo')
VIL=[PL('mudw','mudq','shutg','warmwin','warmwin','dor2','thatch',('curt','white','mari'),'mudt','mudp'),PL('mudy','mudq','shutr','warmwin','warmwin','dor1','thatch',('teal_wool','white','curt'),'mudr','mudp'),PL('mudt','mudp','shutr','warmwin','warmwin','dor3','roofc',('mari','white','sunh'),'mudy','mudw')]
STEP=PL('stpA','stpC','nightjali','nightjalil','nightjalil','mahog','stpT',('curt','mari','teal_wool'),'stpT','stpB')
MOONC='#ffe9b8'
def bagh(a,b):
    """phulkari stitch pattern: big diamonds"""
    d=abs(a%12-6)+abs(b%12-6); return 'phE' if d==0 else 'phD' if d<=1 else 'phC' if d==2 else 'phB' if d in(3,4) else 'phA' if d<11 else 'phD'
def moonat(w,loc,R=9,size=2.4,k=1.7,hal=1): glowball(w,'moon',R,size,MOONC,k,loc,'y',None,'#ffd890'); halo(w,[(tuple(V3(loc)-V3((0,3,0))),R*size*7)],'#ffd8a0',.42*hal,1.5,.04,near_=20)
def slabg(w,x0,x1,y0,y1,z,c,em=.03): o=cubes([(((x0+x1)/2,(y0+y1)/2,z-.25),(x1-x0,y1-y0,.5))],plainmat('slabg'+c,c,em),w,'slabg'); return o
def diyaS(): S={(a,b,0):'terracotta' for a,b in cellround(2)}; S.update({(a,b,1):'terracotta' if math.hypot(a,b)>1.7 else 'waxhot' for a,b in cellround(2.6)}); S[(0,3,1)]='terracotta'; return S
DIYA=diyaS()
def diyas(w,P,size=.045,h=.17,seed=1): multi('diyas',[(DIYA,size,TR(*p)) for p in P],w,shadow=False); flames(w,[((p[0],p[1],p[2]+size*2),h) for p in P],seed,hk=.42)
def strings(w,xs,y,z0,z1,cols,s_=.12,sw=.0,seed=1):
    """curtain of flower strings"""
    r=random.Random(seed); it={c:[] for c in cols}
    for i,x in enumerate(xs):
        a,b=(z0(x) if callable(z0) else z0),(z1(x) if callable(z1) else z1); n=int((b-a)/(s_*1.12)); c=cols[i%len(cols)]
        for k in range(n): it[c if k>1 else cols[(i+1)%len(cols)]].append(((x+r.uniform(-.01,.01),y+r.uniform(-.02,.02),b-k*s_*1.12),(s_,s_,s_*.9)))
    for c,q in it.items():
        if q: cubes(q,plainmat('gar'+c,c,.45),w,'strings').visible_shadow=False
MARI=('#ffa01e','#ff6a1c','#ffc83c')
# ---- doli: the bride's carried cabin, 7 cm blocks, looks back to +y
def doliS():
    S={}; X,Y=10,9
    for a in range(-X,X+1):
        for b in range(-Y,Y+1):
            S[(a,b,0)]='gilt' if abs(a)==X or abs(b)==Y else 'mahog'; S[(a,b,1)]='giltcarv' if abs(a)==X or abs(b)==Y else 'curt'
            for k in range(8):
                q=1-k/8; 
                if abs(a)<=(X+2)*q**.6 and abs(b)<=(Y+2)*q**.6 and abs(a)<=X+1 and abs(b)<=Y+1: S[(a,b,25+k)]='gilt' if k==0 or k==7 else 'curg' if (a//2+b//2)%2 else 'curt'
    for a in(-X,X):
        for b in range(-Y,Y+1):
            for z in range(2,25): S[(a,b,z)]='gilt' if abs(b)==Y or z in(2,24) else 'curg' if z>19 else 'curt'
    for a in range(-X,X+1):
        for z in range(2,25): S[(a,-Y,z)]='gilt' if abs(a)==X or z in(2,24) else 'curg' if z>19 else 'curt'
        for z in range(22,25): S[(a,Y,z)]='giltcarv' if z==24 else 'curg'
        if a%2: S[(a,Y+1,21)]='mari'; S[(a,Y+1,22)]='marid'
    for sg in(-1,1):
        for z in range(2,22): 
            for q in range(1+(z>15)+(z>18)): S[(sg*(X-1-q),Y,z)]='curt'
        for k in range(12): S[(sg*(X+1),Y+1,24-k)]='mari' if k%2 else 'marid'
        for b in range(-46,31): S[(sg*(X+3),b,20)]=S[(sg*(X+3),b,21)]='gilt' if b<-43 or b>27 or b%12==0 else 'waln'
        for b in(-6,6): [S.__setitem__((sg*(X+q),b,20),'gilt') for q in(1,2)]
    for z in range(33,37): S[(0,0,z)]='gilt'
    return S
def curtains(e0,x,y,z0,wd,h,t0,t1,shut,open_,b='curt',size=.07,tin=-1,tout=999,rz=0):
    """two cloth halves that slide. shut/open_: half width shown (0..1 of wd)"""
    n=int(wd/2/size); H=int(h/size); r=[]
    for sg in(-1,1):
        S={(a*sg-(sg<0),int(round(1.2*sin(a*1.05))),z):('gilt' if z in(1,) else 'curg' if z in(2,3) or z>H-4 else b) for a in range(n) for z in range(H)}; o=solo(S,size,(0,-size/2,0),.16,'curtain',tin,tout); e=empty('cur'); kid(o,e); e.parent=e0; noshadow(o); r.append(e)
        for f in range(int((t0-.1)*FPS),int((t1+.1)*FPS)+1):
            u=sm(f/FPS,t0,t1); k=lerp(shut,open_,u); e.location=(x+sg*(wd/2)*(1-1),y,z0); e.scale=(max(.03,k),1,1); e.location=(x+sg*wd/2*(1-k),y,z0); [e.keyframe_insert(p,frame=f) for p in('location','scale')]
    return r
def gaon(w,yd):
    """1. village lane at dusk: painted mud houses, lamps, the doli goes away. yd(t) = where the doli is"""
    r=w.r; S={}; k=0
    for sd in(-1,1):
        y=22
        while y>-96:
            wd=r.choice((16,16,24)); y-=wd; haveli(S,side(-8 if sd<0 else 10,y,'+x' if sd<0 else '-x'),wd,2 if k%3 else 1,VIL[k%3],r,8,.42,False,.75); y-=r.choice((1,2)); k+=1
    oldtree(S,-10,-112,0,26,11,'dkbark','maple_leaves',r,5); emit(w,S,.5,(0,0,0),near=nof,nm='gaon')
    paving(w,-5,6,-60,12,lambda x,y:('brickh' if (x+y//2)%2 else 'terracotta') if abs(x-.5)<2.2 else 'mudq' if 2.2<abs(x-.5)<3.4 else 'mari' if r.random()<.03 else 'mudf'); slabg(w,-160,160,-200,60,-.03,'#8a6248')
    for i,yy in enumerate((-2.4,-6.5,-11,-16.5,-23,-30)): lampstring(w,(-4,yy,4.9+.3*(i%2)),(5,yy-.8,5.2),1.0,('#ffc050','#ff7a4a','#ffe6a0','#ff9ac0'),12,.15,'#ffa040')
    for i,yy in enumerate((-4.6,-9,-14,-20)): garland(w,(-4,yy,4.4),(5,yy+.6,4.5),1.05,MARI,.15); flags(w,(-4,yy-1,5.8),(5,yy-1.6,5.9),.8,('#ff4a78','#ffc83c','#2ab0a4','#fff4e0'),.34)
    D=[(PX+sg*(3.3+.15*sin(i*2)),3.0-i*1.35,.02) for i in range(24) for sg in(-1,1)]; diyas(w,D,.05,.2)
    mandala(w,PX-.1,.7,1.5,.07,('#fff6e0','#ff3a7a','#ffc42a','#22b0a8','#ff7a2c'),.03,10,.2)
    prop(w,cartS(),.115,(PX+3.35,-2.4,0),-62); prop(w,charpai(),.07,(PX-3.2,-3.0,0),86)
    for i,(x,yy,c) in enumerate(((-2.9,.2,'terracotta'),(-3.3,.8,'mesa1'),(3.2,.5,'teal_wool'),(3.5,1.2,'terracotta'),(-3.4,-7.4,'mesa1'),(3.4,-8.6,'terracotta'))): prop(w,potS(c,('white','sunh')[i%2]),.075+.02*(i%2),(PX+x,yy,0))
    for x,yy in((-3.4,-12),(3.3,-14)): fillb(S:={},-9,9,-7,7,0,9,'hay'); fillb(S,-7,7,-5,5,9,14,'hay'); prop(w,S,.1,(PX+x,yy,0),12)
    fall(w,('#ff7a2c','#ffb42c','#ff4a78','#fff0e0'),420,(-5,6,-16,5,0,8),(.25,-.35,-.75),.12,.6,2.3,'petal',.4,301,1.0); fall(w,('#ff9a1e','#ff5a8c'),130,(-4,5,-12,4,0,7),(.2,-.3,-.8),.15,.5,2.2,'flower',.4,302,1.1); orbs(w,('#ffc860','#ff9a4a'),46,(-4,5,-22,3,.4,5),.06,.8,.4,8,.5,303)
    M=V3((PX+3,-150,34)); moonat(w,tuple(M)); return M
def smokefx(): pass
def shaadi(w):
    """2. the wedding hall of the 'what if': flower canopy, red and gold, thousands of lamps"""
    r=w.r; S={}; fl=[]
    for sd in(-1,1):
        P=side(-13 if sd<0 else 15,-26,'+x' if sd<0 else '-x'); arcade(S,P,4,BURG,12,9)
        for u in range(-2,38):
            for z in range(16,30): S[P(u,-1,z)]='burgcarv' if z in(16,17,29) or u%9==0 else 'burgjalil' if u%9 in(3,4,5,6) and 20<z<26 else 'burgst'
            for z in range(0,16): S[P(u,-6,z)]='burgjalil' if u%9 in(4,5) and 4<z<11 else 'burgst'
    P=side(-13,-27,'+y'); arcade(S,P,3,BURG,14,9)
    for u in range(-1,29):
        for z in range(18,32): S[P(u,-1,z)]='brasscarv' if z in(18,31) else 'burgjalil' if u%6 in(2,3) and 21<z<28 else 'burgcarv'
        for z in range(0,18): S[P(u,-5,z)]='burgjalil' if u%4 in(1,2) and z>3 else 'burgst'
    for x in range(-5,8):                                                              # stage
        for y in range(-10,-2): S[(x,y,0)]='giltcarv' if x in(-5,7) or y in(-10,-3) else 'curt'
    for x in range(-4,7): S[(x,-2,0)]='curt' if abs(x-1)<3 else 'brass'
    for x,y in((-5,-10),(7,-10),(-5,-4),(7,-4)):                                      # flower pillars and canopy
        for z in range(1,13): S[(x,y,z)]='brass' if z in(1,12) else ('mari','marid','blos3')[(z+x)%3]
    for x in range(-6,9):
        for y in range(-11,-2):
            e=x in(-6,8) or y in(-11,-3)
            if e: S[(x,y,13)]='brasscarv'; S[(x,y,12)]=('mari','blos3','marid','blos1')[(x+y)%4] if (x+y)%2 else 'mari'
            else: S[(x,y,13)]='curg'
    dome(S,1,-7,14,5,'curg','brass','brass')
    chandelier(w,S,-7,2,17,3,'brass',8,2,.5,fl); chandelier(w,S,9,-1,17,3,'brass',8,2,.5,fl); chandelier(w,S,1,-15,21,4,'brass',10,3,.5,fl)
    emit(w,S,.5,(0,0,0),near=nof,nm='hall'); flames(w,fl,5,hk=.4)
    strings(w,[PX-3.1+i*.155 for i in range(41)],-4.95,lambda x:.5+.25*sin(x*5),6.0,('#ffa01e','#fff0dc','#ff6a1c','#ff4a78'),.12,seed=2)
    strings(w,[PX-2.8+i*.2 for i in range(29)],-1.42,lambda x:5.75-.9*(abs(x-PX)/2.8)**2-.35*(1+sin(x*9))*.5,6.1,('#fff0dc','#ffa01e','#ff4a78'),.10,seed=3)
    paving(w,-6,7,-13,8,lambda x,y:'burgfl' if (x//2+y//2)%2 else 'burgflb'); mandala(w,PX,.35,1.9,.07,('#ffe8b0','#e8306a','#ffb42a','#ff7a2c','#fff6e0'),.03,12,.25)
    D=[(PX+sg*(2.3+.7*(i%2)),2.4-.62*i,.02) for i in range(9) for sg in(-1,1)]+[(PX-2.2+i*.44,-.86,.52) for i in range(11)]; diyas(w,D,.045,.17,3)
    for i,(x,y) in enumerate(((-2.7,-.6),(2.8,-.5),(-3.2,1.2),(3.3,1.0))): prop(w,potS('brass','curt',4),.085,(PX+x,y,0))
    fall(w,('#ff3a5c','#ff7a90','#ffb42c'),460,(-4,5,-7,4,0,7),(.12,.15,-.7),.12,.6,2.2,'petal',.5,311,.9); orbs(w,('#ffc860','#ff8a5a'),50,(-4,5,-7,3,.4,6),.05,.7,.3,8,.5,312)
    halo(w,[((PX,-4.4,3.0),9.5)],'#ff9a50',.34,1.6,.08,near_=3)
def noorgate(S,cx,cy,z,lit='nrjalil',wing=30,back=True):
    """the great gate of Noormahal: red sandstone, carved panels, white star tiles, balconies, kiosks. Looks to +y; the passage (mori) is open"""
    P=lambda u,d,k:(cx+u,cy+d,z+k); H=36; parch=lambda u,W,top:top-int(round((abs(u)/W)**1.8*W*1.05))
    def panel(u,k,s_=0): a,b=(u+60)%6,k%6; return 'nrinl' if (a==0 and b==0) else 'nrst' if a==0 or b==0 else 'nrflo' if ((u+60)//6+k//6+s_)%2 else 'nrcarv'
    for u in range(-13,14):                                                            # middle bay
        for k in range(H+5):
            iw=abs(u)<=8 and k<parch(u,9,28)
            for d in(1,2):
                if not iw: S[P(u,d,k)]='nrinl' if abs(u) in(9,) and d==2 and k<29 or k in(H,H+4) else ('nrjalil' if abs(u)%6 in(2,3) and k in(H+1,H+2,H+3) else panel(u,k)) if d==2 else 'nrst'
            if iw:
                for d in range(-3,1):
                    if abs(u)==8 or k+1>=parch(u,9,28): S[P(u,d,k)]='nrcarv' if d%2 else 'nrst'
                op=abs(u)<=3 and k<parch(u,4,14)
                if not op: S[P(u,-4,k)]='nrinl' if abs(u)==4 and k<15 or k==16 else 'nrjalil' if k in(19,20,21,22) and abs(u) in(1,2,5,6) else 'nrflo' if k>16 else panel(u,k,1)
                if op and (abs(u)==3 or k+1>=parch(u,4,14)):
                    for d in range(-14,-4): S[P(u,d,k)]='nrjalil' if d%4==0 and abs(u)==3 and 4<k<8 else 'nrst' if d%2 else 'nrcarv'
    for sg in(-1,1):
        for q in range(14,27):                                                         # side bays, two floors of balconies
            for k in range(H):
                u=sg*q; c=q-20; n1=abs(c)<=3 and 3<k<parch(c,4,13); n2=abs(c)<=3 and 20<k<parch(c,4,30)
                S[P(u,0 if not(n1 or n2) else -2,k)]=(lit if abs(c)<=2 and k not in(4,21) else 'nrcarv') if n1 or n2 else 'nrinl' if k in(17,H-1) else 'nrjali' if k in(18,) else panel(u,k)
                if n1 or n2:
                    if abs(c)==3: S[P(u,-1,k)]='nrst'
                if k in(3,20) and abs(c)<=4: [S.__setitem__(P(u,d,k),'nrcarv') for d in(1,2)]; S[P(u,2,k+1)]='nrjali'; S[P(u,2,k+2)]='nrst' if q%2 else 'nrjali'
                if k in(14,31) and abs(c)<=4: [S.__setitem__(P(u,d,k),'nrinl') for d in(1,2,3)]
        for q in(27,): tower(S,cx+sg*31,cy-2,z,5,38,NOOR)
        for q in range(14,27):
            if q%3: S[P(sg*q,0,H)]=S[P(sg*q,0,H+1)]='nrinl'
        chhatri(S,cx+sg*20,cy-3,z+H,3,6,NOOR); chhatri(S,cx+sg*10,cy-1,z+H+5,2,5,NOOR)
        for q in range(36,36+wing):                                                    # long walls with lit cells
            c=(q-36)%9-4
            for k in range(20): nn=abs(c)<=2 and 2<k<parch(c,3,12); S[P(sg*q,-3 if nn else -1,k)]=lit if nn and abs(c)<2 else 'nrinl' if k in(14,19) else 'nrst' if k in(0,1,15) or c==-4 else panel(q,k)
            if q%3: S[P(sg*q,-1,20)]=S[P(sg*q,-1,21)]='nrinl'
    for u in range(-13,14):
        if u%3: S[P(u,2,H+5)]=S[P(u,2,H+6)]='nrinl'
    for a in(-5,0,5): dome(S,cx+a,cy-1,z+H+5,2 if a else 3,'nrinl','gilt','nrflo')
def darwaza(w,sign):
    """3. in front of the gate, moonlight"""
    r=w.r; S={}; noorgate(S,1,-34,1); 
    for x in range(-14,17):                                                            # wide steps up to the gate
        for k in range(1): S[(x,-31+k,0)]='nrinl'; S[(x,-32,0)]='nrst'
    for sd in(-1,1):                                                                   # flower beds with lamps, and low walls
        for y in range(-29,6):
            for q in range(5): x=1+sd*(9+q); S[(x,y,0)]='nrcarv' if q in(0,4) or y in(-29,5) else 'hedge'; (S.__setitem__((x,y,1),r.choice(('mari','marid','blos3','sunh','hedge','blos1'))) if 0<q<4 and -29<y<5 else S.__setitem__((x,y,1),'nrjali' if y%6 else 'nrinl'))
        treeas(S,1+sd*21,-14,0,'dark_leaves','dkbark',9,r); treeas(S,1+sd*24,-3,0,'dark_leaves','dkbark',10,r)
    emit(w,S,.5,(0,0,0),near=nof,nm='noor')
    def fl(x,y):
        a,b=(x+400)%8,(y+400)%8; return 'nrinl' if a==b or a+b==8 else 'nrst' if a in(0,) or b==0 else 'nrflo' if (a+b)%3==0 else 'nrst'
    paving(w,-8,9,-16,9,fl); slabg(w,-160,160,-220,60,-.03,'#5a3a48')
    CH_={(a,b,z):('nrinl' if z==5 else 'nrcarv' if z in(1,2,3) else 'nrst') for a,b in cellround(7.4) for z in range(6) if math.hypot(a,b)>5 or z==5}; prop(w,CH_,.085,(PX-.45,-.62,0),0)
    mandala(w,PX-.45,.2,2.5,.07,('#fff6e0','#ff8a2c','#ffc42a','#d83a5c','#2ab0a8'),.035,12,.25)
    [lamp(w,(PX+x,-11.5,z),'#ffa860',e_l,1.2) for x,z,e_l in((-9,2,900),(9,2,900),(0,9,1100))]
    BL=bridgelamp(); LP=[(PX+sg*3.6,y,.5) for y in(-12,-8.2,-4.4,-.6) for sg in(-1,1)]; multi('lampp',[(BL,.17,TR(*p)) for p in LP],w); halo(w,[((x,y,z+2.25),2.6) for x,y,z in LP],'#ffb050',.55,1.8,.08)
    prop(w,cartS(),.12,(PX-3.3,-3.4,0),38); prop(w,cartS('tea'),.12,(PX+3.35,-4.6,0),-20); namesign(w,sign,.062)
    lampstring(w,(PX-4,-7.6,4.7),(PX+4,-7.8,4.7),1.0,('#ffc050','#ff7a4a','#ffe6a0'),12,.16,'#ffa040'); garland(w,(PX-4,-9.5,4.9),(PX+4,-9.6,4.9),1.1,MARI,.16)
    D=[(PX+sg*(1.75),-2.6-i*.95,.02) for i in range(13) for sg in(-1,1)]; diyas(w,D,.05,.2,4)
    halo(w,[((PX,-18.5,3.0),7)],'#ffb860',.75,1.6,.06,near_=2); GL=V3((PX,-26.0,3.4)); glowball(w,'glight',4,.5,'#ffd890',2.0,tuple(GL),'y'); moonat(w,(PX+17,-150,66),9,2.4,1.5); stars(w,260,(0,0,0),170,240,.8,5,3)
    fall(w,('#ffb42c','#ff6a8c','#ffe8c0'),340,(-4,5,-14,5,0,8),(.3,.3,-.6),.11,.6,2.2,'petal',.45,321,1.0); orbs(w,('#ffd070','#ffa04a'),70,(-4,5,-13,3,.3,6),.05,.9,.35,8,.55,322)
    return GL
def ektaraS():
    S={}
    for z in range(-7,8):
        for x in range(-7,8):
            for y in range(-3,8):
                d=math.sqrt(x*x+z*z+(y*.95)**2)
                if d<=7.2 and (d>5.6 or y==-3): S[(x,y,z)]='tumbs' if y==-3 and d<6.6 else 'gilt' if y==-3 else 'tumba'
    for z in range(6,44):
        for sg in(-1,1): S[(sg*2,2,z)]='mudy' if z%9==0 else 'waln'; S[(sg*2,3,z)]='waln'
    for x in range(-3,4): S[(x,2,42)]=S[(x,2,43)]='gilt'
    for q in(1,2,3): S[(3+q,2,40)]='gilt'
    for i,c in enumerate(('curt','mari','teal_wool')): [S.__setitem__((4+i,3,38-k),c) for k in range(2+i)]
    return S
def soundrings(w,c,T_,cols=('#ffd070','#ff9a4a','#fff0c0'),R0=.5,R1=15,life=1.5,z=.07):
    """a ring of light runs over the ground each time the string is struck"""
    for i,t0 in enumerate(T_):
        n=90; col=cols[i%len(cols)]; o=cubes([((cos(k/n*tau),sin(k/n*tau),0),(.050,.050,.012)) for k in range(n)],plainmat('ring'+col,col,3.2),None,'ring'); o.visible_shadow=False; show(o,t0,min(t0+life,w.tout-1/FPS)); o.location=(c[0],c[1],z)
        for q in range(9): u=q/8; k=lerp(R0,R1,1-(1-u)**1.8); o.scale=(k,k,1); o.keyframe_insert('scale',frame=(t0+u*life)*FPS)
# ---- the white horse, 6.5 cm blocks. Looks to +y
def horseparts():
    B={}; fillb(B,-4,5,-12,12,0,10,'horw'); [B.pop((x,y,z),None) for x in(-4,4) for y in range(-12,12) for z in(0,9)]; fillb(B,-5,6,-6,5,3,10,'phulk'); fillb(B,-5,6,-6,5,10,11,'phulk'); [B.__setitem__((x,y,z),'phulg') for x in range(-5,6) for y in range(-6,5) for z in range(3,11) if (y in(-6,4) or z in(3,4)) and (x,y,z) in B]
    [B.__setitem__((x,y,2),'mari') for x in(-5,5) for y in range(-6,5,2)]; fillb(B,-3,4,-4,3,11,12,'curt')
    N={}
    for k in range(17):
        y=9+int(k*.42); fillb(N,-2,3,y-2,y+4,5+k,6+k,'horw'); [N.__setitem__((x,y-3,5+k),'horg') for x in(-1,0,1)]; (N.__setitem__((0,y-4,5+k),'horg') if k%2 else None)
        if k in(3,4,5): [N.__setitem__((x,y2,5+k-(abs(x)<2)),('mari','marid','blos3')[(x+y2)%3]) for x in range(-3,4) for y2 in range(y-3,y+5) if x in(-3,3) or y2 in(y-3,y+4)]
    fillb(N,-2,3,14,19,18,25,'horw'); fillb(N,-2,3,19,25,18,23,'horw'); fillb(N,-1,2,24,27,18,22,'horh'); N[(-1,27,20)]=N[(1,27,20)]='shadow'
    for sg in(-2,2): N[(sg,18,22)]='shadow'; N[(sg,18,23)]='shine'; fillb(N,sg-(sg>0),sg+(sg<0)+(sg>0),14,16,25,28,'horw')
    [N.__setitem__((x,16+q,25-q//2),'horg') for x in(-1,0,1) for q in range(4)]; [N.__setitem__((x,22,z),'curt') for x in(-3,3) for z in range(18,23)]; [N.__setitem__((x,22,23),'gilt') for x in range(-2,3)]; [N.__setitem__((x,y,21),'curt') for x in(-3,3) for y in range(15,22)]; N[(0,19,24)]=N[(0,19,25)]=N[(0,19,26)]='curt'; N[(0,19,23)]='gilt'
    U={}; fillb(U,-1,2,-2,2,-7,2,'horw'); L={}; fillb(L,-1,2,-1,2,-7,0,'horw'); fillb(L,-1,2,-1,3,-8,-6,'mahog'); [L.__setitem__((x,y,-5),'gilt') for x in range(-1,2) for y in range(-1,2)]
    TL={}
    for k in range(12): fillb(TL,-1,2,-k//2-2,-k//2,-k,1-k,'horg')
    return B,N,U,L,TL
def horse(t0,t1,pos,f=2.25,size=.065):
    """gallops from t0 to t1. pos(t) -> (x,y,z,pitch): place of the hooves"""
    B,N,U,L,TL=horseparts(); E=empty('horse'); BH=15*size; o0=(-size/2,-size/2,0); add=lambda S,e:kid(solo(S,size,o0,0,'horse',t0,t1),e); bd=empty('hbody'); bd.parent=E; bd.location=(0,0,BH); add(B,bd); ne=empty('hneck'); ne.parent=bd; ne.location=(0,0,0); add(N,ne); te=empty('htail'); te.parent=bd; te.location=(0,-12*size,8*size); add(TL,te); LG=[]
    for i,(x,y) in enumerate(((-3,9),(3,9),(-3,-10),(3,-10))): u=empty('hu'); u.parent=bd; u.location=(x*size,y*size,1*size); add(U,u); l=empty('hl'); l.parent=u; l.location=(0,0,-7*size); add(L,l); LG.append((u,l,i))
    for fr in range(int(t0*FPS)-1,int(t1*FPS)+2):
        t=fr/FPS; p=pos(t); a=t*f*tau; E.location=p[:3]; E.rotation_euler=(rad(p[3]),0,0); [E.keyframe_insert(q,frame=fr) for q in('location','rotation_euler')]
        ne.rotation_euler=(rad(-4+6*sin(a+.6)),0,0); te.rotation_euler=(rad(-46+16*sin(a*.5+1)),0,rad(12*sin(t*5))); ne.keyframe_insert('rotation_euler',frame=fr); te.keyframe_insert('rotation_euler',frame=fr)
        for u,l,i in LG: q=a+(.0 if i==0 else .75 if i==1 else 3.3 if i==2 else 4.0); s_=sin(q); u.rotation_euler=(rad(46*s_+(6 if i<2 else -8)),0,0); l.rotation_euler=(rad(-62*max(0,cos(q))-6),0,0); u.keyframe_insert('rotation_euler',frame=fr); l.keyframe_insert('rotation_euler',frame=fr)
    return E
def khet(w,v,t0):
    """4. mustard fields under a huge moon; the ground runs back at v m/s. Gives the light in the gate (behind) and the moon (ahead)"""
    r=w.r; G=empty('ground'); S={}; Y0,Y1=-70,116
    for y in range(Y0,Y1):
        for x in range(-26,28):
            a=abs(x-.5+.5); S[(x,y,-1)]='mudf' if a<3 else 'grass_top' if a<4 or (x//1)%13==0 else 'meadow'
            if a>=4 and a<21 and (x%13) and r.random()<(.92 if a<9 else .72): S[(x,y,0)]='mustard'
            elif 3<=a<4 and r.random()<.5: S[(x,y,0)]='tall_grass' if r.random()<.6 else 'dandelion'
    kid(noshadow(emit(w,S,1,(0,0,0),near=nof,nm='khet')),G); T_=[]; H={}
    for i,(x,y) in enumerate(((-9,6),(8,20),(-8,34),(10,46),(-10,58),(8,70),(-9,82),(9,94),(-13,-14),(13,-30),(12,-4),(-14,-42))): treeas(H,int(x*2),int(y*2),0,('dark_leaves','oak_leaves')[i%2],'dkbark',8+i%3,r)
    for i in range(12):                                                                # straw figures, hay and lamp posts by the lane
        y=int((-20+i*10.5)*2); sd=1 if i%2 else -1; x=1+sd*8
        for k in range(6): H[(x,y,k)]='waln'
        H[(x,y,6)]='lampbox'; H[(x,y,7)]='waln'
        if i%3==0: fillb(H,1-sd*9-2,1-sd*9+3,y+6,y+11,0,3,'hay'); fillb(H,1-sd*9-1,1-sd*9+2,y+7,y+10,3,5,'hay')
    kid(emit(w,H,.5,(0,0,0),near=nof,nm='khet2'),G)
    for f in range(int(w.tin*FPS)-1,int(w.tout*FPS)+2): G.location=(0,-v*(f/FPS-t0),0); G.keyframe_insert('location',frame=f)
    slabg(w,-220,220,-260,260,-1.05,'#6a5a2c'); K={}; noorgate(K,1,-150,0,wing=26); emit(w,K,.5,(0,0,0),near=nof,nm='gate2')
    LG=V3((PX,-79.2,3.4)); glowball(w,'glight',4,.5,'#ffd890',2.0,tuple(LG),'y'); halo(w,[(tuple(LG+V3((0,2,0))),26)],'#ffb860',.55,1.5,.05,near_=6)
    M=V3((PX+1.5,170,38)); glowball(w,'moonb',15,2.4,MOONC,1.7,tuple(M),'y',None,'#ffd890'); halo(w,[(tuple(M+V3((0,3,0))),260)],'#ffd8a0',.42,1.5,.04,near_=20); stars(w,300,(0,0,0),190,250,.9,6,3)
    C_=[]; rr=random.Random(4)
    for i in range(24): C_.append(((-120+i*11+rr.uniform(-3,3),120+rr.uniform(0,30),rr.uniform(1,5)),(rr.uniform(9,16),8,rr.uniform(6,13))))
    cubes(C_,plainmat('farhill','#2a3a5c',.05),w,'farhill').visible_shadow=False
    fall(w,('#ffd83c','#ffe88a','#ffb42c'),520,(-6,7,-14,22,.2,6),(.2,-v*.8,-.2),.11,.3,2.2,'petal',.6,331,1.1); orbs(w,('#ffe080','#c8ff8a'),110,(-7,8,-22,26,.6,4.5),.055,.8,.1,8,.6,332)
    for i in range(9):                                                                 # the searchers with torches
        x=PX+(-6+1.55*i); y0=-27-3*((i*7)%4); e=empty('tor%d'%i); q=noshadow([cubes([((0,0,.75),(.42,.3,1.5)),((0,0,1.75),(.42,.42,.42)),((.35,.1,1.6),(.08,.08,1.1))],plainmat('shademan','#2a1c2c',.04),w,'man')]); kid(q,e); a,b=flames(w,[((0,0,0),.55)],20+i,hk=.8)
        for f in range(int(w.tin*FPS)-1,int(w.tout*FPS)+2):
            t=f/FPS; p=(x+.4*sin(t*2+i),y0-1.2*(t-t0),.12*abs(sin(t*9+i))); e.location=p; e.keyframe_insert('location',frame=f)
        for o in(a,): o.parent=e; o.location=(.35,.1,2.2)
        b.hide_render=b.hide_viewport=True; b.animation_data_clear(); b.hide_render=True
    return LG,M
def baoli(w,ZW=-.42):
    """5. a stepwell deep under the moon, lamps on every step. Gives the moon in the water and the middle of the cloth roof"""
    r=w.r; S={}; D=[]; n=11; R0=11
    def wall(P,L):
        for k in range(n):                                                             # terraces: each 5 high, 3 deep, with double stairs that make diamonds
            dp=-(k*3)
            for u in range(-L-k*3,L+k*3+1):
                v=abs(((u+k%2*7+70)%14)-7); st_=int(5*(1-v/7.01))
                for z in range(5): S[P(u,dp,k*5+z)]='stpC' if z==4 else 'stpA' if (u+z)%5 else 'stpB'
                for z in range(st_+1): 
                    if z<5: S[P(u,dp+1,k*5+z)]='stpT' if z==st_ else 'stpB'
                for q in range(1,3): S[P(u,dp-q,k*5+4)]='stpT'
                if v==7 and k<9: D.append((P(u,dp-1,k*5+5),k))
                elif v==0 and k<7 and r.random()<.7: D.append((P(u,dp+1,k*5+5),k))
    y0=-15; wall(lambda u,d,z:(1+u,y0+d-1,z-1),12); wall(lambda u,d,z:(1-13+d,y0+12+u,z-1),12); wall(lambda u,d,z:(1+13-d,y0+12+u,z-1),12)
    zt=n*5-1; P=side(-52,y0-n*3-2,'+y',zt); arcade(S,P,12,STEP,11,9)
    for u in range(-6,8):                                                              # pavilion in the back wall
        for z in range(0,15):
            op=abs(u-.5)<4.2 and z<12-int((abs(u-.5)/4.2)**1.8*4)
            S[(1+u,y0+1,z)]='stpC' if not op and (u in(-6,7) or z>12) else ('stpT' if not op else None) or 'nrjalil' if op and z>1 and abs(u-.5)<3 else 'stpT'
    for u in range(-7,9): S[(1+u,y0+2,15)]='stpC'; S[(1+u,y0+2,16)]='stpT' if u%2 else 'stpC'
    S={k:b for k,b in S.items() if b}
    for x in range(-4,7):                                                              # the platform in the water
        for y in range(-5,4):
            if abs(x-1)+max(0,abs(y+1)-2)<=6: S[(x,y,-1)]='nrinl' if abs(x-1)+max(0,abs(y+1)-2)==6 or y in(-5,3) else 'curg' if abs(x-1)<4 and -4<y<2 else 'stpT'
    emit(w,S,.5,(0,0,0),near=nof,nm='baoli')
    diyas(w,[((x+.5)*.5,(y+.5)*.5,z*.5) for (x,y,z),k in D if abs(x*.5)<17],.07,.34,6)
    rr=random.Random(5); fl_=[]
    while len(fl_)<46:
        x,y=rr.uniform(-5.4,6.4),rr.uniform(-7,4.4)
        if abs(x-PX)<3.6 and y<2.3 or math.hypot(x-PX-.2,y-2.9)<1.1: continue
        fl_.append((x,y,ZW+.03))
    diyas(w,fl_,.05,.2,7); water(w,ZW,-9,10,-9,7,'#0e2a50',1,.10,.10,8); probe(w,ZW,PX,-1,9.5,8)
    MW=V3((PX+.25,2.9,ZW+.015)); o=cubes([((a*.08,b*.08,0),(.081,.081,.02)) for a,b in cellround(9)],plainmat('gb'+MOONC,MOONC,1.5,fog=False),None,'moonw'); o.location=MW; o.visible_shadow=False; showcut(o,w); halo(w,[(tuple(MW+V3((0,0,.05))),3.2)],'#ffd8a0',.4,1.6,.05,near_=.5)
    PT=[({(a,b,0):('lota','lotb','lotc')[(a+b)%3] for a,b in cellround(1.4)},.05,TR(rr.uniform(-5,6),rr.uniform(-6.6,5),ZW+.02)@RZ(rr.random()*6)) for _ in range(150)]; multi('ptl',PT,w,shadow=False)
    CV=phulkari(w,PX,-.25,2.86,3.3,2.7)
    for x in(-1.62,1.62):
        for y in(-1.55,1.05): prop(w,{(a,b,z):('mari','marid','blos3')[(z+a)%3] if z%9 else 'gilt' for a in range(2) for b in range(2) for z in range(int(2.9/.07))},.07,(PX+x,y,0),0)
    garland(w,(PX-1.62,1.08,2.76),(PX+1.62,1.08,2.76),.30,MARI,.09); garland(w,(PX-1.62,-1.55,2.8),(PX+1.62,-1.55,2.8),.35,MARI,.09)
    moonat(w,(PX+9,-120,74),9,2.4,1.6); stars(w,240,(0,0,0),170,230,.8,8,3); rays(w,'',[((PX+5,-26,34),(PX,-1,0),7)],'#c8d8ff',.8,.16,w.tin)
    fall(w,('#ff4a78','#ff8aa8','#ffb42c'),480,(-4,5,-6,4,-.4,9),(.1,.15,-.65),.11,.5,2.2,'petal',.5,341,.9); orbs(w,('#ffd070','#ffe8b0'),70,(-5,6,-7,3,.2,7),.05,.8,.3,8,.55,342)
    return MW,CV
def phulkari(w,cx,cy,z,lx,ly,c=.07,sag=.28):
    """the embroidered cloth held above them. Seen from below"""
    S={}; nx,ny=int(lx/c/2),int(ly/c/2)
    for a in range(-nx,nx+1):
        for b in range(-ny,ny+1): q=-int(round(sag/c*cos(a/nx*pi/2)*cos(b/ny*pi/2))); S[(a,b,q)]='gilt' if abs(a)==nx or abs(b)==ny else ('phB' if (a+b)%2 else 'phD') if abs(a)>nx-3 or abs(b)>ny-3 else bagh(a,b)
    obs=noshadow(prop(w,S,c,(cx,cy,z),0,.22,'phulkari')); return V3((cx,cy,z-sag))
def chhat(w):
    """6. on top of the gate: roof, kiosks, and the whole town far below"""
    r=w.r; S={}
    for x in range(-22,25):
        for y in range(-13,9): 
            e=y==-13 or x in(-22,24); S[(x,y,-1)]='nrcarv' if e else 'nrinl' if (x+y)%8==0 or (x-y)%8==0 else 'nrst'
        for k in range(3): S[(x,-13,k)]='nrjali' if k==1 else 'nrst'
        if x%4<2: S[(x,-13,3)]=S[(x,-13,4)]='nrinl'
        for k in range(2,44): S[(x,-13,-k)]='nrinl' if k%12==2 else 'nrcarv' if (x//6+k//6)%2 else 'nrflo'
    chhatri(S,-11,-8,0,3,7,NOOR); chhatri(S,14,-8,0,3,7,NOOR); emit(w,S,.5,(0,0,0),near=nof,nm='chhat')
    K={}; z0=-44; k=0; TL_=[]                                                              # the town: three lanes of lit houses
    for row,x0 in enumerate((-46,-16,10,40)):
        for y in range(-36,-150,-27):
            pal=(VIL+[NOOR])[k%4]; yy=y-r.randint(0,3); haveli(K,side(x0+(0 if row%2 else 6),yy,'+x' if row<2 else '-x',z0),24 if k%2 else 16,2 if k%3 else 3,pal,r,12,.2,k%5==0,.9); k+=1
    emit(w,K,.5,(0,0,0),near=nof,nm='town'); slabg(w,-220,220,-330,40,z0*.5,'#b0785a',.26)
    for i in range(7): lampstring(w,(-9,-20-i*8,-14.5),(9,-21-i*8,-14.2),1.4,('#ffc050','#ff7a4a','#ffe6a0'),12,.34,'#ffa040')
    for i in range(16):                                                                # searchers: torches that run through the lanes
        lane=(-1.5,1.6,-13,14)[i%4]; e=empty('st%d'%i); q=[cubes([((0,0,.8),(.7,.5,1.6)),((0,0,1.9),(.6,.6,.6))],plainmat('shademan','#2a1c2c',.04),w,'man'),cubes([((.5,0,2.5),(.34,.34,.5))],plainmat('torchh','#ffb040',7,fog=False),w,'torch')]; kid(noshadow(q),e); hk=halo(w,[((0,0,0),5)],'#ff9a40',.9,1.6,.2); hk.hide_render=True
        for f in range(int(w.tin*FPS)-1,int(DUR*FPS)+2): t=f/FPS; e.location=(PX+lane+.8*sin(t*1.7+i*2),-22-((i*7.3+t*(5+i%3)*(1 if i%2 else -1))%52),z0*.5+.15*abs(sin(t*10+i))); e.keyframe_insert('location',frame=f)
        hk.animation_data_clear(); hk.hide_render=hk.hide_viewport=True
    spots(w,[((PX+lx,-30-10*j,-20),(PX+lx-7,-34-8*j,-10),(PX+lx+7,-30-6*j,-8),3.4,'#ffb860',2.6+.5*j) for j,lx in enumerate((-10,1,11))],.5)
    GD={(a,b,z):'curg' if z<3 else ('phulp' if abs(a)<13 and abs(b)<7 else 'gilt') for a in range(-15,16) for b in range(-9,10) for z in range(4) if abs(a)>13 or abs(b)>7 or z==3}; prop(w,GD,.07,(PX,-.18,0)); mandala(w,PX,1.6,1.3,.06,('#fff6e0','#ff3a7a','#ffc42a','#22b0a8','#ff7a2c'),.03,10,.3)
    for x,y in((-1.75,.2),(1.7,.25),(-2.1,-1.0),(2.05,-1.1)): prop(w,bridgelamp() if y<0 else potS('brass','curt',4),.13 if y<0 else .075,(PX+x,y,0))
    diyas(w,[(PX+sg*(1.3+.42*i),.75-.45*i,.02) for i in range(6) for sg in(-1,1)]+[(PX-9+i*1.0,-6.25,2.52) for i in range(19)],.05,.2,8); lampstring(w,(PX-5,-3.2,3.6),(PX+5.8,-3.2,3.6),.7,('#ffc050','#ff7a4a','#ffe6a0','#ff9ac0'),13,.15,'#ffa040')
    M=V3((PX+3,-150,34)); moonat(w,tuple(M)); stars(w,300,(0,0,0),170,230,.8,9,3)
    orbs(w,('#ffb050','#ff9040','#ffd080'),90,(-24,25,-60,-8,-14,24),.42,.7,1.0,5,.5,351,shape=lanternq,em=2.2,near_=4)
    fall(w,('#ff4a78','#ffb42c','#ffe8c0'),380,(-4,5,-7,4,0,7),(.25,.2,-.65),.11,.6,2.2,'petal',.5,352,.9); orbs(w,('#ffd070',),40,(-4,5,-6,3,.3,5),.05,.8,.3,8,.55,353)
    return M
def tentS(c=.07):
    """the phulkari pulled over two heads: open in front"""
    S={}; H=23
    def zz(a,b): return int(round(H*max(0,1-(abs(a)/16)**3.4)**.75*max(0,1-max(0,(-b-2)/9.5)**2.6)**.75))
    for a in range(-15,16):
        for b in range(-11,8):
            z=zz(a,b); lo=min(z,zz(a-1,b),zz(a+1,b),zz(a,b-1) if b>-11 else 0)
            for k in range(lo,z+1): S[(a,b,k)]='gilt' if b==7 else 'phD' if (b==6 or k<2) and (a+b+k)%2 else 'phB' if b==6 or k<2 else bagh(a,b+(k-H if b<0 else 0))
    return S
def flapS():
    return {(a,int(round(.8*sin(a*.8))),-k):'gilt' if k==22 or abs(a)==15 else ('phB' if (a+k)%2 else 'phD') if k>19 else bagh(a,k+3) for a in range(-15,16) for k in range(0,23)}
def haar(cols=('mari','marid','blos3'),em=.5):
    """flower garland for the neck; hangs in front of a person who looks to -y"""
    it={c:[] for c in MARI+('#fff0dc',)}; ks=list(it)
    for k in range(26): a=k/26*tau; q=(sin(a)+1)/2; it[ks[k%4]].append(((.215*cos(a),-.19*sin(a)-.02,-.40*q**1.3),(.062,)*3))
    e=empty('haar'); kid(noshadow([cubes(q,plainmat('gar'+c,c,.45),None,'haar') for c,q in it.items() if q]),e); return e
