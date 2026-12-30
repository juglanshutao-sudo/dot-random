import sys,json,math,csv
from pathlib import Path
import numpy as np
p=Path(sys.argv[1]);data=json.loads((p/'evidence/experiment.json').read_text());rows=data['rows'];assert len(rows)==144
palettes=[[[0,0,0],[255,255,255]],[[16,26,38],[83,99,116],[154,174,188],[244,241,226]],[[18,31,47],[30,93,111],[222,123,77],[248,212,133],[250,243,215]],[[0,0,0],[255,0,0],[0,255,0],[0,0,255],[255,255,0],[0,255,255],[255,0,255],[255,255,255]]]
def source(kind,seed):
 rng=seed;out=[]
 for y in range(64):
  for x in range(96):
   u=x/95;v=y/63;rng=(1664525*rng+1013904223)%2**32;r=rng/2**32
   if kind==0:q=[255*u]*3
   elif kind==1:q=[255*u,255*v,255*(.3+.5*math.sin((u+v)*3))]
   else:q=[127+100*math.sin(u*17+seed*.13)+28*(r-.5),127+95*math.cos(v*21+u*4)+22*(r-.5),128+110*math.sin(u*12-v*10+seed*.07)]
   out.append([math.floor(max(0,min(255,t))+.5) for t in q])
 return np.array(out,dtype=float).reshape(64,96,3)
sources=np.asarray([source(r['kind'],r['seed']) for r in rows])
P=np.zeros((144,8,3));valid=np.zeros((144,8),bool)
for i,r in enumerate(rows):a=palettes[r['palette']];P[i,:len(a)]=a;valid[i,:len(a)]=True
def quantize(diffuse):
 errors=np.zeros_like(sources);out=np.zeros_like(sources)
 for y in range(64):
  for x in range(96):
   v=sources[:,y,x].copy()
   if diffuse:
    if y>0:
     if x>0:v+=errors[:,y-1,x-1]/16
     v+=errors[:,y-1,x]*5/16
     if x<95:v+=errors[:,y-1,x+1]*3/16
    if x>0:v+=errors[:,y,x-1]*7/16
   distances=np.sum((P-v[:,None,:])**2,axis=2)
   distances[~valid]=np.inf
   c=P[np.arange(144),distances.argmin(axis=1)];out[:,y,x]=c;errors[:,y,x]=v-c
 return out
metrics=[]
for diffuse in [False,True]:
 o=quantize(diffuse);e=sources-o
 pixel=(e*e).mean(axis=(1,2,3));avg=e.reshape(144,8,8,12,8,3).mean(axis=(2,4));block=(avg*avg).mean(axis=(1,2,3));metrics.append([pixel,block])
for i,r in enumerate(rows):
 for j,tag in enumerate(['nn','fs']):
  for k,key in enumerate(['Pixel','Block']):assert abs(r[tag+key]-metrics[j][k][i])<1e-8,(i,tag,key,r[tag+key],metrics[j][k][i])
csvrows=list(csv.DictReader((p/'evidence/experiment.csv').open()));assert len(csvrows)==len(rows)
for a,b in zip(csvrows,rows):
 assert all(float(a[k])==v for k,v in b.items())
nn,fs=metrics;print('144 independently reconstructed image pairs, exact archived metrics within 1e−8 and CSV matches')
print('pixel higher',sum(fs[0]>nn[0]+1e-8),'block lower',sum(fs[1]<nn[1]-1e-8),'non-lower',[(r['seed'],r['kind'],r['palette']) for i,r in enumerate(rows) if fs[1][i]>=nn[1][i]-1e-8][:3])
