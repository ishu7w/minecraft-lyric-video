import sys,os; sys.path.insert(0,os.getcwd()); import bpy; bpy.ops.wm.read_factory_settings(use_empty=True)
import ward; ward.LID['boy']=ward.SD
from eng import *
s=bpy.context.scene; g=foggroup(); g.nodes['K'].outputs[0].default_value=0; s.view_settings.view_transform='AgX'; s.view_settings.look='AgX - Medium High Contrast'; s.render.engine='BLENDER_EEVEE'; s.eevee.taa_render_samples=24; s.render.resolution_x,s.render.resolution_y=1900,1000
names=['dkid','drail','dnet','dcup','dsix','dwhite','dfive','dbat','dyel','dtee','dfan','dm1','dm2','dm3']
for i,n in enumerate(names):
    for j in(0,1):
        P=Person('boy'); P.dress(n); r_=i//7; x=(i%7-3)*2.25+(j-.5)*1.02; P.key(0,dict(pos=(x,2.2 if r_==0 else -.6,1.55 if r_==0 else 0),yaw=(16 if j==0 else 196),armL=(-14,10,0),armR=(10,-10,0),elbL=(-30,0,0),elbR=(-10,0,0),legL=(8,0,0),legR=(-10,0,0),kneL=(12,0,0)))
        if n=='dkid': P.root.scale=(.7,)*3
cubes([((0,2.4,.72),(17,1.5,1.6)),((0,0,-.05),(40,30,.1))],plainmat('st','#7a8aa0'))
c=bpy.data.cameras.new('c'); o=link(bpy.data.objects.new('c',c)); o.location=(0,-13.5,3.3); o.rotation_euler=(V3((0,0,1.75))-o.location).to_track_quat('-Z','Y').to_euler(); c.lens=30; s.camera=o
l=bpy.data.lights.new('S','SUN'); l.energy=3.0; l.color=lin('#fff0dc'); q=link(bpy.data.objects.new('S',l)); q.rotation_euler=(rad(48),0,rad(26)); W=bpy.data.worlds.new('W'); s.world=W; b=W.node_tree.nodes.get('Background') if W.node_tree else None
if b: b.inputs[0].default_value=(*lin('#a8c8f4'),1); b.inputs[1].default_value=.9
s.frame_set(0); s.render.filepath=os.getcwd()+'/castd.png'; bpy.ops.render.render(write_still=True); print('CAST OK')
