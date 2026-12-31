"""how big the couple is in the picture: blender -b film.blend --python sizes.py  (run it before every render)
height is given as a share of the picture's WIDTH, so square and tall videos compare fairly"""
import bpy
from bpy_extras.object_utils import world_to_camera_view as W
from mathutils import Vector as V
s=bpy.context.scene; c=s.camera; D=bpy.data.objects; n=s.frame_end; asp=s.render.resolution_y/s.render.resolution_x; R=[]
for f in range(0,n,3):
    s.frame_set(f); b=[]
    for w in ('boy','girl'):
        h=D[w+'_head'].matrix_world; r=D[w+'_root'].matrix_world.translation; top=W(s,c,h.translation+V((0,0,.5))); bot=W(s,c,r); mid=W(s,c,h.translation+V((0,0,.25)))
        if mid.z<=0 or not(0<mid.x<1 and 0<mid.y<1): continue
        face=-(h.col[1].xyz.normalized()); look=(c.matrix_world.translation-h.translation).normalized(); b.append((abs(top.y-bot.y)*asp,face.dot(look)))
    R.append((f/s.render.fps*(s.render.fps_base or 1),max((q[0] for q in b),default=0),max((q[1] for q in b),default=-1)))
T=len(R); sh=lambda k:round(100*sum(1 for r in R if k(r))/T)
print('SIZE seen %d%% of the film | large (over 45%%) %d%% | close (over 80%%) %d%% | face towards us %d%%'%(sh(lambda r:r[1]>0),sh(lambda r:r[1]>.45),sh(lambda r:r[1]>.8),sh(lambda r:r[1]>0 and r[2]>.5)))
best=cur=0
for r in R:
    cur=cur+1 if r[1]>.6 else 0; best=max(best,cur)
print('SIZE longest close shot %.1f s'%(best*3/s.render.fps)); print('SIZE',' '.join('%.1f:%d'%(r[0],r[1]*100) for r in R[::5]))
# targets from the study of 16 channel videos (26 Dec 2026)
import re,os
T_=[('large (over 45%%) at least 25%% of the film',sh(lambda r:r[1]>.45)>=25,sh(lambda r:r[1]>.45)),('one held close shot of 3 s or more',best*3/s.render.fps>=3,round(best*3/s.render.fps,1)),('longest time with nobody under 4 s',None,0),('couple not facing the camera all the time (under 65%%)',sh(lambda r:r[1]>0 and r[2]>.5)<65,sh(lambda r:r[1]>0 and r[2]>.5))]
cur=gap=0
for r in R: cur=0 if r[1]>0 else cur+1; gap=max(gap,cur)
T_[2]=(T_[2][0],gap*3/s.render.fps<4,round(gap*3/s.render.fps,1))
p=os.path.join(os.path.dirname(bpy.data.filepath),'song.py')
if os.path.exists(p):
    t=[float(x) for x in re.findall(r"(?:word|W)\('[^']+',([0-9.]+)",open(p).read())]
    if t: T_.append(('first word within 1 s',min(t)<=1.0,min(t)))
for n_,ok,v in T_: print('CHECK','OK  ' if ok else 'FIX ',n_.replace('%%','%'),'| now',v)
