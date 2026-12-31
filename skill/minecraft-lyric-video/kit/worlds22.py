# worlds22.py: Reflections. Stars on threads, grey street that turns to colour, fall over a toy town, puppet theatre, thorn wood that blooms, water between two worlds, garden of mirrors, terrace over the clouds
PX=.5; from ward import MASKV; STYLES['rise']=((0,0,-18),.46); LW['rise']=.02
GLOWB.update({'thG':.75,'gswin':.55,'gswet':.04,'glsA':.45,'glsB':.45,'pskA':.35,'pskB':.45,'strA':.9,'strB':1.0,'strC':.8,'fthA':.30,'fthB':.40,'fthC':.05,'fthD':2.0})
# ---------------------------------------------------------------- tools
def SP(w):
    """on and off exactly at the picture of a hard change (show() is half a picture wide on both sides)"""
    return (w.tin+(.5/FPS if w.enter=='cut' and w.tin>0 else 0),w.tout-(.5/FPS if w.leave=='cut' and w.tout<90 else 0))
_slabk=slabk
def slabk(w,x0,x1,y0,y1,z,c,em=.03,t0=None,t1=None): return _slabk(w,x0,x1,y0,y1,z,c,em,SP(w)[0] if t0 is None else t0,SP(w)[1] if t1 is None else t1)
def screenat(t,d,ex,t0,t1,shape=None,n=1,side=-1,k=1.0,reach=1.0,ex2=None,mixt=None):
    """a picture (4:3, from shots.py) that hangs in the world exactly d metres in front of where the camera is at time t. At t it fills the view, so the next scene can take over with nobody seeing it.
    shape(x,z) in shares of its half height cuts the outline. ex2 + mixt=(from,to): it turns into a second picture"""
    a,m,l=campose(t,side); H=2*d*18/l; X=min(4/3,reach*2); vs,fs,uv=[],[],[]; nx=max(1,int(n*X)); c=a-m.col[2]*d
    for i in range(nx):
        for j in range(n):
            x0,x1=(-X/2+X*i/nx),(-X/2+X*(i+1)/nx); z0,z1=-.5*reach+reach*j/n,-.5*reach+reach*(j+1)/n
            if shape and not shape(x0+x1,z0+z1): continue
            q=len(vs)
            for x,z in((x0,z0),(x1,z0),(x1,z1),(x0,z1)): vs.append(tuple(c+m.col[0]*(x*H)+m.col[1]*(z*H))); uv+=[x*3/4+.5,z+.5]
            fs.append((q,q+1,q+2,q+3))
    me=bpy.data.meshes.new('scr'); me.from_pydata(vs,[],fs); u=me.uv_layers.new(); u.data.foreach_set('uv',uv); mt=picmat('scr%d'%int(t*100),ex,k)
    if ex2 and os.path.exists(ex2):
        nt=mt.node_tree; em=[q for q in nt.nodes if q.type=='EMISSION'][0]; i1=[q for q in nt.nodes if q.type=='TEX_IMAGE'][0]; i2=nt.nodes.new('ShaderNodeTexImage'); i2.image=bpy.data.images.load(ex2); i2.extension='EXTEND'; mx=nt.nodes.new('ShaderNodeMix'); mx.data_type='RGBA'; nt.links.new(i1.outputs[0],mx.inputs[6]); nt.links.new(i2.outputs[0],mx.inputs[7]); nt.links.new(mx.outputs[2],em.inputs[0])
        for q,v in((mixt[0],0),(mixt[1],1)): mx.inputs[0].default_value=v; mx.inputs[0].keyframe_insert('default_value',frame=q*FPS)
    me.materials.append(mt); o=link(bpy.data.objects.new('scr',me)); o.visible_shadow=False; show(o,t0,t1); return o,c,m,H
def sweep(tc,S,size,half=.24,em=.45,d=1.25,sx=1,tilt=0):
    """block things that sweep past the lens and hide a change at tc: old set on one side, new set on the other"""
    for k_,(ta,tb) in enumerate(((tc-half,tc),(tc,tc+half))):
        e=empty('swp'); obs=noshadow(solo(S,size,None,em[k_] if isinstance(em,tuple) else em,'swp',ta+(.5/FPS if k_ else 0),tb-(0 if k_ else .5/FPS))); kid(obs,e); e.rotation_mode='QUATERNION'
        for f in range(round(ta*FPS)-1,round(tb*FPS)+1):
            t=f/FPS; a,m,l=campose(min(max(t,ta if k_ else 0),DUR),-1 if (k_==0 and f>=round(tc*FPS)) else 0); k=(t-tc)/half; x_=-(k*3.6 if abs(k)<.01 else abs(k)*3.4*(1 if k>0 else -1))*sx; e.location=a-m.col[2]*d+m.col[0]*x_*d/1.25+m.col[1]*(.25*k*d/1.25); e.rotation_quaternion=(m@Matrix.Rotation(rad(-90),3,'X')@Matrix.Rotation(rad(tilt),3,'Y')).to_quaternion(); e.keyframe_insert('location',frame=f); e.keyframe_insert('rotation_quaternion',frame=f)
def rod(A,B,t0,t1,th=.008,c='#fff2cc',em=1.4,step=1):
    """a thread between two moving places"""
    o=cubes([((0,0,.5),(th,th,1))],plainmat('rod'+c,c,em),None,'rod'); o.rotation_mode='QUATERNION'; o.visible_shadow=False; show(o,t0,t1); pq=None
    for f in range(int(t0*FPS)-1,int(t1*FPS)+2,step):
        a,b=V3(A(f/FPS)),V3(B(f/FPS)); v=b-a; L=max(.002,v.length); q=v.to_track_quat('Z','Y') if v.length>.002 else V3((0,0,1)).to_track_quat('Z','Y')
        if pq and pq.dot(q)<0: q.negate()
        pq=q.copy(); o.location=a; o.scale=(1,1,L); o.rotation_quaternion=q; [o.keyframe_insert(p,frame=f) for p in('location','scale','rotation_quaternion')]
    return o
def threads(w,items,c='#ffe0a0',em=.9,th=.012):
    """still threads: [(top, bottom)] straight up"""
    o=cubes([(((p[0],p[1],(p[2]+z)/2)),(th,th,abs(z-p[2]))) for p,z in items],plainmat('thr_'+c,c,em),w,'thr_'); o.visible_shadow=False; return o
def featherwing(sg,burn=False,seed=1):
    """one feather wing, 1.45 m wide. Root at x=0, lies in the x-z plane"""
    r=random.Random(seed+(sg>0)); S={}
    for i in range(32):
        top=int(9*sin(min(1,i/20)*pi/2)-max(0,i-20)*.55); L=int(9+13*sin(min(1,(i+4)/30)*pi*.72))
        fe=(i%4); L-=(3,1,0,2)[fe]
        for k in range(L):
            z=top-k; tip=k>L-4-(i%3); b='fthB' if k<2 or tip else 'fthA'
            if fe==3 and k>5: b='gilt' if k%5==0 else 'fthB'
            if burn:
                h=nz(i,k,.21,seed+3*sg); 
                if tip and r.random()<.55: continue
                if k>L*.55+6*h: b='fthD' if r.random()<.45 else 'fthC'
                if k>L*.8+5*h and r.random()<.35: continue
            S[(sg*i if sg>0 else -i-1,0,z)]=b
            if k<3: S[(sg*i if sg>0 else -i-1,1,z)]='gilt' if k==0 else b
    return S
def wings(P,t0,t1,burn,flap,size=.045):
    """a pair of wings on the back. flap(t) = degrees they are folded back"""
    for sg in(-1,1):
        e=empty('wng'); e.parent=P.J['body']; e.location=(sg*1.2*PXS,2.5*PXS,9.0*PXS); kid(noshadow(solo(featherwing(sg,burn,3 if P.girl else 7),size,(0,-size/2,0),.12,'wng',t0,t1)),e)
        for f in range(int(max(t0,0)*FPS)-1,int(t1*FPS)+2): t=f/FPS; e.rotation_euler=(rad(-6),rad(-sg*(6+10*sin(t*7+.6))),rad(sg*flap(t))); e.keyframe_insert('rotation_euler',frame=f)
