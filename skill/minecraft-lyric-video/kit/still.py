import bpy,sys,os,time
a=sys.argv[sys.argv.index('--')+1:]; out,pct,smp=a[0],int(a[1]),int(a[2]); H=os.getcwd(); s=bpy.context.scene; s.eevee.taa_render_samples=smp; s.render.resolution_percentage=pct; os.makedirs(H+'/'+out,exist_ok=True)
for x in a[3:]:
    f=float(x)*30; s.frame_set(int(f),subframe=f-int(f)); s.render.filepath=f'{H}/{out}/{x}.png'; t=time.time(); bpy.ops.render.render(write_still=True); print('STILL',x,round(time.time()-t,1),flush=True)
