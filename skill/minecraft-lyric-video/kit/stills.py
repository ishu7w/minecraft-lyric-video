# stills.py list.txt k n : lines "seconds percent samples file"; one Blender makes many pictures
import bpy,sys,os
a=sys.argv[sys.argv.index('--')+1:]; L=[l.split() for l in open(a[0])][int(a[1])::int(a[2])]; s=bpy.context.scene; s.render.image_settings.file_format='PNG'; s.render.image_settings.compression=15; ray=s.eevee.use_raytracing
for t,p,n,f in L:
    x=float(t)*30; s.frame_set(int(x),subframe=x-int(x)); s.render.resolution_percentage=int(p); s.eevee.taa_render_samples=int(n); s.eevee.use_raytracing=ray and int(n)>4; s.render.filepath=os.getcwd()+'/'+f; bpy.ops.render.render(write_still=True)
