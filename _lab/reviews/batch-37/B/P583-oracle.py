import math,json,gzip,hashlib,itertools,collections,numpy as np
from pathlib import Path
def volume_and_count(n,r):
 h=3.2/n;off=np.array([-1.51,-1.53,-1.57]);grid=np.indices((n,n,n)).reshape(3,-1).T
 base=off+h*grid;vol=0.;count=0
 def edge(p,q,f,g):return (g[:,None]*p-f[:,None]*q)/(g-f)[:,None]
 def tetvol(a,b,c,d):return abs(np.einsum('ij,ij->i',b-a,np.cross(c-a,d-a)))/6
 for perm in itertools.permutations(range(3)):
  q=np.zeros(3);corners=[q.copy()]
  for k in perm:q[k]=1;corners.append(q.copy())
  P=base[:,None,:]+h*np.array(corners)[None,:,:];F=(P**2).sum(axis=2)-r*r
  masks=(F<0)@np.array([1,2,4,8])
  vol+=(masks==15).sum()*h**3/6
  for mask in range(1,15):
   idx=np.flatnonzero(masks==mask)
   if len(idx)==0:continue
   p,f=P[idx],F[idx];I=[i for i in range(4)if mask>>i&1];O=[i for i in range(4)if not mask>>i&1]
   def cross(i,j):return edge(p[:,i],p[:,j],f[:,i],f[:,j])
   if len(I)==1:
    i=I[0];vol+=tetvol(p[:,i],*(cross(i,j)for j in O)).sum();count+=len(idx)
   elif len(O)==1:
    i=O[0];vol+=len(idx)*h**3/6-tetvol(p[:,i],*(cross(i,j)for j in I)).sum();count+=len(idx)
   else:
    i,j=I;k,l=O;a,b,c,d=cross(i,k),cross(i,l),cross(j,k),cross(j,l)
    vol+=(tetvol(p[:,i],a,b,p[:,j])+tetvol(a,b,c,p[:,j])+tetvol(b,c,d,p[:,j])).sum();count+=2*len(idx)
 return vol,count
def check(q):
 n,r=q['n'],q['r'];a=np.array(q['tris']);v=np.einsum('ij,ij->i',a[:,0],np.cross(a[:,1],a[:,2])).sum()/6
 ref,c=volume_and_count(n,r)
 assert c==len(a) and abs(ref-v)<1e-8 and abs(q['volume']-v)<1e-8,(n,r,ref,v,c,len(a))
 assert np.all(np.einsum('ij,ij->i',np.cross(a[:,1]-a[:,0],a[:,2]-a[:,0]),a.mean(axis=1))>0)
 assert np.max((a*a).sum(axis=2))<=r*r+1e-9
 keys=np.round(a,9);vertices=set();edges=collections.Counter()
 for tri in keys:
  p=[tuple(v)for v in tri];vertices.update(p)
  for j,k in [(0,1),(1,2),(2,0)]:edges[tuple(sorted([p[j],p[k]]))]+=1
 assert set(edges.values())=={2} and len(vertices)-len(edges)+len(a)==2
 assert abs(q['trueVolume']-4*np.pi*r**3/3)<1e-10 and abs(q['relative']-(v/q['trueVolume']-1))<1e-9 and q['relative']<=0
 return c
if __name__=='__main__':
 raw=gzip.decompress(Path('evidence/raw.json.gz').read_bytes());assert hashlib.sha256(raw).hexdigest()==Path('evidence/raw-sha256.txt').read_text().strip()
 r=json.loads(raw);print('PASS',len(r),'sphere meshes',sum(check(q)for q in r),'triangles; independent vectorized clipped-tetra direct determinant volumes, edge watertight/Euler/outward & exact sphere')
