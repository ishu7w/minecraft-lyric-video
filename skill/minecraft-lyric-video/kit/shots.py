# shots.py: light pictures (4:3) of moments of the film itself, for the mirrors, the puddle and her eye. blender -b film.blend --python shots.py -- name [name...]
import bpy,os,sys,math
from mathutils import Vector as V
L={l.split()[0]:[float(x) for x in l.split()[1:]] for l in open('shots.txt') if l.strip()}
N=sys.argv[sys.argv.index('--')+1:] or list(L); s=bpy.context.scene; s.render.use_motion_blur=False; s.camera.data.sensor_fit='VERTICAL'; s.camera.data.sensor_height=36; s.render.resolution_x,s.render.resolution_y,s.render.resolution_percentage=1440,1080,100; s.render.image_settings.file_format='OPEN_EXR'; s.render.image_settings.color_depth='16'; s.eevee.taa_render_samples=16
for n in N:
    q=L[n]; x=q[0]*30
    if len(q)>1:                                          # him, as her eyes see him: camera at her eye, he looks at her
        s.frame_set(int(x)); c=s.camera; D=bpy.data.objects; c.animation_data_clear(); c.data.animation_data_clear(); a=V(q[1:4]); b=V(q[4:7]); c.location=a; c.rotation_mode='QUATERNION'; c.rotation_quaternion=(b-a).to_track_quat('-Z','Y'); c.data.lens=q[7]; c.data.dof.use_dof=False; r=D['boy_root']; r.animation_data_clear(); r.rotation_euler=(0,0,math.radians(q[8])); h=D['boy_head']; h.animation_data_clear(); h.rotation_euler=(math.radians(-3),0,0)
        for o in D:
            if o.name.startswith('girl') or (o.parent and o.parent.name.startswith('girl')) or o.name.startswith(('word_','ltr_')): o.hide_render=True; (o.animation_data_clear() if o.animation_data else None); o.hide_render=True
    if n[0]=='p':                                         # the mirrors show the moments without the words
        for o in bpy.data.objects:
            p=o
            while p and not p.name.startswith('word_'): p=p.parent
            if p: (o.animation_data_clear() if o.animation_data else None); o.hide_render=True
    s.frame_set(int(x),subframe=x-int(x)); s.render.filepath=os.getcwd()+'/pic_'+n+'.exr'; bpy.ops.render.render(write_still=True); print('EXR ok',n,q[0])