def bulbtext(w,text,c0,s_,col,**k):
    """a word made of light bulbs, readable from +y. c0 = middle"""
    W_=sum(len(F[ch][0])+1 for ch in text)-1; x=W_/2; P_=[]
    for ch in text:
        for r_,row in enumerate(F[ch]):
            for a,v in enumerate(row):
                if v=='1': P_.append((c0[0]+(x-a-.5)*s_,c0[1],c0[2]+(3-r_)*s_))
        x-=len(F[ch][0])+1
    bulbs(w,P_,col,s_*.62,s_*2.6,.40,4.5); return W_*s_
_tower10=tower
def tower(S,cx,cy,z,R,h,pal,top=True):
    p=dict(trim=pal['carve'],jali=pal['jalit'],box=pal['carve']); p.update(pal); return _tower10(S,cx,cy,z,R,h,p,top)
# ---------------------------------------------------------------- A. too close to the stars
def bigstar(t): u=t/3.84; return V3((PX,lerp(-46,-19,u),lerp(17,8.2,u)))
def starsky(w):
    """the great star comes nearer, small stars on golden threads sink past"""
    r=random.Random(2); e=empty('bigstar'); kid(noshadow(solo(starS(25,('strA','strB','strC'),3),.36,None,.95,'bigstar',-1,SP(w)[1],True)),e); anim(e,lambda t:(tuple(bigstar(t)),(0,7*sin(t*1.6),0),1+.05*max(0,sin((t-.65)*tau/1.0526))**3),0,SP(w)[1],True,True)
    for s_,c,k in((44,'#ffc24a',.62),(17,'#fff0b0',.55)): movehalo(w,lambda t:tuple(bigstar(t)+V3((0,2.2,0))),s_,c,k,-1,SP(w)[1],near_=7)
    kinds=[starS(6,('strA','strB','strC'),1),starS(9,('strA','strB','strC'),1),starS(6,('glsA','shine','cryb'),1),starS(7,('glsB','shine','cryv'),1)]
    for gi,(n,y0,y1,x0,x1,v,sz) in enumerate(((26,-6,1.0,2.1,5.5,2.6,.045),(46,-19,-6,2.0,12,1.9,.075),(60,-60,-20,6,46,1.1,.17))):
        P_=[]; T_=[]; H_=[]
        for i in range(n):
            sg=1 if i%2 else -1; x=sg*r.uniform(x0,x1); y=r.uniform(y0,y1); x=sg*max(abs(x),7.6*(3.5-y)/25+.9) if gi==1 else x; z=r.uniform(-9 if gi<2 else -20,(18,26,60)[gi]); q=sz*r.uniform(.7,1.5); P_.append((kinds[(i*3+gi)%4],q,TR(PX+x,y,z)@RZ(r.uniform(-.5,.5)))); T_.append(((PX+x,y,z+60),z+q*5)); H_.append(((PX+x,y,z),q*40))
        g=empty('strs'); obs=multi('strs%d'%gi,P_,None,.55); [show(o,-1,SP(w)[1]) for o in obs]; noshadow(obs); kid(obs,g); th=cubes([((p[0],p[1],(p[2]+z)/2),(.010+gi*.01,.010+gi*.01,p[2]-z)) for p,z in T_],plainmat('thrG','#ffd890',.8),None,'thrG'); th.visible_shadow=False; show(th,-1,SP(w)[1]); th.parent=g; hl=halo(w,H_,'#ffd070' if gi!=1 else '#c8d8ff',.35,1.8,.2); hl.parent=g
        anim(g,lambda t,v=v:((0,0,-v*t),),0,SP(w)[1])
    mn=solo(crescentS(),.62,None,.35,'cmoon',-1,SP(w)[1],True); em=empty('cm'); kid(noshadow(mn),em); em.location=(PX+62,-120,92); em.rotation_euler=(0,rad(18),0); halo(w,[((PX+62,-116,92),120)],'#b8b0ff',.42,1.6,.03,near_=20)
    stars(w,620,(0,0,10),170,245,.9,71,3.6); aurora(w,[(-130,130,-170,-10,60,'#7a70ff','#ff8ad0',4.0)],.6); shootstars(w,[(.5,(60,-160,110),(0,-170,70),.7),(1.9,(-70,-160,120),(-10,-170,70),.6),(2.9,(40,-150,120),(-30,-170,86),.6)])
    puffs(w,[(PX-26,-60,-20,2.6,1,1),(PX+24,-66,-24,2.8,2,-1),(PX,-90,-18,3.2,3,.8),(PX-60,-120,-6,3.4,4,1),(PX+64,-120,-4,3.4,5,-1),(PX+8,-34,-26,2.2,0,.6),(PX-14,14,-24,2.2,2,.6)],('nuffa','nuffb','nuffc'),em=.20)
    orbs(w,('#ffe08a','#ffffff'),150,(PX-6,PX+6,-10,2,-4,8),.05,.7,-.9,8,.55,701); fall(w,('#ffb04a','#ffe0a0','#ff7a3c'),240,(PX-2.4,PX+2.4,-2.4,1.6,-4,3.4),(.05,0,-1.9),.055,.35,2.4,'box',2.6,702,.7)
    fall(w,('#fff6e6','#ffe2a8'),70,(PX-2.6,PX+2.6,-3,1.4,-4,4.4),(.1,0,-1.2),.10,.5,2.0,'petal',.6,703,.9)
    lamp(w,(PX+2.6,-2.6,4.2),'#ffc860',210,1.0); lamp(w,(PX-2.6,-2.2,3.8),'#ffc860',170,1.0); lamp(w,(PX+.3,3.4,1.0),'#ffe4c4',60,1.0)
# ---------------------------------------------------------------- B. everybody the same, and one in colour
GP=dict(wall='gsB',wall2='gsC',trim='gscarv',win='gsE',lit='gswin',door='gsE',box='gsE',leaf=('grey_leaves',),fl=('gsD','gsA'),roof='gsE')
def umbman(robe,skin,ua,ub,hat='gsE'):
    """a walker with an umbrella. Cells of one skin pixel, looks to +y"""
    S={}; put3(S,-4,-1,-2,1,0,11,hat); put3(S,0,3,-2,1,0,11,hat); put3(S,-4,3,-2,1,12,23,robe); put3(S,-7,-5,-2,1,12,23,robe); put3(S,-4,3,-3,-3,6,23,robe); put3(S,-4,3,-4,3,24,31,skin); put3(S,-5,4,-5,3,30,33,hat); put3(S,-5,4,-5,-5,26,31,hat); put3(S,-4,3,-4,3,34,35,hat)
    put3(S,4,6,-1,1,16,23,robe); put3(S,4,6,2,8,16,18,robe); put3(S,5,5,7,7,14,41,'inkb')
    for z,R in((41,12.4),(42,11.2),(43,9.2),(44,6.6),(45,3.4)):
        for a,b in cellround(R):
            if math.hypot(a,b)>R-2.8 or z==45: S[(3+a,3+b,z)]=ua if int((math.atan2(b,a)+pi)/(pi/4))%2 else ub
    S[(3,3,46)]=S[(3,3,47)]='inkb'; return S
