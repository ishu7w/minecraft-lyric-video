#!/bin/bash
# exr.sh: takes the last picture of the film and the first picture of the lake as light values, wide, for the cinema screen
. "$(dirname "$0")/env.sh"
cd "$(dirname "$0")"; cat > .exr.py <<'P'
import bpy,os,sys
n,x=sys.argv[-2],float(sys.argv[-1]); s=bpy.context.scene; s.frame_set(int(x),subframe=x-int(x)); s.render.use_motion_blur=False; s.camera.data.sensor_fit='VERTICAL'; s.camera.data.sensor_height=36; s.render.resolution_x,s.render.resolution_y,s.render.resolution_percentage=2560,1920,100; s.render.image_settings.file_format='OPEN_EXR'; s.render.image_settings.color_depth='16'; s.eevee.taa_render_samples=24; s.render.filepath=os.getcwd()+'/'+n+'.exr'; bpy.ops.render.render(write_still=True); print('EXR ok',n,x)
P

"$B" --factory-startup -b film.blend --python .exr.py -- last 664.5 2>&1 | grep -E "EXR ok|Error"   # 664.5 = last picture of THIS film: change it (add "first 98.5" for a second picture)
