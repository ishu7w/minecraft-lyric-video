import sys,os; sys.path.insert(0,os.getcwd()); import bpy; bpy.ops.wm.read_factory_settings(use_empty=True)
from eng import *
s=bpy.context.scene; g=foggroup(); g.nodes['K'].outputs[0].default_value=0; s.view_settings.view_transform='AgX'; s.view_settings.look='AgX - Medium High Contrast'; s.render.engine='BLENDER_EEVEE'; s.eevee.taa_render_samples=32; s.eevee.use_raytracing=True; s.render.resolution_x,s.render.resolution_y=1800,1350
w=World('w',-1,999,(0,0,0),(0,0,0))
for x in range(-12,12):
    for y in range(-6,8): w.W[(x,y,-1)]='quartz' if (x+y)%2 else 'white'
    for z in range(9): w.W[(x,7,z)]='plaster'
emit(w); names=[(k,k) for k in('rswg','rbal','rrai','rshm','rmus','rfrm','rpln','rsno','rhol','rneo','rink')]+[('rgrm','rbri')]
for i,o in enumerate(names):
    for j,who in enumerate(('boy','girl')):
        P=Person(who); P.dress(o[j] if isinstance(o,tuple) else o); P.key(0,dict(pos=((i%6-2.5)*2.05+(j-.5)*1.05,2.4 if i<6 else -.4,1.0 if i<6 else 0),yaw=(14 if j==0 else -14),armL=(-20,10,0),armR=(14,-10,0),elbL=(-35,0,0),elbR=(-12,0,0),legL=(10,0,0),legR=(-14,0,0),kneL=(16,0,0),head=(0,0,4 if j else -4),blink=0))
for i in range(3): fill
c=bpy.data.cameras.new('c'); o=link(bpy.data.objects.new('c',c)); o.location=(0,-10.5,3.1); o.rotation_euler=(V3((0,0,1.45))-o.location).to_track_quat('-Z','Y').to_euler(); c.lens=38; s.camera=o
l=bpy.data.lights.new('S','SUN'); l.energy=3.2; l.color=lin('#fff0dc'); q=link(bpy.data.objects.new('S',l)); q.rotation_euler=(rad(48),0,rad(26)); W=bpy.data.worlds.new('W'); s.world=W; W.node_tree.nodes['Background'].inputs[0].default_value=(*lin('#a8c8f4'),1); W.node_tree.nodes['Background'].inputs[1].default_value=.8
cubes([((x,2.4,.5),(1.4,1.2,1)) for x in (-4.2,-3.1,-1.8,-.6,.6,1.8,3.1,4.2)],plainmat('st','#b89c74'))
s.frame_end=1; s.frame_set(0); s.render.filepath=HERE+'/cast.png'; bpy.ops.render.render(write_still=True); print('CAST OK')
