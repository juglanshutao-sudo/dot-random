import json,sys,gzip,hashlib,math,csv,subprocess
from pathlib import Path
import numpy as np
p=Path(sys.argv[1]);raw=gzip.decompress((p/'evidence/raw.json.gz').read_bytes());assert hashlib.sha256(raw).hexdigest()==(p/'evidence/raw.sha256').read_text().split()[0];rows=json.loads(raw)
def source(r):
 seed=r['seed'];state=seed
 def u():
  nonlocal state
  state=(1664525*state+1013904223)%2**32;return state/2**32
 out=[]
 for y in range(16):
  for x in range(16):
   k=r['kind']
   if k=='flat':v=[seed,255-seed,128]
   elif k=='gradient':v=[x*17,y*17,int(u()*256)]
   elif k=='clusters':v=[max(0,min(255,z+int(u()*41)-20)) for z in [[25,25,220],[230,30,35],[20,225,50],[225,220,40]][int(x>=8)+2*int(y>=8)]]
   else:v=[0 if x%4<2 else 255,0 if y%4<2 else 255,int(u()*5)*63]
   out.append(v)
 assert out==r['pixels']
 return state
def assign(x,c):
 d=((x[:,None,:]-c[None,:,:])**2).sum(2);i=d.argmin(1);return i,int(d[np.arange(len(x)),i].sum())
def center(a):return np.floor(a.mean(axis=0)+.5).astype(int)
def check(r):
 x=np.array(r['pixels']);K=r['K'];unique=np.array(list(dict.fromkeys(map(tuple,x))))
 # independent rank ordering using lexsort and vectorized split candidates.
 boxes=[x.copy()]
 while len(boxes)<K:
  ext=[np.ptp(b,axis=0) for b in boxes];q=int(np.argmax([max(z) for z in ext]));b=boxes[q];j=int(np.argmax(ext[q]))
  ix=np.lexsort((b[:,2],b[:,1],b[:,0],b[:,j]));b=b[ix];choices=np.flatnonzero(np.any(b[1:]!=b[:-1],axis=1))+1
  cut=int(choices[np.argmin(abs(choices-len(b)/2))]);boxes[q:q+1]=[b[:cut],b[cut:]]
 median=np.array([center(b) for b in boxes])
 # farthest-first seeded initializer, Lloyd rounds via matrix argmin and grouped sums.
 ix=((1664525*r['seed']+1013904223)%2**32)*len(unique)//2**32;colors=unique[[ix]]
 while len(colors)<K:
  near=((unique[:,None,:]-colors[None,:,:])**2).sum(2).min(1);colors=np.vstack([colors,unique[near.argmax()]])
 history=[]
 for i in range(30):
  inds,sse=assign(x,colors);history.append(sse);new=np.array([center(x[inds==j]) if np.any(inds==j) else colors[j] for j in range(K)])
  if np.array_equal(new,colors):break
  colors=new
 assert history==r['kmeans']['history'] and len(history)==r['kmeans']['iterations'] and all(a>=b for a,b in zip(history,history[1:]))
 for k,c in [('median',median),('kmeans',colors)]:
  i,s=assign(x,c);q=r[k]
  assert np.array_equal(c,q['palette']) and np.array_equal(i,q['indices']) and s==q['sse'] and abs(s/(3*len(x))-q['mse'])<1e-12
  assert len(set(map(tuple,c)))==K # fixed study only; arbitrary data may have duplicate rounded centroid.
for r in rows:source(r);check(r)
assert len(rows)==30
for a,r in zip(csv.DictReader((p/'evidence/experiment.csv').open()),rows):
 assert a['kind']==r['kind'] and int(a['seed'])==r['seed'] and int(a['K'])==r['K']
 for k in ['median','kmeans']:
  assert abs(float(a[k+'MSE'])-r[k]['mse'])<5.1e-13 and int(a[k+'SSE'])==r[k]['sse']
 assert int(a['iterations'])==r['kmeans']['iterations']
print(len(rows),'cases,',len(rows)*256,'pixels, exact 60 palettes/indices/SSE/history, CSV; kmeans wins',sum(r['kmeans']['sse']<r['median']['sse'] for r in rows),'losses',sum(r['kmeans']['sse']>r['median']['sse'] for r in rows),'PASS')
