# testset.py "setcall" name "t,(camera),(looks at),lens" ... : small test pictures of one set, without people. Use it through ./set.sh
import sys; A_=sys.argv[sys.argv.index('--')+1:]
for q_ in ('stage','worlds','fly','worlds8','worlds9','fx',*('worlds%d'%i for i in range(10,27)),'acts','helpers'): exec(compile(open(q_+'.py').read(),q_+'.py','exec'))
start(120,.4636,0,[0],[(0,0),(99,0)]); cy=lambda t:0.0; C=lambda t:V3((PX,0,0)); late_worlds()
a_=time.time(); w=WD[0]; SKY_=('#5a5490','#10143c','#d8e0ff',.8,(.4,.5,.8),.0036,100,'#fff4e0','#5c6890','#ffe0a0',240); exec(A_[0]); print('SET s',round(time.time()-a_,1)); sky([SKY_])
c=bpy.data.cameras.new('tc'); o=link(bpy.data.objects.new('tc',c)); s.camera=o; s.render.resolution_x,s.render.resolution_y=450,800; s.eevee.taa_render_samples=12
for i,q in enumerate(A_[2:]):
    t,p,l,f=eval(q); o.location=V3(p)+V3((PX,0,0)); o.rotation_euler=(V3(l)+V3((PX,0,0))-o.location).to_track_quat('-Z','Y').to_euler(); c.lens=f; c.sensor_fit='VERTICAL'; c.sensor_height=36; a_=time.time(); s.frame_set(int(t*FPS)); s.render.filepath='%s/ts_%s_%d.png'%(HERE,A_[1],i); bpy.ops.render.render(write_still=True); print('PIC s',round(time.time()-a_,1))
