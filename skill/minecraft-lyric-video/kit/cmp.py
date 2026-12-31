import json,sys
o,n=[json.load(open(f)) for f in sys.argv[1:3]]; D=[j for j,(a,b) in enumerate(zip(o,n)) if a!=b]; r=[]
for j in D:
    if r and j-r[-1][1]==1: r[-1][1]=j
    else: r.append([j,j])
print(*sys.argv[1:3],'equal',len(o)-len(D),'of',len(o),r[:20])
