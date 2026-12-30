import gzip,json,hashlib,math,collections,itertools
from pathlib import Path
import numpy as np
from scipy.spatial import ConvexHull
raw=gzip.decompress(Path('evidence/raw.json.gz').read_bytes());assert hashlib.sha256(raw).hexdigest()==Path('evidence/raw-sha256.txt').read_text().strip()
def independent(n,r):
 h=3.2/n;off=np.array([-1.51,-1.53,-1.57]);vol=0;count=0
 # independent tetra decomposition by coordinate permutations, clipped hull volume
 for z,y,x in itertools.product(range(n),repeat=3):
  base=off+h*np.array([x,y,z])
  for perm in itertools.permutations(range(3)):
   a=np.zeros(3);q=[a.copy()]
   for i in perm:a[i]=1;q.append(a.copy())
   pts=base+h*np.array(q);f=(pts*pts).sum(axis=1)-r*r;I=np.flatnonzero(f<0);O=np.flatnonzero(f>=0)
   if not len(I):continue
   if not len(O):vol+=h**3/6;continue
   count+=1 if len(I)!=2 else 2
   clip=[pts[i]for i in I]
   for i,j in itertools.product(I,O):clip.append((f[j]*pts[i]-f[i]*pts[j])/(f[j]-f[i]))
   vol+=ConvexHull(np.array(clip)).volume
 return vol,count
for r in json.loads(raw):
 a=np.array(r['tris']);v=np.einsum('ij,ij->i',a[:,0],np.cross(a[:,1],a[:,2])).sum()/6
 assert abs(v-r['volume'])<1e-10;assert np.all(np.einsum('ij,ij->i',np.cross(a[:,1]-a[:,0],a[:,2]-a[:,0]),a.mean(axis=1))>0)
 edges=collections.Counter()
 for tri in a:
  keys=[tuple(np.round(q,10))for q in tri]
  for i,j in [(0,1),(1,2),(2,0)]:edges[tuple(sorted([keys[i],keys[j]]))]+=1
 assert set(edges.values())=={2}
 q,c=independent(r['n'],r['r']);assert c==len(a);assert abs(q-v)<1e-9
 print(r['n'],r['r'],'triangles',c,'volume',v,'relative%',100*r['relative'],'independent clipped hull error',abs(q-v),flush=True)
