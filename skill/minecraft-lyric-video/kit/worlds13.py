# ================= sixth set, made for Rabba (part 2: eyes, stars, day and moon). Load after worlds12.py =================
def lidshape(rw,rh): return {(x,z) for x in range(-rw,rw+1) for z in range(-rh,rh+1) if abs(z)<=rh*(1-(abs(x)/rw)**2.0)**.72*(1 if z>0 else .86)}
def bigeye(w,c,look,blink,s_=.25,rw=22,rh=13,seed=0):
    """a huge window in the shape of an eye that looks around and blinks. c = middle. Looks to +y"""
    A=lidshape(rw,rh); S={}; E={}
    for x in range(-27,27):
        for z in range(-18,18):
            if (x,z) in A: E[(x,-5,z)]='eyew'; continue
            d=min(math.hypot(x-a,z-b) for a,b in A if abs(a-x)<5 and abs(b-z)<5) if any((x+a,z+b) in A for a in range(-4,5) for b in range(-4,5)) else 9
            b='brass' if d<1.6 else 'rosecarv' if d<3 else 'rosegold' if d<4.3 else 'nightcarv' if (x+z)%7==0 else 'nightst'
            for y in range(-3,1+(d<3)+(d<1.6)): S[(x,y,z)]=b
    for i in range(-5,6):                                                      # lashes
        x0=i*3.6; z0=rh*(1-(abs(x0)/rw)**2)**.72
        for k in range(1,6): S[(int(round(x0+i*.22*k)),2,int(round(z0+1.5+k)))]=S[(int(round(x0+i*.22*k)),1,int(round(z0+1.5+k)))]='brass' if k<5 else 'tealg'
    emit(w,S,s_,tuple(V3(c)-V3((s_/2,s_/2,s_/2))),near=nof,nm='eyeframe'); emit(w,E,s_,tuple(V3(c)-V3((s_/2,s_/2,s_/2))),near=nof,nm='eyeball')
    I={}
    for a,b in cellround(9):
        d=math.hypot(a,b); an=(math.atan2(b,a)+pi)/tau; I[(a,-4,b)]='shadow' if d<3.7 else 'teald' if d>8 else 'tealg' if int(an*20)%2 else 'teald' if d>6 else 'crym'
    for a,b in ((-3,2),(-2,2),(-3,3),(-2,3),(-4,3),(-3,4),(-2,4),(-4,2)): I[(a,-3,b)]='shine'
    I[(3,-3,-3)]=I[(4,-3,-3)]='shine'
    L_1={(x,-2,z):('rosegold' if (x+z)%5 else 'rosecarv') for x,z in A if z>=0}; L_2={(x,-2,z):('rosegold' if (x+z)%5 else 'rosecarv') for x,z in A if z<0}
    o=noshadow(emit(w,I,s_,(-s_/2,)*3,near=lambda q:True,nm='iris')); u=noshadow(emit(w,L_1,s_,(-s_/2,)*3,near=lambda q:True,nm='lidu')); l=noshadow(emit(w,L_2,s_,(-s_/2,)*3,near=lambda q:True,nm='lidl'))
    for f in range(int(w.tin*FPS)-1,int(min(w.tout,DUR)*FPS)+2):
        t=f/FPS; lx,lz=look(t); b=blink(t)
        for q in o: q.location=V3(c)+V3((lx,0,lz)); q.keyframe_insert('location',frame=f)
        for q,sg in [(q,1) for q in u]+[(q,-1) for q in l]: q.location=V3(c)+V3((0,-.0,sg*rh*s_*(1-b)*1.0)); q.scale=(1,1,max(.02,b)); q.keyframe_insert('location',frame=f); q.keyframe_insert('scale',frame=f)
def telescopeS():
    S={}
    for k in range(34):
        R=2.2 if k<12 else 2.8 if k<24 else 3.5
        for a,b in cellround(R): S[(a,-int(k*.72)+8,16+int(k*.62)+b)]='brass' if k in(0,1,11,12,23,24,32,33) else 'teald' if k<24 else 'rosecarv'
    for a,b in cellround(2.4): S[(a,-int(34*.72)+8,16+int(34*.62)+b)]='tealg'
    for i in range(3):
        an=i/3*tau+.5
        for k in range(18): S[(int(cos(an)*(9-k*.5)),int(sin(an)*(9-k*.5)),k)]='mahog'
    return S
