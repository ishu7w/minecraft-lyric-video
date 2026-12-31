# ready-made block worlds. Each builds around yc, the place along the path where the couple is.
# Vary them for every song (time of day, trees, houses, props) or write new ones the same way.

def village(w):
    """cherry village lane; camera in front of the couple, looking -y. Gate for words over the lane at y=-1.3"""
    global NC
    r=w.r; W=w.W; NC=2
    hf=lambda x,y:max(0,int(5*nz(x,y,.05)+max(0,abs(x)-13)*.35+max(0,-y-46)*.35)) if abs(x)>5 or y<-46 else 0
    H=ground(w,-40,41,-66,18,hf,'grass','dirt',lambda x,y:'path' if abs(x-round(1.6*sin(y*.14)*min(1,abs(y)/14)))<=1 and -46<y else None,lambda x,y,h:r.choice(['tall_grass']*6+['tulip','poppy','dandelion','cornflower','tulip']) if r.random()<.30 else None)
    for q in ((-12,-12,7,6),(6,-15,7,6),(-13,-28,8,7),(7,-32,7,6),(-11,-43,7,6)):
        for a in range(-2,q[2]+2):
            for b in range(-2,q[3]+2):
                for z in range(-1,10): W.pop((q[0]+a,q[1]+b,z),None) if z>=0 else W.__setitem__((q[0]+a,q[1]+b,-1),'grass')
        house(W,q[0],q[1],0,q[2],q[3],4,r.choice(['plaster','bricks','white']),'spruce_log',r.choice(['spruce_planks','bricks']),'mossy')
    for x,y in ((-7,-4),(8,-6),(-8,-20),(7,-23),(-6,-35),(11,-41),(-16,-6),(16,-9),(18,-22),(-19,-20),(5,-50),(-7,-52),(9,5),(-9,7),(14,12),(-15,13)): tree(W,x,y,H.get((x,y),0),'cherry',r.randint(5,7),r)
    for _ in range(34): x,y=r.randint(-38,38),r.randint(-64,-44); tree(W,x,y,H[(x,y)],r.choice(['oak','cherry','cherry']),r.randint(5,8),r)
    for x,y in ((-4,-8),(4,-14),(-4,-24)): lamppost(W,x,y,0); lamp(w,(x+.5,y+1.2,3.4),'#ffb860',50)
    emit(w,near=near)
    G={}; fillb(G,-10,-9,0,1,0,13,'spruce_log'); fillb(G,10,11,0,1,0,13,'spruce_log'); fillb(G,-12,13,0,1,10,11,'spruce_planks'); emit(w,G,.32,(.5,-1.3,0),near=lambda q:True,nm='gate')
    for sx,sy in ((-7,-7),(-9,-9),(8,-9)):
        S={}; fillb(S,0,5,0,3,2,5,'white'); fillb(S,-2,0,0,3,3,6,'packed_snow'); S[(-2,0,4)]=S[(-2,2,4)]='dark_wool'
        for a,b in ((0,0),(4,0),(0,2),(4,2)): fillb(S,a,a+1,b,b+1,0,2,'dark_wool')
        emit(w,S,.24,(sx,sy,0),near=lambda q:True,nm='sheep')
    clouds(w,38,20,'#fff0e4',.55,0,-60,110)
    flurry(w,['#ffb8da','#ffd6ea','#f490be'],420,(-12,12,-24,12,.2,9),(.5,.3,-.75),.075)

def lake_bridge(w,yc):
    """wooden bridge on a night lake with a big moon; camera at the side, looking -x. Word in the sky at x=-30"""
    global NC
    r=w.r; W=w.W; NC=yc
    for y in range(-34,46):
        for x in range(-1,3): W[(x,y,-1)]='spruce_planks' if x in(0,1) else 'spruce_log'
        if y%7==2:
            for x in (-2,3): fillb(W,x,x+1,y,y+1,-4,1 if x>0 else 2,'spruce_log')
            W[(-2,y,2)]='lantern'; lamp(w,(-1.0,y+.5,2.4),'#ffb050',36 if abs(y-yc)<16 else 0.01)
    for x in range(-92,-34):
        for y in range(-60,70):
            h=int(16*max(0,nz(x,y,.035,3)+.1)+max(0,-x-60)*.35)-1
            if h>-1:
                for z in range(max(-2,h-2),h): W[(x,y,z)]='grass' if z==h-1 else 'dirt'
                if r.random()<.035: tree(W,x,y,h,'spruce',r.randint(6,9),r)
    for x,y,n in ((-13,-15,4),(-20,24,5),(-12,30,3),(9,-16,4),(-24,-22,6)):
        for a in range(-n,n+1):
            for b in range(-n,n+1):
                if a*a+b*b<n*n*.8+r.random()*2: W[(x+a,y+b,-1)]='grass'; W[(x+a,y+b,-2)]='dirt'
        tree(W,x,y,0,'cherry' if n!=5 else 'spruce',6,r)
    emit(w,near=near)
    wlit=[((x,y,-.28),1) for x,y in ()]
    L_={}
    for _ in range(26): L_[(r.randint(-34,-3),r.randint(-14,24),0)]='lampbox'
    emit(w,{(x*2,y*2,z):b for (x,y,z),b in L_.items()},.5,(0,0,-.36),near=lambda q:True,nm='floating')
    water(w,-.32,-96,34,-60,70,'#0d2a5c',1,.04,.10)
    square(w,17,'#fff6da',2.4,(-118,yc-7,44),(0,yc,2))
    cubes([((-150+r.uniform(-20,20),r.uniform(-130,140),r.uniform(12,130)),(.7,.7,.7)) for _ in range(300)],plainmat('star','#dfe8ff',3,fog=False),w,'stars')
    flurry(w,['#ffe08a','#ffc860'],90,(-14,4,-10,20,.2,5),(.15,.1,.18),.06,3)

