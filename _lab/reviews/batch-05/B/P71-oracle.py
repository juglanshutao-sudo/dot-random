from pathlib import Path
import json,math
import numpy as np
P=[[(0,0,0),(255,255,255)],[(16,26,38),(83,99,116),(154,174,188),(244,241,226)],[(18,31,47),(30,93,111),(222,123,77),(248,212,133),(250,243,215)],[(0,0,0),(255,0,0),(0,255,0),(0,0,255),(255,255,0),(0,255,255),(255,0,255),(255,255,255)]]
rows=json.loads(Path('evidence/experiment.json').read_text())['rows']
assert len(rows)==144
def original(kind,seed):
 s=seed;out=[]
 for y in range(64):
  for x in range(96):
   u=x/95;v=y/63;s=(s*1664525+1013904223)%2**32;r=s/2**32
   rgb=([255*u]*3 if kind==0 else [255*u,255*v,255*(.3+.5*math.sin((u+v)*3))] if kind==1 else [127+100*math.sin(u*17+seed*.13)+28*(r-.5),127+95*math.cos(v*21+u*4)+22*(r-.5),128+110*math.sin(u*12-v*10+seed*.07)])
   out.append([math.floor(max(0,min(255,a))+.5) for a in rgb])
 return np.array(out).reshape((64,96,3))
def fs(src,p):
 # Gather previously propagated error from top-left, top, top-right, left. 
 E=[[(0.,0.,0.)]*96 for _ in range(64)];O=np.zeros((64,96,3),int)
 for y in range(64):
  for x in range(96):
   val=[float(src[y,x,k])+sum(E[yy][xx][k]*w/16 for yy,xx,w in ((y-1,x-1,1),(y-1,x,5),(y-1,x+1,3),(y,x-1,7)) if 0<=yy<64 and 0<=xx<96) for k in range(3)]
   q=min(p,key=lambda c:sum((a-b)**2 for a,b in zip(c,val)))
   O[y,x]=q; E[y][x]=tuple(a-b for a,b in zip(val,q))
 return O
def metrics(src,q):
 error=(src-q).astype(float)
 return (np.mean(error**2),np.mean(error.reshape(8,8,12,8,3).mean(axis=(1,3))**2))
cache={};err=0;skips=0;pix=0;block=0
for row in rows:
 seed,kind,i=[row[k] for k in ('seed','kind','palette')]
 key=(seed if kind==2 else 0,kind,i)
 if key in cache: vals=cache[key]
 else:
  src=original(kind,seed);p=P[i];palette=np.array(p)
  nn=palette[np.argmin(np.sum((src[:,:,None,:]-palette[None,None,:,:])**2,axis=-1),axis=-1)]
  f=fs(src,p)
  vals=(*metrics(src,nn),*metrics(src,f));cache[key]=vals
 for k,v in zip(('nnPixel','nnBlock','fsPixel','fsBlock'),vals):
  e=abs(row[k]-v);err=max(err,e);assert e<1e-7,(row,k,v,e)
 pix+=vals[2]>vals[0]+1e-8;block+=vals[3]<vals[1]-1e-8
print(len(rows),'rows,',len(cache),'distinct conditions, max err',err,'pixel higher',pix,'block lower',block)
