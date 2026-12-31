import sys,os,random; sys.path.insert(0,os.getcwd()); import bpy; bpy.ops.wm.read_factory_settings(use_empty=True)
from eng import *
w=World('w',-1,999,(0,0,0),(0,0,0)); b,g=Person('boy'),Person('girl'); q=PXS
def put(P,x,y,yaw,pose):
    P.root.location=(x,y,0); P.root.rotation_euler=(0,0,rad(yaw))
    for n,a in pose.items():
        if n!='hipz': P.J[n].rotation_euler=[rad(v) for v in a]
SEP=float(sys.argv[-1]); put(g,SEP,0,-46,dict(body=(2,0,0),head=(-4,0,0))); bpy.context.view_layer.update()
T_=g.J['head'].matrix_world@V3((0,-4.6*q,4.62*q)); print('TARGET',tuple(round(v,3) for v in T_))
def ev(p):
    put(b,-SEP,0,62,dict(body=(p[4],0,p[5]),armL=p[:3],elbL=(p[3],0,p[6]))); bpy.context.view_layer.update(); m=b.J['elbL'].matrix_world; h=m@V3((0,0,-6.3*q)); e=m.translation
    fz=b.J['head'].matrix_world@V3((0,-4*q,0)); return (h-T_).length*10+max(0,e.z-(fz.z-.16))*6+.004*abs(p[1])+.004*abs(p[2])+.02*max(0,abs(p[5])-14)+.05*max(0,-p[4])+.01*abs(p[6])+max(0,p[4]-13)*.2,h,e
r=random.Random(1); best=None
for st in range(6):
    p=[r.uniform(-120,-60),r.uniform(-40,20),r.uniform(-40,40),r.uniform(-60,-5),8,0,0]; v,h,e=ev(p); s_=18
    for i in range(700):
        k=[a+r.gauss(0,s_)*(c) for a,c in zip(p,(1,1,1,1,.3,.4,.6))]; k[3]=min(0,k[3])
        u=ev(k)
        if u[0]<v: v,h,e=u; p=k
        elif i%60==59: s_*=.72
    if best is None or v<best[0]: best=(v,p,h,e)
    print('ST',st,round(v,3))
print('BEST',round(best[0],3),[round(a,1) for a in best[1]],'hand',[round(a,3) for a in best[2]],'elbow',[round(a,3) for a in best[3]],'err',round((best[2]-T_).length,3))
