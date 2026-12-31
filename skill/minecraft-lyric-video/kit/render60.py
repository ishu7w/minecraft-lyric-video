# render60.py k n folder samples stamp : renders its share of folder/todo.txt. Waits while a check is running (.busy), stops by itself when a newer film.blend is there
import bpy,sys,os,time,json
k,n,out,smp,mt=sys.argv[sys.argv.index('--')+1:]; k,n=int(k),int(n); s=bpy.context.scene; r=s.render
r.image_settings.file_format='PNG'; r.image_settings.compression=15; r.engine='BLENDER_EEVEE'; s.eevee.taa_render_samples=int(smp); s.eevee.use_raytracing=True
H=os.path.dirname(bpy.data.filepath); d=H+'/'+out; FP=json.load(open(d+'/now.json')); B=H+'/.busy'
def busy():
    for q in (os.listdir(B) if os.path.isdir(B) else ()):
        try: os.kill(int(q),0); return True
        except (OSError,ValueError):
            try: os.remove(B+'/'+q)
            except OSError: pass
for j in [int(x) for x in open(d+'/todo.txt').read().split()][k::n]:       # 60 fps: two pictures for each frame of the 30 fps timeline
    while busy(): time.sleep(.2)
    if os.path.exists(H+'/film.blend') and str(int(os.path.getmtime(H+'/film.blend')))!=mt: print('NEWER BUILD',flush=True); break
    p=f'{d}/{j:04d}'; x=j*.5-.25; f=int(x//1); s.frame_set(f,subframe=x-f); r.filepath=d+f'/tmp{k}.png'; t=time.time(); bpy.ops.render.render(write_still=True)
    if os.path.exists(p+'.fp'): os.remove(p+'.fp')
    os.replace(d+f'/tmp{k}.png',p+'.png'); open(p+'.fp','w').write(FP[j]+' %d'%os.getpid()); print('F',j,round(time.time()-t,1),flush=True)
