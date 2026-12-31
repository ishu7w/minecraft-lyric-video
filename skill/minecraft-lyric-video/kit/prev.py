# prev.py k n [t0 t1]: fast small pictures (30 a second) of the whole film, to check the camera
import bpy,sys,os
a=sys.argv[sys.argv.index('--')+1:]; k,n=int(a[0]),int(a[1]); s=bpy.context.scene; N=s.frame_end+1; s.render.resolution_x,s.render.resolution_y,s.render.resolution_percentage=180,320,100; s.render.image_settings.file_format='PNG'; s.render.image_settings.compression=15
s.eevee.taa_render_samples=2; s.eevee.use_raytracing=False; s.render.use_motion_blur=False; t0,t1=(float(a[2]),float(a[3])) if len(a)>3 else (0,1e9)
for o in bpy.data.objects:
    if o.type=='LIGHT': o.data.use_shadow=o.data.type=='SUN'
for f in range(k,N,n):
    if not t0<=f/30<=t1: continue
    s.frame_set(f,subframe=.25); s.render.filepath=f'{os.getcwd()}/prev/{f:04d}.png'; bpy.ops.render.render(write_still=True)
