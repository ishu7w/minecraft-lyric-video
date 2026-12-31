# shows the newest finished picture of the full render, refreshed every two seconds
import bpy, os, glob
D=os.path.join(os.path.dirname(os.path.abspath(__file__)),'full'); S={'p':None}
def tick():
    try:
        L=[p for p in glob.glob(D+'/[0-9]*.png')]; L.sort(key=os.path.getmtime)
        if len(L)>1 and L[-2]!=S['p']:
            S['p']=L[-2]; im=bpy.data.images.load(L[-2]); old=bpy.data.images.get('LIVE')
            for w in bpy.context.window_manager.windows:
                a=max(w.screen.areas,key=lambda a:a.width*a.height); a.type='IMAGE_EDITOR'; a.spaces.active.image=im
                r=next(r for r in a.regions if r.type=='WINDOW')
                with bpy.context.temp_override(window=w,area=a,region=r): bpy.ops.image.view_all(fit_view=True)
            if old: bpy.data.images.remove(old)
            im.name='LIVE'
    except Exception as e: print('show',e)
    return 2.0
bpy.app.timers.register(tick,first_interval=2,persistent=True)
