from common import *
import numpy as np,itertools,math
from scipy.spatial import ConvexHull
def hull(v):
 p=np.array(v);H=ConvexHull(p);groups={}
 for tri,plane in zip(H.simplices,H.equations):
  key=tuple(np.round(plane,9));groups.setdefault(key,set()).update(map(int,tri))
 fs=list(groups.values());edges=set()
 for i,j in itertools.combinations(range(len(v)),2):
  if sum(i in f and j in f for f in fs)==2:edges.add((i,j))
 return {frozenset(f) for f in fs},edges
def check(m):
 f,e=hull(m['v']);assert f=={frozenset(q) for q in m['f']} and e=={tuple(sorted(q)) for q in m['e']}
 n=len(m['v']);assert n-len(e)+len(f)==2
 # closed oriented face cycles; every edge appears twice with opposite orientation; actual regular edge lengths
 de={}
 for face in m['f']:
  for a,b in zip(face,face[1:]+face[:1]):de[a,b]=de.get((a,b),0)+1
 assert len(de)==2*len(e) and all(v==1 and de.get((b,a))==1 for (a,b),v in de.items())
 v=np.array(m['v']);lengths=[np.linalg.norm(v[a]-v[b]) for a,b in e];assert np.max(lengths)-np.min(lengths)<1e-12
 return f,e
def dualcheck(p,q):
 F,E=check(p);f,e=check(q)
 assert (len(p['v']),len(E),len(F))==(len(f),len(e),len(q['v']))
 for i,face in enumerate(p['f']):assert np.allclose(q['v'][i],np.mean([p['v'][j] for j in face],axis=0),atol=1e-12)
 for i,face in enumerate(q['f']):assert set(face)=={j for j,v in enumerate(p['f']) if i in v}
 for i,j in e:assert len(set(p['f'][i])&set(p['f'][j]))==2 and tuple(sorted(set(p['f'][i])&set(p['f'][j]))) in E
def norm(v):
 p=np.asarray(v);return p/max(np.linalg.norm(p,axis=1))
def project(v,a,b):
 a,b=map(math.radians,(a,b));RY=np.array([[math.cos(a),0,math.sin(a)],[0,1,0],[-math.sin(a),0,math.cos(a)]]);RX=np.array([[1,0,0],[0,math.cos(b),-math.sin(b)],[0,math.sin(b),math.cos(b)]])
 q=norm(v)@RY.T@RX.T
 return q[:,:2]*[140,-140]+[210,175]
if __name__=='__main__':
 p=Path(sys.argv[1]).resolve();assert sha(p)=='eb7c0616595616a56664adbbcadf66ae19431c6a6d578ae417a95cc15715e1aa';out=candidate(p,'const M=require("./core");console.log(JSON.stringify(["cube","octa","tetra"].map(t=>{let p=M.base(t),q=M.dual(p),r=M.dual(q);return [p,q,r]})))')
 for a,b,c in out:
  dualcheck(a,b);dualcheck(b,c);assert np.allclose(norm(a['v']),norm(c['v']),atol=1e-12)
 print('PASS 3 solids, 9 convex-hull solids, all faces/edges/dual incidence, oppositely oriented edge pairs and regularity, double-dual normalized')
