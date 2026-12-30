from common import *
import itertools,math,gzip,collections,numpy as np
from scipy.spatial import ConvexHull
def volref(n,r):
 # CDF of a linear interpolant over the simplex: truncated cubic divided differences.
 # Volume fraction f<=0 for distinct node samples fi = sum((max(-fi,0))^3 / product(fj-fi)).
 h=3.2/n;off=np.array([-1.51,-1.53,-1.57])
 xyz=np.indices((n,n,n)).reshape(3,-1).T;vol=0.;count=0;ndeg=0
 for perm in itertools.permutations(range(3)):
  q=np.zeros((4,3));q[1:]=np.cumsum(np.eye(3)[list(perm)],axis=0)
  v=off+h*(xyz[:,None,:]+q[None,:,:]);f=np.sum(v*v,axis=2)-r*r;inside=np.sum(f<0,axis=1)
  vol+=(inside==4).sum();count+=((inside==1)|(inside==3)).sum()+2*(inside==2).sum()
  ids=np.where((inside>0)&(inside<4))[0];fp=f[ids]
  delta=fp[:,None,:]-fp[:,:,None];delta[:,np.arange(4),np.arange(4)]=1
  den=np.prod(delta,axis=2);ok=np.all(abs(den)>1e-15,axis=1)
  part=(np.maximum(-fp[ok],0)**3/den[ok]).sum(axis=1)
  assert part.min(initial=0)>-1e-8 and part.max(initial=1)<1+1e-8
  vol+=part.sum()
  # Degenerate equal scalar values: clip the tetrahedron and use volume of its convex hull only if needed.
  for j in ids[~ok]:
   mm=f[j];p=v[j];I=np.flatnonzero(mm<0);O=np.flatnonzero(mm>=0)
   clipped=[p[i] for i in I]+[(mm[b]*p[a]-mm[a]*p[b])/(mm[b]-mm[a]) for a in I for b in O]
   vol+=ConvexHull(clipped).volume/(h**3/6);ndeg+=1
 return vol*h**3/6,int(count),ndeg
def check(n,r,tris):
 a=np.asarray(tris,float);k=len(a)
 normals=np.cross(a[:,1]-a[:,0],a[:,2]-a[:,0]);assert np.all(np.einsum('ij,ij->i',normals,a.mean(axis=1))>0)
 volume=np.einsum('ij,ij->i',a[:,0],np.cross(a[:,1],a[:,2])).sum()/6
 # Vertex/edge manifold after coordinate merge; Euler characteristic sphere=2.
 vs,inv=np.unique(np.round(a.reshape(-1,3),10),axis=0,return_inverse=True);faces=inv.reshape(-1,3);edges=np.sort(np.vstack([faces[:,[0,1]],faces[:,[1,2]],faces[:,[2,0]]]),axis=1);es,c=np.unique(edges,axis=0,return_counts=True)
 assert set(c)=={2} and len(vs)-len(es)+len(faces)==2
 # Field is convex: piecewise linear sphere lies within exact sphere.
 assert np.max(np.linalg.norm(a.reshape(-1,3),axis=1))<=r+1e-10
 ref,count,deg=volref(n,r);assert k==count and abs(ref-volume)<1e-8,(n,r,ref,volume)
 return volume,k,abs(ref-volume),deg
if __name__=='__main__':
 p=Path(sys.argv[1]).resolve();assert sha(p)=='71d4bc00bf7731ede60fa95ddaf27cc8456ce48d99cadfaccb63681aa9e8ba0b';blob=gzip.decompress((p/'evidence/raw.json.gz').read_bytes());assert hashlib.sha256(blob).hexdigest()==(p/'evidence/raw-sha256.txt').read_text().strip();raw=json.loads(blob);assert len(raw)==12
 results=[]
 for a in raw:
  v,k,e,d=check(a['n'],a['r'],a['tris']);assert abs(a['volume']-v)<1e-9 and abs(a['relative']-(v/(4*math.pi*a['r']**3/3)-1))<1e-10;results.append((k,e,d))
 print('PASS 12 meshes',sum(k for k,e,d in results),'triangles, independent divided-difference tetra volume max err',max(e for k,e,d in results),'degenerate fallback',sum(d for k,e,d in results),'Euler characteristic 2/outward/manifold')
