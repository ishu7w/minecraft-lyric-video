# engine: textured block worlds that rebuild in a wave, jointed Minecraft people, block letters, one camera
import bpy, json, math, random, os
import numpy as np
from mathutils import Vector as V3, Matrix, noise
HERE=os.path.dirname(os.path.abspath(__file__)); IDX=json.load(open(HERE+'/atlas.json')); ROWS=int.from_bytes(open(HERE+'/atlas.png','rb').read(24)[20:24],'big')//16; sin,cos,pi,tau,rad=math.sin,math.cos,math.pi,math.tau,math.radians
FPS=30
def lin(h): return [((c/12.92) if c<=.04045 else ((c+.055)/1.055)**2.4) for c in (int(h.lstrip('#')[i:i+2],16)/255 for i in (0,2,4))]
def sm(t,a,b): u=min(max((t-a)/(b-a),0),1); return u*u*(3-2*u)
def lerp(a,b,u): return a+(b-a)*u
def link(o): bpy.context.scene.collection.objects.link(o); return o
def show(o,a,b):       # visible only from second a to b
    for f,h in ((-5,a>0),(a*FPS-.5,False),(b*FPS+.5,True)):
        if f==-5 and a<=0: h=False
        o.hide_render=o.hide_viewport=h; o.keyframe_insert('hide_render',frame=f); o.keyframe_insert('hide_viewport',frame=f)
def showcut(o,w):      # a world that is swapped while the picture is full of one thing: exactly on the frame
    a,b=w.tin*FPS-(0 if w.enter=='cut' else .5),(w.tout*FPS if w.leave=='cut' else (w.tout+2.35)*FPS+.5) if w.tout<90 else 9e4
    for f,h in ((-5,w.tin>0),(a,False),(b,True)):
        if f==a and w.tin<=0: continue
        o.hide_render=o.hide_viewport=h; o.keyframe_insert('hide_render',frame=f); o.keyframe_insert('hide_viewport',frame=f)
# ---- distance haze shared by every material ----
def foggroup():
    g=bpy.data.node_groups.get('FOG')
    if g: return g
    g=bpy.data.node_groups.new('FOG','ShaderNodeTree'); g.interface.new_socket('S',in_out='INPUT',socket_type='NodeSocketShader'); g.interface.new_socket('S',in_out='OUTPUT',socket_type='NodeSocketShader'); n=g.nodes.new; L=g.links.new
    i=n('NodeGroupInput'); o=n('NodeGroupOutput'); c=n('ShaderNodeCameraData'); col=n('ShaderNodeRGB'); col.name='C'; k=n('ShaderNodeValue'); k.name='K'
    m=n('ShaderNodeMath'); m.operation='MULTIPLY'; L(c.outputs['View Distance'],m.inputs[0]); L(k.outputs[0],m.inputs[1]); p=n('ShaderNodeMath'); p.operation='POWER'; p.inputs[1].default_value=1.6; L(m.outputs[0],p.inputs[0]); q=n('ShaderNodeMath'); q.operation='MULTIPLY'; q.inputs[1].default_value=-1; L(p.outputs[0],q.inputs[0]); e=n('ShaderNodeMath'); e.operation='EXPONENT'; L(q.outputs[0],e.inputs[0])
    em=n('ShaderNodeEmission'); L(col.outputs[0],em.inputs[0]); lp=n('ShaderNodeLightPath'); mx=n('ShaderNodeMixShader'); L(e.outputs[0],mx.inputs[0]); L(em.outputs[0],mx.inputs[1]); L(i.outputs[0],mx.inputs[2]); L(mx.outputs[0],o.inputs[0]); return g
def out(nt,sock,alpha=None):
    n=nt.nodes.new; L=nt.links.new; f=n('ShaderNodeGroup'); f.node_tree=foggroup(); L(sock,f.inputs[0]); s=f.outputs[0]
    if alpha is not None: tp=n('ShaderNodeBsdfTransparent'); ms=n('ShaderNodeMixShader'); L(alpha,ms.inputs[0]); L(tp.outputs[0],ms.inputs[1]); L(s,ms.inputs[2]); s=ms.outputs[0]
    o=n('ShaderNodeOutputMaterial'); L(s,o.inputs[0])
def atlasmat(name,see=False):
    m=bpy.data.materials.get(name)
    if m: return m
    m=bpy.data.materials.new(name); nt=m.node_tree; nt.nodes.clear(); n=nt.nodes.new; L=nt.links.new
    t=n('ShaderNodeTexImage'); t.image=bpy.data.images.load(HERE+'/atlas.png',check_existing=True); t.interpolation='Closest'; a=n('ShaderNodeAttribute'); a.attribute_name='AO'; mx=n('ShaderNodeVectorMath'); mx.operation='MULTIPLY'; L(t.outputs[0],mx.inputs[0]); L(a.outputs['Color'],mx.inputs[1])
    p=n('ShaderNodeBsdfPrincipled'); p.inputs['Roughness'].default_value=.85; p.inputs['Specular IOR Level'].default_value=.15; L(mx.outputs[0],p.inputs['Base Color']); L(t.outputs[0],p.inputs['Emission Color']); L(a.outputs['Alpha'],p.inputs['Emission Strength']); s=p.outputs[0]
    if os.path.exists(HERE+'/atlas_n.png') and name!='mc_see':                    # shader-pack relief: every pixel of a block has its own lean and shine
        tn=n('ShaderNodeTexImage'); im_=bpy.data.images.load(HERE+'/atlas_n.png',check_existing=True); im_.colorspace_settings.name='Non-Color'; im_.alpha_mode='CHANNEL_PACKED'; tn.image=im_; tn.interpolation='Closest'; nm_=n('ShaderNodeNormalMap'); nm_.inputs['Strength'].default_value={'mc_shiny':.10,'mc_leaf':.5}.get(name,.85); L(tn.outputs[0],nm_.inputs['Color']); L(nm_.outputs[0],p.inputs['Normal'])
        if name=='mc_solid': rr_=n('ShaderNodeMapRange'); rr_.inputs[3].default_value=.92; rr_.inputs[4].default_value=.42; L(tn.outputs[1],rr_.inputs[0]); L(rr_.outputs[0],p.inputs['Roughness']); p.inputs['Specular IOR Level'].default_value=.32
    if name=='mc_shiny': p.inputs['Roughness'].default_value=.12; p.inputs['Specular IOR Level'].default_value=.6
    if name=='mc_gold': p.inputs['Roughness'].default_value=.25; p.inputs['Metallic'].default_value=.55
    if see=='leaf': tr=n('ShaderNodeBsdfTranslucent'); L(mx.outputs[0],tr.inputs[0]); ad=n('ShaderNodeMixShader'); ad.inputs[0].default_value=.38; L(p.outputs[0],ad.inputs[1]); L(tr.outputs[0],ad.inputs[2]); s=ad.outputs[0]
    out(nt,s,t.outputs[1] if see else None); return m
