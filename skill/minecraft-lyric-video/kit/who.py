# who.py: which things does a line of sight hit?  blender -b film.blend --python who.py -- t u v [u v ...]
import bpy,sys
from mathutils import Vector as V
a=[float(x) for x in sys.argv[sys.argv.index('--')+1:]]; s=bpy.context.scene; f=a[0]*30; s.frame_set(int(f),subframe=f-int(f)); dg=bpy.context.evaluated_depsgraph_get(); c=s.camera; M=c.matrix_world; L=c.data.lens
for i in range(1,len(a),2):
    u,v=a[i],a[i+1]; h=18/L*1.0; d=(M.to_3x3()@V((u*h*.5625,v*h,-1))).normalized(); o=M.translation.copy(); r=[]
    for _ in range(14):
        ok,loc,n,fi,ob,_m=s.ray_cast(dg,o,d)
        if not ok: break
        r.append('%s@%.1f%s'%(ob.name,(loc-M.translation).length,'(h)' if ob.hide_render else '')); o=loc+d*.01
    print('WHO',u,v,r[:10])
