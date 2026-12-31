# fp.py k n out.json : a fingerprint of everything that can be seen in each 60-fps picture (places, shapes, colours, lamps, sky, camera). Same fingerprint = same picture, so nothing needs to be rendered again.
import bpy,sys,json,hashlib,struct,os
import numpy as np
a=sys.argv[sys.argv.index('--')+1:]; k,n,out=int(a[0]),int(a[1]),a[2]; s=bpy.context.scene; N=(s.frame_end+1)*2; md=lambda b:hashlib.blake2b(b,digest_size=12).digest()
def val(v):
    if isinstance(v,float): return b'%.5g;'%(v if abs(v)>1e-6 else 0)
    if isinstance(v,(int,str,bool)) or v is None: return (str(v)+';').encode()
    if isinstance(v,bpy.types.Image): return img(v)
    if isinstance(v,bpy.types.NodeTree): return tree(v)
    if isinstance(v,bpy.types.bpy_struct): return b'x'
    try: return b','.join(val(x) for x in v)
    except TypeError: return b'?'
_I={};_T={}
sheet=lambda i:os.path.basename(i.filepath) in('atlas.png','atlas_n.png')       # the block sheet counts block by block, so a new block changes nothing for the others
_S=None
def tiles(me):
    global _S
    if _S is None:
        _S=[]
        for i in sorted((q for q in bpy.data.images if sheet(q)),key=lambda q:q.filepath): z=np.zeros(len(i.pixels),'f'); i.pixels.foreach_get(z); _S.append((np.round(z*255).astype('u1').reshape(i.size[1],i.size[0],4)))
    if not _S or not me.uv_layers: return b''
    z=np.zeros(len(me.loops)*2,'f'); me.uv_layers[0].data.foreach_get('uv',z); z=z.reshape(-1,2); H,W=_S[0].shape[:2]; c=np.unique((np.clip(z[:,1]*H//16,0,H//16-1).astype(int))*16+np.clip(z[:,0]*W//16,0,W//16-1).astype(int))
    return md(b''.join(p[r*16:r*16+16,q*16:q*16+16].tobytes() for r,q in zip(c//16,c%16) for p in _S))
def onsheet(t): return any(x.type=='TEX_IMAGE' and x.image and sheet(x.image) for x in t.nodes)
def img(i):
    if i.name not in _I: p=bpy.path.abspath(i.filepath); _I[i.name]=b'sheet' if sheet(i) else md(i.packed_file.data) if i.packed_file else md(open(p,'rb').read()) if os.path.isfile(p) else i.name.encode()
    return _I[i.name]
SKIP={'rna_type','name','label','location','location_absolute','width','height','dimensions','select','show_options','show_preview','show_texture','hide','mute_','parent','color','use_custom_color','warning_propagation','bl_idname','bl_label','bl_description','bl_icon','bl_static_type','bl_width_default','bl_width_min','bl_width_max','bl_height_default','bl_height_min','bl_height_max','internal_links','inputs','outputs','image_user','texture_mapping','color_mapping','color_tag'}
def values(t): return b''.join(val(i.default_value) for x in t.nodes for i in x.inputs if hasattr(i,'default_value') and not i.is_linked)+b''.join(val(o.default_value) for x in t.nodes if x.type in('RGB','VALUE') for o in x.outputs)
def tree(t):
    if t in _T: return _T[t]
    _T[t]=b'loop'; ix={x.name:i for i,x in enumerate(t.nodes)}; b=[values(t)]
    for x in t.nodes:
        b.append(x.bl_idname.encode())
        for p in x.bl_rna.properties:
            if p.identifier not in SKIP and not p.identifier.startswith('bl_'):
                v=getattr(x,p.identifier)
                if p.type=='POINTER' and not isinstance(v,(bpy.types.Image,bpy.types.NodeTree)):
                    if isinstance(v,bpy.types.ColorRamp): b.append(b''.join(val(e.position)+val(e.color) for e in v.elements))
                    elif isinstance(v,bpy.types.CurveMapping): b.append(b''.join(val(q.location) for c in v.curves for q in c.points))
                    continue
                if p.type!='COLLECTION': b.append(val(v))
    for l in t.links: b.append(b'%d.%s>%d.%s'%(ix[l.from_node.name],l.from_socket.identifier.encode(),ix[l.to_node.name],l.to_socket.identifier.encode()))
    _T[t]=md(b''.join(b)); return _T[t]
def mov(t,seen):         # node trees with keyframes, this one or one inside it
    if t in seen: return []
    seen.add(t); r=[t] if t.animation_data else []
    for x in t.nodes:
        if x.type=='GROUP' and x.node_tree: r+=mov(x.node_tree,seen)
    return r
_M={}
def mat(m):              # fixed part, moving parts
    if m not in _M: _M[m]=(tree(m.node_tree)+val([m.surface_render_method,m.use_transparent_shadow,m.use_raytrace_refraction,m.use_backface_culling,m.displacement_method,m.thickness_mode]),mov(m.node_tree,set())) if m else (b'-',[])
    return _M[m]
_D={}
def mesh(me):
    if me not in _D:
        b=[]
        for at in me.attributes:
            q={'FLOAT':('value',1,'f'),'INT':('value',1,'i'),'FLOAT_VECTOR':('vector',3,'f'),'FLOAT2':('vector',2,'f'),'FLOAT_COLOR':('color',4,'f'),'BYTE_COLOR':('color',4,'f'),'INT32_2D':('value',2,'i'),'BOOLEAN':('value',1,'?')}.get(at.data_type)
            if q and not at.name.startswith('.select'): z=np.zeros(len(at.data)*q[1],q[2]); at.data.foreach_get(q[0],z); z=np.round(z,4)+0. if q[2]=='f' else z; b.append(at.name.encode()+z.tobytes())
        _D[me]=md(b''.join(sorted(b)))
    return _D[me]
_O={}
def fixed(o):
    if o not in _O:
        b=[o.type.encode(),val([o.visible_shadow,o.visible_camera,o.visible_glossy,o.visible_diffuse,tuple(o.color)])]
        if o.type=='MESH': b.append(mesh(o.data)); b+=[mat(x.material)[0] for x in o.material_slots]; b+=[tiles(o.data)] if any(x.material and onsheet(x.material.node_tree) for x in o.material_slots) else []
        for m in o.modifiers: b.append(m.type.encode()+(tree(m.node_group) if m.type=='NODES' and m.node_group else b'')+val([m.show_render]))
        if o.instance_collection: b.append(b''.join(sorted(fixed(q) for q in o.instance_collection.objects)))
        _O[o]=(md(b''.join(b)))
    return _O[o]
_V={}
def moving(o):
    if o not in _V: _V[o]=list({t for x in o.material_slots for t in mat(x.material)[1]}|{t for m in o.modifiers if m.type=='NODES' and m.node_group for t in mov(m.node_group,set())}) if o.type=='MESH' else []
    return _V[o]
A=[o for o in bpy.data.objects if o.type in('MESH','LIGHT','LIGHT_PROBE') or o.instance_collection]; r=s.render; sv=val([r.use_motion_blur,r.motion_blur_shutter,r.resolution_x,r.resolution_y,s.view_settings.view_transform,s.view_settings.look,s.view_settings.exposure,s.view_settings.gamma]); wt=mov(s.world.node_tree,set()); w0=tree(s.world.node_tree); ev=[p.identifier for p in s.eevee.bl_rna.properties if p.identifier not in('rna_type','taa_render_samples','taa_samples') and p.type!='POINTER']; sv+=val([getattr(s.eevee,p) for p in ev]); R={}
for j in range(k*N//n,(k+1)*N//n):
    x=j*.5-.25; f=int(x//1); s.frame_set(f,subframe=x-f); H=[]; TV={}
    for o in A:
        if o.hide_render: continue
        m=np.round(np.array(o.matrix_world,'f').ravel(),4)+0.
        if abs(m.reshape(4,4)[:3,:3]).max()<2e-4: continue        # shrunk to nothing
        b=fixed(o)+m.tobytes()
        if o.type=='LIGHT':
            l=o.data
            if l.energy<=0: continue
            b+=val([l.type,l.energy,tuple(l.color),l.specular_factor,l.diffuse_factor,l.use_shadow,getattr(l,'shadow_soft_size',0),getattr(l,'angle',0),getattr(l,'spot_size',0),getattr(l,'spot_blend',0)])
        for t in moving(o):
            if t not in TV: TV[t]=values(t)
        b+=b''.join(sorted(TV[t] for t in moving(o)))
        H.append(md(b))
    c=s.camera; d=c.data; H.sort(); H.append((np.round(np.array(c.matrix_world,'f'),5)+0.).tobytes()+val([d.lens,d.dof.use_dof,round(d.dof.focus_distance,3),d.dof.aperture_fstop,d.clip_start,d.clip_end,d.shift_x,d.shift_y,d.sensor_height,d.sensor_width])); H.append(w0+b''.join(values(t) for t in wt)); H.append(sv); R[j]=hashlib.blake2b(b''.join(H),digest_size=8).hexdigest()
json.dump(R,open(out,'w')); print('FP',k,len(R))