PLANT={'tall_grass','poppy','tulip','dandelion','cornflower','wheat','mustard','lavender','daisy','sunflower'}; FLAT={'lily'}; SEE={'oak_leaves','spruce_leaves','cherry_leaves','maple_leaves','gold_leaves','palm_leaves','time_leaves','lime_leaves','dark_leaves','glass'}|PLANT|FLAT
SHINY={'pblk','kobs','cobs','gblk'}; PLANT|={'cvin','cvib','tulR','tulP','tulW','tulY','tulV','tulO'}; SEE|={'cvin','cvib','azal_leaves','azaf_leaves','tulR','tulP','tulW','tulY','tulV','tulO'}; BUSHY=False
GLOWB={'rshrc':.30,'rshrs':.22,'paper':.30,'paperb':.24,'crackb':3.0,'cdA':.2,'cdB':.16,'cdC':.12,'cnA':.24,'cnB':.2,'cnC':.16,'inkg':.8,'lfc':.3,'pale':.35,'waxa':.24,'waxb':.22,'waxr':.16,'waxhot':1.0,'waxglow':.62,'cryc':.55,'crym':.75,'icest':.16,'icecarv':.18,'icejalil':.9,'icejali':.2,'tilice':.12,'icefl':.10,'iceflb':.10,'timwin':1.4,'snowr':.14,'nightjalil':1.2,'nightcarv':.12,'burgjalil':1.3,'burgcarv':.10,'brass':.18,'brasscarv':.12,'whjalil':.7,'whst':.10,'whcarv':.10,'rosegold':.14,'rosecarv':.10,'tealg':.7,'eyew':.9,'coralb':.24,'lemonb':.26,'skyb':.22,'sailw':.24,'bougp':.20,'bougl':.24,'lakeice':.14,'seaa':.16,'seab':.2,'pinew':.12,'whpave':.05,'blos1':.16,'blos2':.18,'blos3':.14,'blos4':.20,'wist1':.26,'wist2':.32,'puffa':.40,'puffb':.36,'puffc':.32,'nuffa':.34,'nuffb':.30,'nuffc':.26,'warmwin':1.5,'sandjalil':.95,'mhjalil':1.0,'ruinjalil':1.1,'gilt':.30,'giltcarv':.16,'whitedome':.18,'inlay':.10,'whaleb':.55,'whalew':.8,'whale':.12,'peab':.15,'peag':.2,'horn':.22,'hornr':.2,'skin_':.1,'sunf':1.25,'sunh':1.6,'sunc':1.1,'mushc':1.5,'mushp':1.4,'tear':.9,'mari':.38,'marid':.34,'moonb':.80,'moond':.62,'joycl':.42,'sadcl':.10,'steps':.35,'cryb':.42,'cryv':.40,'cryt':.36,'shine':1.6,'dial':.95,'mirrorb':.9,'pascloud':.25,**{'rb%d'%q:.42 for q in range(7)},'glowstone':1.5,'lantern':2.2,'window_lit':1.3,'lampbox':1.9,'lampbox_pink':1.7,'starblock':1.5,'yggvein':1.3,'time_leaves':.30,'hrt':.9,'hrtd':.45,'hrth':1.2,'gwin':1.1,'winlitA':.85,'winlitB':.85,'winlitC':.85,'winlitD':.85,'winlitR':.9,'heartglow':1.0,'magma':2.4,'lavacore':1.0,'eyeglow':3.5,'redlamp':2.4,'greenlamp':2.4,'tower1lit':.9,'tower2lit':.9}
GLOWB.update({'sclk':.16,'sclv':.9,'soulL':2.6,'ench':.7,'pice':.10,'bice':.18,'dscz':.10}); SEE|={'jng_leaves'}; SHINY|={'bice'}
GLOWB.update({'shrm':1.7,'lava':2.6,'portal':2.4,'cobs':.5,'erod':2.6,'eeye':1.1,'gbry':2.2,'cvib':.7,'fbl':3.0,'elyG':1.6,'sblm':.22,'crim_log':.16,'amth':.25,'endp':1.0,'endq':1.0,'cwart':.10,'nyl_top':.06,'chorf':.18,'leafP':.2,'ghA':.10,'ends':.04})
def tile(b,f):
    if b=='grass': return 'grass_top' if f==5 else 'dirt' if f==4 else 'grass_side'
    if b.endswith('_log') and f>=4: return b+'_top'
    if b=='nyl': return 'nyl_top' if f==5 else 'nrk' if f==4 else 'nyl_side'
    if b=='efrm': return 'efrm_top' if f==5 else 'ends' if f==4 else 'efrm_side'
    if b=='dsst' and f>=4: return 'dssT'
    if b=='bslt' and f>=4: return 'bslt_top'
    if b=='endp': return ('endp','endq')[f%2]
    if b=='meadow': return 'meadow' if f==5 else 'dirt'
    if b=='snow_grass': return 'packed_snow' if f!=4 else 'dirt'
    return b
DIR=[((1,0,0),(0,1,0)),((-1,0,0),(0,-1,0)),((0,1,0),(-1,0,0)),((0,-1,0),(1,0,0)),((0,0,-1),(1,0,0)),((0,0,1),(1,0,0))]; UP=[(0,0,1)]*4+[(0,-1,0),(0,1,0)]
# ---- the wave: every block grows in or shrinks away when the wave reaches it ----
STYLES={'grow':((0,0,0),.46),'drop':((0,0,16),.70),'rise':((0,0,-10),.60),'slide':((24,0,0),.70),'cut':((0,0,0),.001),'flip':((0,0,0),.46),'swirl':((0,0,7),.80),'boom':((0,0,0),1.05)}   # how blocks arrive or leave: from where (x is outwards), seconds
LW={'cut':0,'flip':0,'boom':0}          # how long a set waits before it leaves
def wavegroup(name,tin,tout,enter='grow',leave='grow',px=.5,ctr=None):
    g=bpy.data.node_groups.new('WAVE_'+name,'GeometryNodeTree'); g.interface.new_socket('G',in_out='INPUT',socket_type='NodeSocketGeometry'); g.interface.new_socket('G',in_out='OUTPUT',socket_type='NodeSocketGeometry'); n=g.nodes.new; L=g.links.new
    i=n('NodeGroupInput'); o=n('NodeGroupOutput'); st=n('GeometryNodeInputSceneTime'); pos=n('GeometryNodeInputPosition'); sp=n('GeometryNodeSetPosition')
    def at(nm,ty): a=n('GeometryNodeInputNamedAttribute'); a.data_type=ty; a.inputs[0].default_value=nm; return a.outputs[0]
    def M(op,a,b=None,clamp=False):
        m=n('ShaderNodeMath'); m.operation=op; m.use_clamp=clamp
        for k,v in enumerate((a,b)):
            if v is None: continue
            if isinstance(v,(int,float)): m.inputs[k].default_value=v
            else: L(v,m.inputs[k])
        return m.outputs[0]
    c=at('c','FLOAT_VECTOR'); d=at('d','FLOAT'); T=st.outputs['Seconds']
    if enter=='cut': tin-=.012          # complete on the very first picture of a hard change
    de=M('ADD',M('MULTIPLY',d,0.0 if enter=='cut' else 1.0),.12 if enter=='flip' else 0); dl_=M('MULTIPLY',d,0.0 if leave=='cut' else 1.0); (ex,_ey,ez),et=STYLES[enter]; (lx,_ly,lz),lt=STYLES[leave]; u=M('DIVIDE',M('SUBTRACT',M('SUBTRACT',T,tin),de),et,True); w=M('SUBTRACT',u,1); w2=M('MULTIPLY',w,w); sin_=M('ADD',M('ADD',M('MULTIPLY',M('MULTIPLY',w2,w),2.75),M('MULTIPLY',w2,1.75)),1)
    v=M('DIVIDE',M('SUBTRACT',M('SUBTRACT',T,tout+LW.get(leave,.20)),dl_),.30 if leave=='grow' else lt,True); v2=M('MULTIPLY',v,v); s=M('MULTIPLY',sin_ if enter=='grow' else M('MULTIPLY',u,1.5 if enter=='swirl' else 8,True),M('SUBTRACT',1,v2 if leave=='grow' else M('MULTIPLY',v,1.0,True) if leave=='swirl' else M('SUBTRACT',M('MULTIPLY',v,8),7,True)))
    sub=n('ShaderNodeVectorMath'); sub.operation='SUBTRACT'; L(pos.outputs[0],sub.inputs[0]); L(c,sub.inputs[1]); sc=n('ShaderNodeVectorMath'); sc.operation='SCALE'; L(sub.outputs[0],sc.inputs[0]); L(s,sc.inputs[3]); ad=n('ShaderNodeVectorMath'); L(c,ad.inputs[0]); L(sc.outputs[0],ad.inputs[1])
    sx=n('ShaderNodeSeparateXYZ'); L(c,sx.inputs[0]); up=M('GREATER_THAN',sx.outputs[2],.9)      # the ground always changes in place (never flies at the camera); only what stands on it moves
    def mv(k): return M('SUBTRACT',M('MULTIPLY',up,k+1.1),1.1) if k else -1.1
    cx=n('ShaderNodeCombineXYZ'); L(M('ADD',M('MULTIPLY',w2,mv(ez)),M('MULTIPLY',v2,mv(lz))),cx.inputs[2])
    if ex or lx: sg=M('SIGN',M('SUBTRACT',sx.outputs[0],px)); L(M('MULTIPLY',M('MULTIPLY',sg,up),M('ADD',M('MULTIPLY',w2,ex),M('MULTIPLY',v2,lx))),cx.inputs[0])
    a2=n('ShaderNodeVectorMath'); L(ad.outputs[0],a2.inputs[0]); L(cx.outputs[0],a2.inputs[1])
    src=a2.outputs[0]
    for ax,nm,A_,B_ in (('X_AXIS','flip',-1.75,1.6),('Z_AXIS','swirl',-2.0,2.0)):          # blocks turn over in place / everything whirls round the middle
        if nm not in (enter,leave): continue
        rv=n('ShaderNodeVectorRotate'); rv.rotation_type=ax; L(src,rv.inputs['Vector'])
        if nm=='flip': L(c,rv.inputs['Center']); an=M('ADD',M('MULTIPLY',w2,A_ if enter==nm else 0),M('MULTIPLY',v2,B_ if leave==nm else 0))
        else: rv.inputs['Center'].default_value=ctr or (px,0,0); an=M('MULTIPLY',up,M('ADD',M('MULTIPLY',w2,A_ if enter==nm else 0),M('MULTIPLY',v2,B_ if leave==nm else 0)))
        L(an,rv.inputs['Angle']); src=rv.outputs[0]
    if leave=='boom':                                               # the whole set flies apart from its middle, every block tumbling
        rv=n('ShaderNodeVectorRotate'); rv.rotation_type='X_AXIS'; L(src,rv.inputs['Vector']); L(c,rv.inputs['Center']); L(M('MULTIPLY',v,5.5),rv.inputs['Angle']); q1=n('ShaderNodeVectorMath'); q1.operation='SUBTRACT'; L(c,q1.inputs[0]); q1.inputs[1].default_value=ctr or (px,0,0); q2=n('ShaderNodeVectorMath'); q2.operation='NORMALIZE'; L(q1.outputs[0],q2.inputs[0]); iv=M('SUBTRACT',1,v); q3=n('ShaderNodeVectorMath'); q3.operation='SCALE'; L(q2.outputs[0],q3.inputs[0]); L(M('MULTIPLY',M('SUBTRACT',1,M('MULTIPLY',iv,iv)),46),q3.inputs[3]); q4=n('ShaderNodeVectorMath'); L(rv.outputs[0],q4.inputs[0]); L(q3.outputs[0],q4.inputs[1]); src=q4.outputs[0]
    L(i.outputs[0],sp.inputs[0]); L(src,sp.inputs['Position']); L(sp.outputs[0],o.inputs[0]); return g
