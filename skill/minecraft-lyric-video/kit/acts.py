# acts.py: small helpers every song uses (poses, soft light on the lens, words seen from the camera). Load last, before song's own code
def run(t,f=2.6,A=40): q=sin(t*f*tau); return dict(legL=(-A*q,0,0),legR=(A*q,0,0),kneL=(46*max(0,-q)+6,0,0),kneR=(46*max(0,q)+6,0,0),armL=(A*q,5,0),armR=(-A*q,-5,0),elbL=(-60,0,0),elbR=(-60,0,0),body=(13,0,0),hipz=.04*abs(cos(t*f*tau)))
sh_=lambda t,a=1:a*sin(t*41)
kneel=lambda t:dict(legL=(-86,-6,0),kneL=(88,0,0),legR=(4,0,0),kneR=(86,0,0),hipz=-.40)
sitp=lambda d=.52:dict(legL=(-84,-5,0),legR=(-84,5,0),kneL=(78,0,0),kneR=(78,0,0),hipz=-d)
f0=lambda t:s.frame_set(int(t*FPS),subframe=t*FPS-int(t*FPS))
ex=V3((1,0,0)); fy_=V3((0,1,0)); up=V3((0,0,1)); dn=V3((0,.02,1)).normalized()
NV,DW='navy_wool','dark_wool'
def veil(tc,c,k,a,b,m=1):
    """soft light on the lens that hides a set change: rises for a s before tc, fades for b s after"""
    g=NTm('veil%d'%int(tc*1000)); mt,nt,mx=g; em=[n for n in nt.nodes if n.type=='EMISSION'][0]; em.inputs[0].default_value=(*lin(c)[:3],1); em.inputs[1].default_value=k
    me=bpy.data.meshes.new('veil'); q=.12; me.from_pydata([(-q,-q,-.010),(q,-q,-.010),(q,q,-.010),(-q,q,-.010)],[],[(0,1,2,3)]); me.materials.append(mt); o=link(bpy.data.objects.new('veil',me)); o.parent=cam; o.visible_shadow=False; show(o,tc-a-1/FPS,tc+b+1/FPS)
    for t,v in ((tc-a,0),(tc-.018,m),(tc+.018,m),(tc+b,0)): mx.inputs[0].default_value=v; mx.inputs[0].keyframe_insert('default_value',frame=t*FPS)
def NTm(n):
    mt=bpy.data.materials.new(n); nt=mt.node_tree; nt.nodes.clear(); o=nt.nodes.new('ShaderNodeOutputMaterial'); mx=nt.nodes.new('ShaderNodeMixShader'); tr=nt.nodes.new('ShaderNodeBsdfTransparent'); em=nt.nodes.new('ShaderNodeEmission'); nt.links.new(tr.outputs[0],mx.inputs[1]); nt.links.new(em.outputs[0],mx.inputs[2]); nt.links.new(mx.outputs[0],o.inputs[0]); mt.surface_render_method='BLENDED'; return mt,nt,mx
def keysof(o,path,i=0):
    """reads a value that is keyed: fn(frame)"""
    keys_done(); A=o.animation_data; b=A.action.layers[0].strips[0].channelbag(A.action_slot); c=[c for c in b.fcurves if c.data_path==path and c.array_index==i][0]; return c.evaluate
def calm_rim(near=3.3,far=4.5):
    """the light behind the couple goes dark while the camera flies past it, so it never flashes on what the lens is close to"""
    ro,rl=bpy.data.objects['Rim'],bpy.data.lights['Rim']; E={}
    M=mats([ro,cam],range(0,int(DUR*FPS)+1)); en=keysof(rl,'energy')
    for f,m in M.items(): E[f]=(en(f),(m[ro].translation-m[cam].translation).length)
    for f,(e,_) in E.items(): d=min(E.get(f+k,(0,99))[1] for k in(-1,0,1)); rl.energy=e*max(0,min(1,(d-near)/(far-near))); rl.keyframe_insert('energy',frame=f)
def W(text,sung,out,t,u,v,d,vs,ent='pop',front='gd:gold',back=NV,tilt=0,**k): p,r_=view(t,u,v,d,tilt); return word(text,sung,out,vs,p,r_,ent,front=front,back=back,em=k.pop('em',.62),wob=k.pop('wob',.12),**k)
def PG(text,sung,out,t,u,v,d,vs,**k): p,r_=view(t,u,v,d); return pageword(text,sung,out,vs,p,r_,**k)
def gone(ws,t):
    for w_ in ws:
        for _,obs in w_.L:
            for o in obs: o.hide_render=o.hide_viewport=True; o.keyframe_insert('hide_render',frame=t*FPS); o.keyframe_insert('hide_viewport',frame=t*FPS)
def hold_(P,side,S,size,t0,t1,tilt,at_=(0,-.07,-.30)):
    obs=tomesh(facegen(S,size,(-size/2,-size/2,0),nof,.2),'held',size,(-size/2,-size/2,0))
    for o in obs: o.parent=P.J['elb'+side]; o.location=at_; o.rotation_euler=(rad(tilt),0,0); show(o,t0,t1); o.visible_shadow=False
    return obs
def mats(objs,ts):
    """where things are at each frame, worked out in a tiny copy of the scene (the full scene is 20 times slower): {frame: {object: matrix}}"""
    keys_done(); ms=bpy.data.scenes.new('mini'); ms.render.fps=FPS; need=set()
    for o in objs:
        while o and o not in need: need.add(o); o=o.parent
    for o in need: ms.collection.objects.link(o)
    ms.frame_set(0); r={}
    for f in ts:
        i=math.floor(f); ms.frame_set(i,subframe=f-i); dg=ms.view_layers[0].depsgraph; r[f]={o:o.evaluated_get(dg).matrix_world.copy() for o in objs}
    bpy.data.scenes.remove(ms); return r
def handpos(P,side,ts,off_=(0,-.02,-.33)):
    """where a hand is at each time: {frame: place}. Call after animate()"""
    q=P.J['elb'+side]; return {f:m[q]@V3(off_) for f,m in mats([q],ts).items()}
def pitch(e,p,A,hc,t0=0,t1=None):
    """turns a whole person (parented to the empty e) about the middle of the body: p(t) place, A(t) degrees (+ = on the back when looking to +y), hc(t) height of the middle"""
    for f in range(int(t0*FPS)-1,int((t1 or DUR)*FPS)+2):
        t=f/FPS; q=V3(p(t)); a=rad(A(t)); M=TR(q.x,q.y,q.z+hc(t))@RX(a)@TR(0,0,-.95)@TR(-q.x,-q.y,-q.z); e.location=M.translation; e.rotation_euler=(a,0,0); e.keyframe_insert('location',frame=f); e.keyframe_insert('rotation_euler',index=0,frame=f)
def stick(w_,e,t):
    """hangs a word on a moving empty so that it is where it was placed at time t"""
    M=mats([e],[t*FPS])[t*FPS][e].inverted()@TR(*w_.loc)@w_.rot.to_4x4(); w_.e.parent=e; w_.e.location=M.translation; w_.e.rotation_euler=M.to_euler(); return w_
