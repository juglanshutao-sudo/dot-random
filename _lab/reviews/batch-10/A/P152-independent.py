import sys,json,subprocess,itertools,math
from pathlib import Path
import numpy as np
p=Path(sys.argv[1]);cases=list(itertools.product(range(3),[0,10,280,1500,65025],[0,2,4,6]))
js="const m=require(process.argv[1]);let a=JSON.parse(require('fs').readFileSync(0));console.log(JSON.stringify(a.map(([k,t,d])=>{let x=m.source(k),root=m.build(x,t,d);return {x,leaves:m.leaves(root),stats:m.stats(root)}})))"
out=json.loads(subprocess.check_output(['node','-e',js,str((p/'core.js').resolve())],input=json.dumps(cases).encode()))
def source(k):
 a=[]
 for y in range(64):
  for x in range(64):
   u=x/63;v=y/63
   if k==0:c=[34+190*u,95+100*v,170-90*u]
   elif k==1:
    c=[48+70*v,100+85*v,116+78*v]
    if (x-42)**2+(y-18)**2<100:c=[249,205,125]
    if y>29+9*math.sin(x*.12):c=[58,109,95]
    if y>43+5*math.cos(x*.15):c=[189,137,99]
   else:
    c=[235,203,142] if (x//8+y//8)%2 else [66,119,124]
    if (x-32)**2+(y-32)**2<150:c=[190,95,104]
   a.extend(math.floor(t+.5) for t in c)
 return np.array(a).reshape(64,64,3)
def recurse(a,x,y,s,path,threshold,depth):
 r=a[y:y+s,x:x+s].astype(float);mean=r.mean(axis=(0,1));var=r.var(axis=(0,1)).mean()
 if len(path)<depth and s>1 and var>threshold+1e-10:
  z=s//2;return sum([recurse(a,x+dx,y+dy,z,path+str(i),threshold,depth) for i,(dx,dy) in enumerate([(0,0),(z,0),(0,z),(z,z)])],[])
 c=np.floor(mean+.5).astype(int);mse=((r-c)**2).mean()
 return [dict(x=x,y=y,size=s,path=path,mean=mean,color=c,variance=var,mse=mse)]
for (k,t,d),z in zip(cases,out):
 a=source(k);assert np.array_equal(a.ravel(),z['x'])
 ref=recurse(a,0,0,64,'',t,d)
 assert len(ref)==len(z['leaves']) and z['stats']['leaves']==len(ref) and z['stats']['area']==4096
 reconstructed=np.zeros_like(a);covered=np.zeros((64,64),int)
 for got,v in zip(z['leaves'],ref):
  for key in ('x','y','size','path'):assert got[key]==v[key]
  for key in ('mean','color','variance','mse'):assert np.allclose(got[key],v[key],atol=1e-9,rtol=0)
  x,y,s=v['x'],v['y'],v['size'];reconstructed[y:y+s,x:x+s]=v['color'];covered[y:y+s,x:x+s]+=1
 assert np.all(covered==1) and abs(((a-reconstructed)**2).mean()-z['stats']['mse'])<1e-9
print(len(cases),'quadtree configs; independent source pixels, regional mean/variance and recursive threshold, exact leaf coverage/colors, reconstruction MSE')