class World:
    def __init__(s,name,tin,tout,o_in,o_out,seed=1,enter='grow',leave='grow'): s.enter,s.leave=enter,leave; s.name,s.tin,s.tout,s.oi,s.oo=name,tin,tout,V3(o_in),V3(o_out); s.W={}; s.r=random.Random(seed); s.g=wavegroup(name,tin if tin>0 else -50,tout,enter,leave,o_in[0],tuple(o_in)); s.obs=[]; s.lamps=[]; s.q=1.0
    def delay(s,c): d=(V3(c)-s.oi).length; h=((c[0]*12.9898+c[1]*78.233+c[2]*37.7)%1.0); return s.q*(1.15*(min(d,140)/75)**.72+h*.10)
    def wave(s,o,vis=True):
        m=o.modifiers.new('W','NODES'); m.node_group=s.g; s.obs.append(o)
        if vis: showcut(o,s) if 'cut' in (s.enter,s.leave) else show(o,s.tin,s.tout+2.35 if s.tout<90 else 999)
        return o
def facegen_slow(W,size=1,org=(0,0,0),near=None,em=0,delay=None):
    G={}; occ=lambda k: k in W and W[k] not in PLANT and W[k] not in FLAT
    for p,b in W.items():
        gk='leaf' if b.endswith('leaves') else 'see' if b in SEE else 'gold' if b=='gold' else 'shiny' if b in('ice','quartz','pillar','wetstone','marble','marbleb','gswet','wetroad','wetline','slatefloor','lakeice','icefl','iceflb','burgfl','burgflb','nightfl','parq','parqb','dinr','dinw','desk','limoW','limoK','quay','quayb','court','courtb') or b in SHINY else 'solid'; x,y,z=p; g=None; e=max(em,GLOWB.get(b,0)); cen=(x+.5,y+.5,z+.5) if b not in PLANT else (x+.5,y+.5,z)
        dl=delay([cen[k]*size+org[k] for k in range(3)]) if delay else 0
        def face(q,t,a):
            g=G.setdefault(gk,dict(v=[],f=[],uv=[],ao=[],c=[],d=[])); n=len(g['v']); g['v'].extend(q); g['f'].append((n,n+1,n+2,n+3)); i=IDX[t]; u0,v0=(i%16)/16,1-(i//16+1)/ROWS; h=.0008; hv=h*64/ROWS; g['uv'].extend([(u0+h,v0+hv),(u0+1/16-h,v0+hv),(u0+1/16-h,v0+1/ROWS-hv),(u0+h,v0+1/ROWS-hv)]); g['ao'].extend([(k,k,k,e) for k in a]); g['c'].extend([cen]*4); g['d'].extend([dl]*4)
        if b in PLANT:
            ox,oy=.18*sin(x*12.9+y*7),.18*cos(x*5.1+y*11)
            for d in ((.15,.15,.85,.85),(.15,.85,.85,.15)): face([(x+d[0]+ox,y+d[1]+oy,z),(x+d[2]+ox,y+d[3]+oy,z),(x+d[2]+ox,y+d[3]+oy,z+1),(x+d[0]+ox,y+d[1]+oy,z+1)],b,[.8,.8,1,1])
            continue
        if b in FLAT: face([(x,y,z+.03),(x+1,y,z+.03),(x+1,y+1,z+.03),(x,y+1,z+.03)],b,[1]*4); continue
        op=[not(((x+d[0],y+d[1],z+d[2]) in W) and (W[(x+d[0],y+d[1],z+d[2])] not in SEE or (W[(x+d[0],y+d[1],z+d[2])]==b and b=='glass'))) for d,_ in DIR]
        if not any(op): continue
        if BUSHY and gk=='leaf':                                                    # leaves of a shader pack: loose sheets stick out of every leaf block
            rb=random.Random(x*7349+y*9151+z*3331); a0=rb.uniform(0,pi)
            for k_ in (0,1):
                a_=a0+k_*pi/2; h_=.72; cx_,cy_,cz_=[c_+rb.uniform(-.12,.12) for c_ in cen]; dx,dy=cos(a_)*h_,sin(a_)*h_; tl=rb.uniform(-.35,.35); ux,uy=-sin(a_)*tl*h_,cos(a_)*tl*h_; face([(cx_-dx-ux,cy_-dy-uy,cz_-h_),(cx_+dx-ux,cy_+dy-uy,cz_-h_),(cx_+dx+ux,cy_+dy+uy,cz_+h_),(cx_-dx+ux,cy_-dy+uy,cz_+h_)],b,[.86,.86,1.05,1.05])
        full=near and gk!='leaf' and near(cen)
        for f,(d,r) in enumerate(DIR):
            if not(op[f] or full): continue
            u=UP[f]; nb=(x+d[0],y+d[1],z+d[2]); c=(x+.5+d[0]*.5,y+.5+d[1]*.5,z+.5+d[2]*.5); q=[]; a=[]
            for sr,su in ((-1,-1),(1,-1),(1,1),(-1,1)):
                q.append(tuple(c[k]+r[k]*.5*sr+u[k]*.5*su for k in range(3)))
                if not op[f]: a.append(.8); continue
                s1=occ(tuple(nb[k]+r[k]*sr for k in range(3))); s2=occ(tuple(nb[k]+u[k]*su for k in range(3))); co=occ(tuple(nb[k]+r[k]*sr+u[k]*su for k in range(3))); a.append((1,.80,.64,.50)[3 if s1 and s2 else s1+s2+co])
            face(q,tile(b,f),a)
    return G
# ---- the same in one go for whole worlds, and keyframes written together: builds are about 4 times faster ----
SHN_=('ice','quartz','pillar','wetstone','marble','marbleb','gswet','wetroad','wetline','slatefloor','lakeice','icefl','iceflb','burgfl','burgflb','nightfl','parq','parqb','dinr','dinw','desk','limoW','limoK','quay','quayb','court','courtb')
_D=np.array([d for d,_ in DIR]); _R=np.array([r for _,r in DIR]); _U=np.array(UP); _CR=((-1,-1),(1,-1),(1,1),(-1,1)); _H=.0008
def _uv(t): i=IDX[t]; u0,v0=(i%16)/16,1-(i//16+1)/ROWS; h=_H; hv=h*64/ROWS; return ((u0+h,v0+hv),(u0+1/16-h,v0+hv),(u0+1/16-h,v0+1/ROWS-hv),(u0+h,v0+1/ROWS-hv))
def facegen(W,size=1,org=(0,0,0),near=None,em=0,delay=None):
    if len(W)<40: return facegen_slow(W,size,org,near,em,delay)
    K0=list(W); K=np.array(K0)
    if K.dtype.kind not in 'iu': return facegen_slow(W,size,org,near,em,delay)
    lo=K.min(0)-2; dim=K.max(0)-lo+3
    if int(dim[0])*int(dim[1])*int(dim[2])>9e7: return facegen_slow(W,size,org,near,em,delay)
    vals=list(W.values()); names=list(dict.fromkeys(vals)); nid={b:i for i,b in enumerate(names)}; B=np.array([nid[b] for b in vals]); n=len(B)
    KIND=np.array([1 if b in PLANT else 2 if b in FLAT else 0 for b in names]); see=np.array([b in SEE for b in names]+[False]); glass=np.array([b=='glass' for b in names]+[False]); leaf=np.array([b.endswith('leaves') for b in names])
    GK=['leaf' if b.endswith('leaves') else 'see' if b in SEE else 'gold' if b=='gold' else 'shiny' if b in SHN_ or b in SHINY else 'solid' for b in names]; Em=np.array([max(em,GLOWB.get(b,0)) for b in names],float)
    occb=np.array([k==0 for k in KIND]+[False]); G3=np.full(dim,len(names),np.int32); q=K-lo; G3[q[:,0],q[:,1],q[:,2]]=B; at_=lambda k:G3[k[:,0],k[:,1],k[:,2]]
    cu=np.where(KIND[B]==0)[0]; qc,bc=q[cu],B[cu]; op=np.zeros((len(cu),6),bool)
    for f in range(6): nb=at_(qc+_D[f]); op[:,f]=(nb==len(names))|(see[nb]&~((nb==bc)&glass[nb]))
    any_=op.any(1); full=np.zeros(len(cu),bool)
    if near:
        co=near.__code__; const=co.co_code==(lambda q:False).__code__.co_code and False in co.co_consts
        if not const:
            for i in np.where(any_&~leaf[bc])[0]: x,y,z=K0[cu[i]]; full[i]=bool(near((x+.5,y+.5,z+.5)))
    BI=[];OR=[];V=[];AO_=[];TN=[]                                    # block number, order inside the block, corners, corner shade, texture
    TB={}; tid=lambda t:TB.setdefault(t,len(TB)); tt=np.array([[tid(tile(b,f)) if KIND[i]==0 else 0 for f in range(6)] for i,b in enumerate(names)]).reshape(-1,6)
    for f in range(6):
        J=np.where(any_&(op[:,f]|full))[0]
        if not len(J): continue
        k=K[cu[J]].astype(float); c=k+.5+_D[f]*.5; r,u=_R[f],_U[f]; v=np.stack([c+r*.5*sr+u*.5*su for sr,su in _CR],1); nb=qc[J]+_D[f]; a=np.empty((len(J),4))
        for m,(sr,su) in enumerate(_CR):
            s1=occb[at_(nb+r*sr)]; s2=occb[at_(nb+u*su)]; co_=occb[at_(nb+r*sr+u*su)]; a[:,m]=np.array((1,.80,.64,.50))[np.where(s1&s2,3,s1.astype(int)+s2+co_)]
        a[~op[J,f]]=.8; BI.append(cu[J]); OR.append(np.full(len(J),2+f)); V.append(v); AO_.append(a); TN.append(tt[bc[J],f])
    bi=[];od=[];vv=[];aa=[];tn=[]                                    # plants, flat things and loose leaves: few, one by one
    def one(i,o_,q_,b,a): bi.append(i); od.append(o_); vv.append(q_); aa.append(a); tn.append(tid(b))
    for i in np.where(KIND[B]>0)[0]:
        x,y,z=K0[i]; b=vals[i]
        if b in PLANT:
            ox,oy=.18*sin(x*12.9+y*7),.18*cos(x*5.1+y*11)
            for m,d in enumerate(((.15,.15,.85,.85),(.15,.85,.85,.15))): one(i,m,[(x+d[0]+ox,y+d[1]+oy,z),(x+d[2]+ox,y+d[3]+oy,z),(x+d[2]+ox,y+d[3]+oy,z+1),(x+d[0]+ox,y+d[1]+oy,z+1)],b,[.8,.8,1,1])
        else: one(i,0,[(x,y,z+.03),(x+1,y,z+.03),(x+1,y+1,z+.03),(x,y+1,z+.03)],b,[1]*4)
    if BUSHY:
        for i in cu[any_&leaf[bc]]:
            x,y,z=K0[i]; b=vals[i]; cen=(x+.5,y+.5,z+.5); rb=random.Random(x*7349+y*9151+z*3331); a0=rb.uniform(0,pi)
            for k_ in (0,1):
                a_=a0+k_*pi/2; h_=.72; cx_,cy_,cz_=[c_+rb.uniform(-.12,.12) for c_ in cen]; dx,dy=cos(a_)*h_,sin(a_)*h_; tl=rb.uniform(-.35,.35); ux,uy=-sin(a_)*tl*h_,cos(a_)*tl*h_; one(i,k_,[(cx_-dx-ux,cy_-dy-uy,cz_-h_),(cx_+dx-ux,cy_+dy-uy,cz_-h_),(cx_+dx+ux,cy_+dy+uy,cz_+h_),(cx_-dx+ux,cy_-dy+uy,cz_+h_)],b,[.86,.86,1.05,1.05])
    if bi: BI.append(np.array(bi)); OR.append(np.array(od)); V.append(np.array(vv,float)); AO_.append(np.array(aa,float)); TN.append(np.array(tn))
    G={}
    if not BI: return G
    BI,OR,V,AO_,TN=[np.concatenate(z) for z in (BI,OR,V,AO_,TN)]; so=np.argsort(BI*16+OR,kind='stable'); BI,V,AO_,TN=BI[so],V[so],AO_[so],TN[so]; UVT=np.array([_uv(t) for t in TB])
    cen=K+np.array((.5,.5,.5)); cen[KIND[B]==1,2]=K[KIND[B]==1,2]; dl=np.zeros(n)
    if delay:
        for i in np.unique(BI): dl[i]=delay([cen[i,k].item()*size+org[k] for k in range(3)])
    gid=np.array([GK.index(g) for g in GK])[B[BI]]
    for g in dict.fromkeys(gid.tolist()):
        m=gid==g; b_=BI[m]; N_=int(m.sum()); G[GK[g]]=dict(v=V[m].reshape(-1,3),f=np.arange(N_*4).reshape(-1,4),uv=UVT[TN[m]].reshape(-1,2),ao=np.concatenate([np.repeat(AO_[m].reshape(-1,1),3,1),np.repeat(Em[B[b_]],4)[:,None]],1),c=np.repeat(cen[b_],4,0),d=np.repeat(dl[b_],4))
    return G
def quads(name,v,f):
    """a mesh of loose four-sided faces, corners in order (from_pydata for big worlds)"""
    f=np.asarray(f)
    if len(f)<200 or f.ndim!=2: me=bpy.data.meshes.new(name); me.from_pydata(np.asarray(v).tolist(),[],f.tolist()); return me
    me=bpy.data.meshes.new(name); me.vertices.add(len(v)); me.vertices.foreach_set('co',np.asarray(v,'f').ravel()); me.loops.add(f.size); me.loops.foreach_set('vertex_index',f.ravel().astype(np.int32)); me.polygons.add(len(f)); me.polygons.foreach_set('loop_start',np.arange(0,f.size,4,dtype=np.int32)); me.update(calc_edges=True); me.shade_flat(); return me
# ---- keyframes: kept in a list and written together (keyframe_insert gets slower with every key a curve already has) ----
_KQ={}; _KS={}; _kins=bpy.types.Object.keyframe_insert; _FAST={'location':3,'rotation_euler':3,'rotation_quaternion':4,'scale':3}
def _act(o): A=o.animation_data; return A.action.as_pointer() if A and A.action else 0
def _kadd(self,data_path,index=-1,frame=None,**k):
    if data_path not in _FAST or frame is None or k: return _kins(self,data_path,index=index,**({} if frame is None else {'frame':frame}),**k)
    p=(self.as_pointer(),data_path,index); a=_act(self)
    if not a or _KS.get(p)!=a: _KQ.pop(p,None); r=_kins(self,data_path,index=index,frame=frame); _KS[p]=_act(self); return r          # the first one makes the curves (again after animation_data_clear)
    v=getattr(self,data_path); _KQ.setdefault(p,(self,[],a))[1].append((frame,*(v if index<0 else (v[index],)))); return True
def keys_done():
    """write all waiting keyframes; call it before reading curves (frame_set does it by itself)"""
    if not _KQ: return
    Q=dict(_KQ); _KQ.clear()
    for (a,path,index),(o,L,ac) in Q.items():
        try: A=o.animation_data; same=_act(o)==ac
        except ReferenceError: continue
        if not same: continue                                       # its keyframes were cleared meanwhile
        cb=A.action.layers[0].strips[0].channelbag(A.action_slot) if A and A.action else None; M=np.array(L,float)
        for i in range(_FAST[path]) if index<0 else (index,):
            fc=cb.fcurves.find(path,index=i) if cb else None
            if fc is None: _kins(o,path,index=i,frame=L[0][0]); A=o.animation_data; cb=A.action.layers[0].strips[0].channelbag(A.action_slot); fc=cb.fcurves.find(path,index=i)
            kp=fc.keyframe_points; n0=len(kp); co=np.empty(n0*2,'f'); kp.foreach_get('co',co); ip=np.empty(n0,np.int32); kp.foreach_get('interpolation',ip); co=co.reshape(-1,2)
            X=np.concatenate([co[:,0],M[:,0].astype('f')]); Y=np.concatenate([co[:,1],M[:,1+(i if index<0 else 0)].astype('f')]); I=np.concatenate([ip,np.full(len(M),-1,np.int32)]); so=np.argsort(X,kind='stable'); X,Y,I=X[so],Y[so],I[so]
            keep=np.ones(len(X),bool); st=0
            for j in np.where(np.diff(X)<.01)[0]+1:                 # a second key at the same moment replaces the first
                p=j-1
                while p>st and not keep[p]: p-=1
                if X[j]-X[p]<.01:
                    if so[j]>so[p]: Y[p]=Y[j]
                    keep[j]=False
            X,Y,I=X[keep],Y[keep],I[keep]
            for j in np.where(I<0)[0]: I[j]=I[j-1] if j else 2
            kp.add(len(X)-n0); kp.foreach_set('co',np.stack([X,Y],1).ravel()); kp.foreach_set('interpolation',I); h=np.full(len(X),4,np.int32); kp.foreach_set('handle_left_type',h); kp.foreach_set('handle_right_type',h); fc.update()
bpy.types.Object.keyframe_insert=_kadd; bpy.app.handlers.frame_change_pre.append(lambda *a:keys_done())
def nofog(obs):
    """far things such as planets keep their own colours"""
    for o in obs:
        m=o.data.materials[0]; k=bpy.data.materials.get(m.name+'_nf')
        if not k:
            k=m.copy(); k.name=m.name+'_nf'; nt=k.node_tree; f=[n for n in nt.nodes if n.type=='GROUP'][0]; src=f.inputs[0].links[0].from_socket; to=[l.to_socket for l in f.outputs[0].links]
            for t in to: nt.links.new(src,t)
        o.data.materials[0]=k
    return obs
def tomesh(G,name,size=1,org=(0,0,0)):
    obs=[]; org=np.array(org,'f')
    for gk,g in G.items():
        me=quads(name+gk,np.array(g['v'],'f')*size+org,g['f']); l=me.uv_layers.new(); l.data.foreach_set('uv',np.array(g['uv'],'f').ravel()); at=me.color_attributes.new('AO','FLOAT_COLOR','CORNER'); at.data.foreach_set('color',np.array(g['ao'],'f').ravel())
        a=me.attributes.new('c','FLOAT_VECTOR','POINT'); a.data.foreach_set('vector',(np.array(g['c'],'f')*size+org).ravel()); a=me.attributes.new('d','FLOAT','POINT'); a.data.foreach_set('value',np.array(g['d'],'f'))
        me.materials.append(atlasmat('mc_'+gk,{'leaf':'leaf','see':True}.get(gk,False))); obs.append(link(bpy.data.objects.new(name+gk,me)))
    return obs
def emit(w,W=None,size=1,org=(0,0,0),near=None,em=0,nm=''):      # put blocks into a world
    obs=tomesh(facegen(W if W is not None else w.W,size,org,near,em,w.delay),w.name+nm,size,org)
    for o in obs: w.wave(o)
    return obs
def plainmat(name,c,em=0,rough=.8,fog=True):
    m=bpy.data.materials.get(name)
    if m: return m
    m=bpy.data.materials.new(name); nt=m.node_tree; nt.nodes.clear(); n=nt.nodes.new
    p=n('ShaderNodeBsdfPrincipled'); p.inputs['Base Color'].default_value=(*lin(c),1); p.inputs['Emission Color'].default_value=(*lin(c),1); p.inputs['Emission Strength'].default_value=em; p.inputs['Roughness'].default_value=rough
    if fog: out(nt,p.outputs[0])
    else: o=n('ShaderNodeOutputMaterial'); nt.links.new(p.outputs[0],o.inputs[0])
    return m
def cubes(items,mat,w=None,name='cubes',dl=None):     # items: (centre, (sx,sy,sz))
    vs=[];fs=[];c=[];d=[]
    for q,s in items:
        n=len(vs); vs+=[(q[0]+a*s[0]/2,q[1]+b*s[1]/2,q[2]+e*s[2]/2) for a,b,e in ((-1,-1,-1),(1,-1,-1),(1,1,-1),(-1,1,-1),(-1,-1,1),(1,-1,1),(1,1,1),(-1,1,1))]; fs+=[tuple(n+i for i in f) for f in ((3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7))]; c+=[tuple(q)]*8; d+=[(dl(q) if dl else w.delay(q) if w else 0)]*8
    me=bpy.data.meshes.new(name); me.from_pydata(vs,[],fs); a=me.attributes.new('c','FLOAT_VECTOR','POINT'); a.data.foreach_set('vector',np.array(c,'f').ravel()); a=me.attributes.new('d','FLOAT','POINT'); a.data.foreach_set('value',np.array(d,'f')); me.materials.append(mat); o=link(bpy.data.objects.new(name,me)); 
    if w: w.wave(o)
    return o
def clouds(w,z,n,c,em,cx,cy,span=130,seed=3,dk=1):      # dk below 1: leave sooner
    r=random.Random(seed); it=[]
    for _ in range(n):
        x0,y0=cx+r.uniform(-span,span),cy+r.uniform(-span,span)
        for _ in range(r.randint(2,5)): sx,sy=r.randint(2,5)*4,r.randint(1,4)*4; it.append(((x0+r.randint(-3,3)*4,y0+r.randint(-2,2)*4,z+r.random()*.3),(sx,sy,3.2)))
    o=cubes(it,plainmat('cloud'+c+str(em),c,em,1),w,'clouds',(lambda q:w.delay(q)*dk) if dk!=1 else None); o.visible_shadow=False; return o
def square(w,size,c,k,loc,look):
    m=plainmat('sq'+c+str(k),c,k,fog=False); o=cubes([((0,0,0),(size*2,size*2,.2))],m,None,'sq'); o.location=loc; o.rotation_euler=(V3(look)-V3(loc)).to_track_quat('-Z','Y').to_euler(); o.visible_shadow=False
    for f,s in ((w.tin*FPS-1,.001),(w.tin*FPS+22,1),(w.tout*FPS,1),(w.tout*FPS+18,.001)):
        if w.tin<=0 and s==.001 and f<5: continue
        o.scale=(s,)*3; o.keyframe_insert('scale',frame=f)
    show(o,w.tin,w.tout+.7 if w.tout<90 else 999); return o
def water(w,z,x0,x1,y0,y1,c,alpha=.8,rough=.05,bump=.16,step=2,skip=None,mir=0):      # mir = how much of a mirror it is seen from above (0-1)
    vs=[];fs=[];cc=[];d=[]
    for x in range(x0,x1,step):
        for y in range(y0,y1,step):
            if skip and skip(x,y): continue
            n=len(vs); vs+=[(x,y,z),(x+step,y,z),(x+step,y+step,z),(x,y+step,z)]; fs.append((n,n+1,n+2,n+3)); q=(x+step/2,y+step/2,z); cc+=[q]*4; d+=[w.delay(q)]*4
    me=bpy.data.meshes.new('water'); me.from_pydata(vs,[],fs); a=me.attributes.new('c','FLOAT_VECTOR','POINT'); a.data.foreach_set('vector',np.array(cc,'f').ravel()); a=me.attributes.new('d','FLOAT','POINT'); a.data.foreach_set('value',np.array(d,'f'))
    m=bpy.data.materials.new('water'+w.name); nt=m.node_tree; nt.nodes.clear(); n=nt.nodes.new; L=nt.links.new; p=n('ShaderNodeBsdfPrincipled'); p.inputs['Base Color'].default_value=(*lin(c),1); p.inputs['Roughness'].default_value=rough; p.inputs['Specular IOR Level'].default_value=.9; p.inputs['IOR'].default_value=1.6
    t=n('ShaderNodeTexCoord'); wv=n('ShaderNodeTexNoise'); wv.noise_dimensions='4D'; wv.inputs['Scale'].default_value=.9; wv.inputs['Detail'].default_value=2; bp=n('ShaderNodeBump'); bp.inputs['Strength'].default_value=bump; bp.inputs['Distance'].default_value=.25; L(t.outputs['Object'],wv.inputs['Vector']); L(wv.outputs[0],bp.inputs['Height']); L(bp.outputs[0],p.inputs['Normal'])
    for f,v in ((0,0),(1000,16)): wv.inputs['W'].default_value=v; wv.inputs['W'].keyframe_insert('default_value',frame=f)
    if mir: gl=n('ShaderNodeBsdfAnisotropic'); gl.inputs['Roughness'].default_value=.015; gl.inputs['Color'].default_value=(.92,.97,1,1); L(bp.outputs[0],gl.inputs['Normal']); lw=n('ShaderNodeLayerWeight'); lw.inputs[0].default_value=.5; mr=n('ShaderNodeMapRange'); mr.inputs[1].default_value=.35; mr.inputs[2].default_value=.95; mr.inputs[3].default_value=mir; mr.inputs[4].default_value=.97; L(lw.outputs['Facing'],mr.inputs[0]); mx=n('ShaderNodeMixShader'); L(mr.outputs[0],mx.inputs[0]); L(p.outputs[0],mx.inputs[1]); L(gl.outputs[0],mx.inputs[2]); p=mx
    if alpha<1: vl=n('ShaderNodeValue'); vl.outputs[0].default_value=alpha; out(nt,p.outputs[0],vl.outputs[0])
    else: out(nt,p.outputs[0])
    me.materials.append(m); o=link(bpy.data.objects.new('water',me)); o.visible_shadow=False; return w.wave(o)          # see-through shadows from a sea are 7x slower and look the same
def wet(w,z,x0,x1,y0,y1,k=.25,top=.85,tint='#ffffff',rough=.03):
    """a clear polished skin on a floor: a mirror when seen flat, nearly nothing from above. Put a probe at the same height"""
    m=bpy.data.materials.new('wet'+w.name); nt=m.node_tree; nt.nodes.clear(); n=nt.nodes.new; L=nt.links.new; gl=n('ShaderNodeBsdfAnisotropic'); gl.inputs['Roughness'].default_value=rough; gl.inputs['Color'].default_value=(*lin(tint),1); lw=n('ShaderNodeLayerWeight'); lw.inputs[0].default_value=.5; mr=n('ShaderNodeMapRange'); mr.inputs[1].default_value=.30; mr.inputs[2].default_value=.95; mr.inputs[3].default_value=k; mr.inputs[4].default_value=top; L(lw.outputs['Facing'],mr.inputs[0]); tr=n('ShaderNodeBsdfTransparent'); mx=n('ShaderNodeMixShader'); L(mr.outputs[0],mx.inputs[0]); L(tr.outputs[0],mx.inputs[1]); L(gl.outputs[0],mx.inputs[2]); o_=n('ShaderNodeOutputMaterial'); L(mx.outputs[0],o_.inputs[0])
    me=bpy.data.meshes.new('wet'); me.from_pydata([(x0,y0,z),(x1,y0,z),(x1,y1,z),(x0,y1,z)],[],[(0,1,2,3)]); me.materials.append(m); o=link(bpy.data.objects.new('wet',me)); o.visible_shadow=False; showcut(o,w); return o
MIRR=[]
def one_mirror():
    """two floor mirrors at the same height in one picture: Blender takes one of them by chance, picture by picture, and the reflection flickers. The leaving one goes off when the new one comes on"""
    n=0; on={}
    for b in MIRR:                                                   # the frames when it is really on (a song may have changed them)
        A=b[0].animation_data; c=[c for c in A.action.layers[0].strips[0].channelbag(A.action_slot).fcurves if c.data_path=='hide_render'][0]; K=[(k.co[0],k.co[1]>.5) for k in c.keyframe_points]
        f0=[f for f,h in K if not h][:1]; on[b[0]]=(f0[0],([f for f,h in K if h and f>f0[0]] or [9e4])[0]) if f0 else None
    for o,w,cx,cy,z,sx,sy in MIRR:
        if not on[o]: continue
        a,e_=on[o]; q=[on[b[0]][0] for b in MIRR if b[0]!=o and on[b[0]] and max(a,w.tout*FPS-1.5)<=on[b[0]][0]<e_ and abs(b[4]-z)<.6 and abs(b[2]-cx)<sx+b[5] and abs(b[3]-cy)<sy+b[6]]
        if q:
            o.animation_data_clear(); n+=1
            for f,h in ((-5,a>-5),(a,False),(min(q),True)): o.hide_render=o.hide_viewport=h; o.keyframe_insert('hide_render',frame=f); o.keyframe_insert('hide_viewport',frame=f)
    if n: print('MIRRORS that now end earlier',n)
def probe(w,z,cx,cy,sx,sy):
    pd=bpy.data.lightprobes.new('mirror','PLANE'); o=link(bpy.data.objects.new('mirror',pd)); o.location=(cx,cy,z+.02); o.scale=(sx,sy,1); pd.influence_distance=.4; show(o,w.tin+.1,w.tout if w.leave=='cut' else w.tout+1.2); MIRR.append((o,w,cx,cy,z,sx,sy)); return o
def lamp(w,loc,c,e,size=.3,shadow=False,delay=None):
    l=bpy.data.lights.new('L','POINT'); l.color=lin(c); l.shadow_soft_size=size; l.use_shadow=shadow; l.specular_factor=0 if size>=1 else .5; o=link(bpy.data.objects.new('L',l)); o.location=loc; d=w.delay(loc)
    for f,v in ((w.tin+d,0),(w.tin+d+.4,e),(w.tout+d*.5+.1,e),(w.tout+d*.5+.5,0)):
        if w.tin<=0 and v==0 and f<w.tin+d+.3: continue
        if (w.enter=='cut' and f<w.tin+d+.3) or (w.leave=='cut' and f>=w.tout): continue
        if w.enter=='cut' and v==e: f=w.tin if f<w.tout else w.tout
        if w.tout>90 and f>90: continue
        l.energy=v; l.keyframe_insert('energy',frame=f*FPS)
    show(o,w.tin,w.tout+1.6 if w.tout<90 else 999); return o
# ---- people ----
PXS=1.82/32
def skinmat():
    m=bpy.data.materials.get('skin')
    if m: return m
    m=bpy.data.materials.new('skin'); nt=m.node_tree; nt.nodes.clear(); n=nt.nodes.new; p=n('ShaderNodeBsdfPrincipled'); a=n('ShaderNodeAttribute'); a.attribute_name='Col'; nt.links.new(a.outputs['Color'],p.inputs['Base Color']); nt.links.new(a.outputs['Color'],p.inputs['Emission Color']); p.inputs['Emission Strength'].default_value=.07; p.inputs['Roughness'].default_value=.7; p.inputs['Specular IOR Level'].default_value=.25; out(nt,p.outputs[0]); return m
def skinbox(name,V,origin,parent,loc,scale=1,var=.05,mat=None):
    vs=[];fs=[];cs=[]; ox,oy,oz=origin; V={k:c for k,c in V.items() if c}
    for (x,y,z),c in V.items():
        r=random.Random(x*31+y*1700+z*70001); base=np.array(lin(c))*(1+r.uniform(-var,var)*2)
        for f,(d,rr) in enumerate(DIR):
            if (x+d[0],y+d[1],z+d[2]) in V: continue
            u=UP[f]; n=len(vs); c0=(x+.5+d[0]*.5-ox,y+.5+d[1]*.5-oy,z+.5+d[2]*.5-oz)
            vs+=[tuple((c0[k]+rr[k]*.5*a+u[k]*.5*b)*PXS for k in range(3)) for a,b in ((-1,-1),(1,-1),(1,1),(-1,1))]; fs.append((n,n+1,n+2,n+3)); cs+=[(*np.clip(base,0,1),1)]*4
    me=bpy.data.meshes.new(name); me.from_pydata(vs,[],fs); a=me.color_attributes.new('Col','FLOAT_COLOR','CORNER'); a.data.foreach_set('color',np.array(cs,'f').ravel()); me.materials.append(mat or skinmat()); o=link(bpy.data.objects.new(name,me)); o.parent=parent; o.location=loc; o.scale=(scale,)*3 if not hasattr(scale,'__len__') else scale; return o
def fill(w,d,z0,z1,fn): return {(x,y,z):fn(x,y,z) for x in range(w) for y in range(d) for z in range(z0,z1)}
from ward import OUTFITS, FACE, LID
class Person:
    def __init__(s,who):
        s.who=who; s.girl=who=='girl'; s.aw=3 if s.girl else 4; s.J={}; s.sets={}
        def J(n,par,loc): e=link(bpy.data.objects.new(who+'_'+n,None)); e.parent=par; e.location=[k*PXS for k in loc]; e.empty_display_size=.05; s.J[n]=e; return e
        s.root=J('root',None,(0,0,0)); hip=J('hip',s.root,(0,0,12)); J('body',hip,(0,0,0)); J('head',s.J['body'],(0,0,12)); J('hair',s.J['head'],(0,2.6,0))
        for sg,n in ((-1,'L'),(1,'R')): J('arm'+n,s.J['body'],(sg*(4+s.aw/2),0,10)); J('elb'+n,s.J['arm'+n],(0,0,-5)); J('leg'+n,hip,(sg*2,0,0)); J('kne'+n,s.J['leg'+n],(0,0,-6))
        s.lids=[]
        if who in LID:
            for x0 in (-3,1): o=skinbox('lid',{(x,0,z):LID[who] if z else '#4a2c20' for x in range(2) for z in range(2)},(0,0,2),s.J['head'],(x0*PXS,-4.12*PXS,4*PXS),(1,1,.001),.01); s.lids.append(o)
    def dress(s,outfit,ti=-9,to=999,qi=False,qo=False):      # qi / qo: change at once (hidden change)
        F=OUTFITS[s.who][outfit]; H,B=s.J['head'],s.J['body']; aw=s.aw; parts=[]
        def add(tag,o): parts.append((tag,o)); return o
        add(1.0,skinbox('head',fill(8,8,0,8,F.get('face') or FACE[s.who]),(4,4,0),H,(0,0,0),1,.015)); add(1.0,skinbox('hair',fill(8,8,0,8,F.get('hair') or FACE[s.who+'_hair']),(4,4,4),H,(0,0,4*PXS),1.13,.06))
        add(.6,skinbox('body',fill(8,4,0,12,F['body']),(4,2,0),B,(0,0,0),1,.03)); add(.6,skinbox('bodyO',fill(8,4,0,12,F['bodyO']),(4,2,6),B,(0,0,6*PXS),(1.085,1.17,1.05),.03))
        for sg,n in ((-1,'L'),(1,'R')):
            fl=(lambda x:x) if sg>0 else (lambda x:aw-1-x); lg=(lambda x:x) if sg>0 else (lambda x:3-x)
            for (a,b,jn,oz) in ((5,12,'arm',10),(0,6,'elb',5)):
                add(.7,skinbox('arm',fill(aw,4,a,b,lambda x,y,z:F['arm'](fl(x),y,z)),(aw/2,2,oz),s.J[jn+n],(0,0,0),1 if jn=='arm' else .985,.03)); add(.7,skinbox('armO',fill(aw,4,a,b,lambda x,y,z:F['armO'](fl(x),y,z)),(aw/2,2,oz),s.J[jn+n],(0,0,0),(1.15,1.13,1.03) if jn=='arm' else (1.13,1.11,1.02),.03))
            for (a,b,jn,oz) in ((6,12,'leg',12),(0,7,'kne',6)):
                add(.2,skinbox('leg',fill(4,4,a,b,lambda x,y,z:F['leg'](lg(x),y,z)),(2,2,oz),s.J[jn+n],(0,0,0),(.995,1,1) if jn=='leg' else (.98,.985,1),.03)); add(.2,skinbox('legO',fill(4,4,a,b,lambda x,y,z:F['legO'](lg(x),y,z)),(2,2,oz),s.J[jn+n],(0,0,0),(1.06,1.10,1.02),.03))
        for part,V,org,loc in F.get('extra',lambda:[])(): add({'body':.4 if min(k[2] for k in V)<0 else .75,'head':1.0,'hair':1.0}.get(part,.6),skinbox('extra',V,org,s.J[part],[k*PXS for k in loc],1,.05))
        for tag,o in parts:                                    # clothes change from the feet up, each piece pops in
            s0=tuple(o.scale); a=ti+tag*(0 if qi else .42); b=to+tag*(0 if qo else .42)
            if ti>0 and not qi:
                for k,v in ((0,1.0),(2,1.22),(5,.97),(8,1)): o.scale=[q*v for q in s0]; o.keyframe_insert('scale',frame=round(a*FPS)+k)
            for f,h in ((-5,ti>0),(round(a*FPS)-.5,False),(round(b*FPS)-.5,True)):
                if f==-5 or (f<=-6): h=ti>0; f=-5
                if to>900 and h and f>0: continue
                o.hide_render=o.hide_viewport=h; o.keyframe_insert('hide_render',frame=f); o.keyframe_insert('hide_viewport',frame=f)
        return parts
    def key(s,f,pose):
        for n,a in pose.items():
            if n=='pos': s.root.location=a; s.root.keyframe_insert('location',frame=f)
            elif n=='yaw': s.root.rotation_euler=(0,0,rad(a)); s.root.keyframe_insert('rotation_euler',index=2,frame=f)
            elif n=='hipz': s.J['hip'].location[2]=12*PXS+a; s.J['hip'].keyframe_insert('location',index=2,frame=f)
            elif n=='blink':
                for o in s.lids: o.scale[2]=max(.001,a); o.keyframe_insert('scale',index=2,frame=f)
            else: s.J[n].rotation_euler=[rad(v) for v in a]; s.J[n].keyframe_insert('rotation_euler',frame=f)
# ---- block letters that live in the world ----
exec(open(HERE+'/font.py').read())
MARK=(open('name.txt').read() if os.path.exists('name.txt') else '').strip().upper(); MARK=''.join(c for c in MARK if c in F) or '\u2665'       # the maker's name for signs in the background (name.txt in the work folder). No name: a heart
import json as _js
FS=_js.load(open(HERE+'/fontstyles.json')) if os.path.exists(HERE+'/fontstyles.json') else {}       # serif, italic, slab, heavy (mkfonts.py); capitals and small letters
for q_ in FS.values(): q_['g'].setdefault(' ',[4,[]])          # a gap between two words on one line
def wwidth(t,style=None):
    if style: q=FS[style]; return (sum(q['g'][c][0]+2 for c in t)-2)*7/q['cap']
    return sum(len(F[c][0])+1 for c in t)-1
class Word:
    def __init__(s,text,vs,loc,rot=(0,0,0),front='white',back='dark_wool',em=.25,depth=2,outline=True,tops=None,style=None):
        s.vs=vs; s.e=link(bpy.data.objects.new('word_'+text,None)); s.e.location=loc; s.e.rotation_euler=[rad(k) for k in rot]; s.e.empty_display_size=.1; s.L=[]; s.text=text; s.style=style; x=-wwidth(text,style)/2; s.loc=loc; s.rot=s.e.rotation_euler.to_matrix()
        if style:                                                   # real letter shapes, no box behind them: solid letters with coloured sides
            q=FS[style]; H=q['cap']; v=vs*7/H
            for i,ch in enumerate(text):
                w,on=q['g'][ch]; W={}; fr=front[i%len(front)] if isinstance(front,(list,tuple)) else front
                for a,b in on:
                    W[(a,0,b)]='gd_'+fr[3:]+str(max(0,min(6,b*7//H))) if fr.startswith('gd:') else fr
                    for y in range(1,depth+2): W[(a,y,b)]=back
                obs=[]; org=(-w/2*v,-v*.5,-H/2*v)
                for o in tomesh(facegen(W,v,org,em=em),'ltr_'+ch,v,org): o.parent=s.e; obs.append(o)
                s.L.append((x*vs+w/2*v,obs)); x+=(w+2)*7/H
            return
        for i,ch in enumerate(text):
            g=F[ch]; w=len(g[0]); on={(c,6-r) for r in range(7) for c in range(w) if g[r][c]=='1'}; W={}
            for a,b in on:
                fr=front[i%len(front)] if isinstance(front,(list,tuple)) else front
                W[(a,0,b)]='gd_'+fr[3:]+str(b) if fr.startswith('gd:') else fr
                for y in range(1,depth+1): W[(a,y,b)]=back
                if outline:
                    for u in (-1,0,1):
                        for v in (-1,0,1):
                            if (a+u,b+v) not in on: W[(a+u,1,b+v)]=back
                            if tops and b==6 and v==1: W[(a+u,1,7)]=W[(a+u,2,7)]=tops
            obs=[]
            for o in tomesh(facegen(W,vs,(-w/2*vs,-vs*.5,-3.5*vs),em=em),'ltr_'+ch,vs,(-w/2*vs,-vs*.5,-3.5*vs)): o.parent=s.e; obs.append(o)
            s.L.append(((x+w/2)*vs,obs)); x+=w+1
    def times(s,ti,to,ent='rise',gap=.05,sway=0,wob=1,exit='sink'):
        h=7*s.vs; f=lambda t:t*FPS
        for i,(x,obs) in enumerate(s.L):
            a=ti-.06+i*gap; b=to+i*.03; sg=1 if i%2 else -1
            for o in obs:
                show(o,a,b+.55); o.rotation_mode='XYZ'
                def k(t,l=(0,0,0),r=(0,0,0),sc=1): o.location=(x+l[0],l[1],l[2]); o.rotation_euler=[rad(q) for q in r]; o.scale=(max(sc,.001),)*3; [o.keyframe_insert(p,frame=f(t)) for p in ('location','rotation_euler','scale')]
                for q in range(0,17):
                    u=q/16*.62; e=1-math.exp(-u*9)*cos(u*15) if q else 0
                    if exit=='quick' and a+u>to+i*.012-.01: continue
                    if ent=='rise': k(a+u,(0,0,-h*1.25*(1-e)),(0,0,0),min(1,.4+e*.6))
                    elif ent=='drop': k(a+u,(0,0,h*1.6*(1-e) if e<1 else h*.0),(0,(1-e)*12*sg,0),min(1,.3+q*.14))
                    elif ent=='pop': k(a+u,(0,0,0),(0,0,(1-e)*70*sg),e)
                    elif ent=='flip': k(a+u,(0,0,0),(-100*(1-e),0,0),min(1,.2+e*.8))
                    elif ent=='hang': k(a+u,(0,0,h*1.2*(1-e)),(55*(1-e),0,0),min(1,.2+e*.8))
                t=a+.72
                while t<b-.05:
                    if ent=='hang': k(t,(0,0,0),(sway*sin(t*2.3+i*.5),0,sway*.3*sin(t*1.7+i)))
                    else: k(t,(0,0,wob*.035*h*sin(t*2.2+i*.55)),(0,wob*1.6*sin(t*1.9+i*.8),0))
                    t+=.1
                for q in range(0,7):
                    p=q/6
                    if exit=='quick': k(to+i*.012+p*.20,(0,0,-h*.25*p*p),(0,0,0),1-p*p); continue
                    if exit=='sink': k(b+p*.5,(0,0,-h*1.3*p*p),(0,0,0),1-p**3)
                    elif exit=='fall': k(b+p*.5,(0,-h*1.1*p*p,-h*.35*p*p),(88*min(1,p*p*1.2),0,8*sg*p),1 if p<1 else .001)
                    elif exit=='stay': pass
                    else: k(b+p*.5,(0,0,h*.5*p),(0,140*p*sg,0),1-p*p)
        return s
    def corners(s,at=0): w=wwidth(s.text,s.style)/2*s.vs; h=3.7*s.vs; return [V3(s.loc)+s.rot@V3((a*w,0,b*h)) for a in (-1,1) for b in (-1,1)]
def burst(t,loc,cols,n=60,R=6,size=.35,grav=2,life=1.1,em=1.6,seed=1):     # fireworks, snow puffs, hearts
    r=random.Random(seed)
    for c in cols:
        it=[]; 
        for _ in range(n//len(cols)): v=V3((r.gauss(0,1),r.gauss(0,1),r.gauss(0,1))).normalized()*r.uniform(.55,1); it.append((tuple(v),(size/R,)*3))
        o=cubes(it,plainmat(f'b{c}{em}',c,em),None,'burst'); o.visible_shadow=False
        for q in range(13): u=q/12; o.location=(loc[0],loc[1],loc[2]-grav*u*u); s=R*(1-(1-u)**3); o.scale=(max(s,.001)*(1 if u<.6 else 1),)*3; o.keyframe_insert('location',frame=(t+u*life)*FPS); o.keyframe_insert('scale',frame=(t+u*life)*FPS)
        g=wavegroup(f'b{t}{c}{seed}',-50,t+life*.45); m=o.modifiers.new('W','NODES'); m.node_group=g; a=o.data.attributes['d'].data; rr=[r.random()*life*.3 for _ in range(len(a)//8)]; a.foreach_set('value',[x for x in rr for _ in range(8)]); show(o,t,t+life)
# ---- building pieces ----
def fillb(W,x0,x1,y0,y1,z0,z1,b):
    for x in range(x0,x1):
        for y in range(y0,y1):
            for z in range(z0,z1): W[(x,y,z)]=b
def tree(W,x,y,z,kind='cherry',h=6,r=random,snow=False):
    for k in range(h): W[(x,y,z+k)]=kind+'_log'
    if kind=='spruce':
        for k in range(1,h+3):
            j=h+2-k; rr=0 if j==0 else 1+(j%2)+j//4
            for a in range(-rr,rr+1):
                for b in range(-rr,rr+1):
                    if abs(a)+abs(b)<=rr+(rr>1):
                        W.setdefault((x+a,y+b,z+k),'spruce_leaves')
                        if snow and (a or b or j==0) : W.setdefault((x+a,y+b,z+k+1),'packed_snow') if (j%2==0 and abs(a)+abs(b)>=rr) or j==0 else None
        return
    ch=kind=='cherry'; R_=4 if ch else 2
    if ch:
        for s,dx in enumerate((1,-1)):
            for k in range(1,3): W[(x+dx*k,y,z+h-3+k-1+s)]='cherry_log'
    for a in range(-R_,R_+1):
        for b in range(-R_,R_+1):
            q=math.hypot(a,b)
            for c in range(-1,3):
                lim=(R_+.2,R_+.4,R_-.6,R_-2)[c+1] if ch else (2.7,2.7,1.5,1.1)[c+1]
                if q<=lim and not(q>lim-.6 and r.random()<.3): W.setdefault((x+a,y+b,z+h+c-(0 if ch else 1)),kind+'_leaves')
            if ch and 2.8<q<4.2 and r.random()<.4: W.setdefault((x+a,y+b,z+h-2),'cherry_leaves')
def house(W,x,y,z,w=7,d=6,h=4,wall='plaster',beam='spruce_log',roof='spruce_planks',base='cobble',snow=False,faces='y'):
    for a in range(w):
        for b in range(d):
            W[(x+a,y+b,z-1)]=base
            for k in range(h):
                if a in(0,w-1) or b in(0,d-1):
                    corner=a in(0,w-1) and b in(0,d-1); W[(x+a,y+b,z+k)]=beam if corner or k==h-1 else base if k==0 else ('window_lit' if k in(1,2) and ((a%3==2 and b in(0,d-1)) or (b%3==2 and a in(0,w-1))) else wall)
    for yf in (y,y+d-1): W[(x+w//2,yf,z)]='door_bottom'; W[(x+w//2,yf,z+1)]='door_top'
    for k in range(d//2+2):
        for a in range(-1,w+1):
            for b in (y-1+k,y+d-k):
                W[(x+a,b,z+h+k)]=roof
                if snow: W[(x+a,b,z+h+k+1)]='packed_snow'
        for a in (0,w-1):
            for b in range(y+k,y+d-k): W.setdefault((x+a,b,z+h+k),wall)
def treeas(W,x,y,z,leaf,log='oak_log',h=7,r=random):
    """the wide cherry tree in other colours: maple_leaves, gold_leaves ..."""
    V={}; tree(V,x,y,z,'cherry',h,r)
    for k,b in V.items(): W.setdefault(k,leaf if b=='cherry_leaves' else log)
def palm(W,x,y,z,h=7,dx=0,dy=1):
    for k in range(h): W[(x+(k//3)*dx,y+(k//3)*dy,z+k)]='oak_log'
    cx,cy,cz=x+((h-1)//3)*dx,y+((h-1)//3)*dy,z+h
    for a,b in ((1,0),(-1,0),(0,1),(0,-1),(1,1),(-1,-1),(1,-1),(-1,1)):
        for k in range(0,4): W.setdefault((cx+a*k,cy+b*k,cz-(k>1)-(k>2)),'palm_leaves')
def lamppost(W,x,y,z,h=4,b='spruce_log'):
    for k in range(h-1): W[(x,y,z+k)]=b
    W[(x,y,z+h-1)]='lantern'; W[(x,y,z+h)]='spruce_planks'