SLP=(PX-1.75,3.35,2.75)            # the star lamp the camera comes out of
def avenue(wg,wc,tt):
    """the same street twice: rain and grey, then evening sun and colour"""
    col=dict(CD); CA=[dict(col,wall=a,wall2=b,trim='white',win='daywin',lit='warmwin',roof=rf,door=dr,leaf=('hedge','lime_leaves','lfb'),fl=('bougp','blos1','mari','rose' if 'rose' in IDX else 'blos3')) for a,b,rf,dr in(('hpink','hcream','rooft','tealg'),('hlem','hcream','roofc','dor2'),('hmint','hcream','roofv','dor1'),('hsky','hcream','roofo','dor3'),('hcream','hpink','rooft','dor2'))]
    for k,w in enumerate((wg,wc)):
        r=random.Random(31); S={}; pal=lambda i:GP if k==0 else CA[i%5]
        for i,(y,W_,H) in enumerate(((-152,44,52),(-106,36,44),(-68,34,56),(-32,34,44),(4,34,52))): facade(S,(lambda y:lambda u,d,z:(26-d,y+u,z))(y),W_,H,pal(i),r,8,i%2==0)
        for i,(y,W_,H) in enumerate(((-150,42,46),(-106,36,56),(-68,34,42),(-32,34,54),(4,34,44))): facade(S,(lambda y:lambda u,d,z:(-26+d,y+u,z))(y),W_,H,pal(i+3),r,8,i%2==1)
        for i,(x,W_,H) in enumerate(((-52,40,50),(14,40,54))): facade(S,(lambda x:lambda u,d,z:(x+u,-158+d,z))(x),W_,H,pal(i+2),r,8,False)
        emit(w,S,.25,(PX,0,0),near=nof,nm='ave'); P_={}
        for x in range(-26,27):
            for y in range(-84,30):
                e=abs(x)>9; a=(x//2+y//2)%2
                P_[(x,y,-1)]=(('gsC' if a else 'gsD') if e else 'gswet') if k==0 else (('whpave' if a else 'plazac') if e else ('plaza' if abs(x)<8 and (abs(x)+y)%8<4 else 'plazab' if abs(x)<8 else 'gilt'))
        emit(w,P_,.5,(PX-.25,0,0),near=nof,nm='avf'); slabk(w,-160,160,-240,60,-.55,'#4a5260' if k==0 else '#e8a878',.03,w.tin,w.tout+.3)
        T_={}; gt=(lambda b:'gsB' if b in('mhl','marble','hcream') else 'gsE' if b in('roofc','inkb') else 'gscarv' if b in('mhcarv','gilt') else 'gswin' if b=='dial' else b) if k==0 else (lambda b:b)
        tower(T_,0,-77,0,7,46,dict(wall='hcream',carve='mhcarv',jalit='warmwin'),False); dome(T_,0,-77,47,9,'roofc','gilt')
        for a in range(-6,7):
            for b in range(-6,7):
                q=math.hypot(a,b)
                if q<6.4: T_[(a,-69,37+b)]='gilt' if q>5.3 else 'inkb' if (a==0 and 0<=b<4) or (b==0 and 0<=a<3) else 'dial'
        emit(w,{p:gt(b) for p,b in T_.items()},.5,(PX,0,0),near=nof,nm='clk',em=.05)
        for i,(x,y) in enumerate(((-4.6,-4),(4.6,-1.5),(-4.6,-12),(4.6,-10),(-4.6,-21),(4.6,-19),(4.6,6.0))):
            prop_(w,bridgelamp('gsE' if k==0 else 'gilt'),.24,(PX+x,y,0),0,0)
        halo(w,[((PX+x,y,3.0),4.6 if k else 3.0) for x,y in((-4.6,-4),(4.6,-1.5),(-4.6,-12),(4.6,-10),(-4.6,-21),(4.6,-19),(4.6,6.0))],'#ffc070' if k else '#c8d8f0',.6 if k else .30,1.7,.05)
        PO={}; put3(PO,0,0,0,0,0,24,'inkb'); put3(PO,-1,1,-1,1,0,3,'inkb'); put3(PO,-3,3,0,0,24,24,'inkb'); prop_(w,PO,.09,(SLP[0],SLP[1]-.10,0)); obs=noshadow(solo(starS(9,('strA','strB','strC'),2),.055,None,.95,'slamp',w.tin,w.tout+.2,True))
        for o in obs: o.location=SLP
        halo(w,[((SLP[0],SLP[1]+.1,SLP[2]),4.2)],'#ffc860',.5,1.8,.05,near_=1.6)
        CR=[umbman(a,b,c,d,e) for a,b,c,d,e in ((('gsE','gsC','gsD','gsB','gsE'),('gsB','gsC','gsE','gsA','gsE'),('gsA','gsC','gsB','gsC','gsE')) if k==0 else (('hsky','skin_','bougl','white','navy_wool'),('hlem','skin_','coralb','white','mahog'),('teald','skin_','lemonb','white','navy_wool'),('hpink','skin_','skyb','white','mahog'),('lime_leaves','skin_','wist1','white','mahog')))]
        for g_,(sg,vy) in enumerate(((-1,.95),(1,-.85))):
            P2=[]; rr=random.Random(5+g_); clear=lambda y:max(y,y+vy*3.3)>-1.2 and min(y,y+vy*3.3)<3.9
            for i in range(30):
                x=sg*(1.55+(i%3)*1.12+rr.uniform(-.1,.1)); y=-24+(i//3)*3.2+rr.uniform(-.35,.35)+(i%3)*.9
                if i%3==0 and clear(y) or k==1 and (i%3<2 and -.8<y+vy*3.2<4.4 or sg>0 and -2.4<y+vy*3.2<4.4): continue
                P2.append((CR[(i*2+g_)%len(CR)],.0535*rr.uniform(.96,1.05),TR(PX+x,y,0)@RZ(rad((0 if vy>0 else 180)+rr.uniform(-6,6)))))
            e=empty('crowd'); obs=multi('crd%d%d'%(k,g_),P2,None,.05); [show(o,w.tin if k==0 else tt+.04,(tt+.20 if k==0 else w.tout+.7)) for o in obs]; kid(obs,e)
            def cf(t,vy=vy,k=k,g_=g_):
                y=vy*(min(t,tt)-wg.tin); b=.035*abs(sin(t*7+g_))
                if k==0: return ((0,y,b),(0,0,0),(1,1,1-.98*sm(t,tt,tt+.18)))
                d=max(0,t-w.tout); return ((0,y,b*1.6-7*d-9*d*d),(0,0,0),(1,1,max(.02,back((t-tt-.04)/.32))))
            anim(e,cf,w.tin if k==0 else tt,(tt+.2 if k==0 else w.tout+.7),False,True)
        if k==0: puffs(w,[(PX-30,-130,40,3.4,1,1),(PX+26,-140,46,3.6,2,-1),(PX,-120,60,3.6,3,1)],('gsC','gsB','gsE'),em=.10); lamp(w,(PX+.8,1.6,3.2),'#dfe8f8',55,.9); lamp(w,(PX,-6,4),'#a8b8d8',160,1.2); lamp(w,(PX+.6,-.2,1.6),'#ff5a4a',16,.5)
        else:
            glowball(w,'esun',15,2.6,'#ffc85a',3.0,(PX-14,-190,58),'y',None,'#ff9a6a'); halo(w,[((PX-14,-184,58),300)],'#ffb070',.6,1.5,.03,near_=20); puffs(w,[(PX-44,-160,60,3,1,1),(PX+36,-170,66,3,2,-1),(PX+4,-165,96,3,3,1)],('white','cnA','cnB'),em=.2)
            for y,z in((-7,7.6),(-14,8.4),(-23,9.0)): lampstring(w,(PX-6.2,y,z),(PX+6.2,y+.6,z+.4),1.3,('#ffe0a0','#ff9ab8','#9ae0ff'),16,.18,'#ffd8a0')
            flags(w,(PX-6.2,-10.5,8.8),(PX+6.2,-10.8,9.2),1.4,('#ff7a6a','#ffdc5a','#5ab4f4','#ffffff')); fall(w,('#ffc4dc','#ffffff','#ff9dc3','#ffd070'),420,(PX-5.5,PX+5.5,-9,5.5,.1,7),(.3,.25,-.8),.12,.6,2.4,'petal',.4,711,1.3); butterflies(w,(('#ffb03a','#fff0b0'),('#7ac8ff','#f0faff')),20,(PX-4,PX+4,-6,1,.6,1.9),.22,8,1.0,2.4)
            lamp(w,(PX+1.4,2.2,3.0),'#fff0dc',70,1.0); lamp(w,(PX-.5,-5,4),'#ffb870',220,1.2)
# ---------------------------------------------------------------- C. falling just as hard
def toytown(t0,tl,t1):
    """a round toy town 14 m wide with a clearing in the middle. It rushes up from far below and is on the stage from tl on"""
    r=random.Random(6); D={}
    for a,b in cellround(28.4):
        d=math.hypot(a,b); rv=abs(a-7*sin(b*.13)-9)<2.2; rd=abs(d-13)<1.3 or (abs(a)<1.4 and d>6) or (abs(b)<1.4 and d>6); k='gilt' if d>27.2 else ('plaza' if (a+b)%2 else 'plazac') if d<6.2 else 'gilt' if d<6.9 else 'whpaveb' if rd else ('seaa' if (a+b)%3 else 'seab') if rv else ('medB' if nz(a,b,.18,3)>.05 else 'medA')
        D[(a,b,-1)]=k; D[(a,b,-2)]='waln'
    e=empty('town'); kid(solo(D,.25,(0,0,0),.05,'town',t0,t1),e); hs=[]
    for w1,rf in(('hpink','roofc'),('hcream','rooft'),('hsky','roofv'),('hmint','roofo'),('hlem','roofc'),('white','roofv')):
        H={}; put3(H,-4,3,-3,2,0,7,w1); [H.__setitem__((x,y,z),'warmwin') for x in(-3,2) for y in(-3,2) for z in(3,4)]; [H.__setitem__((x,y,z),'mahog') for x in(-1,0) for y in(-3,2) for z in(0,1,2,3)]
        for k in range(5): put3(H,-5,4,-4+k,3-k,8+k,8+k,rf)
        put3(H,2,3,0,0,9,14,'brickh'); hs.append(H)
    TR_={}; put3(TR_,0,0,0,0,0,4,'dkbark'); ballS(TR_,0,0,7,3.4,('lfa','lfb','lime_leaves'),r); T2={}; put3(T2,0,0,0,0,0,4,'dkbark'); ballS(T2,0,0,7,3.4,('blos1','blos3','blos2'),r); CH_={}; put3(CH_,-2,2,-5,3,0,8,'white'); [put3(CH_,-3,3,-6+0,4,9+k,9+k,'roofc') if k==0 else put3(CH_,-3+k,3-k,-6,4,9+k,9+k,'roofc') for k in range(4)]; put3(CH_,-2,2,4,7,0,18,'white'); [put3(CH_,-2+k//2,2-k//2,4+k//2,7-k//2,19+k,19+k,'roofv') for k in range(5)]; CH_[(0,5,24)]=CH_[(0,5,25)]='gilt'; put3(CH_,-1,1,8,8,12,15,'dial')
    P_=[(CH_,.085,TR(-3.6,-3.6,0)@RZ(.5))]; k=0
    for R,n in((2.35,9),(4.1,17),(5.0,20),(6.1,26)):
        for i in range(n):
            a=i/n*tau+R; x,y=R*cos(a),R*sin(a)
            if abs(x-(7*sin(y*4*.13)+9)*.25)<.75 or abs(x)<.45 or abs(y)<.45 or math.hypot(x+3.6,y+3.6)<1.1: continue
            if y>.6 and R<4: continue
            k+=1; P_.append((hs[(k*5)%6],.066*r.uniform(.85,1.2)*(.75 if y>1.5 else 1),TR(x,y,0)@RZ(a+pi/2)) if k%3 else ((TR_,T2)[k%2],.075*(.8 if y>1.5 else 1),TR(x,y,0)))
    obs=multi('tw',P_,None,.06); [show(o,t0,t1) for o in obs]; kid(obs,e); anim(e,lambda t:((PX,0,min(0,-78*(tl-t))),),t0,min(t1,tl+.2)); return e
def fallsky(w,tl):
    """clouds and burning feathers rush up past them"""
    r=random.Random(12); CL=[]
    for i in range(3): rr=random.Random(i+40); L=lump([(0,0,0,7,5,4)]+[(rr.randint(-8,8),rr.randint(-4,4),rr.randint(-2,2),rr.uniform(3,6),rr.uniform(3,4.6),rr.uniform(2.4,4.2)) for _ in range(6)]); CL.append({p:'white' if p[2]>1 else 'cnA' if p[2]>-2 else 'cnB' for p in L})
    for i in range(26):
        a=r.random()*tau; q=r.uniform(6,24); x,y=q*cos(a),q*sin(a); z0=r.uniform(-90,8); sp=r.uniform(26,40); e=empty('cl'); obs=noshadow(solo(CL[i%3],.20+.012*q,None,.25,'fcl',*SP(w))); kid(obs,e)
        if x>0 and abs(y)<x*1.2+2: x=-x
        anim(e,lambda t,x=x,y=y,z0=z0,sp=sp:((PX+x,y,z0+sp*(t-w.tin)),(0,0,0),min(1,(t-w.tin)*6+.02)),*SP(w),False,True)
    fall(w,('#ff9a3c','#ffe0a0','#ff6a2c'),420,(PX-3.4,PX+3.4,-3.6,3.6,-6,7),(.2,.1,9.5),.075,.35,3.4,'box',3.0,721,.9); fall(w,('#fff6e6','#ffd8a0'),130,(PX-3.4,PX+3.4,-3.6,3.6,-6,7),(.2,.1,6.5),.13,.6,3.0,'petal',.6,722,1.0); fall(w,('#ffffff',),150,(PX-6,PX+6,-6,6,-9,10),(0,0,26),.05,.1,.2,'flake',.6,723,1.2)
    slabk(w,-500,500,-500,500,-150,'#3f6ad0',.25); P_=[]                                                   # the blue far below, and a sea of clouds with a hole for the town
    for i in range(70): a=r.random()*tau; q=r.uniform(15,105); P_.append((CL[i%3],r.uniform(.5,1.15),TR(PX+q*cos(a),q*sin(a),r.uniform(-140,-70))@RZ(a)))
    e=empty('sea'); obs=noshadow(multi('sea',P_,None,.22)); [show(o,*SP(w)) for o in obs]; kid(obs,e); anim(e,lambda t:((0,0,15*(t-w.tin)),),*SP(w))
    puffs(w,[(PX-60,-150,-20,4,1,1),(PX+50,-160,-10,4,2,-1),(PX-150,-40,-24,4,3,1),(PX-160,60,0,4,4,1),(PX-120,-120,24,3.6,5,1)],('white','cnA','cnB'),em=.2)
    lamp(w,(PX+2.4,1.2,2.6),'#fff0dc',70,1.0); lamp(w,(PX,-.4,-1.6),'#ff9a4a',60,.8)
# ---------------------------------------------------------------- D. the puppet theatre
PRY=3.5                             # where the great frame of the stage stands
def puppetS(a,b,h):
    """a used wooden puppet with a cross over it. 0.05 m cells, hangs from z=0 of its feet"""
    S={}; put3(S,-2,-1,0,1,0,6,b); put3(S,1,2,0,1,0,6,b); put3(S,-2,2,-1,1,8,14,a); put3(S,-3,-3,0,1,13,14,b); put3(S,3,3,0,1,13,14,b); put3(S,-5,-4,0,1,8,14,a); put3(S,4,5,0,1,9,18,a); put3(S,-2,2,-2,2,16,20,'camel'); put3(S,-2,2,-2,2,21,21,h); S[(-1,3,18)]=S[(1,3,18)]='inkb'
    for x,z in((-5,15),(5,19),(0,22)): put3(S,x,x,0,0,z,40,'thrt' if 'thrt' in IDX else 'pale')
    put3(S,-7,7,0,0,41,41,'waln'); put3(S,0,0,-4,4,42,42,'waln'); return S
def crossS():
    S={}; put3(S,-11,11,0,1,0,1,'waln'); put3(S,-1,0,-7,7,2,3,'walnc'); put3(S,-7,6,-5,-4,2,3,'waln')
    for x in(-11,11): put3(S,x,x,0,1,0,1,'gilt')
    put3(S,-1,0,7,7,2,3,'gilt'); return S
def theatre(w):
    r=random.Random(19); S={}; O_,H=25,45                                                       # the frame, quarter blocks: opening half width, height
    for x in range(-44,45):
        for z in range(-7,64):
            i=abs(x)<=O_ and z<=H-max(0,(abs(x)/O_)**2.4)*7
            if i: continue
            for d in range(2 if abs(x)>O_+7 or z>H+3 else 5):
                e=(abs(x)<=O_+2 and z<=H+2)
                S[(x,d-3,z)]='gilt' if e else 'burgcarv' if (x+z)%11 in(0,1) and (x-z)%11 in(0,1) else 'giltcarv' if abs(x) in(O_+7,O_+8,40) or z in(H+4,59) else 'curt' if d<2 and abs(x)>O_+8 else 'mahog'
    for sg in(-1,1):                                                                             # two pillars and two boxes
        for z in range(-7,47):
            for a,b in cellround(2.3+(1 if z%22 in(0,1,20,21) else 0)): S[(sg*31+a,3+b,z)]='gilt' if z%22 in(0,1,20,21) or (a+b+z)%7==0 else 'burgst'
        for z0 in(12,30):
            for a,b in cellround(8):
                if b>=-2: S[(sg*39+a,3+b,z0)]='gilt'; S[(sg*39+a,3+b,z0-1)]='giltcarv'
                if b>=-2 and math.hypot(a,b)>6.6: [S.__setitem__((sg*39+a,3+b,z0+q),'curt' if q<3 else 'gilt') for q in range(1,4)]
    for x in range(-15,16):                                                                      # the name board
        for z in range(47,58): S[(x,3,z)]='gilt' if abs(x)==15 or z in(47,57) else 'navy_wool'; S[(x,2,z)]='gilt'
    for x in range(-30,31):                                                                      # stage floor and front
        for y in range(-36,18): S[(x,y-14+0,-1)]='stagew' if (x//3)%2 else 'stagewb'
        for z in range(-7,-1): S[(x,4,z)]='gilt' if z in(-2,-7) else 'giltcarv' if x%6==0 else 'burgcarv'
    S2={p:b for p,b in S.items()}; emit(w,S2,.25,(PX,PRY-.25,-.02),near=nof,nm='thr'); bulbtext(w,MARK,(PX+.06,PRY+.86,13.1),.29,'#ffd070'); fr=[]
    for x in range(-24,25,3): z=(H-(abs(x)/O_)**2.4*7)*.25+.55; fr.append((PX+x*.25,PRY+.62,z))
    for z in range(1,38,3): fr+=[(PX+sg*(O_+1.4)*.25,PRY+.62,z*.25) for sg in(-1,1)]
    bulbs(w,fr,'#ffc860',.13,.75,.38,4); fl=[(PX+x*.25,PRY+1.18,.16) for x in range(-27,28,4)]; bulbs(w,fl,'#ffe0a0',.18,1.7,.42,5)
    F_={}                                                                                        # hall: carpet, rows of seats
    for x in range(-34,35):
        for y in range(8,50): F_[(x,y,-5)]='curt' if abs(x)<3 else 'burgst'
    emit(w,F_,.5,(PX-.25,PRY-3.2,.72),near=nof,nm='hall'); VS=[umbman(a,'camel','x','x',h) for a,h in(('navy_wool','inkb'),('burgst','inkb'),('mahog','inkb'),('nightst','inkb'))]; VS=[{p:b for p,b in V.items() if p[2]<37 and p[2]>9 and b not in('x','inkb') or (p[2]<36 and p[2]>24 and b=='inkb')} for V in VS]; P_=[]
    for q in range(6):
        for i in range(17):
            x=(i-8)*1.02+(q%2)*.5
            if abs(x)<.9: continue
            P_.append((VS[(i*3+q)%4],.0535,TR(PX+x,PRY+2.6+q*1.35,-2.05)@RZ(rad(180+r.uniform(-9,9)))))
    multiw('aud',P_,w,.02); CLD=[]
    for i in range(3): rr=random.Random(i+50); CLD.append({(x,0,z):'pskB' if math.hypot(x,z)<99 else 'paper' for x,y,z in lump([(0,0,0,9,1,5)]+[(rr.randint(-10,10),0,rr.randint(-2,2),rr.uniform(4,7),1,rr.uniform(3,5)) for _ in range(5)]) if y==0})
    for c_ in CLD:                                                                               # painted clouds: blue rim, pale middle
        for p in [p for p in c_ if any((p[0]+a,0,p[2]+b) not in c_ for a,b in((1,0),(-1,0),(0,1),(0,-1)))]: c_[p]='pskA'
    for i,(x,y,z,s_,v) in enumerate(((-4.2,-2.4,4.3,.12,.5),(4.5,-3.0,3.4,.12,-.4),(-2.6,-5.4,7.4,.13,.3),(3.4,-5.0,7.0,.13,-.6),(-5.2,-6.4,2.2,.15,.4),(5.4,-6.8,5.4,.15,-.3),(.6,-7.4,9.2,.15,.5),(0.2,-8.0,3.2,.17,-.4))):
        e=empty('pcl'); kid(noshadow(solo(CLD[i%3],s_,None,.30,'pcl',*SP(w))),e); th=cubes([((sx*s_*6,0,8),(.02,.02,14)) for sx in(-1,1)],plainmat('rope_','#c8a468',.3),None,'pcr'); th.visible_shadow=False; show(th,*SP(w)); th.parent=e; u0=lambda t,i=i:1-(1-min(1,max(0,(t-w.tin-.03*i)/.5)))**3
        anim(e,lambda t,x=x,y=y,z=z,v=v,u0=u0,i=i:((PX+x+.35*sin(t*v*2+i),y,z+.12*sin(t*1.4+i)+9*(1-u0(t))),(0,2.5*sin(t*1.2+i),0)),*SP(w),True,step=2)
    SU={(a,0,b):'labelg' if math.hypot(a,b)<11 else 'strB' for a,b in cellround(13)}; [SU.__setitem__((int(round(q*sin(k*pi/8))),0,int(round(q*cos(k*pi/8)))),'strC') for k in range(16) for q in range(15,21)]
    e=empty('psun'); kid(noshadow(solo(SU,.13,None,.45,'psun',*SP(w))),e); th=cubes([((0,0,9),(.03,.03,15))],plainmat('rope_','#c8a468',.3),None,'psr'); show(th,*SP(w)); th.parent=e; anim(e,lambda t:((PX-3.2,-8.6,8.2),(0,3*sin(t*.9),0)),*SP(w),True,step=2); halo(w,[((PX-3.2,-8.3,8.2),8)],'#ffd070',.4,1.7,.04)
    B_={}                                                                                        # beams under the roof with used puppets
    for y in range(-28,10,6): put3(B_,-34,34,y,y+1,46,47,'waln')
    for x in(-20,-8,8,20): put3(B_,x,x+1,-30,10,48,49,'mahog')
    emit(w,B_,.25,(PX,0,0),near=nof,nm='beam'); PU=[puppetS(a,b,h) for a,b,h in(('gsB','gsE','gsE'),('gsC','gsD','mahog'),('sadcd','gsE','dkbark'),('gsA','gsE','inkb'))]; k=0
    for g in range(4):
        P_=[]
        for i in range(8):
            x=(-3.9,-2.6,-1.4,1.4,2.6,3.9,-.2,.6)[i]+r.uniform(-.2,.2); y=1.0-g*1.7+r.uniform(-.3,.3); z=6.2+r.uniform(-.5,1.3)
            if i>5 and g<1: continue
            P_.append((PU[(i+g)%4],.052*r.uniform(.9,1.15),TR(x,y,z-11.6)@RZ(rad(180+r.uniform(-40,40))))); 
        e=empty('pup'); obs=multi('pup%d'%g,P_,None,.10); th=cubes([((M[0][3],M[1][3],(M[2][3]+42*s_)/2),(.012,.012,-(M[2][3]+42*s_))) for _,s_,M in P_],plainmat('rope_','#c8a468',.3),None,'pupr'); obs.append(th); [show(o,*SP(w)) for o in obs]; kid(noshadow(obs),e)
        anim(e,lambda t,g=g:((PX,0,11.6),(2.2*sin(t*1.5+g*1.3),2.6*sin(t*1.1+g*2),0)),*SP(w),True,step=2)
    BX={}                                                                                        # the crate he stands on
    for x in range(-5,5):
        for y in range(-4,4):
            for z in range(9): 
                e=(x in(-5,4))+(y in(-4,3))+(z in(0,8)); BX[(x,y,z)]='waln' if e>=2 or abs(x+.5)==z-.5 else 'walnc'
    prop(w,BX,.1111,(PX,-.86,0),0)
    for sg in(-1,1): halo(w,[((PX+sg*4.6,PRY-.8,10.2),3)],'#fff0d0',.5,1.6,.05)
    spots(w,[((PX-4.6,PRY-.9,10.4),(PX-.3,-.4,.4),(PX+.3,-.4,.4),2.0,'#ffe8c0',4.0),((PX+4.6,PRY-.9,10.4),(PX+.3,-.6,.6),(PX-.3,-.6,.6),2.0,'#ffc8d8',4.6)],.34)
    lamp(w,(PX+.2,2.7,1.0),'#ffe0b8',46,.7); lamp(w,(PX-2.4,1.6,4.2),'#fff0d8',120,.7); lamp(w,(PX+2.4,1.6,4.2),'#ffd0d8',90,.7); lamp(w,(PX,-3.5,6.5),'#ffb070',150,1.2); lamp(w,(PX,PRY+3.2,8),'#ffb060',260,1.4); lamp(w,(PX,-1,9.5),'#c8d4ff',130,1.4)
    orbs(w,('#ffe0a0',),60,(PX-3,PX+3,-3,3,.3,6),.03,.5,.12,8,.4,731)
# ---------------------------------------------------------------- E. the thorn wood, and the same wood in bloom
def _thorn(b):
    if b in('hedge','lfb','lfa','lime_leaves','lawnb'): return 'thA'
    if b.startswith('blos') or b in('bougp','mari','rose','white','wist1','wist2','lipB'): return 'thG' if b in('mari','lipB') else 'thB'
    return {'lawn':'thK','medA':'thK','medB':'thA','whpave':'nightst','plazac':'nightst','whpaveb':'thB','gilt':'thB','mhl':'nightst','mhcarv':'nightcarv','dkbark':'thA','seaa':'thK','pinkst':'nightst','lapis':'thK','rosedome':'thA','tealdome':'thA','whitedome':'nightst'}.get(b,b)
def thornwood(wd,wb):
    """same trees, arches and path twice: black thorns with embers, then flowers"""
    r=random.Random(27); S={}
    for x in range(-40,41):
        for y in range(-80,24):
            h=0 if abs(x)<9 else int(max(0,(abs(x)-9)*.12+1.6*nz(x,y,.12,5)))
            p=abs(x+1.4*sin(y*.16))<3.4; S[(x,y,h-1)]=('whpave' if (x+y)%2 else 'plazac') if p else 'whpaveb' if abs(x+1.4*sin(y*.16))<4.4 else 'medA' if nz(x,y,.2,8)>0 else 'medB'
            if not p and h>=0 and abs(x)>5 and r.random()<.12: S[(x,y,h)]=r.choice(('hedge','blos1','bougp','mari','white'))
    for i,y in enumerate((3,-6,-14,-23,-33)):                                                    # ribs over the path
        R=8 if i else 9
        for a in range(0,181,3):
            th=rad(a); x=R*cos(th)*(1+.10*sin(a*.2+i)); z=(R+4)*sin(th)+1.2*sin(a*.13+i*2); q=1.3-.5*sin(th)
            for u,v in((0,0),(1,0),(0,1),(1,1)): S[(int(x)+u,y+v,int(z)+(u&v))]='hedge' if (a//3+u)%3 else ('blos1','bougp','blos3','mari')[(a//3+i)%4]
            if a%12==0:                                                                          # spikes, later blossoms
                nx,nz_=cos(th),sin(th)
                for k in range(1,4 if a%24 else 5): S[(int(x+nx*k),y,int(z+nz_*k))]=('dkbark' if k<3 else 'lipB'); (S.__setitem__((int(x-nx*k),y+1,int(z-nz_*k)),'dkbark' if k<2 else 'blos1') if k<3 and z>6 else None)
    for x in range(-13,14):                                                                      # the last gate with its rose window
        for z in range(0,34):
            q=math.hypot(x,z-20); a=abs(x)<=4 and z<=12-(max(0,abs(x)-1)**2)*.3
            if a or z>34-abs(x)*1.1: continue
            S[(x,-46,z)]='gilt' if abs(q-7)<.7 or abs(q-3)<.5 else ('lipB' if int((math.atan2(z-20,x)+pi)/tau*12)%2 else 'mari') if q<7 else 'mhcarv' if (x+z)%7==0 or abs(x)>11 else 'mhl'
    for sg in(-1,1): tower(S,sg*16,-46,0,3,36,dict(wall='mhl',carve='mhcarv',jalit='mari'),False); dome(S,sg*16,-46,37,5,'rosedome','gilt')
    emit(wd,{p:_thorn(b) for p,b in S.items()},.5,(PX-.25,0,0),near=nof,nm='wood'); emit(wb,S,.5,(PX-.25,0,0),near=nof,nm='wood'); T_={}
    for i,(x,y) in enumerate(((-17,-8),(18,-12),(-19,-28),(19,-30),(-16,12),(17,10),(-28,-50),(28,-52),(-32,-16),(33,-20))): oldtree(T_,x,y,1,14+i%4,9+i%3,'dkbark',(('blos1','blos3','white'),('blos2','bougp','white'),('lime_leaves','lfb','mari'))[i%3],random.Random(i+3),6,('wist1','wist2','lfb'))
    D_={p:_thorn(b) for p,b in T_.items()}; D_={p:b for p,b in D_.items() if b=='thA' and T_[p]=='dkbark' or hash(p)%5<2}; emit(wd,D_,.5,(PX-.25,0,0),near=nof,nm='wtr'); emit(wb,T_,.5,(PX-.25,0,0),near=nof,nm='wtr',em=.06)
    slabk(wd,-200,200,-240,60,-.55,'#141c28',.02); slabk(wb,-200,200,-240,60,-.55,'#6cb85a',.05)
    glowball(wd,'pmoon',15,2.4,'#dff4ff',2.2,(PX+3,-150,44),'y',None,'#7ae0e8'); halo(wd,[((PX+3,-146,44),190)],'#6ad0e0',.5,1.5,.03,near_=20); stars(wd,300,(0,0,10),170,240,.8,73,2.6); puffs(wd,[(PX-46,-130,40,3,1,1.4),(PX+44,-135,50,3,2,-1.2)],('cdB','cdC','navy_wool'),em=.05)
    halo(wd,[((PX+x,y,z),7) for x,y,z in((-5,-6,.6),(5,-9,.6),(-4,-15,.8),(4,-19,1),(0,-24,1.4),(-7,1,.4),(7,-2,.4),(0,-11,3),(0,-20,4),(-3,-27,5),(4,-27,5))],'#58b0c0',.34,1.5,.15,near_=3); orbs(wd,('#ff5a5a','#ff9a6a'),90,(PX-6,PX+6,-16,3,.3,5),.05,.8,.35,8,.5,741); fall(wd,('#2a2038','#4a3458'),150,(PX-6,PX+6,-10,4,.1,6),(.5,.3,-.6),.12,.7,2.2,'petal',.12,742,1.4); butterflies(wd,(('#0c0814','#1a1028'),),24,(PX-6,PX+6,-16,-1,2.6,6),.42,9,1.9,2.4)
    glowball(wb,'gsn',15,2.6,'#ffe08a',3.2,(PX+3,-190,56),'y',None,'#ffb070'); halo(wb,[((PX+3,-184,56),300)],'#ffd090',.6,1.5,.03,near_=20); puffs(wb,[(PX-50,-160,56,3,1,1),(PX+44,-170,64,3,2,-1),(PX-6,-165,96,3,3,1)],('white','cnA','cnB'),em=.2); rays(wb,None,[((PX-12,-50,24),(PX+x,1,0),2.4) for x in(-3.5,-1,2)],'#fff0c0',.6,.34,wb.tin+.3)
    fall(wb,('#ffc4dc','#ffffff','#ff9dc3','#ffd070'),520,(PX-6,PX+6,-10,4,.1,7),(.3,.25,-.75),.13,.6,2.4,'petal',.45,743,1.2); fall(wb,('#ff7aa8','#ffd24a','#ffffff'),160,(PX-6,PX+6,-10,4,.1,7),(.3,.2,-.7),.18,.6,2.3,'flower',.45,744,1.4); butterflies(wb,(('#ffb03a','#fff0b0'),('#7ac8ff','#f0faff'),('#ff8ac0','#fff0fa')),30,(PX-4.5,PX+4.5,-8,1,.7,3.6),.24,10,1.0,2.2); orbs(wb,('#fff0a0','#ffc0d8'),80,(PX-6,PX+6,-12,3,.3,5),.05,.8,.3,8,.5,745)
    lamp(wd,(PX+1.6,2.8,3.0),'#b8e0f0',60,1.0); lamp(wd,(PX,-5,3.5),'#58c8d8',420,1.4); lamp(wd,(PX,-13,4),'#58c8d8',520,1.6); lamp(wd,(PX-2.2,-1.6,1.0),'#ff5a4a',40,.8); lamp(wb,(PX+1.6,2.8,3.0),'#fff2e0',70,1.0); lamp(wb,(PX,-5,3.5),'#ffd890',220,1.4)
# ---------------------------------------------------------------- F. one water, two worlds
def twoworlds(w):
    """night above, day below, the same towers and trees upside down"""
    r=random.Random(33); S={}
    for i,(x,y,R,h) in enumerate(((-15,-26,3,22),(15,-28,3,26),(-26,-40,4,32),(27,-44,4,30),(-8,-60,5,40),(9,-62,5,36),(-40,-60,5,30),(41,-64,5,34))): tower(S,x,y,0,R,h,dict(wall='mhl',carve='mhcarv',jalit='warmwin'),False); dome(S,x,y,h+1,R+2,('rosedome','tealdome')[i%2],'gilt')
    for i,(x,y) in enumerate(((-11,-14),(12,-16),(-20,-20),(21,-22),(-30,-30),(32,-34),(-14,8),(15,8))): blossom(S,x,y,0,8,6,('blos1','blos3','white') if i%2 else ('lfa','lfb','lime_leaves'),r,'dkbark',5)
    for i,(x,y,n) in enumerate(((-15,-24,9),(15,-26,9),(-26,-38,10),(27,-42,10),(0,-62,16),(-41,-60,12),(41,-62,12),(-14,8,5),(15,8,5),(-11,-14,4),(12,-16,4))):
        for a,b in cellround(n): S.setdefault((x+a,y+b,0),'medA' if (a*b)%3 else 'medB')
    nf={'mhl':'nightst','mhcarv':'nightcarv','warmwin':'nightjalil','rosedome':'darkdome','tealdome':'nightcarv','medA':'dkgrass','medB':'thK','blos1':'wist1','blos3':'wist2','white':'cryv','lfa':'teald','lfb':'dkgrass','lime_leaves':'teald','dkbark':'thA'}
    emit(w,{p:nf.get(b,b) for p,b in S.items()},.5,(PX,0,0),near=nof,nm='upw',em=.12); emit(w,{(x,y,-z-1):b for (x,y,z),b in S.items()},.5,(PX,0,0),near=nof,nm='dnw',em=.42)
    me=bpy.data.meshes.new('dayd'); vs,fs,cs=[],[],[]; R=235; n=24; m=9                         # the day sky: a bowl under the water
    for j in range(m+1):
        th=j/m*pi/2
        for i in range(n): a=i/n*tau; vs.append((R*cos(th)*cos(a),R*cos(th)*sin(a),-R*sin(th)-.4)); cs.append((*[lerp(p,q,min(1,j/m*1.5)) for p,q in zip(lin('#ffc49a'),lin('#5aa8f4'))],1))
    for j in range(m):
        for i in range(n): fs.append((j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i))
    me.from_pydata(vs,[],fs); q=me.color_attributes.new('col','FLOAT_COLOR','POINT'); q.data.foreach_set('color',np.array(cs,'f').ravel()); mt=bpy.data.materials.new('dayd'); nt=mt.node_tree; nt.nodes.clear(); o_=nt.nodes.new('ShaderNodeOutputMaterial'); em=nt.nodes.new('ShaderNodeEmission'); at_=nt.nodes.new('ShaderNodeAttribute'); at_.attribute_name='col'; nt.links.new(at_.outputs[0],em.inputs[0]); nt.links.new(em.outputs[0],o_.inputs[0]); me.materials.append(mt); o=link(bpy.data.objects.new('dayd',me)); o.visible_shadow=False; showcut(o,w)
    g=NTm('wsk'); mt,nt,mx=g; em=[k for k in nt.nodes if k.type=='EMISSION'][0]; em.inputs[0].default_value=(*lin('#bfe4ff')[:3],1); em.inputs[1].default_value=.9; mx.inputs[0].default_value=.10; me=bpy.data.meshes.new('wsk'); me.from_pydata([(-120,-160,0),(120,-160,0),(120,30,0),(-120,30,0)],[],[(0,1,2,3)]); me.materials.append(mt); o=link(bpy.data.objects.new('wsk',me)); o.visible_shadow=False; showcut(o,w)      # the skin of the water
    for k in range(5):                                                                           # rings run out from their feet
        o=cubes([((cos(i/160*tau),sin(i/160*tau),0),(.03,.03,.006)) for i in range(160)],plainmat('rgw','#d8f0ff',1.1,fog=False),None,'rgw'); o.visible_shadow=False; e=empty('rgw'); o.parent=e; show(o,*SP(w)); anim(e,lambda t,k=k:((PX,0,.004),(0,0,20*k),.05+2.3*(((t*.55+k/5)%1.0)**1.2)),*SP(w),True,True)
    glowball(w,'nmoon',14,1.9,'#e4ecff',2.4,(PX-22,-150,46),'y',None,'#9ab0ff'); halo(w,[((PX-22,-146,46),170)],'#8aa0ff',.45,1.5,.03,near_=20); glowball(w,'dsun',14,1.9,'#ffe08a',3.4,(PX+22,-150,-46),'y',None,'#ffb060'); halo(w,[((PX+22,-146,-46),220)],'#ffd080',.7,1.5,.03,near_=20)
    it=[]
    while len(it)<620:
        v=V3((r.gauss(0,1),r.gauss(0,1),abs(r.gauss(0,1)))).normalized(); q_=v*r.uniform(170,230); (it.append((tuple(q_),(r.choice((.5,.7,1,1.4)),)*3)) if q_.z>5 else None)
    o=cubes(it,plainmat('star3.4','#e4ecff',3.4,fog=False),w,'stars'); o.visible_shadow=False; aurora(w,[(-120,120,-160,12,56,'#5a7aff','#c08aff',4.0)],.6)
    puffs(w,[(PX-54,-120,34,2.6,1,1),(PX+50,-130,44,2.6,2,-1)],('nuffa','nuffb','nuffc'),em=.15); puffs(w,[(PX+54,-120,-36,2.6,3,1),(PX-46,-130,-46,2.6,4,-1),(PX+6,-140,-70,3,5,1)],('white','cnA','cnB'),em=.55)
    orbs(w,('#a8c8ff','#ffffff'),110,(PX-6,PX+6,-10,2,.2,6),.05,.8,.3,8,.5,751); fall(w,('#ffc4dc','#ffffff','#ffd070'),260,(PX-6,PX+6,-10,2.4,-6.5,-.1),(.3,.2,.75),.13,.6,2.2,'petal',.7,752,1.2)
    lots=[((PX+r.uniform(-9,9),-r.uniform(3,16),.02),r.uniform(.04,.07),('pink','violet','white')[i%3],-1,.9) for i in range(16)]; blooms(w,lots,0,em=.5)
    lamp(w,(PX+1.2,3.0,2.2),'#d8e4ff',50,.8); lamp(w,(PX-1.2,3.0,-2.2),'#fff0d0',62,.8); lamp(w,(PX+1.5,-2.4,-3.2),'#ffc860',170,1.0); lamp(w,(PX-1.8,-2.6,3.4),'#7a9aff',150,1.0)
# ---------------------------------------------------------------- G. the garden of mirrors
GLW,GLH=1.16,2.12
def mirframe(top='gilt'):
    """golden frame round a tall mirror, 0.07 m cells, looks to +y, stands on z=0"""
    S={}; hw,H=9,33
    for x in range(-hw-3,hw+4):
        for z in range(0,H+6):
            zt=H-(abs(x)/hw)**2.6*4 if abs(x)<=hw else 0
            if abs(x)<hw and 1<z<zt-1: S[(x,-1,z)]='mhl'; continue
            q=z<=H+3-(abs(x)/(hw+3))**2.6*5
            if q: S[(x,0,z)]='giltcarv' if (x+z)%4 else 'gilt'; S[(x,-1,z)]='gilt'; (S.__setitem__((x,1,z),'gilt') if abs(x) in(hw,hw+3) or z in(0,1) else None)
    for a,b in cellround(3): S[(a,1,H+4+b)]=('bougp','blos3','curt')[(a+b)%3]
    for sg in(-1,1):
        for k in range(16): S[(sg*(hw+2+k%2),2,k*2)]=('blos1','hedge','blos3','hedge')[k%4]; S[(sg*(hw+3),1,k*2+1)]='hedge'
        put3(S,sg*(hw+1)-1,sg*(hw+1)+1,-4,4,0,1,'gilt')
    return S
def mirrorat(w,x,y,rz,ex,frame):
    """a mirror with a picture of the story in it"""
    prop_(w,frame,.07,(x,y,0),rz); me=bpy.data.meshes.new('mpic'); a=GLW/2+.06; k=(GLW/GLH)/(4/3)/2; me.from_pydata([(a,.0,.10),(-a,.0,.10),(-a,.0,.10+GLH+.06),(a,.0,.10+GLH+.06)],[],[(0,1,2,3)]); u=me.uv_layers.new(); u.data.foreach_set('uv',[.5-k,0,.5+k,0,.5+k,1,.5-k,1]); me.materials.append(picmat('mp%d%d'%(int(x*10),int(y*10)),ex,.95)); o=link(bpy.data.objects.new('mpic',me)); o.location=(x,y,0); o.rotation_euler=(0,0,rad(rz)); o.visible_shadow=False; showcut(o,w); return o
def mirrorgarden(w,pics,skip):
    """a round lawn with tall mirrors. pics: [(angle, picture)], skip: place kept free for the last mirror"""
    r=random.Random(44); S={}
    for x in range(-40,41):
        for y in range(-60,30):
            d=math.hypot(x,y); p=abs(math.sin(math.atan2(y,x)*6)); S[(x,y,-1)]=('marble' if (x+y)%2 else 'pinkst') if d<9 else 'gilt' if d<9.9 else 'mhcarv' if d<13 else ('whpave' if (x+y)%2 else 'plazac') if abs(x)<4 else 'lawn'
    for x in range(-40,41):
        for y in range(-56,26):
            d=math.hypot(x,y)
            if 19<d<22 and abs(x)>4 or (abs(abs(x)-7)<1.4 and y<-20): 
                for z in range(0,7 if d<22 else 9): S[(x,y,z)]='hedge' if r.random()<.86 else r.choice(('blos1','blos3','white','bougp'))
    for i in range(10):
        a=(i+.5)/10*tau; x,y=int(16*cos(a)),int(16*sin(a)); 
        for z in range(9): [S.__setitem__((x+u,y+v,z),'hedge') for u,v in cellround(1.6*(1-(z%3)/4)+.5)]
        S[(x,y,9)]='gilt'
    for x,y in((-17,-30),(18,-32),(-20,-50),(21,-52),(-30,-14),(31,-16),(-30,10),(30,10)): blossom(S,x,y,0,9,7,('blos1','blos3','white') if x<0 else ('wist1','blos2','white'),r,'dkbark',5)
    tierfountain(S,0,-34,0); emit(w,S,.5,(PX-.25,0,0),near=nof,nm='mgd'); fr=mirframe()
    for a,ex in pics: mirrorat(w,PX+2.95*sin(rad(a)),-2.95*cos(rad(a)),a,ex,fr)
    P_=[]; 
    for i in range(14):
        a=rad(i/14*360+13); q=8.2; x,y=q*sin(a),-q*cos(a)
        if abs(x)<1.7 and y<0: continue
        P_.append((fr,.075,TR(PX+x,y,0)@RZ(a)))
    multiw('mfr',P_,w,.05); cubes([],plainmat('x','#ffffff'),w) if False else None
    for M in [p[2] for p in P_]:                                                                 # far mirrors shine with the sky
        me=bpy.data.meshes.new('mg'); me.from_pydata([(.64,.02,.10),(-.64,.02,.10),(-.64,.02,2.4),(.64,.02,2.4)],[],[(0,1,2,3)]); me.materials.append(plainmat('mgl','#ffd8c8',.75)); o=link(bpy.data.objects.new('mg',me)); o.matrix_world=M; o.visible_shadow=False; showcut(o,w)
    slabk(w,-200,200,-240,60,-.55,'#7cc06a',.05); glowball(w,'msun',15,2.4,'#ffdc8a',3.2,(PX-20,-180,40),'y',None,'#ff9a8a'); halo(w,[((PX-20,-175,40),280)],'#ffb890',.6,1.5,.03,near_=20); puffs(w,[(PX-50,-150,50,3,1,1),(PX+36,-160,58,3,2,-1),(PX+2,-155,86,3,3,1)],('pascloud','cnA','cnB'),em=.25)
    fall(w,('#ffc4dc','#ffffff','#ff9dc3'),320,(PX-6,PX+6,-9,5,.1,6),(.3,.25,-.7),.12,.6,2.4,'petal',.4,761,1.2); orbs(w,('#fff0c0','#ffc8e0'),90,(PX-6,PX+6,-8,5,.3,5),.05,.8,.3,8,.5,762); butterflies(w,(('#7ac8ff','#f0faff'),('#ffb03a','#fff0b0')),18,(PX-5,PX+5,-6,3,.8,3),.22,11,1.0,2.2)
    lamp(w,(PX,0,4.2),'#fff0dc',90,1.0); fountain(w,[((PX,-17,8),1.2,1.6),((PX,-17,4.4),1.0,3.0)])
# ---------------------------------------------------------------- H. sunrise over the clouds
def sunterrace(w):
    """a round flower terrace over a sea of clouds, islands with trees and waterfalls, a great sun"""
    r=random.Random(52); S={}
    for x in range(-16,17):
        for y in range(-16,17):
            d=math.hypot(x,y)+.6*nz(x,y,.4,2)
            if d<13:
                k=int((math.atan2(y,x)+pi)/tau*16)%2; S[(x,y,-1)]='gilt' if abs(d-5.4)<.5 or abs(d-9.6)<.5 else ('marble' if k else 'pinkst') if d<5 else ('hcream' if k else 'marble') if d<9.4 else 'lawn'; S[(x,y,-2)]='mhcarv'; [S.__setitem__((x,y,-3-q),'rockm' if q%2 else 'clfB') for q in range(int(max(0,(13-d)*1.1)))]
                if 10<d<12.8 and y<8: S[(x,y,0)]='hedge' if r.random()<.5 else r.choice(('blos1','blos3','bougp','white','mari')); (S.__setitem__((x,y,1),r.choice(('blos1','bougp','white'))) if r.random()<.35 and abs(x)>4 else None)
    for sg in(-1,1):
        blossom(S,sg*14,-9,0,10,6,('blos1','blos3','white') if sg<0 else ('blos2','bougp','white'),r,'dkbark',6)
        for y in(-11,): tower(S,sg*7,y,0,1,8,dict(wall='mhl',carve='mhcarv',jalit='mhl'),False); S[(sg*7,y,9)]='strA'
    emit(w,S,.5,(PX-.25,0,0),near=nof,nm='ter'); I_={}
    for i,(x,y,z,n) in enumerate(((-34,-60,-8,11),(38,-70,-4,13),(-58,-100,4,15),(62,-110,10,16),(-20,-130,12,12),(24,-140,2,14))): isl(I_,x,y,z,n,'lawn','rockm',.24,1,1,1.3,i); blossom(I_,x,y,z,8,7,(('blos1','blos3','white'),('mari','lemonb','white'),('wist1','wist2','white'))[i%3],r,'dkbark',5); put3(I_,x+n//2,x+n//2+2,y+n-4,y+n-4,z-22,z-1,'cryb')
    emit(w,I_,.8,(PX,0,0),near=nof,nm='isl8',em=.06)
    puffs(w,[(PX+r.uniform(-90,90),-r.uniform(34,150),-r.uniform(20,30),r.uniform(2.4,3.8),i%6,r.uniform(-.8,.8)) for i in range(26)]+[(PX-26,-24,-22,2.0,1,.5),(PX+26,-22,-24,2.0,2,-.5),(PX+40,20,-26,2.4,3,.4),(PX-40,16,-26,2.4,4,.4)],('pascloud','cnA','cnB'),em=.25)
    glowball(w,'hsun',19,2.6,'#ffd070',3.0,(PX,-190,26),'y',None,'#ff9a5a'); halo(w,[((PX,-184,26),330)],'#ffb060',.62,1.5,.03,near_=20); halo(w,[((PX,-180,26),150)],'#ffe8b0',.5,1.6,.03,near_=20)
    fall(w,('#ffc4dc','#ffffff','#ff9dc3','#ffd8a0'),300,(PX-4,PX+4,-6,4,-.5,5),(.3,.2,-.55),.10,.6,2.2,'petal',.45,771,1.1); orbs(w,('#ffe8a0','#ffc0d8'),110,(PX-5,PX+5,-8,3,.2,5),.045,.7,.25,8,.55,772); butterflies(w,(('#ffb03a','#fff0b0'),('#ff8ac0','#fff0fa')),14,(PX-4,PX+4,-6,-1.2,.6,2.2),.20,12,1.0,2.2)
    lamp(w,(PX+.2,2.8,2.4),'#fff0e0',64,1.0); lamp(w,(PX,-3.0,2.6),'#ffb868',130,1.0)
