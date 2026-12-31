import bpy,sys
from mathutils import Vector as V
s=bpy.context.scene
for t in [float(q) for q in sys.argv[sys.argv.index("--")+1:]]:
    f=t*30; s.frame_set(int(f),subframe=f-int(f)); dg=bpy.context.evaluated_depsgraph_get(); m=s.camera.matrix_world; c={}
    for u in range(-4,5):
        for v in range(-6,7):
            d=(m.to_3x3()@V((u/4*.52*.98,v/6*.97,-1.03))).normalized(); o=m.translation+d*.02
            for k in range(6):
                h,p,n,i,ob,_=s.ray_cast(dg,o,d)
                if not h: break
                if ob.hide_render: o=p+d*.01; continue
                q=(ob.name,ob.active_material.name if ob.active_material else ''); a=c.setdefault(q,[0,99]); a[0]+=1; a[1]=min(a[1],round((p-m.translation).length,2)); break
    print('R',t,sorted(c.items(),key=lambda x:x[1][1])[:8])
