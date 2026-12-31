import bpy,sys,numpy as np
bpy.ops.wm.open_mainfile(filepath=sys.argv[-1]); s=bpy.context.scene; c=bpy.data.objects['Cam']; N=s.frame_end+1
fc={}
def curves(a):
    try: return list(a.fcurves)
    except AttributeError: return [f for l in a.layers for st in l.strips for b in st.channelbags for f in b.fcurves]
for a in (c.animation_data.action,c.data.animation_data.action):
    for f in curves(a): fc[(f.data_path,f.array_index)]=f
T=[j*.5-.25 for j in range(2*N)]; g=lambda p,i=0: np.array([fc[(p,i)].evaluate(t) for t in T])
P=np.stack([g('location',i) for i in range(3)],1); Q=np.stack([g('rotation_quaternion',i) for i in range(4)],1); Q/=np.linalg.norm(Q,axis=1)[:,None]; L=g('lens')
ang=np.degrees(2*np.arccos(np.clip(np.abs((Q[1:]*Q[:-1]).sum(1)),0,1)))*1920/85   # rough pixels per picture
lz=np.abs(np.diff(L))/L[1:]*960
ok=np.linalg.norm(np.diff(P,axis=0),axis=1)<20
d2=np.abs(np.diff(ang)); m=ok[1:]&ok[:-1]
print('pan speed px/picture: median',round(float(np.median(ang[ok])),1),'90%',round(float(np.percentile(ang[ok],90)),1)); print('speed change between pictures: median',round(float(np.median(d2[m])),1),'90%',round(float(np.percentile(d2[m],90)),1),'99%',round(float(np.percentile(d2[m],99)),1))
odd=d2[m][::1]; e=d2[0::2][m[0::2][:len(d2[0::2])]]; o=d2[1::2][m[1::2][:len(d2[1::2])]]; print('change on even / odd pictures',round(float(e.mean()),1),round(float(o.mean()),1))
print('zoom punch px in one picture, 99%',round(float(np.percentile(lz[ok],99)),1),'max',round(float(lz[ok].max()),1))