def market(w,yc):
    """lantern night market street; camera behind the couple, looking +y. Word hangs on a rope at yc+10.5"""
    global NC
    r=w.r; W=w.W; y2=yc; NC=y2; Y0=int(y2)
    for x in range(-26,28):
        for y in range(Y0-12,Y0+74): W[(x,y,-1)]=('stone_bricks' if (x+y)%7 else 'mossy') if -4<=x<=5 else 'cobble'; W[(x,y,-2)]='stone'
    aw=['awning','awning2','awning3']; walls=['bricks','plaster','terracotta','white','stone_bricks','cherry_planks']
    for sd in (-1,1):
        y=Y0-11; k=0
        while y<Y0+66:
            wd=r.choice((6,7,8)); h=r.choice((6,7,9)); wl=walls[(k*2+(sd>0))%6]; a=aw[(k+(sd>0))%3]; face_=-5 if sd<0 else 6; dp=range(face_-7,face_+1) if sd<0 else range(face_,face_+8)
            for x in dp:
                for b in range(wd):
                    if b in(0,wd-1) or x==face_ or x in(dp[0],dp[-1]):
                        for z in range(h): c=b in(0,wd-1); W[(x,y+b,z)]='spruce_log' if (c and x==face_) or z in(3,h-1) else 'window_lit' if x==face_ and z>3 and z<h-1 and b%3==2 and z%3!=0 else 'oak_planks' if z==0 else wl
                    W[(x,y+b,h)]='spruce_planks'
                    if x==face_ : W[(x,y+b,h+1)]='spruce_planks' if b%2 else 'cobble'
            for b in range(1,wd-1):                              # open shop front with awning and goods
                for z in (0,1,2): W[(face_,y+b,z)]='lampbox' if z==2 and b%2 else 'spruce_planks'
                W[(face_-sd,y+b,3)]=a; W[(face_-2*sd,y+b,3)]=a if b not in(1,wd-2) else W.get((face_-2*sd,y+b,3),a)
                W[(face_-sd,y+b,0)]=r.choice(['barrel','melon','pumpkin','hay','barrel'])
                if r.random()<.4: W[(face_-sd,y+b,1)]=r.choice(['melon','pumpkin','tulip','poppy'])
            W[(face_-2*sd,y+wd//2,2)]='lantern'
            if y<Y0+30: lamp(w,(face_-3.0*sd,y+wd/2,2.6),'#ffa850',85)
            y+=wd+(1 if r.random()<.3 else 0); k+=1
    emit(w,near=near)
    for j in range(9):                                            # strings of lamp boxes over the street
        if j in(3,4): continue
        y=y2-3+j*3.6; S={}; up=1.5 if j<4 else .9 if j<6 else 0
        for i in range(0,41):
            z=int(round(20-7*(1-((i-20)/20)**2))); S[(i,0,z)]='dark_wool'
            if i%5==2: S[(i,0,z-1)]=S[(i,0,z-2)]=['lampbox','lampbox_pink'][(i//5+j)%2]; S[(i+1,0,z-1)]=S[(i+1,0,z-2)]=S[(i,0,z-1)]
        emit(w,S,.24,(-4.4,y,1.7+up),near=lambda q:True,nm='string')
    clouds(w,60,8,'#2a2f66',.12,0,60,100); square(w,9,'#fff2c8',2.2,(-26,150,74),(0,0,2))
    cubes([((r.uniform(-120,120),170,r.uniform(20,150)),(.8,.8,.8)) for _ in range(170)],plainmat('star','#dfe8ff',3,fog=False),w,'stars')
    flurry(w,['#ffd070','#ff9a50'],110,(-4,5,y2-6,y2+22,.3,7),(.1,.1,.35),.05,3)
    # the shop sign that carries the watermark

def mirror_lake(w,yc):
    """still lake at dawn that mirrors everything; camera high behind, looking +y. Word stands in the water at yc+10"""
    global NC
    r=w.r; W=w.W; NC=yc; Y0=int(yc)
    for x in range(-56,58):
        for y in range(Y0-22,Y0+92):
            d=math.hypot(x,(y-Y0-6)*.9); h=int(max(0,d-38)*.42+max(0,d-34)*.8*max(0,nz(x,y,.07,2)+.25))
            if d>33+3*nz(x,y,.2): 
                for z in range(max(-1,h-3),h+1): W[(x,y,z)]=('grass' if h<9 else 'stone' if h<15 else 'packed_snow') if z==h else 'dirt' if h<9 else 'stone'
                if h<9 and r.random()<.055: tree(W,x,y,h+1,r.choice(['cherry','spruce','cherry']),r.randint(5,7),r)
            elif abs(x)>5 and r.random()<.012: W[(x,y,0)]='lily'
    for x,y,n in ((-15,Y0+17,4),(17,Y0+23,5),(-22,Y0+31,5)):
        for a in range(-n,n+1):
            for b in range(-n,n+1):
                q=a*a+b*b
                if q<n*n*.8+r.random()*2: W[(x+a,y+b,0)]='grass'
        tree(W,x,y,1,'cherry',6,r)
    emit(w,near=near); water(w,.0,-58,60,Y0-24,Y0+94,'#1f5c9c',1,.02,.03); cubes([((.5,Y0+30,-.8),(120,120,.1))],plainmat('bed','#6f9ac8'),w,'bed')
    clouds(w,46,16,'#ffe6ee',.6,0,Y0+70,120); square(w,13,'#fff0c4',3.2,(-30,Y0+150,37),(0,Y0,2)); flurry(w,['#ffd0e4','#ffffff'],160,(-9,10,Y0-8,Y0+16,.3,7),(.35,-.1,-.3),.07)

def snow_village(w,yc,yS):
    """snowy pine village; camera at the left looking +x, then in front looking -y. yS = y of the snow hill that carries the big words"""
    global NC
    r=w.r; W=w.W; NC=yc; Y0=int(yc)
    def hs(x,y):
        h=2.2*max(0,nz(x,y,.09,4)+.15)*min(1,max(0,abs(x-.5)-(4 if x>0 else 8))/5)+max(0,x-9)*.42*(1 if x<19 else 0)+(4.2 if x>=19 else 0)+max(0,x-19)*.12+max(0,-x-14)*.35
        if y<yS+4: h=max(h,min(7,(yS+4-y)*1.4)*(1 if abs(x)<20 else .8))
        return int(h)
    H=ground(w,-34,46,Y0-46,Y0+26,hs,'packed_snow','dirt',lambda x,y:None)
    for x,y in ((-14,Y0-6),(-19,Y0-16),(-11,Y0+6),(11,Y0-13),(10,Y0+13),(-15,Y0-1),(-21,Y0-19),(15,Y0-24),(24,Y0-9),(27,Y0+3),(25,Y0+13),(33,Y0-2),(31,Y0+10),(-20,Y0+4),(-10,Y0+15),(8,Y0+19),(20,Y0-20),(-25,Y0-24),(29,Y0-14)): tree(W,x,y,H.get((x,y),0),'spruce',r.randint(5,9),r,True)
    for q in ((-18,Y0-12,7,6),(11,Y0-20,7,6),(26,Y0-4,7,6)):
        z=max(H.get((q[0]+a,q[1]+b),0) for a in range(7) for b in range(6)); fillb(W,q[0],q[0]+7,q[1],q[1]+6,0,z,'cobble'); house(W,q[0],q[1],z,7,6,4,'spruce_planks','spruce_log','oak_planks','cobble',True)
    for x,y in ((-7,Y0-9),(5,Y0-7),(-4,Y0+9),(5,Y0+12)): lamppost(W,x,y,0); lamp(w,(x+.5,y+.5,3.0),'#ffb050',50)
    for x,y in ((8,Y0+4),(9,Y0-4)):
        z=H[(x,y)]; W[(x,y,z)]=W[(x,y,z+1)]='packed_snow'; W[(x,y,z+2)]='pumpkin'
    emit(w,near=near); clouds(w,42,14,'#e4ecff',.5,0,Y0-40,110); flurry(w,['#ffffff'],900,(-12,18,Y0-22,Y0+14,.2,11),(.5,.2,-1.5),.07,.5)

def palace(w,yc):
    """ballroom with red carpet, gold and chandeliers; camera in front and above, looking -y"""
    global NC
    r=w.r; W=w.W; NC=yc; Y0=int(yc)
    for x in range(-13,15):
        for y in range(Y0-24,Y0+14): W[(x,y,-1)]='gold' if (x-1)%6==0 or (y-Y0)%6==0 else 'quartz' if (x+y)%2 else 'pillar'
        for z in range(12): W[(x,Y0-24,z)]='window_lit' if x%5 in(1,2,3) and 1<z<9 else 'gold' if z in(0,9) else 'quartz'
    for y in range(Y0-24,Y0+14):
        for x in (-13,14):
            for z in range(12): W[(x,y,z)]='window_lit' if y%5 in(1,2,3) and 1<z<9 else 'gold' if z in(0,9) else 'quartz'
    fillb(W,-3,5,Y0-23,Y0+6,-1,0,'gold'); fillb(W,-2,4,Y0-23,Y0+5,-1,0,'red_wool')
    for y in range(Y0-20,Y0+12,6):
        for x in (-8,9):
            for z in range(11): W[(x,y,z)]='gold' if z in(0,9) else 'pillar'
            W[(x+(1 if x<0 else -1),y,5)]='lantern'; lamp(w,(x+(2.4 if x<0 else -1.4),y+.5,5.2),'#ffb860',70)
    for y in (Y0-14,Y0-5):
        for a,b,c in ((0,0,0),(1,0,0),(-1,0,0),(2,0,0),(-2,0,0),(0,1,0),(0,-1,0),(0,2,0),(0,-2,0),(0,0,1),(0,0,2),(0,0,-1)): W[(a,y+b,9+c)]='glowstone' if c<=0 else 'gold'
        lamp(w,(.5,y+.5,7.4),'#ffd890',420,.6)
    emit(w,near=near); cubes([((r.uniform(-120,120),-130,r.uniform(5,140)),(.8,.8,.8)) for _ in range(220)],plainmat('star','#dfe8ff',3,fog=False),w,'stars')
    flurry(w,['#ffe08a','#fff4d0','#ff9ab0'],260,(-6,7,Y0-12,Y0+8,.2,8),(.1,.1,-.5),.06,.9)

def sunset_hill(w,yc):
    """flower hill above the clouds with floating islands and a huge sun; camera in front, looking -y. Sky words at yc-60"""
    global NC
    r=w.r; W=w.W; NC=yc; Y0=int(yc)
    for x in range(-20,22):
        for y in range(Y0-14,Y0+24):
            d=math.hypot((x-.5)*.9,(y-Y0-3)*.8)+3*nz(x,y,.13,7)
            if d<15:
                h=0
                for z in range(-2-int((15-d)*.7),h): W[(x,y,z)]='grass' if z==h-1 else 'dirt' if z>-4 else 'stone'
                if r.random()<.42 and math.hypot(x-.5,y-Y0)>1.8: W[(x,y,0)]=r.choice(['tall_grass']*3+['tulip','tulip','poppy','dandelion','cornflower'])
    for x,y in ((-9,Y0-3),(10,Y0-5),(-11,Y0+8),(12,Y0+7)): tree(W,x,y,0,'cherry',7,r)
    def isle(cx,cy_,cz,n,tr):
        for a in range(-n,n+1):
            for b in range(-n,n+1):
                q=math.hypot(a,b)+1.6*nz(cx+a,cy_+b,.3)
                if q<n:
                    for z in range(-int((n-q)*1.3)-2,0): W[(cx+a,cy_+b,cz+z)]='grass' if z==-1 else 'dirt' if z>-4 else 'stone'
        for a,b in tr: tree(W,cx+a,cy_+b,cz,'cherry',6,r)
        for z in range(-22,0): W[(cx+n-2,cy_+n-2,cz+z)]=W[(cx+n-3,cy_+n-2,cz+z)]='ice'
    isle(-26,Y0-34,4,9,((-3,0),(4,-3))); isle(29,Y0-40,1,10,((0,0),(-5,4),(5,-4))); isle(-15,Y0-74,-6,8,((0,0),)); isle(16,Y0-20,-9,5,((0,0),)); isle(-40,Y0-66,14,8,((1,1),(-3,-3)))
    emit(w,near=near); clouds(w,-16,85,'#ffd9c8',.42,0,Y0-70,130,5); clouds(w,62,12,'#ffc4a8',.5,0,Y0-90,120,8)
    square(w,20,'#ffe9a8',4.2,(6,Y0-165,9),(0,Y0,6)); flurry(w,['#ffb8da','#ffd6ea','#ffe08a'],420,(-9,10,Y0-14,Y0+16,.2,9),(.6,.25,-.5),.075,.35)

def shop_sign(w,text,x,y,z,arm=48):
    """wooden shop sign with lit letters, facing a camera that looks +y: this is where the watermark goes"""
    W_=wwidth(text)+6; S={}; fillb(S,0,W_,0,2,0,12,'spruce_planks')
    for a in range(W_):
        for b in range(12):
            if a in(0,W_-1) or b in(0,11): S[(a,0,b)]=S[(a,1,b)]='oak_log'
    fillb(S,4,5,0,2,12,15,'dark_wool'); fillb(S,W_-5,W_-4,0,2,12,15,'dark_wool'); fillb(S,-1,arm,0,2,15,16,'spruce_log'); emit(w,S,.1,(x,y,z),near=lambda q:True,nm='sign'); S={}; q=0
    for ch in text:
        g=F[ch]
        for a in range(len(g[0])):
            for b in range(7):
                if g[6-b][a]=='1': S[(q+a,0,b)]='lampbox'
        q+=len(g[0])+1
    emit(w,S,.1,(x+.3,y-.1,z+.25),near=lambda q:True,em=.9,nm='signtext'); lamp(w,(x+1.35,y-.7,z+1.55),'#ffd9a0',14); SIGNS.append((text,w,x,y,z,W_*.1))
def rope(w,x0,x1,y,z,s=.16):
    """dark rope with short strings that carries a hanging word"""
    n=int((x1-x0)/s); S={}; fillb(S,0,n,0,1,0,1,'dark_wool')
    for a in range(6,n-4,8): fillb(S,a,a+1,0,1,-3,0,'dark_wool')
    emit(w,S,s,(x0,y,z),near=lambda q:True,nm='rope')

# ================= second set, made for Main Tera Ho Gaya =================
def spinner(w,S,size,loc,deg_s,near=None,em=0,nm='spin'):
    """blocks that turn like a wheel facing the y direction (windmill, big wheel)"""
    obs=emit(w,S,size,(-size/2,-size/2,-size/2),near or (lambda q:False),em,nm)
    for o in obs:
        o.location=loc
        for t in (w.tin-1,min(w.tout,DUR)+3): o.rotation_euler=(0,rad(deg_s*t),0); o.keyframe_insert('rotation_euler',index=1,frame=t*FPS)
    return obs
def drift(w,obs,loc,fn,step=4):
    """moves objects slowly around loc: fn(t) gives (dx,dy,dz) or (dx,dy,dz,rx,ry,rz in degrees)"""
    a,b=int(w.tin*FPS)-4,int((min(w.tout,DUR)+2.4)*FPS)
    for f in range(a,b+step,step):
        v=fn(f/FPS)
        for o in obs:
            o.location=[p+q for p,q in zip(loc,v[:3])]; o.keyframe_insert('location',frame=f)
            if len(v)>3: o.rotation_euler=[rad(q) for q in v[3:]]; o.keyframe_insert('rotation_euler',frame=f)
def cloth_line(w,x0,x1,y,z,cols):
    """washing line whose cloths swing in the wind (camera looks along y)"""
    S={}; n=int((x1-x0)/.12)
    for a in range(n+1): S[(a,0,-int(round(3*(1-((a-n/2)/(n/2))**2))))]='dark_wool'
    emit(w,S,.12,(x0,y,z),near=lambda q:True,nm='line')
    for x in (x0,x1): cubes([((x,y,z/2),(.16,.16,z+.2))],plainmat('pole','#6a4a2c'),w,'pole')
    for i,(c,wd,h) in enumerate(cols):
        px=x0+(x1-x0)*(i+.6)/len(cols); o=cubes([(((a-1.5)*wd/4,.02*(a%2),-h*(b+.5)/6),(wd/4,.05,h/6+.004)) for a in range(4) for b in range(6)],plainmat('cl'+c,c,.06),None,'cloth'); show(o,w.tin+.35,w.tout+.35)
        drift(w,[o],(px,y,z-.30),lambda t,i=i:(0,0,0,14+15*sin(t*2.6+i*.9)+5*sin(t*5.7+i),0,4*sin(t*1.9+i)),3)

def wheat_farm(w):
    """golden wheat field with a turning windmill; camera in front of the couple, looking -y"""
    global NC
    r=w.r; W=w.W; NC=2
    hf=lambda x,y:max(0,int(5*nz(x,y,.045,2)+max(0,abs(x)-15)*.30+max(0,-y-40)*.30)) if abs(x)>9 or y<-34 else 0
    H=ground(w,-46,47,-74,20,hf,'grass','dirt',lambda x,y:'path' if abs(x-round(1.3*sin(y*.12)*min(1,abs(y)/16)))<=1 and -40<y else None,
        lambda x,y,h:None if (abs(x)<=2 and y>-3 and y<12 and r.random()<.75) else 'poppy' if r.random()<.035 else 'cornflower' if r.random()<.02 else 'wheat' if r.random()<.93 and y>-60 else None)
    for a in range(-14,-7):                                            # windmill tower
        for b in range(-29,-22):
            for z in range(-1,14):
                m=0 if z<5 else 1
                for z2 in ((z,)):
                    if -14+m<=a<=-8-m and -29+m<=b<=-23-m and (a in(-14+m,-8-m) or b in(-29+m,-23-m)): W[(a,b,z2)]='cobble' if z<2 else 'window_lit' if z in(4,8) and a==-11 else 'white' if z<11 else 'spruce_planks'
                    else: W.pop((a,b,z2),None) if z>=0 else None
    for k in range(4): fillb(W,-14+k,-7-k,-29+k,-22-k,14+k,15+k,'red_wool')
    S={}
    for q in range(4):
        dx,dz=((1,0),(0,1),(-1,0),(0,-1))[q]; ex,ez=((0,1),(-1,0),(0,-1),(1,0))[q]
        for k in range(1,19):
            S[(dx*k,0,dz*k)]='spruce_log'
            if k>3:
                for j in range(1,5): S[(dx*k+ex*j,0,dz*k+ez*j)]='canvas' if (k%4 and j<4) else 'spruce_planks'
    fillb(S,-1,2,-1,2,-1,2,'spruce_log'); spinner(w,S,.42,(-10.5,-21.2,11.6),52)
    for a in range(7,18):
        for b in range(-30,-20):
            for z in range(0,14): W.pop((a,b,z),None)
            W[(a,b,-1)]='path'
    house(W,8,-29,0,9,8,6,'red_wool','white','spruce_planks','cobble')
    for x,y in ((5,-12),(6,-12),(5,-13),(-6,-9),(-5,-17),(13,-15)): W[(x,y,0)]='hay'; W.pop((x,y,1),None)
    W[(5,-12,1)]='hay'
    for y in range(-20,8,1):
        for x in (-4,5):
            if y%3==0: W[(x,y,0)]='spruce_log'
    for x,y in ((-18,-14),(20,-18),(-22,-36),(15,-40),(3,-50),(-8,-52),(26,-30),(-30,-22)): tree(W,x,y,H.get((x,y),0),'oak',r.randint(5,7),r)
    for _ in range(40): x,y=r.randint(-44,44),r.randint(-72,-52); tree(W,x,y,H[(x,y)],'oak',r.randint(5,8),r)
    emit(w,near=near)
    G={}; fillb(G,-17,-16,0,1,0,13,'spruce_log'); fillb(G,17,18,0,1,0,13,'spruce_log'); fillb(G,-19,20,0,1,11,12,'spruce_planks'); emit(w,G,.36,(.4,-9.2,0),near=lambda q:True,nm='gate')
    clouds(w,36,22,'#ffe4c0',.6,0,-70,120); square(w,17,'#fff0b8',3.6,(-46,-170,30),(0,0,2)); flurry(w,['#ffe49a','#fff4d0','#f4c04a'],420,(-13,13,-26,10,.2,7),(2.6,.5,-.25),.055,.5)

def rain(w,freeze,n=3600,v=15.0,box_=(-7,8,-9,9),y0=0):
    """rain that stops in mid-air between freeze[0] and freeze[1], then falls again"""
    r=random.Random(9); a,b=w.tin,min(w.tout,DUR)+1.0; slow=lambda t:1-sm(t,freeze[0]-.10,freeze[0]+.12)*(1-sm(t,freeze[1]-.12,freeze[1]+.2)); L=v*(b-a)+14; x0,x1,y1,y2=box_
    dens=n/14; m=plainmat('rain','#cfe4ff',.75,.2)
    cp=[campose(a+k*.1)[0] for k in range(int((b-a)*10))] if 'CP' in globals() else []       # call it after camera(): no drop falls right in front of the lens
    def xy():
        for _ in range(40):
            x,y=r.uniform(x0,x1),y0+r.uniform(y1,y2)
            if all((x-c.x)**2+(y-c.y)**2>2.6 for c in cp): break
        return x,y
    for part in range(3):
        o=cubes([((*xy(),r.uniform(0,L)),(.022,.022,.20)) for _ in range(int(dens*L/3))],m,None,'rain'); o.visible_shadow=False; show(o,a+.05,w.tout+.25); z=0
        for f in range(int(a*FPS)-1,int(b*FPS)+2):
            t=f/FPS; o.location=(0,0,-z); o.keyframe_insert('location',index=2,frame=f); z+=v*slow(t)/FPS
def rain_street(w,yc):
    """wet town street in the rain with lit cafes; camera at -x looking +x, words as shop letters at x=7.6"""
    global NC
    r=w.r; W=w.W; NC=yc; Y0=int(yc)
    for x in range(-20,30):
        for y in range(Y0-36,Y0+40): W[(x,y,-1)]='wetstone'; W[(x,y,-2)]='stone'
    walls=['bricks','mud','stone_bricks','terracotta','teal_wool','plaster']
    for sd,face_ in ((1,8),(-1,-9)):
        y=Y0-34; k=0
        while y<Y0+36:
            wd=r.choice((7,8,9)); h=r.choice((10,12,13)); wl=walls[(k*2+(sd>0))%6]; dp=range(face_,face_+8) if sd>0 else range(face_-7,face_+1)
            for x in dp:
                for b in range(wd):
                    if b in(0,wd-1) or x==face_ or x in(dp[0],dp[-1]):
                        for z in range(h):
                            c=b in(0,wd-1); W[(x,y+b,z)]='spruce_log' if c or z in(4,h-1) else 'window_lit' if x==face_ and 0<z<4 and b%4 else 'window_lit' if x==face_ and z>5 and z%3!=2 and b%3==2 and r.random()<.6 else 'cobble' if z==0 else wl
                    W[(x,y+b,h)]='spruce_planks'
                    if x==face_: W[(x,y+b,h+1)]='cobble' if b%2 else 'spruce_planks'
            for b in range(1,wd-1): W[(face_-sd,y+b,4)]=['awning','awning2','awning3'][k%3]; W[(face_-2*sd,y+b,3)]=['awning','awning2','awning3'][k%3] if sd<0 or b not in(1,wd-2) else W.get((face_-2*sd,y+b,3),['awning','awning2','awning3'][k%3])
            if abs(y+wd/2-yc)<22: lamp(w,(face_-1.6*sd,y+wd/2,2.2),'#ffb060',90)
            y+=wd; k+=1
    for x,y in ((6,Y0-7),(6,Y0+7),(-7,Y0-9),(-7,Y0+12),(6,Y0+18),(6,Y0-19)): lamppost(W,x,y,0,5); lamp(w,(x+.5-(1.1 if x>0 else -1.1),y+.5,4.2),'#ffc070',70)
    for y in (Y0-3,Y0+3): W[(6,y,0)]='barrel'; W[(6,y,1)]='tulip'
    emit(w,near=near); clouds(w,30,34,'#4a5270',.08,0,Y0,120)
def umbrella(w,pos,c1='#e8344e',c2='#fff4ec',a=None,b=None):
    """big block umbrella that follows pos(t)"""
    p=.095; A,B=[],[]
    for z,rad_ in ((0,9.6),(1,8.6),(2,7.0),(3,4.8),(4,2.2)):
        for x in range(-10,11):
            for y in range(-10,11):
                d=math.hypot(x,y)
                if d<=rad_ and (d>rad_-2.6 or z==4): (A if int((math.atan2(y,x)+pi)/(pi/4))%2 else B).append(((x*p,y*p,z*p),(p,p,p)))
    st=[((0,0,-.1*k),(.05,.05,.1)) for k in range(-4,13)]; a=w.tin+.35 if a is None else a; b=w.tout+.25 if b is None else b
    for it,c in ((A,c1),(B,c2),(st,'#5a3a24')):
        o=cubes(it,plainmat('um'+c,c,.12),None,'umbrella'); show(o,a,b)
        for f in range(int(a*FPS)-1,int(b*FPS)+3):
            t=f/FPS; o.location=pos(t); k=max(.001,sm(t,a,a+.3)*(1-sm(t,b-.25,b))); o.scale=(k,k,k); o.rotation_euler=(rad(3*sin(t*1.8)),rad(4*sin(t*1.3)),.2*sin(t)); [o.keyframe_insert(q,frame=f) for q in ('location','scale','rotation_euler')]

def mustard_village(w,yc):
    """mustard fields and mud houses on a clear morning; camera at -y looking +y"""
    global NC
    r=w.r; W=w.W; NC=yc; Y0=int(yc)
    hf=lambda x,y:max(0,int(5*nz(x,y,.05,8)+max(0,abs(x)-18)*.28+max(0,y-Y0-34)*.22)) if abs(x)>14 or y>Y0+28 else 0
    yard=lambda x,y:abs(x-.5)<4.6 and -9<y-Y0<8.5
    def deco(x,y,h):
        if yard(x,y): return 'daisy' if r.random()<.05 and abs(x-.5)>2.4 else None
        return 'mustard' if y<Y0+44 and r.random()<.93 else 'tall_grass' if r.random()<.2 else None
    H=ground(w,-42,44,Y0-20,Y0+66,hf,lambda x,y:'path' if yard(x,y) and (abs(x-.5)<2.2 or r.random()<.6) else 'grass','dirt',None,deco)
    for q in ((-15,Y0+9,8,7),(9,Y0+13,8,7),(-20,Y0+24,7,6)):
        for a in range(-2,q[2]+2):
            for b in range(-2,q[3]+2):
                for z in range(0,8): W.pop((q[0]+a,q[1]+b,z),None)
                W[(q[0]+a,q[1]+b,-1)]='path'
        house(W,q[0],q[1],0,q[2],q[3],4,'mud','spruce_log','hay','mud')
    for a in range(3):                                                 # well
        for b in range(3):
            if (a,b)!=(1,1): W[(-9+a,Y0+2+b,0)]='mossy' if (a+b)%2 else 'cobble'
    for z in (1,2): W[(-9,Y0+3,z)]=W[(-7,Y0+3,z)]='spruce_log'
    for a in range(-10,-5):
        for b in range(1,6): W[(a,Y0+b,3)]='hay'
    for a in range(-9,-6): W[(a,Y0+3,4)]='hay'
    for x,y,k in ((4,Y0+7,1),(5,Y0+7,2),(6,Y0+8,1),(-6,Y0+3,1)): fillb(W,x,x+1,y,y+1,0,k,'hay')
    W[(3,Y0+6,0)]='barrel'; W[(-1,Y0+8,0)]='pumpkin'
    for x,y in ((14,Y0+6),(-14,Y0+2),(-26,Y0+16),(22,Y0+26),(-9,Y0+36),(12,Y0+38),(27,Y0+12)): tree(W,x,y,H.get((x,y),0),'oak',r.randint(6,8),r)
    for _ in range(38): x,y=r.randint(-40,42),r.randint(Y0+48,Y0+64); tree(W,x,y,H[(x,y)],'oak',r.randint(5,8),r)
    emit(w,near=near); clouds(w,40,20,'#ffffff',.6,0,Y0+80,120); cloth_line(w,1.6,6.6,Y0+5.4,2.7,(('#f05a90',.8,1.5),('#ffffff',.7,1.0),('#f8b83a',.8,1.6),('#3aa8a0',.6,1.1)))
    for i,(x,y,z,c,d) in enumerate(((-9,Y0+30,19,'#e83a4a','#ffd84a'),(8,Y0+36,24,'#3a8ae8','#ffffff'),(1,Y0+48,33,'#ff8a2a','#fff0c0'))):      # kites
        K=[((a*.3,0,b*.3),(.3,.08,.3)) for a in range(-4,5) for b in range(-4,5) if abs(a)+abs(b)<=4]
        for part,cc in ((K[::2],c),(K[1::2],d),([((.10*(q%2),0,-1.4-q*.3),(.14,.05,.2)) for q in range(9)],d)): o=cubes(part,plainmat('kite'+cc,cc,.3),None,'kite'); show(o,w.tin+.5,w.tout+.3); drift(w,[o],(x,y,z),lambda t,i=i:(2.2*sin(t*.8+i*2),0,1.2*sin(t*1.3+i),0,16*sin(t*1.1+i*2),0))
    flurry(w,['#ffe45a','#ffffff'],200,(-9,10,Y0-6,Y0+20,.3,7),(.8,.2,.25),.05,.4)

def beach(w,yc):
    """bright beach; camera at +x looking -x over a turquoise sea"""
    global NC
    r=w.r; W=w.W; NC=yc; Y0=int(yc)
    for x in range(-13,34):
        for y in range(Y0-44,Y0+46):
            e=-4.2+1.2*nz(x,y,.12,3); z=-1 if x>e else -2 if x>e-3 else -3; z+=int(max(0,x-13)*.35+1.4*max(0,nz(x,y,.1,5)) if x>9 else 0)
            for k in (z,z-1): W[(x,y,k)]='sand'
            if x>12 and r.random()<.12: W[(x,y,z+1)]='tall_grass'
    palm(W,-3,Y0-9,0,7,-1,0); palm(W,-4,Y0+10,0,8,-1,0); palm(W,-2,Y0+13,0,6,0,1); palm(W,9,Y0-8,0,7,1,0); palm(W,10,Y0+9,1,8,0,-1)
    for x,y,n in ((-52,Y0-24,7),(-60,Y0+30,9),(-84,Y0-4,10),(-80,Y0+66,9),(-74,Y0-62,9)):
        for a in range(-n,n+1):
            for b in range(-n-3,n+4):
                q=math.hypot(a,b*.8)+1.6*nz(x+a,y+b,.25)
                if q<n:
                    hh=int((n-q)*.55)
                    for z in range(-2,hh): W[(x+a,y+b,z)]='sand' if hh<2 else 'grass' if z==hh-1 else 'stone'
        for a,b in ((0,0),(2,4),(-2,-4),(1,-7)): palm(W,x+a,y+b,int((n-math.hypot(a,b*.8))*.5),r.randint(6,8),r.choice((-1,0,1)),r.choice((-1,1)))
    emit(w,near=near)
    S={}; fillb(S,0,7,0,7,0,3,'sand')                                   # sand castle, bucket and starfish
    for a,b in ((0,0),(6,0),(0,6),(6,6)): fillb(S,a,a+1,b,b+1,3,6,'sand')
    fillb(S,2,5,2,5,3,5,'sand'); S[(3,3,5)]='sand'; S[(3,3,6)]=S[(3,3,7)]='spruce_planks'; S[(3,4,7)]='red_wool'; emit(w,S,.13,(-2.7,yc+2.0,0),near=lambda q:True,nm='castle')
    cubes([((-2.2,yc-2.4,.12),(.24,.24,.24)),((-2.2,yc-2.4,.30),(.30,.30,.08))],plainmat('bucket','#3a8ae8',.1),w,'bucket')
    water(w,-.38,-150,-4,Y0-110,Y0+112,'#12809c',.86,.03,.07); cubes([((-70,Y0,-2.4),(160,240,.1))],plainmat('bed2','#2aa0a8'),w,'bed')
    B={}; fillb(B,1,12,0,5,0,1,'spruce_planks'); fillb(B,0,13,-1,6,1,2,'oak_planks'); fillb(B,1,12,0,5,1,2,'spruce_planks'); fillb(B,6,7,2,3,2,15,'spruce_log')
    for k in range(10): fillb(B,7,7+(10-k)//2+1,2,3,4+k,5+k,'white' if k%4 else 'red_wool')
    drift(w,emit(w,B,.42,(-2.7,-1,0),near=lambda q:False,nm='boat'),(-30,yc-13.5,-.45),lambda t:(0,.5*(t-w.tin),.10*sin(t*2),3*sin(t*1.5),2*sin(t*1.9),90))
    clouds(w,34,20,'#ffffff',.65,-90,Y0,120)
    for i in range(7): o=cubes([((0,0,0),(.5,.14,.10)),((.42,0,.08),(.5,.10,.06)),((-.42,0,.08),(.5,.10,.06))],plainmat('gull','#ffffff',.5),None,'gull'); show(o,w.tin+.6,w.tout+.3); drift(w,[o],(-34-3*(i%3),yc-14+3.4*i,16.5+1.7*(i%4)),lambda t,i=i:(0,1.6*(t-w.tin),.4*sin(t*2+i),18*sin(t*8+i),0,90))
    flurry(w,['#ffffff'],60,(-8,3,Y0-7,Y0+9,.4,4),(.2,.5,.2),.03,.6)

def fair(w,yc,wheel_y=36):
    """night fair with a turning big wheel; camera at -y looking +y"""
    global NC
    r=w.r; W=w.W; NC=yc; Y0=int(yc)
    for x in range(-34,36):
        for y in range(Y0-18,Y0+66): W[(x,y,-1)]='stone_bricks' if abs(x-.5)<5 and (x+y)%5 else 'path' if abs(x-.5)<7 else 'grass'; W[(x,y,-2)]='dirt'
    aw=[('red_wool','white'),('teal_wool','white'),('yellow_wool','purple_wool'),('pink_wool','white'),('blue_wool','yellow_wool')]; k=0
    for sd in (-1,1):
        for j in range(5):
            y=Y0+3+j*8; x=-13 if sd<0 else 7; a,b=aw[k%5]; k+=1
            for p in range(7):
                for q in range(6):
                    if p in(0,6) or q in(0,5):
                        for z in range(4):
                            if (p==(6 if sd<0 else 0)) and 1<=q<=4 and z in(1,2): continue
                            W[(x+p,y+q,z)]=a if (p+q)%2 else b
            for z in range(4):
                for p in range(-1+z,8-z):
                    for q in range(-1+z,7-z): W[(x+p,y+q,4+z)]=a if (p+q)%2 else b
            W[(x+3,y+2,8)]='glowstone'; W[(x+(6 if sd<0 else 0),y,3)]='lantern'; lamp(w,(x+(8.2 if sd<0 else -1.2),y+3,2.6),['#ffb060','#ff90b0','#90d8ff'][k%3],100)
            for q in (1,2,3,4): W[(x+(6 if sd<0 else 0),y+q,1)]='spruce_planks'
            for q in (1,3): W[(x+(6 if sd<0 else 0),y+q,2)]=r.choice(['pumpkin','melon','lampbox','lampbox_pink'])
    fillb(W,-6,-5,Y0+17,Y0+18,0,4,'spruce_log'); fillb(W,6,7,Y0+17,Y0+18,0,4,'spruce_log')
    for x in range(-7,8): W[(x,Y0+17,4)]='lampbox' if x%2 else 'lampbox_pink'
    yy=Y0+wheel_y                                                      # legs of the wheel
    for z in range(0,16):
        d=int((16-z)*.45)
        for s_ in (-1,1): W[(s_*d,yy+2,z)]=W[(s_*d,yy-2,z)]='white'
    emit(w,near=near)
    for j in range(7):                                                 # strings of coloured lamps between the tents
        y=yc+3+j*4.6; S={}
        for i in range(0,49):
            z=int(round(8*(((i-24)/24)**2))); S[(i,0,z)]='dark_wool'
            if i%4==2: S[(i,0,z-1)]=['lampbox','lampbox_pink','starblock'][(i//4+j)%3]
        emit(w,S,.24,(-5.5,y,(5.6,8.4,11.2,17,19.5,22,24.5)[j]),near=lambda q:True,nm='string')
    R1,R2=26,21; S={}
    for a in range(-R1-1,R1+2):
        for b in range(-R1-1,R1+2):
            d=math.hypot(a,b)
            if abs(d-R1)<.62: S[(a,0,b)]='lampbox' if (a+b)%3==0 else 'white'
            elif abs(d-R2)<.55: S[(a,0,b)]='starblock' if (a*3+b)%4==0 else 'purple_wool'
    for q in range(12):
        for k_ in range(2,R1): a,b=round(k_*cos(q*pi/6)),round(k_*sin(q*pi/6)); S.setdefault((a,0,b),'lampbox_pink' if k_%4==0 else 'white')
    fillb(S,-2,3,-1,2,-2,3,'gold'); spinner(w,S,.5,(.5,yy+.5,16),24,em=.3,nm='wheel')
    for q in range(12):                                                # cabins always hang straight
        c1=['red_wool','yellow_wool','teal_wool','pink_wool','blue_wool','orange_wool'][q%6]; S={}; fillb(S,0,5,0,4,0,2,c1); fillb(S,0,5,0,4,5,6,c1); fillb(S,2,3,1,2,6,8,'white')
        for a,b in ((0,0),(4,0),(0,3),(4,3)): fillb(S,a,a+1,b,b+1,2,5,'white')
        S[(2,1,2)]='lampbox'; drift(w,emit(w,S,.42,(-1.05,-.84,-3.3),near=lambda q:False,nm='cabin'),(.5,yy+.5,16),lambda t,q=q:(13*cos(rad(-24*t)+q*pi/6),-1.0,13*sin(rad(-24*t)+q*pi/6)),2)
    square(w,8,'#fff2c8',2.2,(-46,Y0+150,74),(0,0,2)); cubes([((r.uniform(-140,140),Y0+170,r.uniform(20,160)),(.8,.8,.8)) for _ in range(200)],plainmat('star','#dfe8ff',3,fog=False),w,'stars')
    flurry(w,['#ffd070','#ff8ab8','#8ad8ff'],260,(-6,7,Y0-5,Y0+18,.3,8),(.15,.1,-.5),.06,1.2)

def autumn_park(w,yc,ye):
    """red and gold park path with a stream; camera behind the couple, looking +y. ye = where they stop"""
    global NC
    r=w.r; W=w.W; NC=(yc+ye)/2; Y0=int(yc); Ys=int(ye)+17
    hf=lambda x,y:max(0,int(4*nz(x,y,.06,6)+max(0,abs(x-.5)-13)*.4+max(0,y-Ys-16)*.3)) if abs(x-.5)>9 or y>Ys+12 else 0
    for x in range(-36,38):
        for y in range(Y0-16,Ys+58):
            if 0<=y-Ys-int(1.5*sin(x*.22))<5: W[(x,y,-2)]=W[(x,y,-3)]='stone'; continue
            h=hf(x,y); b='path' if abs(x-.5)<2 and h==0 else 'litter' if nz(x,y,.22,4)+r.random()*.5>.05 else 'grass'
            for z in range(h-3,h): W[(x,y,z)]=b if z==h-1 else 'dirt'
            if abs(x-.5)>2.6 and r.random()<.07: W[(x,y,h)]=r.choice(['tall_grass','poppy','dandelion'])
    for k in range(9):                                                 # stone bridge
        z=(0,0,1,1,1,1,1,0,0)[k]
        for x in range(-2,4): W[(x,Ys-2+k,z-1)]='stone_bricks'; W[(x,Ys-2+k,z-2)]='mossy'
        for x in (-2,3): W[(x,Ys-2+k,z)]='mossy' if k%2 else 'cobble'
    n=0
    for y in range(Y0-12,Ys+24,6):
        for x in (-9,10):
            if abs(y-Ys-2)<4: continue
            treeas(W,x+r.randint(-1,1),y+r.randint(-1,1),0,['maple_leaves','gold_leaves','maple_leaves'][n%3],'oak_log',r.randint(7,9),r); n+=1
    for _ in range(46):
        x,y=r.choice([r.randint(-34,-15),r.randint(16,35)]),r.randint(Y0-8,Ys+50); treeas(W,x,y,hf(x,y),r.choice(['maple_leaves','gold_leaves','maple_leaves','maple_leaves']),'oak_log',r.randint(6,9),r)
    for _ in range(16): x,y=r.randint(-13,14),r.randint(Ys+22,Ys+50); treeas(W,x,y,hf(x,y),r.choice(['maple_leaves','gold_leaves']),'oak_log',r.randint(6,9),r)
    for i,y in enumerate(range(Y0-4,Ys-2,7)):
        x=-5 if i%2 else 6; lamppost(W,x,y,0); lamp(w,(x+.5+(1 if x<0 else -1),y+.5,3.2),'#ffb860',55)
        bx=4 if i%2 else -4; fillb(W,bx,bx+1,y+2,y+5,0,1,'spruce_planks')
    for x,y in ((-4,Y0+8),(5,Y0+13),(4,Ys-4),(-3,Ys-4)): W[(x,y,0)]='pumpkin'
    emit(w,near=near); water(w,-.35,-36,38,Ys-3,Ys+9,'#1c4a6c',.9,.04,.08); clouds(w,44,14,'#ffe8cc',.55,0,Y0+90,120)
    square(w,15,'#fff0c0',3.2,(-52,Y0+170,40),(0,Y0,2))
    flurry(w,['#e8702a','#f4bc34','#d8501e','#f0c850'],620,(-9,10,Y0-4,Ys+18,.2,10),(.9,.25,-1.0),.10,.18)

def balloon(w,x,y,z,c1,c2,sc,i):
    S={}; R=6
    for a in range(-R,R+1):
        for b in range(-R,R+1):
            for c in range(-R-3,R+1):
                rr=R*(1 if c>=0 else 1-(c/(R+3.6))**2*.72); 
                if c>=0: rr=math.sqrt(max(0,R*R-c*c))+.3
                d=math.hypot(a,b)
                if d<=rr and (d>rr-1.6 or c in(R,)): S[(a,b,c)]=c1 if int((math.atan2(b,a)+pi)/(pi/4)+.01)%2 else c2
    fillb(S,-1,2,-1,2,-13,-11,'spruce_planks')
    for a in (-1,1):
        for b in (-1,1): S[(a,b,-10)]=S[(a,b,-11)]='dark_wool'
    S[(0,0,-9)]='lampbox'
    drift(w,emit(w,S,sc,(-sc/2,-sc/2,-sc/2),near=lambda q:False,nm='balloon'),(x,y,z),lambda t:(.8*sin(t*.5+i),.0,.55*(t-w.tin)+.35*sin(t*1.1+i),0,2*sin(t*.9+i),6*sin(t*.3+i)))
def balloon_sky(w,yc):
    """flower island above the clouds with hot-air balloons at sunrise; camera at -y looking +y, big sky words at yc+60"""
    global NC
    r=w.r; W=w.W; NC=yc; Y0=int(yc)
    for x in range(-20,22):
        for y in range(Y0-22,Y0+16):
            d=math.hypot((x-.5)*.9,(y-Y0+3)*.8)+3*nz(x,y,.13,9)
            if d<15:
                for z in range(-2-int((15-d)*.7),0): W[(x,y,z)]='grass' if z==-1 else 'dirt' if z>-4 else 'stone'
                q=math.hypot(x-.5,y-Y0); 
                if q>2 and r.random()<(.55 if y>Y0-4 else .22): W[(x,y,0)]=r.choice(['lavender']*5+['daisy','daisy','tulip','tall_grass'])
    for x,y in ((-10,Y0+4),(11,Y0+2)): tree(W,x,y,0,'cherry',7,r)
    def isle(cx,cy_,cz,n,tr):
        for a in range(-n,n+1):
            for b in range(-n,n+1):
                q=math.hypot(a,b)+1.6*nz(cx+a,cy_+b,.3)
                if q<n:
                    for z in range(-int((n-q)*1.3)-2,0): W[(cx+a,cy_+b,cz+z)]='grass' if z==-1 else 'dirt' if z>-4 else 'stone'
        for a,b in tr: tree(W,cx+a,cy_+b,cz,'cherry',6,r)
        for z in range(-26,0): W[(cx+(2 if cx<0 else -2),cy_-n+1,cz+z)]=W[(cx+(3 if cx<0 else -3),cy_-n+1,cz+z)]='ice'
    isle(-27,Y0+36,3,9,((-2,2),(3,3))); isle(30,Y0+44,0,10,((1,1),(-5,3),(5,-3))); isle(-14,Y0+78,-7,8,((0,1),)); isle(20,Y0+24,-10,5,((0,1),))
    emit(w,near=near)
    for i,(x,y,z,a,b,sc) in enumerate(((-13,26,9,'red_wool','yellow_wool',.55),(15,30,13,'teal_wool','white',.55),(-25,52,24,'pink_wool','white',.8),(29,58,20,'orange_wool','yellow_wool',.85),(-46,95,34,'blue_wool','white',1.1),(48,100,44,'purple_wool','pink_wool',1.1),(9,20,-1,'yellow_wool','orange_wool',.42),(-10,96,6,'red_wool','white',.8))): balloon(w,x,Y0+y,z,a,b,sc,i*1.7)
    clouds(w,-15,90,'#ffd0d4',.46,0,Y0+60,130,5); clouds(w,66,10,'#ffc4c0',.5,0,Y0+90,120,8); square(w,18,'#fff0c4',3.8,(10,Y0+165,4),(0,Y0,6))
    flurry(w,['#ffd6ea','#ffffff','#d8c4ff'],420,(-9,10,Y0-8,Y0+16,.2,9),(.5,.2,-.4),.07,.4)

def lantern_lake(w,yc):
    """castle on a night lake with hundreds of sky lanterns; camera at +x looking -x, sky words at x=-40"""
    global NC
    r=w.r; W=w.W; NC=yc; Y0=int(yc)
    for x in range(-3,28):
        for y in range(Y0-26,Y0+28):
            W[(x,y,-1)]=('quartz' if (x+y)%2 else 'stone_bricks') if x<13 and abs(y-Y0)<15 else 'grass'; W[(x,y,-2)]='stone'; W[(x,y,-3)]='stone'
            if x==-3 and 3<abs(y-Y0)<15 and y%5==0: W[(x,y,0)]='pillar'; W[(x,y,1)]='lantern' if abs(y-Y0)>2 else 'quartz'
            elif x>=13 or abs(y-Y0)>=15:
                if r.random()<.04 and (x>15 or abs(y-Y0)>17): tree(W,x,y,0,r.choice(['oak','cherry']),r.randint(5,7),r)
    for y in (Y0-10,Y0-5,Y0+5,Y0+10): lamp(w,(-1.6,y+.5,1.7),'#ffb860',40)
    def tower(x,y,rad_,h,roof='blue_wool'):
        for a in range(-rad_,rad_+1):
            for b in range(-rad_,rad_+1):
                if max(abs(a),abs(b))==rad_:
                    for z in range(-1,h): W[(x+a,y+b,z)]='window_lit' if (a==rad_ and b==0 and z%5 in(2,3)) or (abs(b)==rad_ and a==0 and z%5 in(2,3)) else 'quartz' if z%9 else 'stone_bricks'
        for k in range(rad_*2+3):
            q=rad_+1-(k+1)//2
            if q>=0: fillb(W,x-q,x+q+1,y-q,y+q+1,h+k,h+k+1,roof)
        W[(x,y,h+rad_*2+3)]='gold'
    cx=-88
    for x in range(-104,-72):
        for y in range(Y0-34,Y0+36):
            q=math.hypot((x-cx)*1.1,(y-Y0)*.52)+2*nz(x,y,.15)
            if q<17: 
                for z in range(-2,int(min(3,(17-q)*.7))): W[(x,y,z)]='grass' if z>=1 else 'stone'
    fillb(W,cx-5,cx+6,Y0-11,Y0+12,0,15,'quartz')
    for y in range(Y0-10,Y0+11):
        for z in (4,5,9,10):
            if y%3: W[(cx+5,y,z)]='window_lit'
        if y%2: W[(cx+5,y,15)]='quartz'
    for z in range(3,8):
        for y in range(Y0-1,Y0+2): W[(cx+5,y,z)]='lampbox' if z<7 else 'gold'
    for y,h,rr in ((-15,20,2),(15,20,2),(-9,27,2),(9,27,2),(0,36,3),(-22,13,2),(22,13,2)): tower(cx+(2 if abs(y)>12 else -1),Y0+y,rr,h)
    for x in range(-128,-100,1):
        for y in range(Y0-96,Y0+98,1):
            h=int(9+13*max(0,nz(x,y,.03,3)+.25)-max(0,x+108)*1.2)
            if h>0: W[(x,y,h-1)]='grass'; W[(x,y,h-2)]='dirt'
            if h>3 and r.random()<.02: tree(W,x,y,h,'spruce',r.randint(6,9),r)
    emit(w,near=near); water(w,-.55,-130,-2,Y0-100,Y0+102,'#0c2458',1,.035,.06)
    L_={}
    for _ in range(80): L_[(r.randint(-78,-5),r.randint(Y0-44,Y0+46),0)]='lampbox'
    emit(w,{(x*2,y*2,z):b for (x,y,z),b in L_.items()},.5,(0,0,-.56),near=lambda q:True,nm='floating')
    for g in range(9):                                                 # sky lanterns, group by group, all rising
        it=[]
        while len(it)<34:
            x=r.uniform(-84,-12); y=yc+r.uniform(-1,1)*(6+abs(x)*.62); z=r.uniform(-10,58)
            if x>-42 and abs(y-yc)<abs(x-7)*.40 and z>8+abs(x)*.10: continue
            it.append(((x,y,z),(.75,.75,1.05)))
        for q,(cc,em_) in enumerate((('#ffb050',3.2),('#ffd890',4.2))):
            jt=[((c_[0],c_[1],c_[2]-(.38 if q else 0)),(s_[0]*(.8 if q else 1),s_[1]*(.8 if q else 1),.28 if q else s_[2])) for c_,s_ in it]; o=cubes(jt,plainmat('sky'+cc,cc,em_),w,'skylantern'); o.visible_shadow=False; vz=.55+.09*g
            for t in (w.tin-.1,DUR+.3): o.location=(0,.25*sin(g)*(t-w.tin),vz*(t-w.tin)); o.keyframe_insert('location',frame=t*FPS)
    for i in range(12):                                                # close ones with paper texture
        S={}; fillb(S,0,3,0,3,1,5,'lampbox'); fillb(S,0,3,0,3,0,1,'glowstone'); y=yc+(-1 if i%2 else 1)*r.uniform(3.2,9); x=r.uniform(-14,-3.6); z=r.uniform(-1,6)
        drift(w,emit(w,S,.17,(-.25,-.25,0),near=lambda q:True,nm='near'),(x,y,z),lambda t,i=i:(.2*sin(t+i),.3*sin(t*.7+i),.42*(t-w.tin),3*sin(t*1.4+i),3*sin(t*1.1+i),20*sin(t*.4+i)))
    square(w,13,'#fff4d8',2.4,(-150,yc+62,88),(0,yc,2)); cubes([((-160+r.uniform(-15,15),r.uniform(-140,170),r.uniform(20,150)),(.7,.7,.7)) for _ in range(300)],plainmat('star','#dfe8ff',3,fog=False),w,'stars')
    flurry(w,['#ffd070','#ffb050'],140,(-10,5,Y0-8,Y0+10,.2,6),(.1,.1,.35),.05,3)
def paper_lantern(t0,t1,t2,pos):
    """the couple's own lantern: held at pos from t0, let go at t1, gone at t2"""
    S={}; fillb(S,0,4,0,4,1,6,'lampbox'); fillb(S,0,4,0,4,0,1,'glowstone'); obs=tomesh(facegen(S,.13,(-.26,-.26,0),em=2.0),'paper',.13,(-.26,-.26,0)); l=bpy.data.lights.new('PL','POINT'); l.color=lin('#ffb050'); l.use_shadow=False; l.shadow_soft_size=.3; lo=link(bpy.data.objects.new('PL',l)); obs.append(lo)
    for o in obs: show(o,t0,t2)
    for f in range(int(t0*FPS)-1,int(t2*FPS)+2):
        t=f/FPS; u=max(0,t-t1); k=max(.001,sm(t,t0,t0+.4)); q=V3(pos)+V3((-1.2*u*u,.12*sin(t*1.6)*min(1,u),.95*u*u*.5 if u<1.4 else .93+1.33*(u-1.4)))+V3((0,0,.03*sin(t*3)))
        for o in obs: o.location=q+(V3((0,0,.35)) if o is lo else V3((0,0,0))); o.scale=(k,)*3; o.rotation_euler=(0,0,.25*sin(t*.8)); [o.keyframe_insert(p,frame=f) for p in ('location','scale','rotation_euler')]
        l.energy=38*k; l.keyframe_insert('energy',frame=f)

# ================= third set, made for The End Of The World (Avengers: Doomsday) =================
def skypic(w,img,loc,size,look,k=1.5,roll=0,a=.9):
    """a pixel picture far away (galaxy.png, neb_green.png, neb_violet.png) that fades in and out with its world"""
    m=bpy.data.materials.new('pic'+img+w.name); nt=m.node_tree; nt.nodes.clear(); n=nt.nodes.new; L=nt.links.new; t=n('ShaderNodeTexImage'); t.image=bpy.data.images.load(HERE+'/'+img,check_existing=True); t.interpolation='Closest'; t.extension='CLIP'
    e=n('ShaderNodeEmission'); L(t.outputs[0],e.inputs[0]); e.inputs[1].default_value=k; v=n('ShaderNodeMath'); v.operation='MULTIPLY'; L(t.outputs[1],v.inputs[0]); tr=n('ShaderNodeBsdfTransparent'); mx=n('ShaderNodeMixShader'); L(v.outputs[0],mx.inputs[0]); L(tr.outputs[0],mx.inputs[1]); L(e.outputs[0],mx.inputs[2]); o_=n('ShaderNodeOutputMaterial'); L(mx.outputs[0],o_.inputs[0])
    for f,q in ((w.tin+.1,0),(w.tin+1.0,a),(w.tout,a),(w.tout+.7,0)):
        if q==0 and w.tin<=0 and f<1: continue
        v.inputs[1].default_value=q; v.inputs[1].keyframe_insert('default_value',frame=f*FPS)
    me=bpy.data.meshes.new('pic'); h=size/2; me.from_pydata([(-h,-h,0),(h,-h,0),(h,h,0),(-h,h,0)],[],[(0,1,2,3)]); uv=me.uv_layers.new(); uv.data.foreach_set('uv',[0,0,1,0,1,1,0,1]); me.materials.append(m); o=link(bpy.data.objects.new('pic',me)); o.location=loc; o.visible_shadow=False
    o.rotation_euler=((V3(look)-V3(loc)).to_track_quat('Z','Y').to_matrix()@Matrix.Rotation(rad(roll),3,'Z')).to_euler(); show(o,w.tin+.05,w.tout+.75 if w.tout<90 else 999); return o
def stars(w,n,c,r0,r1,size=.8,seed=5,em=3):
    r=random.Random(seed); it=[]
    while len(it)<n:
        v=V3((r.gauss(0,1),r.gauss(0,1),r.gauss(0,1))).normalized()
        q=V3(c)+v*r.uniform(r0,r1); s=size*r.choice((.5,.7,1,1.5)); it.append((tuple(q),(s,s,s)))
    o=cubes(it,plainmat('star%s'%em,'#e4ecff',em,fog=False),w,'stars'); o.visible_shadow=False; return o
PAL={'earth':('ocean','land','sand','packed_snow'),'red':('ocean2','land2','magma','terracotta'),'ice':('ice','packed_snow','mist','white'),'sand':('sand','terracotta','path','plaster'),'pink':('pink_wool','cherry_leaves','white','quartz'),'gold':('gold','orange_wool','yellow_wool','white')}
def planetvox(R,pal,seed=1,f=.16,chunks=1):
    """block planet: one or more pieces, each {cell: block}, with a glowing middle when it is in pieces"""
    sea,land,shore,pole=PAL[pal]; g=pi*(3-math.sqrt(5)); D=[V3((math.sqrt(1-(1-2*(i+.5)/chunks)**2)*cos(g*i),math.sqrt(1-(1-2*(i+.5)/chunks)**2)*sin(g*i),1-2*(i+.5)/chunks)) for i in range(chunks)]; S=[{} for _ in D]
    for x in range(-R-1,R+2):
        for y in range(-R-1,R+2):
            for z in range(-R-1,R+2):
                d=math.sqrt(x*x+y*y+z*z)
                if d>R+.35 or d<R-(3.4 if chunks>1 else 1.3): continue
                if d>R-1.0:
                    k=noise.noise(V3((x*f+seed*7,y*f,z*f)))+.45*noise.noise(V3((x*f*2.3,y*f*2.3+seed*3,z*f*2.3))); b=pole if abs(z)/R>.86+.05*noise.noise(V3((x*.4,y*.4,seed))) else land if k>.10 else shore if k>.045 else sea
                else: b='lavacore' if d<R-1.9 else 'stone'
                i=max(range(chunks),key=lambda i:D[i].x*x+D[i].y*y+D[i].z*z) if chunks>1 else 0; S[i][(x,y,z)]=b
    return list(zip(D,S))
def planet(w,R,size,loc,pal='earth',seed=1,spin=4,move=None,tilt=18,em=0,f=.16):
    obs=emit(w,planetvox(R,pal,seed,f)[0][1],size,(-size/2,)*3,near=lambda q:False,em=em,nm='planet')
    nofog(obs)
    for o in obs: o.visible_shadow=False
    drift(w,obs,loc,lambda t:(*(move(t) if move else (0,0,0)),0,tilt,spin*t),4); return obs
def bolt(t0,t1,a,b,c='#fff2a0',th=.22,seed=1,n=9,jit=.09,em=14):
    """a lightning bolt of blocks between two points, flickering"""
    r=random.Random(seed); P=[V3(a).lerp(V3(b),i/n)+(V3((r.uniform(-1,1),r.uniform(-1,1),r.uniform(-1,1)))*(V3(a)-V3(b)).length*jit if 0<i<n else V3((0,0,0))) for i in range(n+1)]; it=[]
    for p,q in zip(P,P[1:]):
        m=max(2,int((q-p).length/(th*.8)))
        for k in range(m): v=p.lerp(q,k/m); it.append((tuple(round(e/th)*th for e in v),(th,)*3))
    o=cubes(it,plainmat('bolt'+c+str(em),c,em,fog=False),None,'bolt'); o.visible_shadow=False; show(o,t0,t1); return o
def flashlamp(loc,c,keys,size=1.0):
    l=bpy.data.lights.new('FL','POINT'); l.color=lin(c); l.shadow_soft_size=size; l.use_shadow=False; l.specular_factor=0; o=link(bpy.data.objects.new('FL',l)); o.location=loc
    for t,e in keys: l.energy=e; l.keyframe_insert('energy',frame=t*FPS)
    show(o,keys[0][0],keys[-1][0]); return o
def beam(t0,t1,a,b,c,th=.3,em=12):
    a,b=V3(a),V3(b); L=(b-a).length; o=cubes([((0,0,(i+.5)*th*2),(th*(1 if i%2 else 1.25),)*2+(th*2,)) for i in range(int(L/(th*2)))],plainmat('beam'+c,c,em,fog=False),None,'beam'); o.visible_shadow=False; o.location=a; o.rotation_euler=(b-a).to_track_quat('Z','Y').to_euler(); show(o,t0,t1)
    for t,s in ((t0,.02),(t0+.14,1)): o.scale=(1,1,s); o.keyframe_insert('scale',frame=t*FPS)
    for t,s in ((t1-.16,1),(t1,.02)): o.scale=(s,s,1); o.keyframe_insert('scale',frame=t*FPS)
    return o
def giant(w,look,scale,poses,eyes=None,delay=0):
    """a film character as big as a house: poses(t) gives the pose"""
    P=Person('npc'); P.dress(look,w.tin+.12+delay,min(w.tout,900)+.05 if w.tout<90 else 999); P.root.scale=(scale,)*3
    for f in range(int(w.tin*FPS)-2,int((min(w.tout,DUR)+1.2)*FPS),2): P.key(f,poses(f/FPS))
    if eyes:
        for x in (-2,2): o=cubes([((0,0,0),(2*PXS,.3*PXS,1*PXS))],plainmat('eye'+eyes,eyes,9,fog=False),None,'eye'); o.parent=P.J['head']; o.location=(x*PXS,-4.15*PXS,(4.0 if look=='sentinel' else 4.5)*PXS); o.visible_shadow=False; show(o,w.tin+.65+delay,w.tout+.45 if w.tout<90 else 999)
    return P
def heroes(w,people):
    """film characters at normal size: (look, x, y, z, facing, pose function or None)"""
    for q,(k_,x,y,z,yw,fn) in enumerate(people):
        P=Person('npc'); P.dress(k_,w.tin+.35+q*.05,w.tout+.1+q*.03 if w.tout<90 else 999)
        for f in range(int(w.tin*FPS)-2,int(min(w.tout,DUR)*FPS)+40,2):
            t=f/FPS; p=dict(pos=(x,y,z),yaw=yw,head=(3*sin(t*2+q),0,7*sin(t*1.1+q)),body=(2*sin(t*1.7+q),0,0),armR=(4*sin(t*2+q),-7,0),armL=(-4*sin(t*2+q),7,0)); p.update(fn(t) if fn else {}); P.key(f,p)
def disc(R=6):
    """the round shield: red, white, red, blue, star. {cell: block} facing -y"""
    S={}
    for a in range(-R,R+1):
        for b in range(-R,R+1):
            d=math.hypot(a,b)
            if d<R+.45: S[(a,0,b)]='red_wool' if d>R-1.2 else 'white' if d>R-2.4 else 'red_wool' if d>R-3.3 else 'blue_wool'
    for a,b in ((0,2),(-2,1),(-1,1),(0,1),(1,1),(2,1),(-1,0),(0,0),(1,0),(-1,-1),(1,-1)): S[(a,0,b)]='white'
    return S
def held(P,joint,S,size,loc,rot,t0,t1,em=0,nm='held'):
    """something in a hand: pops in at t0 and out at t1"""
    for o in tomesh(facegen(S,size,(-size/2,)*3,em=em),nm,size,(-size/2,)*3):
        o.parent=P.J[joint]; o.location=loc; o.rotation_euler=[rad(q) for q in rot]; show(o,t0,t1)
        for t,s in ((t0,.01),(t0+.12,1.2),(t0+.24,1),(t1-.15,1),(t1,.01)): o.scale=(s,)*3; o.keyframe_insert('scale',frame=t*FPS)
HAMMER={**{(0,0,z):'spruce_planks' for z in range(-7,0)},**{(0,0,-7):'leather',(0,0,-4):'leather'},**{(x,y,z):'chrome' if (x in(-4,4)) else 'metal' for x in range(-4,5) for y in range(-2,3) for z in range(0,5)}}
def heartcells(a0=0,a1=8):
    """the Minecraft heart: dark edge, red middle, white shine. {cell: block} facing -y"""
    on={(a,b) for b,row in enumerate(HEART) for a,v in enumerate(row) if v=='1'}; S={}
    for a,b in on:
        e=any(q not in on for q in ((a+1,b),(a-1,b),(a,b+1),(a,b-1))); c='hrth' if (a,b) in((2,1),(1,2),(2,2)) else 'hrtd' if e else 'hrt'
        if a0<=a-(b%2)*0<a1:
            for y in ((0,1) if e else (-1,0,1)): S[(a-4,y,3-b)]=c
    return S
def breakheart(loc,sz,t0,tb,t1,rz=0,gl='#ff4a66'):
    """a heart that beats with the drum, then breaks in two at tb"""
    full=heartcells(); cut=lambda k:k[0]<(0 if k[2]%2 else -1)
    for sg in (-1,1):
        S={k:v for k,v in full.items() if cut(k)==(sg<0)}
        for o in tomesh(facegen(S,sz,(0,-sz/2,0),em=.5),'bheart',sz,(0,-sz/2,0)):
            o.visible_shadow=False; show(o,t0,t1); t=t0
            while t<t1:
                u=max(0,t-tb); p=.5+.5*cos((t-B0)/BEAT*tau); s_=min(1,(t-t0)*4)*(1+.10*p**6*(u==0)); fly=1-math.exp(-u*4)
                o.location=(loc[0]+sg*cos(rad(rz))*(.42*fly+.10*u),loc[1]+sg*sin(rad(rz))*.4*fly,loc[2]+.05*sin(t*3)*(u==0)+.12*fly-1.1*u*u); o.rotation_euler=(-.9*u*fly,sg*(.35*fly+.9*u),rad(rz)); o.scale=(max(.001,s_*(1-sm(t,t1-.25,t1))),)*3
                [o.keyframe_insert(q,frame=t*FPS) for q in ('location','rotation_euler','scale')]; t+=1/30
    burst(tb,loc,['#ff4a66','#b8143a','#ffd8e0'],90,1.5,.10,1.4,1.0,1.4,8)
def tears(who,P,t0,t1):
    """block tears: a line under each eye, and drops that fall from the face"""
    m=plainmat('tear','#8fd0ff',.9,.2,False); sg=1; tt_=t0
    for x in (-2,2):
        o=cubes([((0,0,-.45*PXS*2),(.85*PXS,.35*PXS,2.0*PXS))],m,None,'tear'); o.parent=P.J['head']; o.location=(x*PXS,-4.18*PXS,2.0*PXS); o.visible_shadow=False; show(o,t0,t1)
        for t,s_ in ((t0,.02),(t0+.5,1),(t1-.2,1),(t1,.02)): o.scale=(1,1,s_); o.keyframe_insert('scale',frame=t*FPS)
    while tt_<t1-.4:
        (x,y,z),yaw=place(who,tt_); a=rad(yaw); f=(sin(a),-cos(a)); d=(cos(a)*.115*sg,sin(a)*.115*sg); o=cubes([((0,0,0),(.055,.055,.085))],m,None,'drop'); o.visible_shadow=False; show(o,tt_,tt_+.56); sg=-sg
        for q in range(9): u=q/8*.55; o.location=(x+f[0]*(.27+.25*u)+d[0],y+f[1]*(.27+.25*u)+d[1]+(cy(tt_+u)-cy(tt_)),1.40-4.6*u*u); o.keyframe_insert('location',frame=(tt_+u)*FPS)
        tt_+=.13
def walkers(w,people):
    """people who go on with their day: (look, x, y, speed x, speed y, looks at a phone)"""
    for q,(k_,x,y,vx,vy,ph) in enumerate(people):
        P=Person('npc'); P.dress(k_,w.tin+.3+q*.05,w.tout+.1+q*.03); yw=90 if vx>0 else 270 if vx<0 else 180 if vy>0 else 0; v=abs(vx)+abs(vy)
        for f in range(int(w.tin*FPS)-2,int(w.tout*FPS)+40,2):
            t=f/FPS; u=t-w.tin; a=u*v*3.6+q; P.key(f,dict(pos=(x+vx*u,y+vy*u,0),yaw=yw,legL=(-24*sin(a),0,0),legR=(24*sin(a),0,0),kneL=(max(0,cos(a))*26,0,0),kneR=(max(0,-cos(a))*26,0,0),armL=(20*sin(a),6,0),elbL=(-14,0,0),armR=(-46+2*sin(a),4,0) if ph else (-20*sin(a),-6,0),elbR=(-62,0,-8) if ph else (-14,0,0),head=(22 if ph else 0,0,3*sin(u*1.3+q)),hipz=.02*abs(cos(a))))
        if ph: held(P,'elbR',{(0,0,0):'lampbox',(0,0,1):'lampbox',(0,1,0):'dark_wool',(0,1,1):'dark_wool'},.085,(0,-.12,-.36),(-70,0,0),w.tin+.7,w.tout+.3,nm='phone')
def neon(w,text,x,y,z,s=.13,c='lampbox_pink',off=None):
    """lit sign on a wall for a camera that looks -y (right on screen is -x)"""
    n=wwidth(text)+6; S={}; fillb(S,0,n,0,2,0,13,'dark_wool')
    for a in range(n):
        for b in (0,12): S[(a,1,b)]='metal'
    for b in range(13): S[(0,1,b)]=S[(n-1,1,b)]='metal'
    emit(w,S,s,(x,y,z),near=lambda q:True,nm='neon'); S={}; q=3
    for ch in text:
        g=F[ch]
        for a in range(len(g[0])):
            for b in range(7):
                if g[6-b][a]=='1': S[(n-1-q-a,0,b)]=c
        q+=len(g[0])+1
    T_=emit(w,S,s,(x,y+2*s,z+3*s),near=lambda q:True,em=1.6,nm='neontext')
    if off:                                                               # the power fails: it flickers and goes dark
        for o in T_:
            for t,h in ((off,True),(off+.08,False),(off+.2,True),(off+.27,False),(off+.4,True)): o.hide_render=o.hide_viewport=h; o.keyframe_insert('hide_render',frame=round(t*FPS)); o.keyframe_insert('hide_viewport',frame=round(t*FPS))
    SIGNS.append((text,w,x,y,z,n*s))

def home(w):
    """quiet 1950s house at sunset with a red Earth low in the sky; camera at -y looking +y. Words over the porch at y=11"""
    global NC
    r=w.r; W=w.W; NC=5
    hf=lambda x,y:max(0,int(5*nz(x,y,.05,2)+max(0,abs(x)-17)*.3+max(0,y-32)*.28)) if abs(x)>11 or y>27 else 0
    H=ground(w,-46,47,-14,72,hf,'grass','dirt',lambda x,y:'pave' if abs(x)<=1 and y<10 else None,lambda x,y,h:r.choice(['tall_grass']*6+['daisy','daisy','poppy','dandelion']) if r.random()<.22 and not(-9<x<11 and y>9) and not(abs(x)<5 and y<5) else None)
    for k in [k for k in W if -8<k[0]<10 and 9<k[1]<24 and k[2]>=0]: del W[k]
    house(W,-6,13,0,13,9,5,'siding','white','shingle','bricks'); fillb(W,4,6,17,19,8,14,'bricks')
    for a,b in ((-4,-2),(3,5)):
        for z in (1,2,3): fillb(W,a,b+1,13,14,z,z+1,'window_lit')
        for x in (a-1,b+1): fillb(W,x,x+1,12,13,1,4,'navy_wool')
    fillb(W,-7,8,9,13,-1,0,'oak_planks'); fillb(W,-8,9,8,13,4,5,'shingle')
    for x in (-7,-3,3,7): fillb(W,x,x+1,9,10,0,4,'white')
    for x,y in ((-6,10),(6,10)): W[(x,y,0)]='barrel'; W[(x,y,1)]='poppy' if x<0 else 'tulip'
    for x,y,h in ((-13,6,7),(14,9,8),(-16,18,8),(17,22,7),(-11,27,8),(12,30,8)): treeas(W,x,y,H.get((x,y),0),'oak_leaves','oak_log',h,r)
    for _ in range(46):
        x,y=r.randint(-44,44),r.randint(24,68); tree(W,x,y,H[(x,y)],r.choice(['oak','oak','spruce']),r.randint(5,8),r) if abs(x)>14 or y>32 else None
    emit(w,near=near)
    S={}                                                               # white picket fence with a gate gap
    for x0,x1 in ((-46,-8),(12,50)):
        for a in range(x0,x1):
            if (a-x0)%3!=2: fillb(S,a,a+1,0,1,0,4 if (a-x0)%3 else 5,'white')
            else: S[(a,0,1)]=S[(a,0,3)]='white'
    emit(w,S,.22,(.0,7.2,0),near=lambda q:True,nm='fence')
    M={}                                                               # the motorbike
    for cx_ in (3,17):
        for a in range(-3,4):
            for b in range(-3,4):
                d=math.hypot(a,b)
                if d<3.5: M[(cx_+a,1,3+b)]='dark_wool' if d>2.4 else 'chrome'
    fillb(M,5,15,1,2,3,6,'metal'); fillb(M,7,13,0,3,3,5,'chrome'); fillb(M,6,11,0,3,6,9,'navy_wool'); fillb(M,11,17,0,3,6,8,'leather'); fillb(M,3,5,1,2,5,10,'chrome'); fillb(M,4,5,-3,6,10,11,'dark_wool'); fillb(M,2,4,0,3,8,10,'lampbox'); fillb(M,10,20,-1,0,2,3,'chrome'); fillb(M,15,20,1,2,7,8,'navy_wool')
    emit(w,M,.115,(-4.6,3.4,0),near=lambda q:True,nm='bike')
    emit(w,disc(6),.10,(3.1,6.9,.62),near=lambda q:True,nm='shieldprop')
    S={}; fillb(S,0,9,0,6,6,7,'oak_planks'); [fillb(S,a,a+1,b,b+1,0,6,'oak_log') for a in (0,8) for b in (0,5)]; fillb(S,1,8,1,5,7,12,'spruce_planks'); fillb(S,2,5,0,1,8,11,'lampbox'); S[(6,0,10)]=S[(6,0,8)]='gold'; emit(w,S,.13,(2.5,4.3,0),near=lambda q:True,nm='radio')
    for x in (-4.5,5.5): lamp(w,(x,8.6,3.2),'#ffc070',70)
    lamp(w,(.5,9.5,3.4),'#ffc070',60); lamp(w,(3.0,3.9,1.5),'#ffc878',12)
    S={}; fillb(S,0,2,0,2,0,9,'white'); fillb(S,-1,3,-2,5,9,13,'blue_wool'); S[(3,1,12)]=S[(3,2,12)]='red_wool'; emit(w,S,.13,(-1.9,6.6,0),near=lambda q:True,nm='mailbox')
    clouds(w,52,16,'#ffc8a0',.42,0,100,120,8,.3); planet(w,15,2.6,(41,176,140),'red',3,3,lambda t:(-.4*t,-2.2*t,-.5*t),em=.32)
    flurry(w,['#ffe6a0'],110,(-6,7,-3,10,.3,5),(.12,.05,.16),.035,2.4)

def yggdrasil(w,yc):
    """SPACE: the tree that holds the worlds, a pulsing heart in its trunk, small Earths in the branches; camera at +x looking -x"""
    global NC
    r=w.r; W=w.W; NC=yc; Y0=int(yc)
    for x in range(-13,14):
        for y in range(Y0-13,Y0+14):
            d=math.hypot(x-.5,y-Y0)+2.4*nz(x,y,.22,3)
            if d<9.2:
                dd=math.hypot(x-.5,y-Y0); W[(x,y,-1)]='gold' if 4.5<dd<5.5 else 'marbleb' if (x+y)%2 else 'marble'
                for z in range(-2-int((9.4-d)*.8+r.random()*1.6),-1): W[(x,y,z)]='marbleb' if z==-2 else 'stone' if r.random()<.8 else 'marbleb'
    for x in range(-19,-8):                                              # broken bridge to the tree
        for y in range(Y0-1,Y0+2):
            if r.random()<.86-(.3 if -15<x<-12 else 0): W[(x,y,-1)]='gold' if y==Y0 else 'marble'; W[(x,y,-2)]='marbleb'
    for x,y in ((-6,-7),(-7,6),(2,-8),(3,8)):
        h=r.randint(2,6)
        for z in range(h): W[(x,Y0+y,z)]='marble' if z<h-1 else 'gold'
    cx=-25; G=lambda x,y,z,b='ygg':None if b=='ygg' and x>-24.5 and abs(y-Y0)<4.6 and 2.5<z<12 else W.setdefault((int(round(x)),int(round(y)),int(round(z))),b)
    for z2 in range(-56,40):                                             # five strands twist into a trunk and open around the heart
        z=z2/2; rr=2.4+max(0,-z-6)*.55+2.9*math.exp(-((z-7)/4.2)**2)+max(0,z-15)*.45
        for i in range(6):
            a=z*.13+i*tau/6; x,y=cx+rr*cos(a),Y0+rr*sin(a)
            for dx in (0,1):
                for dy in (0,1): G(x+dx,y+dy,z)
                if z<14: G(x+dx,y-1,z); G(x-1,y+dx,z)
            if i%2==0 and z2%2==0: W[(int(round(x+1.35*cos(a)+.4)),int(round(y+1.35*sin(a)+.4)),int(round(z)))]='yggvein' if not(x>-24.5 and abs(y-Y0)<4.6 and 2.5<z<12) else W.get((int(round(x+1.35*cos(a)+.4)),int(round(y+1.35*sin(a)+.4)),int(round(z))),'yggvein')
    for i in range(13):                                                  # branches with glowing leaves
        a=i*tau/13+.2; L_=r.uniform(12,21); zt=r.uniform(6,13)
        for k in range(int(L_)*2):
            u=k/(L_*2); q=3+u*L_; x,y,z=cx+q*cos(a),Y0+q*sin(a),16+zt*sin(u*2.2)
            G(x,y,z); G(x,y+1,z); G(x+1,y,z+(u<.5))
            if u>.40 and k%8==0:                                         # round leaf clouds, like real Minecraft trees
                R1=r.uniform(2.4,3.9); n_=int(R1)+1; bx,by,bz=x,y,z+1
                for dx in range(-n_,n_+1):
                    for dy in range(-n_,n_+1):
                        for dz in range(-2,3):
                            if (dx/R1)**2+(dy/R1)**2+(dz/(R1*.62))**2<1+.25*(r.random()-.5): G(bx+dx,by+dy,bz+dz,'time_leaves')
    emit(w,near=near)
    S=heartcells()                                                       # the World Heart beats with the song
    for o in emit(w,S,.80,(0,-.40,0),near=lambda q:True,em=.4,nm='wheart'):
        o.location=(-20.2,yc,7.2); o.rotation_euler=(0,0,rad(90)); o.visible_shadow=False; t=B0
        while t<w.tout+1:
            if t>w.tin-.5:
                for u,s_ in ((-.04,1),(.07,1.26),(.24,1.02),(.33,1.15),(.55,1)): o.scale=(s_,)*3; o.keyframe_insert('scale',frame=(t+u)*FPS)
            t+=BEAT
    lamp(w,(-13,yc-7,3),'#ffb860',900,2); lamp(w,(-14,yc+8,16),'#ffd890',1500,2)
    K=[(w.tin-.1,0)]; t=B0
    while t<w.tout+.2:
        if t>w.tin+.4: K+=[(t-.05,350),(t+.07,2100),(t+.24,600),(t+.33,1300),(t+.55,350)]
        t+=BEAT
    flashlamp((-14.5,yc,6.5),'#ff3a58',K+[(w.tout+.9,0)],1.5); flashlamp((-3.2,yc,2.6),'#ff5a70',[(a,b*.035) for a,b in K]+[(w.tout+.9,0)],.8)      # its light falls on them
    for i,(x,y,z,p,R) in enumerate(((-21,-12.5,13.5,'earth',6),(-20,12,12.5,'red',6),(-30,-17,21,'ice',5),(-28,18,20,'gold',5),(-17,-8.5,1.5,'sand',4),(-18,9.5,0.5,'pink',4),(-34,4,29,'earth',5))): planet(w,R,.42,(x,yc+y,z),p,i+4,22,lambda t,i=i:(0,0,.5*sin(t*.9+i)),em=.22,f=.4)
    for i in range(16):                                                  # broken pieces hang in space
        S={}; n=r.randint(1,3); [S.__setitem__((a,b,c),r.choice(['marble','marbleb','gold','stone'])) for a in range(n+1) for b in range(n) for c in range(r.randint(1,3))]; y=(-1 if i%2 else 1)*r.uniform(8,20)
        drift(w,emit(w,S,r.uniform(.4,1.1),(0,0,0),near=lambda q:False,nm='bit'),(r.uniform(-22,-1),yc+y,r.uniform(-7,13)),lambda t,i=i:(0,.3*sin(t*.5+i),.5*sin(t*.7+i),9*t+i*20,7*t,5*t))
    skypic(w,'neb_green.png',(-300,yc-10,40),620,(0,yc,0),1.0,15); skypic(w,'neb_violet.png',(-20,yc-310,50),560,(0,yc,0),1.0,40); skypic(w,'galaxy.png',(34,yc-250,88),120,(0,yc,0),1.8,20); skypic(w,'galaxy.png',(-240,yc+52,72),185,(0,yc,0),2.0,-12); stars(w,700,(0,yc,0),150,260,.9,7)
    flurry(w,['#a0ffcc','#ffe89a'],300,(-14,4,Y0-9,Y0+9,-1,9),(.1,.1,.5),.05,3)

def ruins(w,yc):
    """burning ruined school under a red sky with two walking Sentinels; camera at +y looking -y"""
    global NC
    r=w.r; W=w.W; NC=yc; Y0=int(yc)
    for x in range(-44,46):
        for y in range(Y0-66,Y0+16):
            h=max(0,int(3*nz(x,y,.09,5)+max(0,abs(x)-17)*.3)) if abs(x)>5 else 0; b=('wetstone' if r.random()<.55 else 'pave') if abs(x)<=2 else 'cobble' if abs(x)==3 else 'dirt' if nz(x,y,.16,3)>.22 else 'meadow'
            for z in range(h-2,h): W[(x,y,z)]=b if z==h-1 else 'dirt'
            if r.random()<.035 and abs(x)>2: W[(x,y,h)]=r.choice(['cobble','bricks','tall_grass','tall_grass','tall_grass'])
    yb=Y0-46                                                             # the school front, broken at the top
    for x in range(-24,26):
        top=int(13+3*(abs(x)>17)+5*(abs(x)<5)-9*max(0,nz(x,3,.16,8)+.12)-r.random()*2)
        for z in range(0,top):
            win=x%4 in(1,2) and z%5 in(2,3)
            if r.random()<.05: continue
            W[(x,yb,z)]='sand' if z in(5,10) or x%8==0 else ('window_lit' if r.random()<.3 else 'obsid') if win else 'bricks'
            if not win: W[(x,yb-1,z)]='bricks'
    for x in (-3,4): fillb(W,x,x+1,yb+1,yb+2,0,6,'quartz')
    fillb(W,-5,7,yb+1,yb+3,6,7,'sand')
    for x in (-6,6): fillb(W,x,x+2,Y0-15,Y0-13,0,5,'bricks'); fillb(W,x,x+2,Y0-15,Y0-13,5,6,'sand'); W[(x,Y0-14,6)]='lantern'
    for a in range(-6,7):                                                # the round X over the door
        for b in range(-6,7):
            d=math.hypot(a,b)
            if abs(d-5.6)<.62 or (abs(abs(a)-abs(b))<=.5 and d<5.4): W[(a,yb+1,14+b)]='gold'
            elif d<5.4: W[(a,yb,14+b)]='dark_wool'
    for x,y in ((-9,-8),(10,-12),(-12,-24),(13,-28),(5,-33),(-5,-36)):
        for a,b,c in ((0,0,0),(1,0,0),(0,1,0),(0,0,1)): W[(x+a,Y0+y+b,c+(1 if abs(x)>9 else 0))]='magma'
        lamp(w,(x,Y0+y+.5,3),'#ff7a2a',260,.8)
    for x,y in ((-14,2),(16,-3),(-17,-14),(19,-20),(-22,-32),(24,-36)):
        for k in range(r.randint(4,8)): W[(x,Y0+y,k)]='oak_log'
        for d_ in (-1,1): W[(x+d_,Y0+y,4)]='oak_log'
    emit(w,near=near)
    walk=lambda x,y,yw,ph:(lambda t:dict(pos=(x,Y0+y+1.9*(t-w.tin),0),yaw=yw,legL=(-20*sin(t*1.8+ph),0,0),legR=(20*sin(t*1.8+ph),0,0),kneL=(max(0,cos(t*1.8+ph))*22,0,0),kneR=(max(0,-cos(t*1.8+ph))*22,0,0),armL=(18*sin(t*1.8+ph),14,0),armR=(-70-8*sin(t*1.8+ph),-8,0),elbL=(-20,0,0),elbR=(-12,0,0),head=(12,0,6*sin(t*.9+ph))))
    giant(w,'sentinel',8.6,walk(-10.5,-36,188,0),'#fff07a'); giant(w,'sentinel',8.6,walk(12,-41,174,1.6),'#fff07a',.1)
    planet(w,15,2.6,(-22,Y0-150,92),'red',3,3,lambda t:(.8*(t-w.tin),3.2*(t-w.tin),-1.2*(t-w.tin)),em=.4)
    flurry(w,['#ff9a3a','#ffc860'],260,(-7,8,Y0-14,Y0+6,.1,7),(.6,.3,1.0),.05,4); flurry(w,['#4a4048'],160,(-9,10,Y0-18,Y0+6,.1,8),(.5,.2,-.6),.06,0)

def newyork(w,yc,ye,drop):
    """INCURSION: a New York street, and a second city upside down that comes closer; drop(t) is its height. Camera at +y looking -y"""
    global NC
    r=w.r; W=w.W; NC=(yc+ye)/2; Y0=int(yc); Y1=int(ye)
    for x in range(-10,12):
        for y in range(Y0-92,Y1+20):
            W[(x,y,-1)]='pave' if x<-6 or x>7 else 'wetline' if x==0 and y%5<3 else 'white' if (y-Y0)%26==4 and x%2 else 'wetroad'; W[(x,y,-2)]='stone'
    def block(D,x0,x1,y0,y1,h,q,up=1,base=0):
        L={}; P_='pier'+q                                                # calm front: columns every 3 blocks, a ledge on each floor, some rooms lit
        for x in range(x0,x1):
            for y in range(y0,y1):
                ex,ey=x in(x0,x1-1),y in(y0,y1-1)
                if ex or ey:
                    c=(y-y0) if ex else (x-x0)
                    for z in range(h):
                        k=(ex,c//3,z//4,x if ex else y); L.setdefault(k,r.random()<(.30 if q!='R' else .42)); D[(x,y,base+up*z)]=P_ if (ex and ey) or c%3==0 or z%4==3 or z==h-1 else ('winlit' if L[k] else 'win')+q
                    D[(x,y,base+up*h)]=P_
                D[(x,y,base+up*(h-1))]=D.get((x,y,base+up*(h-1)),'stone')
        a,b_=(x0+x1)//2,(y0+y1)//2
        if r.random()<.5: fillb(D,a-1,a+2,b_-1,b_+2,min(base+up*h,base+up*(h+3)),max(base+up*h,base+up*(h+3)),'metal')
        elif up>0:                                                       # water tank
            fillb(D,a-1,a+2,b_-1,b_+2,h+1,h+4,'spruce_planks'); D[(a,b_,h+4)]='spruce_planks'; [D.__setitem__((a+dx,b_+dy,h),'metal') for dx in (-1,1) for dy in (-1,1)]
    kinds=['A','B','C','D','B','A','C']
    for sd in (-1,1):
        y=Y1+18
        while y>Y0-88:
            d=r.randint(8,12); h=r.randint(13,24) if y>Y0-20 else r.randint(20,42); b=r.choice(kinds); x0,x1=(-10-r.randint(9,12),-10) if sd<0 else (12,12+r.randint(9,12)); block(W,x0,x1,y-d,y,h,b)
            xa=x1 if sd<0 else x0-1                                      # shop front with awning
            for q in range(y-d+1,y-1): W[(xa,q,3)]='awning' if (y//7)%2 else 'awning2'; W[(x1-1 if sd<0 else x0,q,1)]='window_lit'
            y-=d+(3 if r.random()<.3 else 0)
    for a in range(-9,11):                                               # the tower with the A at the end of the street
        for b in range(-8,9):
            if a in(-9,10) or b in(-8,8):
                for z in range(0,62):
                    k=max(0,(z-34)//5)
                    if -9+k<=a<=10-k: W[(a,Y0-100+(8-k if b==8 else b),z)]='chrome' if z%6==0 else 'pierD' if a%4==0 else 'winlitD' if (a*7+z//6*13)%11==0 else 'winD'
    for a in range(-10,11):
        for b in range(-10,11):
            d=math.hypot(a,b)
            if abs(d-8.2)<.8 and not(a>3 and -4<b<-1): W[(a,Y0-90,44+b)]='starblock'
    for k in range(13):
        for s_ in (-1,1):
            for q in (0,1): W[(int(round(s_*(6-k*.45)))+q,Y0-90,37+k)]='starblock'
    fillb(W,-4,6,Y0-90,Y0-89,41,43,'starblock')
    for x,y in ((-7,-3),(8,-12),(-7,-22),(8,-33),(-7,6),(8,8)):
        fillb(W,x,x+1,Y0+y,Y0+y+1,0,5,'metal'); W[(x,Y0+y,5)]='glowstone'; lamp(w,(x+(1.2 if x<0 else -.4),Y0+y+.5,4.7),'#ffd090',90)
    for x,y in ((-4,-17),(5,-26),(-3,-38)): fillb(W,x,x+2,Y0+y,Y0+y+2,-1,0,'magma'); lamp(w,(x+1,Y0+y+1,1),'#ff7a2a',200,.8)
    emit(w,near=near)
    def car(c):
        S={}; fillb(S,0,8,0,17,2,5,c); fillb(S,1,7,4,13,5,8,'glasswall'); fillb(S,1,7,4,13,8,9,c); fillb(S,2,6,7,9,9,10,'lampbox')
        for a in (0,7):
            for b in (2,12): fillb(S,a,a+1,b,b+3,0,3,'dark_wool')
        for a in (1,6): S[(a,16,3)]=S[(a,16,4)]='lampbox'; S[(a,0,3)]='red_wool'
        return S
    for i,(x,y,c,t0) in enumerate(((-4.6,-9,'taxi',18.6),(3.3,-14,'taxi',18.3),(-4.4,-22,'blue_wool',17.9),(3.6,-30,'taxi',18.9),(-4.8,-34,'red_wool',18.2),(3.4,-2.5,'white',19.4),(-5,4,'taxi',19.8))):
        drift(w,emit(w,car(c),.26,(-1.04,-2.2,0),near=lambda q:False,nm='car'),(x+1,Y0+y,0),lambda t,i=i,t0=t0:((-.5 if i==6 else .3)*max(0,t-t0),0,(.6 if i in(0,1,5) else .3 if i==6 else 1.15)*max(0,t-t0)**1.8,9*max(0,t-t0)*(1 if i%2 else -1),7*max(0,t-t0),6*max(0,t-t0)),3)
    U={}                                                                 # the other city hangs from the sky (blocks of 2 m)
    for x in range(-26,28):
        for y in range(-50,12): U[(x,y,0)]='asphalt' if abs(x)<5 or y%14<2 else 'pave'; U[(x,y,1)]='terracotta'; U[(x,y,2)]='magma' if nz(x,y,.2,4)>.1 else 'terracotta'
    for sd in (-1,1):
        for col in range(2):
            y=11
            while y>-48:
                d=r.randint(5,7); x0=(5 if sd>0 else -12)+sd*col*9; h=r.randint(5,12)+3*col; block(U,x0,x0+7,y-d,y,h,'R',up=-1,base=-1); y-=d+2
    block(U,-3,5,-41,-33,18,'R',up=-1,base=0); fillb(U,-1,2,-38,-36,-23,-18,'chrome')
    up=emit(w,U,2.0,(-.5,0,0),near=lambda q:False,em=.05,nm='upcity')
    for o in up: o.visible_shadow=False
    drift(w,up,(.5,Y0-6,0),lambda t:(0,0,drop(t)+.25*sin(t*9)*sm(t,19,21)),2)
    clouds(w,58,12,'#f0a0a8',.22,0,Y0-60,90,6)
    for i,(t,x,y) in enumerate(((16.77,-16,-50),(18.51,14,-44),(18.6,-8,-62),(19.4,18,-60),(20.26,-15,-40),(20.36,9,-56),(21.1,16,-38),(21.5,-12,-52))):
        for k in range(2): bolt(t+k*.12,t+k*.12+.09,(x+3*k,Y0+y,drop(t)-20),(x+1.5,Y0+y+4,18),'#ff8a6a',.5,i*3+k)
        flashlamp((x*.6,Y0+y*.4,20),'#ff7a5a',((t-.02,0),(t+.03,9000),(t+.32,0)),3)
    lamp(w,(.5,Y0-24,34),'#ff7a5a',5200,6); lamp(w,(.5,Y1+1,9),'#ffd0b0',420,3); flurry(w,['#8a8a92','#6a6a74','#b8946a'],330,(-9,10,Y0-34,Y1+5,0,14),(0,.1,1.9),.16,.05); flurry(w,['#ff9a4a','#ffd070'],200,(-7,8,Y0-16,Y1+5,.1,8),(.4,.2,1.4),.05,4)

def latveria(w,yc):
    """the dark castle: a giant Doom on his throne, green fire, heroes frozen in ice; camera at +y looking -y"""
    global NC
    r=w.r; W=w.W; NC=yc; Y0=int(yc)
    for x in range(-30,32):
        for y in range(Y0-70,Y0+14):
            W[(x,y,-1)]=('gold' if abs(x)==3 else 'dkcarpet' if abs(x)<3 else 'slatefloor') if y>Y0-23 else 'doomstone'; W[(x,y,-2)]='stone'
    for k in range(5): fillb(W,-10+k,12-k,Y0-40,Y0-20-k*2,k,k+1,'doomstone' if k%2 else 'obsid')
    yt=Y0-37                                                             # throne with tall points
    fillb(W,-6,8,yt-4,yt+4,5,9,'obsid'); fillb(W,-6,8,yt-4,yt-2,9,24,'obsid'); fillb(W,-8,-5,yt-3,yt+5,5,12,'goldtile'); fillb(W,7,10,yt-3,yt+5,5,12,'goldtile')
    for a,h in ((-8,27),(-6,32),(-3,29),(0,37),(1,37),(4,29),(7,32),(9,27)): fillb(W,a,a+1,yt-4,yt-2,9,h,'doomstone'); W[(a,yt-2,h)]='greenlamp'
    def spire(x,y,q,h):
        for a in range(-q,q+1):
            for b in range(-q,q+1):
                if max(abs(a),abs(b))==q:
                    for z in range(0,h): W[(x+a,y+b,z)]='greenlamp' if a==0 and z%6 in(3,4) else 'doomstone' if z%7 else 'obsid'
        for k in range(q*4+4):
            u=max(0,q+1-(k+1)//3); fillb(W,x-u,x+u+1,y-u,y+u+1,h+k,h+k+1,'obsid')
        W[(x,y,h+q*4+4)]='greenlamp'
    for x,y,q,h in ((-20,-46,3,26),(22,-46,3,28),(-13,-58,3,38),(15,-60,3,40),(-27,-30,2,18),(28,-32,2,20)): spire(x,Y0+y,q,h)
    fillb(W,-22,24,Y0-56,Y0-54,0,24,'doomstone'); yb=Y0-54                  # back wall with a round green window behind his head and tall pointed ones
    for a in range(-13,14):
        for b in range(-13,14):
            q=math.hypot(a,b)
            if q<12.6: W[(1+a,yb,26+b)]='obsid' if q>11.4 or abs(q-6.2)<.6 or (q>6 and int((math.degrees(math.atan2(b,a))+360)%45)<6) else 'gwin'; W[(1+a,yb-1,26+b)]='doomstone'
    for x in (-19,-15,17,21):
        for a in range(0,3):
            for z in range(4,17+(a==1)*2): W[(x+a-1,yb,z)]='gwin' if z%5 else 'obsid'
    for x in (-7,8):
        for y in (-4,-11,-18):
            fillb(W,x,x+1,Y0+y,Y0+y+1,0,4,'obsid'); W[(x,Y0+y,4)]='magma'; lamp(w,(x+(1.4 if x<0 else -.4),Y0+y+.6,5.2),'#ffa04a',330,.5)
    emit(w,near=near)
    seat=lambda t:dict(pos=(1.0,yt+2.2,4.0),yaw=180,legL=(-88,-7,0),legR=(-88,7,0),kneL=(86,0,0),kneR=(86,0,0),armL=(-38,16,0),armR=(-38-64*sm(t,23.0,23.6)*(1-sm(t,24.3,24.9)),-10,0),elbL=(-50,0,0),elbR=(-50+44*sm(t,23.0,23.6)*(1-sm(t,24.3,24.9)),0,0),head=(13,0,5*sin(t*.8)),body=(4,0,0))
    giant(w,'doom',8.4,seat,'#7affa8'); lamp(w,(1,yt+9,19),'#6affa0',2600,2); lamp(w,(1,Y0-20,7),'#b0ffd0',900,2)
    for x,y,k in ((-4.6,-8,'panther'),(5.6,-8,'thing'),(-4.6,-15,'thor'),(5.6,-15,'capsam')):  # frozen heroes
        S={}; fillb(S,0,2,0,2,0,3,'glass'); emit(w,S,.86,(x-.86,Y0+y-.86,0),near=lambda q:True,em=.35,nm='icebox'); heroes(w,[(k,x,Y0+y,0,180,lambda t:dict(head=(-6,0,0),body=(0,0,0),armL=(-30,20,0),armR=(-34,-20,0),elbL=(-50,0,0),elbR=(-50,0,0)))]); lamp(w,(x,Y0+y+1.3,1.6),'#a8e8ff',30,.4)
    for x in (-13,15): beam(w.tin+.7,w.tout+.3,(x,Y0-58,44),(x*1.3,Y0-60,150),'#5aff9a',.9,3)
    clouds(w,60,14,'#5a7a86',.10,0,Y0-60,90,9); planet(w,15,2.6,(34,Y0-170,120),'red',3,3,em=.3); flurry(w,['#ffffff','#dcecf4'],420,(-9,10,Y0-22,Y0+7,.1,10),(.5,.2,-1.1),.05,.5)

def collision(w,yc,te,tj,sep):
    """SPACE: two Earths meet at te, break apart and join into one world by tj. The couple's ground splits by sep(t). Camera at +x looking -x"""
    global NC
    r=w.r; NC=yc; Y0=int(yc)
    for sg in (-1,1):                                                    # their piece of home, in two halves
        S={}
        for x in range(-5,6):
            for y in range(0,6):
                d=math.hypot(x,y+.5)+1.3*nz(x*3+sg*9,y*3,.2,7)
                if d<5.2:
                    for z in range(-1-int((5.6-d)*.9+r.random()),0): S[(x,y if sg>0 else -1-y,z)]='meadow' if z==-1 else 'dirt' if z>-3 else 'stone'
                    if d>2.0 and r.random()<.5: S[(x,y if sg>0 else -1-y,0)]=r.choice(['daisy','tall_grass','poppy','tall_grass','cornflower'])
        if sg>0: fillb(S,-3,-2,3,4,0,3,'white'); S[(-3,3,3)]='lantern'
        else:
            for k in range(3): S[(-4,-1-k,0)]='white'; S[(-4,-1-k,1)]='white' if k%2==0 else None
            S={k:v for k,v in S.items() if v}
        obs=emit(w,S,.8,(-.4,0,0),near=lambda q:True,nm='half'); drift(w,obs,(.5,yc,0),lambda t,sg=sg:(0,sg*sep(t),0),1)
        l=lamp(w,(-1.6,yc+sg*2.6,2.6),'#ffc070',24)
    C0=V3((-88,yc,17)); sz=1.5; R=16; kk=lambda t:(43-19*sm(t,w.tin-1.6,te-.45)**1.3) if t<te-.45 else 24-4.2*sm(t,te-.45,te+.1)
    for sg,pal in ((-1,'earth'),(1,'red')):
        for ci,(n,S) in enumerate(planetvox(R,pal,3 if sg>0 else 8,.13,34)):
            obs=emit(w,S,sz,(-sz/2,)*3,near=lambda q:False,em=.06 if sg<0 else .16,nm='chunk'); keep=n.y*sg>-.12; rr=random.Random(ci+sg*50); ax=[rr.uniform(-1,1) for _ in range(3)]; v=n*rr.uniform(26,46)+V3((rr.uniform(4,26),sg*rr.uniform(2,14),rr.uniform(-4,10)))
            def fn(t,n=n,keep=keep,ax=ax,v=v,sg=sg):
                c=V3((0,sg*kk(min(t,te)),0)); u=max(0,t-te)
                if u==0: return (*c,0,0,0)
                if keep: k=(1-math.exp(-u*5))*(1-sm(t,te+.9,tj)); m=sm(t,te+.5,tj); p=c.lerp(V3((0,0,0)),m)+n*17*k; a=50*k; return (*p,ax[0]*a,ax[1]*a,ax[2]*a)
                p=c+v*(1-math.exp(-u*2.2))+v*.35*u; return (*p,ax[0]*26*u,ax[1]*26*u,ax[2]*20*u)
            for o in obs: o.visible_shadow=False
            drift(w,obs,C0,fn,2)
    o=cubes([((x,y,z),(1,1,1)) for x in range(-6,7) for y in range(-3,4) for z in range(-9,10) if (x/6.4)**2+(y/3.6)**2+(z/6.6)**2<1],plainmat('core','#ffb860',9,fog=False),None,'core'); o.location=C0; o.visible_shadow=False; show(o,te-.62,te+.8)
    for t,s_ in ((te-.62,.05),(te-.3,.9),(te,1.7),(te+.12,2.9),(te+.4,1.1),(te+.8,.02)): o.scale=(s_*1.25,s_*1.1,s_*1.25); o.keyframe_insert('scale',frame=t*FPS)
    for j,(c,dt,R2,tl) in enumerate((('#fff0c0',0,150,0),('#ff9a5a',.12,120,20))):          # rings of light race outwards
        o=cubes([((0,cos(a*tau/220)*(1+.012*(a%3)),sin(a*tau/220)*(1+.012*(a%3))),(.012,.026,.026)) for a in range(220)],plainmat('ring'+c,c,9,fog=False),None,'ring'); o.location=C0; o.rotation_euler=(0,rad(tl-8),rad(12)); o.visible_shadow=False; show(o,te+dt,te+dt+1.9)
        for q in range(13): u=q/12; s_=8+R2*(1-(1-u)**2.2); o.scale=(s_*(1-u*.7),s_,s_); o.keyframe_insert('scale',frame=(te+dt+u*1.9)*FPS)
    burst(te,tuple(C0+V3((16,0,0))),['#ffd070','#ff8a4a','#ffffff','#8ac8ff'],420,78,1.5,0,2.6,5,3)
    flashlamp((-14,yc,9),'#ffb868',((te-.7,0),(te-.1,1500),(te+.05,9500),(te+.5,3600),(te+1.6,500),(w.tout+.3,0)),3)
    skypic(w,'neb_violet.png',(-330,yc-20,30),640,(0,yc,0),1.0,40); skypic(w,'galaxy.png',(-260,yc-62,96),150,(0,yc,0),2.0,30); stars(w,800,(0,yc,0),150,280,.9,9)
    for i in range(18):
        S={}; n=r.randint(1,3); [S.__setitem__((a,b,c),r.choice(['stone','cobble','dirt','grass'])) for a in range(n+1) for b in range(n) for c in range(n)]; y=(-1 if i%2 else 1)*r.uniform(6.5,24)
        drift(w,emit(w,S,r.uniform(.35,.9),(0,0,0),near=lambda q:False,nm='rock'),(r.uniform(-34,-3),yc+y,r.uniform(-9,14)),lambda t,i=i:(.0+3.0*(1-math.exp(-max(0,t-te)*2)),.3*sin(t*.5+i)+(1 if i%2==0 else -1)*2.2*(1-math.exp(-max(0,t-te)*2)),.4*sin(t*.7+i),14*t+i*20,11*t,8*t))

def battleworld(w,yc):
    """SPACE: a new world made of pieces of every old one, a Doom statue, rocks in rings and the galaxy; camera at +x looking -x, pulling back"""
    global NC
    r=w.r; W=w.W; NC=yc; Y0=int(yc); cx=-16; H={}
    sd=[(-2,0,'meadow'),(-13,-13,'snow'),(-12,14,'sand'),(6,-9,'autumn'),(5,9,'cherry'),(-33,-10,'doom'),(-33,14,'doom'),(-24,-34,'autumn'),(-26,36,'city'),(-46,-26,'city'),(-48,28,'snow'),(8,-15,'autumn'),(8,16,'cherry')]
    for x in range(-64,24):
        for y in range(Y0-52,Y0+54):
            q=math.hypot((x-cx)*1.0,(y-Y0)*.86); 
            if q>41+3*nz(x,y,.12,4): continue
            k=min(sd,key=lambda s:math.hypot(x-s[0]+3*nz(x,y,.1,8),(y-Y0)-s[1]+3*nz(x,y,.1,9)))[2]; h=-int((max(0,q-14)/9.5)**2); H[(x,y)]=(h,k)
            top={'meadow':'meadow','snow':'packed_snow','sand':'sand','doom':'doomstone','autumn':'litter','city':'pave','cherry':'meadow'}[k]; und={'snow':'ice','sand':'terracotta','doom':'obsid','city':'stone'}.get(k,'dirt')
            for z in range(h-3-int(max(0,41-q)*.35),h): W[(x,y,z)]=top if z==h-1 else und if z>h-4 else 'magma' if z<h-7 and r.random()<.3 else 'stone'
            if abs(y-Y0)<=1 and -23<x<4 and h==0: W[(x,y,-1)]='marble' if (x+y)%2 else 'marbleb'; continue
            if k in('meadow','cherry') and r.random()<(.55 if abs(y-Y0)<9 else .3): W[(x,y,h)]=r.choice(['lavender','lavender','tulip','daisy','tall_grass','poppy','cornflower'])
    def spot(k,n,f,mind=5,near_=0):
        L=[p for p,v in H.items() if v[1]==k and math.hypot(p[0]-.5,p[1]-Y0)>8 and abs(p[1]-Y0)>7 and not(p[0]>2 and abs(p[1]-Y0)<9)]; r.shuffle(L); got=[]
        for p in L:
            if len(got)>=n: break
            if all(math.hypot(p[0]-g[0],p[1]-g[1])>mind for g in got): got.append(p); f(p[0],p[1],H[p][0])
    spot('snow',9,lambda x,y,z:tree(W,x,y,z,'spruce',r.randint(6,9),r,True)); spot('sand',6,lambda x,y,z:palm(W,x,y,z,r.randint(5,8),0,1)); spot('autumn',9,lambda x,y,z:treeas(W,x,y,z,r.choice(['maple_leaves','gold_leaves']),'oak_log',7,r),6); spot('cherry',4,lambda x,y,z:tree(W,x,y,z,'cherry',6,r),7)
    def tw(x,y,z):
        h=r.randint(9,20); b=r.choice(['tower1','tower2','glasswall'])
        for a in range(5):
            for c in range(5):
                if a in(0,4) or c in(0,4): fillb(W,x+a,x+a+1,y+c,y+c+1,z-2,z+h,b); 
                W[(x+a,y+c,z+h)]='stone'
        for _ in range(16): a,c=r.choice([(4,r.randint(0,4)),(r.randint(0,4),4)]); W[(x+a,y+c,z+r.randint(1,h-1))]='tower1lit'
    spot('city',8,tw,7)
    for x in (-3,-9,-15,-21):
        for s_ in (-1,1): fillb(W,x,x+1,Y0+3*s_,Y0+3*s_+1,0,2,'marble'); W[(x,Y0+3*s_,2)]='lantern'; lamp(w,(x+.5,yc+3*s_-.8*s_,2.6),'#ffc070',60)
    fillb(W,-37,-25,Y0-6,Y0+7,-6,5,'obsid'); fillb(W,-36,-26,Y0-5,Y0+6,5,7,'goldtile')
    for y in (-15,-11,12,16): 
        fillb(W,-37,-34,Y0+y,Y0+y+3,-6,20-abs(y)//2,'doomstone'); W[(-36,Y0+y+1,20-abs(y)//2)]='greenlamp'; W[(-34,Y0+y+1,9)]=W[(-34,Y0+y+1,14)]='greenlamp'
    emit(w,near=near)
    P=giant(w,'doom',12.5,lambda t:dict(pos=(-31,yc+.5,7),yaw=90,armL=(-12,96,0),armR=(4,-16,0),elbL=(-30,0,0),elbR=(-34,0,0),head=(10,0,-8+3*sin(t)),body=(-2,0,0)),'#7affa8')
    held(P,'elbL',planetvox(6,'earth',4,.2)[0][1],.040,(0,-.02,-.62),(20,0,0),w.tin+.7,99,em=.25,nm='orb')          # he holds the world in his hand; lamp(w,(-20,yc+.5,20),'#7affb0',5000,3); lamp(w,(-12,yc,9),'#ffe0c0',900,3)
    skypic(w,'neb_violet.png',(-330,yc+30,20),700,(0,yc,0),1.0,120); skypic(w,'galaxy.png',(-250,yc+18,122),230,(0,yc,0),2.1,8); stars(w,800,(0,yc,0),150,280,.9,12)
    it=[]                                                                # rings of rock around the new world
    for _ in range(620): a=r.uniform(0,tau); q=r.gauss(66,5); s_=r.uniform(.5,1.9); it.append(((q*cos(a),q*sin(a),r.gauss(0,1.0)),(s_,s_*r.uniform(.7,1.2),s_)))
    o=cubes(it,plainmat('ringrock','#b8a8c8',.12),w,'ringrock'); o.visible_shadow=False; drift(w,[o],(cx,yc,-6),lambda t:(0,0,0,12,-14,5*t),4)
    planet(w,8,1.1,(-120,yc-46,48),'ice',9,8,em=.2,f=.3); planet(w,6,1.0,(-105,yc+44,14),'gold',5,-8,em=.2,f=.3)
def escape_ship(t0,t1,a,b):
    """the little ship that falls through the sky with a burning tail"""
    S={}; fillb(S,-4,5,-2,3,-1,2,'chrome'); fillb(S,-2,3,-1,2,2,3,'glasswall'); fillb(S,5,7,-1,2,0,1,'red_wool'); fillb(S,-6,-4,-2,3,0,1,'gold'); d=(V3(b)-V3(a)).normalized(); rot=d.to_track_quat('X','Z').to_euler()
    for o in tomesh(facegen(S,.5,(-.25,)*3,em=.4),'pod',.5,(-.25,)*3):
        o.rotation_euler=rot; show(o,t0,t1)
        for t,p in ((t0,a),(t1,b)): o.location=p; o.keyframe_insert('location',frame=t*FPS)
    r=random.Random(4)
    for k,(c,n,sp) in enumerate((('#fff0a0',26,.5),('#ff9a3a',46,1.0),('#ff5a2a',46,1.5))):
        o=cubes([((-(2.6+(i/n)**1.2*(9+9*k)),r.gauss(0,sp*.45),r.gauss(0,sp*.45)),((1.0-.6*i/n),)*3) for i in range(n)],plainmat('tail'+c,c,8,fog=False),None,'tail'); o.rotation_euler=rot; o.visible_shadow=False; show(o,t0,t1)
        for t,p in ((t0,a),(t1,b)): o.location=p; o.keyframe_insert('location',frame=t*FPS)
