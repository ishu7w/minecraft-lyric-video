# keeps a Blender window up to date: reloads live.blend whenever a new version is saved, shows it through the camera and plays it
import bpy, os
P=os.path.join(os.path.dirname(os.path.abspath(__file__)),'live.blend'); S={'m':0,'n':0}
def dress():
    w=bpy.context.window_manager.windows[0]
    for a in w.screen.areas:
        if a.type=='VIEW_3D':
            sp=a.spaces.active; sp.shading.type='RENDERED'; sp.overlay.show_overlays=False; sp.show_gizmo=False; sp.region_3d.view_perspective='CAMERA'
            r=next(r for r in a.regions if r.type=='WINDOW')
            with bpy.context.temp_override(window=w,area=a,region=r): bpy.ops.view3d.view_center_camera()
    bpy.context.scene.eevee.taa_samples=8
    if os.path.exists(os.path.join(os.path.dirname(P),'.quiet')): return          # during a render: the project stays open but does not play
    if bpy.context.scene.frame_end>10 and not w.screen.is_animation_playing:
        with bpy.context.temp_override(window=w): bpy.ops.screen.animation_play()
def tick():
    try:
        if S['n']==1: dress(); S['n']=0
        m=os.path.getmtime(P) if os.path.exists(P) else 0
        if m and m!=S['m']: S['m']=m; bpy.ops.wm.open_mainfile(filepath=P,load_ui=False); S['n']=1
    except Exception as e: print('watch',e)
    return 2.0
bpy.app.timers.register(tick,first_interval=1.5,persistent=True)
