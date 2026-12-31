import bpy,bmesh,os
S=bpy.context.scene
j=554; x=j*.5-.25; f=int(x//1); S.frame_set(f,subframe=x-f)
o=bpy.data.objects['islesleaf']; c=o.matrix_world.inverted()@S.camera.matrix_world.translation
bm=bmesh.new(); bm.from_mesh(o.data); L=[q for q in bm.faces if (q.calc_center_median()-c).length<3.2]; print('CUT',len(L),len(bm.faces)); bmesh.ops.delete(bm,geom=L,context='FACES'); bm.to_mesh(o.data)
S.render.image_settings.file_format='PNG'; S.render.image_settings.compression=15; S.render.engine='BLENDER_EEVEE'; S.eevee.taa_render_samples=10; S.eevee.use_raytracing=True
S.frame_set(f,subframe=x-f); S.render.filepath=os.getcwd()+'/seam/new_0554.png'; bpy.ops.render.render(write_still=True)
