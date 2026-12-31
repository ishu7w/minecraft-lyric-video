# left.py : how far the render is and how long it still takes
import json,os,time,glob
d='full'
try: F=json.load(open(d+'/now.json'))
except OSError: print('render not started'); raise SystemExit
D=[]
for j in range(len(F)):
    p=f'{d}/{j:04d}'
    try:
        if open(p+'.fp').read().split()[0]==F[j]: D.append(os.path.getmtime(p+'.png'))
    except (OSError,IndexError): pass
D.sort(); L=len(F)-len(D); Q=D[-150:]; g=[b-a for a,b in zip(Q,Q[1:]) if b-a<6]; sp=sum(g)/len(g) if len(g)>5 else .9        # pauses do not count
new='' if os.path.exists(d+'/now.mt') and int(open(d+'/now.mt').read())==int(os.path.getmtime('film.blend')) else ' (a newer build is waiting to be taken over)'
print(f'{len(D)} of {len(F)} pictures ready'+(f', about {max(1,round(L*sp/60))} min left' if L else ', all done')+new)