def startower(w,yc,ey):
    """round observatory; ey = height of the two window eyes"""
    global NC
    r=w.r; NC=yc; Y0=int(yc); YY=2*Y0; S={}; yw=Y0-17
    def fl(x,y):
        d=math.hypot(x-1,y-YY); a=math.atan2(y-YY,x-1)
        if d<3.2: return 'tilstar'
        if d<14: return 'rosecarv' if d<4.4 or 12.8<d else 'brass' if abs(sin(a*4))*13<(13-d)*.62 else 'nightfl' if d<8 or d>9.2 else 'teald'
        return 'nightfl' if (x//3+y//3)%2 else 'tilstar' if (x//3)%3==0 and (y//3)%3==0 else 'nightcarv'
    paving(w,-15,16,Y0-17,Y0+13,fl)
    for x in range(-31,34):                                                    # end wall round the eyes
        for z in range(0,66):
            X,Z=x*.5+.25,z*.5+.25
            if -13.2<X-PX<13.0 and ey-4.3<Z<ey+4.3: continue
            d=math.hypot(X-PX,Z-ey)
            S[(x,yw*2-1,z)]='nightjalil' if (z//4)%3==1 and (x//3)%4==1 else 'rosecarv' if z%12==0 or (x-1)%12==0 else 'nightcarv' if (x+z)%9==0 else 'nightst'
    for sd in (-1,1):
        for tier in (0,1,2): arcade(S,side(-28 if sd<0 else 30,YY-34,'+x' if sd<0 else '-x',tier*15),7,NIGHT,12,9)
        for y in range(YY-34,YY+26):
            for z in range(0,46):
                k=z%15; b='rosecarv' if k==0 or k==14 else 'brass' if k%5==0 else ('wmust','wteal','wrose','coralb','wcream','teald','wviol')[(y*7+z//5*3+(y//3))%7] if y%9 not in(0,1) else 'mahog'
                S[(-33 if sd<0 else 34,y,z)]=b                                    # book shelves up to the roof
    for y in range(YY-32,YY+20,12):                                             # ribs of the dome with little lamps
        for i in range(80):
            a=i/79*pi; px,pz=int(round(1+31*cos(a))),int(round(44+22*sin(a))); S[(px,y,pz)]=S[(px,y+1,pz)]='rosecarv' if i%8 else 'lampbox'
    chandelier(w,S,1,YY-16,40,6,'brass',10,4)
    emit(w,S,.5,(0,0,0),near=nof,nm='tower')
    T0=w.tin; look=lambda t:(1.5*(sm(t,T0+.5,T0+.75)-2*sm(t,T0+.95,T0+1.25)+sm(t,T0+1.6,T0+1.85)),-.75*sm(t,T0+1.55,T0+1.8)-.1); bl=lambda t:max(0,1-abs(t-T0-1.42)/.10)
    for sg in (-1,1): bigeye(w,(PX+sg*6.75,yw,ey),look,bl)
    halo(w,[(V3((PX+sg*6.75,yw+.7,ey)),15) for sg in(-1,1)],'#60ffe8',.28,1.6,.1,near_=6); [lamp(w,(PX+sg*6,yw+4,ey),'#8ff8ec',900,1) for sg in(-1,1)]
    for x,y,rz in ((-4.6,-3.4,-16),(5.0,-4.2,18),(-8.6,1.6,-52)): prop(w,telescopeS(),.11,(PX+x,Y0+y,0),rz)
    G={}                                                                       # globe on a stand
    for a in range(-6,7):
        for b in range(-6,7):
            for c in range(-6,7):
                d=math.sqrt(a*a+b*b+c*c)
                if 4.9<d<6.2: G[(a,b,c+13)]='tealg' if nz(a+c,b,.25,3)>0 else 'rosegold'
    for k in range(8): [G.__setitem__((a,b,k),'mahog' if k%7 else 'brass') for a,b in cellround(4 if k<1 else 1.2)]
    prop(w,G,.13,(PX+7.4,Y0-.4,0),20)
    for i in range(7):                                                          # books in piles
        a=r.uniform(0,tau); P_={}
        for k in range(r.randint(3,7)): q=r.randint(-1,1); [P_.__setitem__((x+q,y,k),('wmust','wteal','wrose','coralb','teald')[(k+i)%5] if y<3 else 'wcream') for x in range(-4,5) for y in range(-3,4)]
        prop(w,P_,.10,(PX+(-1 if i%2 else 1)*r.uniform(5.5,9.5),Y0-r.uniform(1,12),0),r.uniform(0,180))
    for i,(R,z,s_,pal,v) in enumerate(((8.6,4.2,.17,'earth',34),(10.5,16.5,.24,'earth',-24),(8.4,18.4,.16,'earth',40))):     # brass planets turn round the room
        q=noshadow(emit(w,{k:('brass' if (k[2]%3) else 'rosegold') if i==0 else ('coralb' if k[2]%3 else 'lemonb') if i==1 else ('tealg' if k[2]%3 else 'eyew') for k in planetvox(5,pal,i)[0][1]},s_,(-s_/2,)*3,near=nof,nm='orrery')); drift(w,q,(0,0,0),lambda t,R=R,z=z,v=v,i=i:(PX+R*cos(rad(v*t+i*130)),Y0-5+R*.8*sin(rad(v*t+i*130)),z,0,20,60*t),2)
    for i,(x,y,z,s_) in enumerate(((-5,-9,18.5,.16),(5.6,-9,17.6,.15),(-9,-6,13,.14),(9.4,-7,14,.15),(-3.2,-13,16.6,.13),(3.8,-13,18,.14))):
        q=noshadow(emit(w,starS(6,('lampbox','sunh','brass'),1),s_,(-s_/2,)*3,near=lambda q:True,nm='hstar')); drift(w,q,(PX+x,Y0+y,z),lambda t,i=i:(0,0,.12*sin(t*2+i),0,0,50*sin(t*1.4+i)),2); cubes([((PX+x,Y0+y,z+6*s_+(28-z)/2),(.03,.03,28-z))],plainmat('wire','#2a2030'),w,'cord'); halo(w,[(V3((PX+x,Y0+y+.6,z)),2.6)],'#ffd080',.6)
    orbs(w,('#8ff8ec','#ffd0b0'),110,(-10,11,Y0-15,Y0+7,.6,17),.06,.9,.25,8,.5,71); fall(w,('#ffd080','#ffb8a0','#8ff8ec'),220,(-9,10,Y0-14,Y0+7,0,18),(.05,.1,-.5),.09,.5,1.4,'box',2.2,72,1.2); lamp(w,(PX,Y0-4,9),'#ffc8a0',700,1.5)
def couplecopy(p,n,t0,t1,k=[None]):
    """a true mirror picture of the two, seen in a mirror at p that faces n"""
    if k[0] is None:
        k[0]=bpy.data.collections.new('couple')
        for P in (boy,girl): [k[0].objects.link(o) for o in [P.root,*P.root.children_recursive] if o.name not in k[0].objects]
    e=link(bpy.data.objects.new('mirrored',None)); e.instance_type='COLLECTION'; e.instance_collection=k[0]; n=V3(n).normalized(); R=Matrix.Identity(4)
    for i in range(3):
        for j in range(3): R[i][j]-=2*n[i]*n[j]
    c=V3((PX,p[3]+6.2,0)); q=V3(p[:3]); d=(q-c); d.z=0; d.normalize(); th=math.atan2(d.x,-d.y); e.matrix_world=Matrix.Translation(q+d*p[4])@Matrix.Rotation(th,4,'Z')@Matrix.Diagonal((-1,1,1,1))@Matrix.Translation(-V3((PX,p[3],0))); show(e,t0,t1); return e
def mirrorhall(w,yc,opens):
    """five tall mirrors round the two. opens: second when each door turns (middle, left, right, far left, far right)"""
    r=w.r; Y0=yc; R=5.6; s_=.25
    def fl(x,y): d=math.hypot(x-1,y-2*yc); a=math.atan2(y-2*yc,x-1); return 'tilstar' if d<2.6 else 'rosegold' if abs(sin(a*2.5+.0))*10>d else 'nightfl' if d<10 else 'rosecarv' if d<11.4 else 'nightfl'
    paving(w,-8,9,int(yc)-8,int(yc)+12,fl)
    for i,(an,t0) in enumerate(zip((0,-38,38,-76,76),opens)):
        n=V3((sin(rad(an)),cos(rad(an)),0)); p=V3((PX,yc,0))-n*R; p.x=PX-n.x*R; S={}; rz=180-an
        for x in range(-9,9):
            for z in range(0,44):
                X=x+.5; hole=abs(X)<5.6 and z>1 and z<17+math.sqrt(max(0,31-X*X)); e=not hole and abs(X)<7.2 and z<19.4+math.sqrt(max(0,52-X*X))
                if hole: continue
                b='brass' if e and (abs(X)<6.4 and z<18.2+math.sqrt(max(0,42-X*X))) else 'rosecarv' if e else 'lampbox' if z in(30,31) and abs(X)<1 else 'rosecarv' if z%14==13 else 'teald' if (x+z)%6 else 'tealg'
                for y in range(0,2+(1 if e else 0)): S[(x,-y,z)]=b
        obs=tomesh(facegen(S,s_,(0,0,0),nof),'mwall',s_,(0,0,0))
        for o in obs: o.location=p; o.rotation_euler=(0,0,rad(rz)); show(o,w.tin,w.tout+.75)
        D={}                                                                   # the door: a painted eye
        for x in range(-6,6):
            for z in range(2,23):
                X=x+.5
                if abs(X)<5.6 and z<17+math.sqrt(max(0,31-X*X)): d=math.hypot(X,z-12); D[(x,0,z)]='shadow' if d<2.6 else 'tealg' if d<4.6 else 'teald' if d<5.4 else 'rosegold' if (x+z)%4 else 'rosecarv'
        dr=tomesh(facegen(D,s_,(0,-s_/2,0),lambda q:True),'mdoor',s_,(0,-s_/2,0))
        for o in dr:
            show(o,w.tin,t0+.30)
            for q in range(0,11): u=q/10; o.location=p; o.rotation_euler=(0,0,rad(rz+270*u*u*(3-2*u))); o.scale=(1,1,1); [o.keyframe_insert(k_,frame=(t0+.28*u)*FPS) for k_ in('location','rotation_euler')]
        couplecopy((p.x,p.y,0,yc,(5.5,.9,.9,.7,.7)[i]),n,t0+.02,w.tout+.04)
        for o in obs:                                                          # on the big hit every mirror flies away
            for q in range(0,12): u=q/11; o.location=p-n*(26*u*u)+V3((0,0,-9*u*u)); o.rotation_euler=(rad(0),rad(60*u*u*(1 if i%2 else -1)),rad(rz)); [o.keyframe_insert(k_,frame=(w.tout+.70*u)*FPS) for k_ in('location','rotation_euler')]
        halo(w,[(p+n*.6+V3((0,0,7.7)),1.8)],'#ffd0a0',.6)
    stars(w,260,(PX,yc,4),24,60,.16,14,3); lamp(w,(PX,yc+2,6.4),'#ffe0c8',500,1); lamp(w,(PX,yc-9,5),'#8ff8ec',300,1)
    orbs(w,('#8ff8ec','#ffd0b0'),60,(-4,5,yc-4,yc+5,.4,8),.05,.8,.3,8,.5,81)
def twinstar(loc,size,t0,t1,c,rz=180,seed=0,face=True):
    """a star that jumps out and shines. Fixed in the world, not part of a set"""
    S=starS(9,('lemonb','sunf','sunc'),2)
    if face:
        for sg in (-1,1): [S.__setitem__((sg*3+a,-3,b),'navy_wool') for a in(0,) for b in(0,1,2)]; S[(sg*5,-3,-1)]='cryc'
        for a,b in ((-2,-2),(-1,-3),(0,-3),(1,-3),(2,-2)): S[(a,-3,b)]='navy_wool'
    obs=tomesh(facegen(S,size,(-size/2,)*3,lambda q:True,.55),'twin',size,(-size/2,)*3)
    for o in obs:
        o.visible_shadow=False; show(o,t0-.05,t1); o.location=loc
        for f in range(int(t0*FPS)-2,int(min(t1,DUR)*FPS)+2):
            u=max(0,f/FPS-t0); e=1-math.exp(-u*7)*cos(u*13) if u>0 else .001; o.scale=(max(.001,e*(1+.05*sin(f/FPS*5+seed))),)*3; o.rotation_euler=(0,rad(8*sin(f/FPS*2.2+seed)),rad(rz)); [o.keyframe_insert(q,frame=f) for q in('scale','rotation_euler')]
    burst(t0,loc,[c,'#fff6c8','#ffffff'],70,7,.22,.6,1.1,2.6,int(t0*7)); return obs
def dotline(w,P,t0,dt,c='#bfe0ff',s_=.12,gap=.55):
    """a line of light dots that draws itself through the points"""
    it=[]; 
    for a,b in zip(P,P[1:]):
        a,b=V3(a),V3(b); n=max(1,int((b-a).length/gap)); it+=[(tuple(a.lerp(b,i/n)),(s_,)*3) for i in range(n)]
    n=len(it); k=max(1,n//8)
    for j in range(0,n,k): o=cubes(it[j:j+k],plainmat('dots'+c,c,3.2,fog=False),None,'dots'); o.visible_shadow=False; show(o,t0+dt*j/n,w.tout)
    halo(w,[(V3(p),1.5) for p in P],c,.8,t0=t0,near_=2)
def stargarden(w,yc,A,B,tA,tB):
    global NC
    r=w.r; NC=yc; Y0=int(yc); YY=2*Y0; S={}
    H=isl(S,1,YY,0,17,'nightfl','cryv',.12,1,1,.9,4)
    for a,b in H:
        d=math.hypot(a-1,b-YY); an=math.atan2(b-YY,a-1); S[(a,b,-1)]='tilstar' if d<3 else 'rosegold' if d<4 or 12<d<13.2 else 'brass' if abs(sin(an*2.5))*12<(12-d)*.6 else 'nightfl' if d<12 else ('lawnb' if nz(a,b,.2,3)>.1 else 'cryv' if (a+b)%3 else 'nightcarv')
        if d>13.4 and r.random()<.22: S[(a,b,0)]=r.choice(('wist1','blos3','sunh','blos1','hedge'))
    for y in range(YY-86,YY-14):                                                # crystal bridge to the far gate
        for x in range(-3,6): S[(x,y,-1)]='cryb' if (y//3)%2 else 'cryv'
        for x in (-4,6): S[(x,y,-1)]='rosecarv'; S[(x,y,0)]='rosegold' if y%6 else 'lampbox'; (S.__setitem__((x,y,1),'lampbox') if y%6==0 else None)
    isl(S,1,YY-96,0,15,'tilstar','cryv',.12,1,1,1.2,5); chhatri(S,1,YY-96,0,8,16,NIGHT,'rosegold'); [tower(S,1+sg*13,YY-98,0,3,24,NIGHT) for sg in(-1,1)]
    for i,(a,b,c,n) in enumerate(((-30,-24,-10,8),(32,-34,-6,9),(-40,-70,8,9),(44,-80,14,10),(-20,16,-22,6),(26,12,-26,7))):     # small worlds with a home on each
        x,y=1+a,YY+b
        for u,v in cellround(n): 
            q=math.hypot(u,v); dep=int(math.sqrt(max(0,n*n-q*q))*1.0)
            for z in range(-dep,1): 
                if z==0 or z<-dep+2 or q>n-1.5: S[(x+u,y+v,c+z)]=('lawnb' if z==0 else ('coralb','lemonb','tealg','wist1')[i%4] if (z//2)%2 else ('rosegold','sunc','teald','wist2')[i%4])
        chhatri(S,x,y,c+1,3,6,(NIGHT,MARB,WHC)[i%3]); oldtree(S,x+(n-3)*(1 if a<0 else -1),y+2,c+1,9,5,'mahog',('blos1','blos3','wist1') if i%2 else ('sunh','lemonb','mari'),r,3)
    for sd in (-1,1): crystals(S,1+sd*13,YY-7,9,6,r,('cryv','cryb')); 
    emit(w,S,.5,(0,0,0),near=nof,nm='garden')
    fl_=[((PX+sx*x,yc+y,z),s_,c,w.tin+d,1.0) for sx in(-1,1) for x,y,z,s_,c,d in ((3.2,-1.6,1.3,.12,'gold',.2),(4.8,-4.4,1.9,.16,'violet',.3),(3.7,-6.6,1.5,.13,'pink',.42),(6.0,-1.0,2.2,.17,'blue',.36),(4.4,2.2,.9,.10,'white',.28))]; blooms(w,fl_,38); stems(w,fl_,0)
    twinstar(A,.30,tA,w.tout,'#ffe070',180,1); twinstar(B,.30,tB,w.tout,'#ffe070',180,2)
    halo(w,[(V3(A)+V3((0,-.9,0)),13)],'#ffd060',.75,1.6,.12,t0=tA,near_=2); halo(w,[(V3(B)+V3((0,-.9,0)),13)],'#ffd060',.75,1.6,.12,t0=tB,near_=2); lamp(w,tuple(V3(A)+V3((1,4,-2))),'#ffd890',900,1); lamp(w,tuple(V3(B)+V3((-1,4,-2))),'#ffd890',900,1)
    q=yc-30; dotline(w,[(PX-13,q,26),(PX-8,q,31),(PX-2.6,q,28.4),(PX,q,24.6),(PX+2.6,q,28.4),(PX+8,q,31),(PX+13,q,26),(PX+8,q,18),(PX,q,12.6),(PX-8,q,18),(PX-13,q,26)],w.tin+.35,1.1,'#a8dcff',.26,.9)
    planet(w,11,.7,(PX-34,yc-66,30),'earth',3,14); planet(w,8,.55,(PX+36,yc-58,12),'earth',6,-18)
    for c,R,H_,t0,k in (('#ffd060',2.0,4.4,w.tin+.1,1),('#80e8ff',2.6,5,w.tin+.4,2)): comet(w,c,100,R,H_,2.0,(PX,yc,0),t0,w.tout,.62,.06,k)
    stars(w,620,(0,yc,0),150,230,.85,9,3.4); skypic(w,'neb_violet.png',(-70,yc-150,70),130,(0,yc,0),1.1); skypic(w,'galaxy.png',(56,yc-150,88),74,(0,yc,0),1.5); skypic(w,'neb_violet.png',(60,yc-140,-30),110,(0,yc,0),.8)
    shootstars(w,[(w.tin+.3,(40,yc-110,80),(-6,yc-110,46),.5),(w.tin+.9,(-50,yc-110,84),(-10,yc-110,50),.5),(w.tin+1.3,(54,yc-110,66),(10,yc-110,36),.5)])
    orbs(w,('#ffe9a0','#a8dcff','#e0b0ff'),130,(-11,12,yc-22,yc+7,-3,14),.07,1.0,.3,8,.5,91); fall(w,('#e0b0ff','#ffd8f0','#a8dcff'),260,(-10,11,yc-18,yc+7,-3,14),(.2,.2,-.7),.17,.6,2.2,'flower',.7,92,1.4)
# ----------------------------------------------------------------- 10. bright hill town by the sea
def seahouse(S,P,W,H,r,dep=9,dm=None,lit='daywin'):
    B=lambda u,d,z,b:S.__setitem__(P(u,d,z),b); w1=r.choice(('whst','whst','whst','whst','coralb','lemonb','skyb')) if dm is None else 'whst'; dc=('bluedome','bluedoor','bluedome','cordome')[r.randrange(4)]
    for z in range(H):
        for u in range(W): B(u,-1,z,'whcarv' if z==H-1 else w1)
        for d in range(-dep,-1): B(0,d,z,w1); B(W-1,d,z,w1)
    for u in range(W):
        for d in range(-dep,0): B(u,d,H,'whpave')
        for d in (-1,-dep): B(u,d,H+1,'whst'); (B(u,d,H+2,'whst') if u%3 else None)
    for d in range(-dep,0): B(0,d,H+1,'whst'); B(W-1,d,H+1,'whst')
    m=r.randint(2,W-6)                                                          # arched door with a small awning and steps
    for z in range(6):
        for u in range(3): 
            if z<5 or u==1: B(m+u,-1,z,dc if z<4 else 'whjalil')
    for u in range(-1,4): B(m+u,0,6,'coralb' if u%2 else 'sailw'); B(m+u,1,5,'coralb' if u%2 else 'sailw')
    for u in range(2,W-3,5):
        for z0 in range(2,H-4,6):
            if z0<7 and abs(u-m)<5: continue
            for a in range(2):
                for z in range(3): B(u+a,-1,z0+z,lit)
                B(u+a,0,z0-1,'whst'); B(u+a,0,z0,r.choice(('bougp','bougl','hedge','coralb')))
            for z in range(3): B(u-1,0,z0+z,'shutb'); B(u+2,0,z0+z,'shutb')
    if r.random()<.75:                                                         # bougainvillea hangs down the wall
        u0=r.choice((0,W-3)); 
        for u in range(u0-1,u0+4):
            for z in range(H+2,H-r.randint(3,9),-1): B(u,0,z,r.choice(('bougp','bougp','bougl','hedge')))
        for u in range(u0-1,u0+4): B(u,-1,H+2,'bougp'); B(u,1,H+1,'bougl')
    if dm is not False and (dm or r.random()<.42):
        c=P(W//2,-dep//2-0,H+1); R=min(5,W//2-2,dep//2)
        for k in range(3): [S.__setitem__((c[0]+a,c[1]+b,c[2]+k),'whst') for a,b in cellround(R) if math.hypot(a,b)>R-1.3]
        dome(S,c[0],c[1],c[2]+3,R,dc if dc!='bluedoor' else 'bluedome','gilt')
def boatS(c='coralb'):
    S={}
    for z in range(4):
        L=11+z
        for y in range(-L,L+1):
            q=int((3+z*.7)*math.sqrt(max(0,1-(abs(y)/(L+.6))**2.4)))
            for x in range(-q,q+1):
                if abs(x)==q or z==0: S[(x,y,z)]=c if z<3 else 'sailw'
                elif z==1: S[(x,y,z)]='mahog'
    for k in range(26): S[(0,1,k)]='mahog'
    for k in range(20):
        for y in range(2,2+int((20-k)*.62)): S[(0,y,5+k)]='sailw' if (k//3)%3 else 'skyb'
        for y in range(0,-int((20-k)*.42),-1): S[(0,y,5+k)]='sailw'
    return S
def namesign(w,loc,s_=.075,text=MARK):
    """carved name board of the shop: looks to +y"""
    W_=wwidth(text)+8; S={}
    for a in range(W_):
        for b in range(13): e=a in(0,W_-1) or b in(0,12); [S.__setitem__((a-W_//2,y,b),'whcarv' if e else 'bluedome') for y in ((0,1,-1) if e else (0,1))]
    q=4-W_//2
    for ch in text:
        g=F[ch]
        for a in range(len(g[0])):
            for b in range(7):
                if g[b][a]=='1': S[(q+a,-1,9-b)]='shine'
        q+=len(g[0])+1
    return prop(w,S,s_,loc,180,nm='name')
def hillh(x,y,Y0):
    """terrace height in metres and its number; None = sea"""
    d=Y0+3-y; k=math.floor(d/6); k=max(-6,min(9,k)); q=abs(x-.5)*1.0+3*nz(x,y,.06,4); lim=40-max(0,k)*1.6
    if q>lim: k-=int((q-lim)/2.2)+1
    return k
def hilltown(w,yc,sun):
    global NC
    r=w.r; W=w.W; NC=yc; Y0=int(yc); YY=2*Y0; S={}; Hh={}; st=5
    for x in range(-58,60):
        for y in range(Y0-62,Y0+44):
            k=hillh(x,y,Y0)
            if k<-5: continue
            Hh[(x,y)]=k; z1=k*st
            for z in range(z1-st,z1): 
                for a in (0,1):
                    for b in (0,1):
                        if z==z1-1 or a==0 or b==0 or True: 
                            edge=hillh(x+(1 if a else -1),y,Y0)<k or hillh(x,y+(1 if b else -1),Y0)<k
                            if z==z1-1 or edge: S[(2*x+a,2*y+b,z)]=('whpave' if (x+y)%2 else 'whpaveb' if (x//2+y//2)%3==0 else 'whpave') if z==z1-1 else 'whst' if (z+k)%5 else 'whcarv'
    for y in range(Y0-52,Y0+34):                                                # the grand stairs in the middle
        d=Y0+3-y; f=((d%6)+6)%6; k=math.floor(d/6)
        if k<-5 or k>8: continue
        if f<2.5 and k!=0 or (k==0 and False): pass
        for b in (0,1):
            u=(d-b*.5+.0)/6; z=int(math.floor(k*st)); fr=(d%6)-(b*.5); 
            top=k*st if fr>2.4 else int((k-1)*st+(fr/2.5)*st)
            if k==0 and fr>-.1: top=0
            for x in range(-4,7):
                for q in range((k-1)*st-1,k*st+1): S.pop((x,2*y+b,q),None)
                for q in range(top-2,top): S[(x,2*y+b,q)]='tilsea' if abs(x-1)<1 and q==top-1 else 'whst' if q<top-1 else 'whpaveb' if (y+b)%2 else 'whpave'
            for x in (-5,7): S[(x,2*y+b,top)]='whst'; S[(x,2*y+b,top+1)]=('bougp','bougl','hedge')[(y+b)%3] if y%4<2 else 'whst'
    for a in range(-14,17):                                                     # the square of the two, with a sea-star pattern
        for b in range(-6,6):
            d=math.hypot(a-1,b); S[(a,YY+b,-1)]='tilsea' if d<2.6 else 'bluedome' if 4<d<5.2 else 'tilcor' if abs(sin(math.atan2(b,a-1)*4))*6>d and d<4 else 'whpaveb' if (a+b)%2 else 'whpave'
    for k in range(-4,9):                                                       # a row of houses on each terrace, looking at the sea
        y=2*(Y0+3)-12*k-9; x=-78+r.randint(0,6)
        while x<76:
            wd=r.randint(12,17)
            if x<9 and x+wd>-7: x=9+r.randint(0,2); continue
            cx=(x+wd/2)/2; yy=(y+3)/2
            if hillh(int(cx),int(yy)-2,Y0)==k and hillh(int(x/2),int(yy)-2,Y0)==k and hillh(int((x+wd)/2),int(yy)-2,Y0)==k and not(k==0 and abs(x+wd/2-1)<36): seahouse(S,side(x,y,'+y',k*st),wd,r.choice((8,9,10,14,15)),r,8)
            x+=wd+r.randint(1,4)
    y=2*(Y0+3)-12*8-9; [S.__setitem__((a,b,8*st-1),'whpave') for a in range(-15,18) for b in range(y-14,y+8)]; seahouse(S,side(-12,y-3,'+y',40),26,16,r,12,True); dome(S,1,y-10,40+19,9,'bluedome','gilt')
    for sg in (-1,1): tower(S,1+sg*17,y-8,40,3,26,WHT)
    for sd in (-1,1):                                                           # the two houses beside the square
        seahouse(S,side(9 if sd>0 else -22,YY-16,'+y',0),16,13,r,7,sd>0); oldtree(S,1+sd*20,YY-3,0,9,5,'mahog',('bougp','bougl','bougp') if sd<0 else ('lemonb','olive','olive'),r,3)
        for a in range(2): [S.__setitem__((1+sd*(7+a*5),YY+5,z),'whst' if z<2 else 'whcarv') for z in range(3)]
    emit(w,S,.5,(0,0,0),near=nof,nm='hill')
    namesign(w,(PX+5.6,Y0-7.38,4.15)) if False else None
    zs=-12.6; water(w,zs,-190,190,Y0-150,Y0+190,'#1f9ce0',1,.10,.22,10); cubes([((r.uniform(-90,90),r.uniform(Y0-90,Y0+150),zs+.06),(r.uniform(.8,3),.16,.05)) for _ in range(420)],plainmat('foamw','#e8fbff',.8),w,'foam').visible_shadow=False
    rr=random.Random(6)
    for i,(x,y,c,s_,v) in enumerate(((-14,34,'coralb',.22,.8),(12,42,'lemonb',.24,-.7),(26,28,'skyb',.2,.6),(-32,48,'coralb',.26,-.5),(3,60,'teald',.26,.9),(-56,10,'lemonb',.26,.6),(58,-10,'coralb',.28,-.5),(40,62,'coralb',.28,.4),(-20,76,'skyb',.3,.6))):
        o=noshadow(prop(w,boatS(c),s_,(0,0,-60),0,nm='boat')); rz=rr.uniform(-70,70)
        for f in range(int(w.tin*FPS)-1,int(min(w.tout,DUR)*FPS)+3,3): t=f/FPS-w.tin; [(setattr(o_,'location',(PX+x+v*t,Y0+y,zs-.15+.12*sin(t*2+i))),setattr(o_,'rotation_euler',(rad(3*sin(t*2+i)),rad(5*sin(t*1.6+i)),rad(rz))),o_.keyframe_insert('location',frame=f),o_.keyframe_insert('rotation_euler',frame=f)) for o_ in o]
    so=nofog(noshadow(emit(w,sunface(12),.95,(-.475,)*3,near=lambda q:True,em=.5,nm='sunny'))); drift(w,so,sun,lambda t:(1.4*sin(t*1.1),0,.7*sin(t*1.7),0,9*sin(t*2.1),180),2); halo(w,[(V3(sun)+V3((0,-3,0)),58)],'#fff0b0',.55,1.5,.08,near_=9)
    for i in range(6):                                                          # clouds
        x,y,z=(-46,38,-22,60,-70,14)[i],Y0-(80,96,110,70,66,120)[i],(40,58,66,34,56,72)[i]; puffs(w,[(x,y,z,1.5,i,.8),(x+7,y+1,z-1.5,1.0,i+3,.8),(x-7,y+1,z-1.2,1.1,i+5,.8)],('nuffa','nuffa','nuffb') if i%2 else ('puffa','puffb','puffa'))
    butterflies(w,(('#ffffff','#dfeaf4'),('#ffffff','#c8dcec')),14,(-14,15,Y0-20,Y0+4,5,15),1.0,101,1.3,5)
    fall(w,('#ff5a9c','#ff96c4','#ffffff'),420,(-10,11,Y0-16,Y0+9,0,14),(.7,.2,-.9),.17,.6,2.4,'flower',.4,102,1.4); fall(w,('#ff5a9c','#ffdc5a'),120,(-9,10,Y0-12,Y0+7,0,12),(.7,.2,-.8),.15,.6,2.2,'petal',.4,103,1.4)
    for sd in (-1,1): flags(w,(PX+sd*1.6,Y0-4,7.4),(PX+sd*9,Y0-3,5.6),1.1,('#ff7a6a','#ffdc5a','#5ab4f4','#ffffff')); garland(w,(PX+sd*3.4,Y0+2.6,1.3),(PX+sd*7.2,Y0+2.6,1.3),.5,('#ff5a9c','#ffdc5a','#ffffff'),.15)
    prop(w,cartS('flower'),.12,(PX-5.2,Y0-1.4,0),58)
    for x,y in ((-3.4,1.9),(4.2,2.0),(6.2,-1.2)): prop(w,{**potS('bluedome','whst',4),**{(a,b,9+z):('bougp','hedge','bougl')[(a+z+b)%3] for z in range(6) for a,b in cellround(4.4-abs(z-2)*.8)}},.12,(PX+x,Y0+y,0))
    return zs
def outlinemoon(w,loc,R,t0):
    """only a dotted line where the moon should be"""
    it=[]
    for i in range(44): a=i/44*tau; it.append(((loc[0]+R*cos(a),loc[1],loc[2]+R*sin(a)),(.55,.3,.55)))
    for j in (0,1): o=cubes(it[j::2],plainmat('moondots%d'%j,'#ffffff',1.6 if j else 1.0,fog=False),None,'moondots'); o.visible_shadow=False; show(o,t0+.12*j,w.tout)
# ----------------------------------------------------------------- 11. balloon market over the sea (drawn on top of the hill town)
def airballoon(c1,c2,c3='gilt',R=9):
    S={}
    for c in range(-13,R+1):
        rr_=math.sqrt(max(0,R*R-c*c))+.3 if c>=0 else R*(1-(-c/(13.4))**1.9*.74)
        for a,b in cellround(rr_):
            d=math.hypot(a,b)
            if d>rr_-1.5 or c>=R-1: k=int((math.atan2(b,a)+pi)/tau*12+.01)%12; S[(a,b,c)]=c3 if c in(-12,-13,0) and k%2==0 else c1 if k%2 else c2
    return S
def basketS():
    S={}
    for a in range(-11,12):
        for b in range(-8,9):
            e=a in(-11,11) or b in(-8,8)
            S[(a,b,0)]='baskd'
            if e: [S.__setitem__((a,b,z),'bask' if (a+b+z)%2 else 'baskd') for z in range(1,8)]; S[(a,b,8)]='mahog'
    for a in (-11,11):
        for b in (-8,8): [S.__setitem__((a,b,z),'mahog' if z<52 else 'baskd') for z in range(9,64)]
    for a in range(-10,11,2): [S.__setitem__((a,b_,7-q),('bougp','lemonb','bougl')[(a+q)%3]) for b_ in(-9,9) for q in range(1+(a%4==0))]
    return S
def ownballoon(w,t0,t1,pos):
    """the balloon that lifts the two"""
    o=noshadow(tomesh(facegen(basketS(),.12,(-.06,-.06,0),lambda q:True),'basket',.12,(-.06,-.06,0))); e=noshadow(tomesh(facegen(airballoon('coralb','sailw'),.62,(-.31,)*3,nof,.12),'envelope',.62,(-.31,)*3))
    for q in o+e: show(q,t0,t1)
    for f in range(int(t0*FPS)-1,int(min(t1,DUR)*FPS)+2):
        t=f/FPS; p=V3(pos(t)); u=sm(t,t0,t0+.35)
        for q in o: q.location=p-V3((0,0,.12)); q.scale=(1,1,max(.01,u)); [q.keyframe_insert(g_,frame=f) for g_ in('location','scale')]
        for q in e: q.location=p+V3((0,0,7.6+8.4)); q.scale=(max(.01,u),)*3; q.rotation_euler=(0,0,.3*t); [q.keyframe_insert(g_,frame=f) for g_ in('location','scale','rotation_euler')]
    return e
def balloonmarket(w,yc,z0,L):
    """L: middle of the lemon balloon the camera flies into"""
    rr=random.Random(9); r=w.r; cols=(('coralb','sailw'),('lemonb','coralb'),('skyb','sailw'),('lemonb','sailw'),('bougp','lemonb'),('skyb','lemonb'),('coralb','lemonb'))
    for i in range(22):
        sd=-1 if i%2 else 1; x=sd*rr.uniform(7.5,34); y=-rr.uniform(3,52); z=z0+rr.uniform(-15,13); s_=rr.uniform(.22,.42); c=cols[i%7]
        o=noshadow(tomesh(facegen({**airballoon(*c),**{(a,b,-22+q):'bask' for a in range(-2,3) for b in range(-2,3) for q in range(3)},**{(a,b,-19+q):'mahog' for a in(-2,2) for b in(-2,2) for q in range(6)}},s_,(-s_/2,)*3,nof,.1),'fair',s_,(-s_/2,)*3)); t0=w.tin+.02*i
        for q in o:
            show(q,t0,w.tout)
            for f in range(int(t0*FPS)-1,int(w.tout*FPS)+3,2): t=f/FPS-w.tin; q.location=(PX+x+.8*sin(t*.9+i),yc+y,z-22*(1-sm(t,-.1,.9+.02*i))+1.2*t); q.rotation_euler=(0,rad(3*sin(t+i)),rad(9*t*sd)); [q.keyframe_insert(g_,frame=f) for g_ in('location','rotation_euler')]
    o=nofog(noshadow(tomesh(facegen(airballoon('lemonb','lemonb','lemonb'),.5,(-.25,)*3,nof,.35),'lemon',.5,(-.25,)*3)))
    for q in o: show(q,w.tin+.3,w.tout); [(setattr(q,'location',V3(L)+V3((0,0,-26*(1-sm(t,w.tin+.3,w.tout-.25))))),q.keyframe_insert('location',frame=t*FPS)) for t in np.arange(w.tin+.27,w.tout+.05,1/30)]
    for i in range(3): p=V3((PX+(-14,15,-10)[i],yc-(14,20,30)[i],z0+(3,8,12)[i])); flags(w,p,p+V3(((10,-11,20)[i],-5,1)),1.5,('#ff7a6a','#ffdc5a','#5ab4f4','#ffffff'),.6)
    fall(w,('#ffffff','#ffdc5a','#ff96c4'),240,(-10,11,yc-22,yc+8,z0-9,z0+11),(.6,.2,-1.0),.18,.6,2.4,'flower',.5,111,1.6); butterflies(w,(('#ffffff','#dfeaf4'),('#ffffff','#ffd8c8')),16,(-12,13,yc-20,yc+3,z0-6,z0+9),1.0,112,1.4,5)
    puffs(w,[(rr.choice((-1,1))*rr.uniform(9,40),yc-rr.uniform(4,46),z0+rr.uniform(-12,6),rr.uniform(.5,1.1),i,rr.uniform(-1,1)) for i in range(16)],('nuffa','puffa','puffb'))
# ----------------------------------------------------------------- 12. she is his moon
def crescentS(R=26,r2=21.5,ox=5.5,oz=11):
    S={}; TH_=5
    for x in range(-R,R+1):
        for z in range(-R,R+1):
            d=math.hypot(x,z); e=math.hypot(x-ox,z-oz)
            if d<=R+.3 and e>=r2:
                k=min(d and R-d,e-r2); th=int(min(TH_,1+k*.9))
                for y in range(-th,th+1): S[(x,y,z)]='waxb' if nz(x+y*.5,z,.17,5)>.2 else 'waxa' if k>1 else 'waxglow'
    return S
def moonrise(w,yc,pos,t0,tn,th):
    """pos(t): where the two stand (on the crescent). t0 first word, tn the night comes, th the big hit"""
    global NC
    r=w.r; NC=yc; Y0=int(yc); YY=2*Y0; s_=.2; rr=random.Random(12)
    S=crescentS(); fr=lambda x,z,k:[S.__setitem__((x,y_+(1 if k!='pigp' else 0),z),k) for y_ in [max([y for y in range(-6,7) if (x,y,z) in S] or [5])]]
    for sg in (-1,1):
        for q,dz in ((-2,0),(-1,-1),(0,-1),(1,-1),(2,0)): fr(-4+sg*5+q,-16+dz,'navy_wool')
        for q in range(3): fr(-5+sg*8+q,-19,'pigp'); fr(-5+sg*8+q,-20,'pigp')
    for q,dz in ((-2,0),(-1,-1),(0,-1),(1,-1),(2,0)): fr(-4+q,-20+dz,'navy_wool')
    mo=nofog(noshadow(emit(w,S,s_,(-s_/2,)*3,near=lambda q:True,em=0,nm='crescent')))      # inner floor: x=ox, z=oz-r2
    for f in range(int(w.tin*FPS)-1,int(DUR*FPS)+3):
        p=V3(pos(f/FPS))+V3((-5.5*s_,0,(21.5-11)*s_)); [(setattr(o,'location',p),o.keyframe_insert('location',frame=f)) for o in mo]
    zs=-12.6; water(w,zs,-190,190,Y0-190,Y0+110,'#1a3f9c',1,.10,.22,10)
    D={}
    for i,(x,y,n) in enumerate(((-26,-44,14),(30,-52,16),(-62,-90,20),(66,-100,22),(4,-120,24),(-20,-150,18),(100,-60,16),(-104,-50,18))):        # islands with white houses and lit windows
        for a,b in cellround(n):
            q=math.hypot(a,b); h=int((n-q)*.42)
            for z in range(max(0,h-2),h+1): D[(x+a,YY+y+b,-25+z)]='whpave' if z==h else 'whst'
        for k in range(7): 
            a=rr.uniform(0,tau); q=n*.62*(k>0); hx_=int(x+q*cos(a)); hy_=int(YY+y+q*sin(a)*.8); seahouse(D,side(hx_-6,hy_,'+y',-25+int((n-q)*.42)),12,rr.choice((8,9,14)),rr,8,None,'timwin')
        if i%2==0: tower(D,x+n-5,YY+y,-23,3,30,WHT)
    emit(w,D,.5,(0,0,0),near=nof,nm='isles12')
    it=[]
    for i in range(520): a=rr.uniform(-pi,0); d=rr.uniform(8,95); it.append(((PX+d*cos(a),yc+3+d*sin(a),zs+.18),(.34,.34,.34)))
    for j in range(4): o=cubes(it[j::4],plainmat('sealamp%d'%j,('#ffb850','#ffd890','#ff9a60','#ffe8b0')[j],4),None,'sealamps'); o.visible_shadow=False; show(o,th-.05+.16*j,99); halo(w,[(V3(p)+V3((0,0,.2)),2.6) for p,_ in it[j::4][:60]],'#ffb050',.6,t0=th-.05+.16*j)
    z_=pos(th)[2]
    puffs(w,[(PX+rr.uniform(-46,46),yc-rr.uniform(6,80),z_-rr.uniform(8,14),rr.uniform(.7,1.7),i,rr.uniform(-1.2,1.2)) for i in range(34)],('puffa','puffb','nuffb')); puffs(w,[(PX+sg*rr.uniform(8,16),yc-rr.uniform(3,14),z_-rr.uniform(3.5,7),rr.uniform(.5,.8),i,rr.uniform(-.5,.5)) for i in range(10) for sg in [(-1,1)[i%2]]],('puffa','nuffa','puffb'))
    bl=[]                                                                       # moonflowers open on the moon and in the clouds
    for i,(x,z,s2,c) in enumerate(((-2.3,.45,.07,'white'),(-3.2,1.4,.085,'blue'),(2.3,.5,.07,'violet'),(3.2,1.4,.08,'white'),(-3.8,2.6,.08,'pink'),(3.75,2.5,.07,'blue'),(-1.7,-.55,.08,'gold'),(1.9,-.6,.08,'pink'))): bl.append(((x,.95,z),s2,c,tn+.10*i,1.0))
    for i,(p,s2,c,t_,op) in enumerate(bl):                                       # each flower rides on the moon
        PC=petalcells(6,2); q=[]; 
        for k in range(7):
            a=k/7*tau
            for x,y,l,tn_ in PC: R_=x*s2; q.append(((R_*cos(a)-y*s2*sin(a),.10+l*s2*.8,R_*sin(a)+y*s2*cos(a)),(s2*1.05,s2*.7,s2*1.05)))
        o1=cubes(q,plainmat('mf'+c,{'white':'#f4f6ff','blue':'#8ec8ff','violet':'#c8a0ff','pink':'#ffa8d8','gold':'#ffd870'}[c],.65,fog=False),None,'mflower'); o2=cubes([((0,.22,0),(s2*2.4,s2*1.4,s2*2.4))],plainmat('mfc','#fff0a0',3,fog=False),None,'mflower'); 
        for o in (o1,o2):
            o.visible_shadow=False; show(o,t_-.05,99)
            for f in range(int(t_*FPS)-2,int(DUR*FPS)+3): t=f/FPS; u=max(0,t-t_); e=1-math.exp(-u*6)*cos(u*10) if u else .001; o.location=V3(pos(t))+V3(p); o.scale=(max(.001,e),)*3; o.rotation_euler=(0,rad(30*(1-min(1,u*2))+5*sin(t*2+i)),0); [o.keyframe_insert(g_,frame=f) for g_ in('location','scale','rotation_euler')]
    st_=noshadow([]); 
    for k,(R0,R1,n,sd) in enumerate(((150,220,420,3),(150,220,420,8))): W2=World('w12s%d'%k,tn+.25+.5*k,99,(PX,yc,z_),(PX,yc,z_),20+k,'grow','grow'); stars(W2,n,(0,yc,0),R0,R1,.95,sd,3.4)
    W3=World('w12n',tn+.6,99,(PX,yc,z_),(PX,yc,z_),25,'grow','grow'); skypic(W3,'neb_violet.png',(80,yc-160,84),130,(0,yc,0),.9); skypic(W3,'galaxy.png',(-64,yc-160,104),78,(0,yc,0),1.5); aurora(W3,[(-110,100,yc-150,6,52,'#60e8ff','#a080ff',5.0)],.6)
    shootstars(w,[(th+.1+.62*i,(x0,yc-130,z0),(x1,yc-130,z1),.6) for i,(x0,z0,x1,z1) in enumerate(((60,110,6,70),(-66,104,-16,66),(74,86,24,50),(-40,120,8,82),(66,120,14,84),(-74,92,-26,56)))])
    for k,(c,R,H,sd) in enumerate((('#ffe080',5.4,5.0,1),('#a0d8ff',6.0,5.6,2),('#ffb0e0',6.6,6.2,3))): comet(w,c,130,R,H,2.2,lambda t:V3(pos(t))+V3((0,0,-1.5)),th+.05+.22*k,DUR+.4,.42,.075,sd)
    fall(w,('#ffffff','#c8e0ff','#ffd8f0'),420,(-11,12,yc-18,yc+9,z_-8,z_+13),(.2,.2,-.8),.17,.6,2.2,'petal',.7,121,1.6); orbs(w,('#fff0b0','#c8e8ff'),130,(-11,12,yc-20,yc+7,z_-8,z_+13),.07,.9,.35,8,.5,122); orbs(w,('#ffb050','#ff9040','#ffd080'),120,(-24,25,yc-40,yc-7,z_-12,z_+16),.42,.7,1.2,5,.5,123,shape=lanternq,em=2.2,near_=4)
