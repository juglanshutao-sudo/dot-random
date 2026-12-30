import sys,json,subprocess,random,itertools
from pathlib import Path
import numpy as np
from scipy.spatial import ConvexHull
p=Path(sys.argv[1]);r=random.Random(927)
cases=[[[0,0]],[[0,0],[640,420]],[[0,0],[640,0],[0,420],[640,420]],[[100,100],[103,100]],[[100,200],[200,200],[300,200],[400,200]],[[320,210],[0,0],[640,0],[0,420],[640,420]],[[100,100],[100,103],[103,100],[103,103]]]
for n in [2,3,5,10,20,30]:
 for _ in range(8):
  sites=[]
  while len(sites)<n:
   a=[r.uniform(0,640),r.uniform(0,420)]
   if all((a[0]-b[0])**2+(a[1]-b[1])**2>=9 for b in sites):sites.append(a)
  cases.append(sites)
js="const m=require(process.argv[1]);let a=JSON.parse(require('fs').readFileSync(0));console.log(JSON.stringify(a.map(s=>m.cells(s))))"
out=json.loads(subprocess.check_output(['node','-e',js,str((p/'core.js').resolve())],input=json.dumps(cases).encode()))
def reference(sites,i):
 # Enumerate intersections of every pair of boundary lines, filter all halfplanes.
 # ConvexHull area from feasible vertices, not sequential clipping.
 s=np.asarray(sites);v=s[i];A=np.vstack([[-1,0],[1,0],[0,-1],[0,1],2*(np.delete(s,i,0)-v)])
 C=np.r_[0,640,0,420,np.sum(np.delete(s,i,0)**2,axis=1)-np.dot(v,v)]
 idx=np.array(list(itertools.combinations(range(len(C)),2)))
 a=A[idx[:,0]];b=A[idx[:,1]];u=C[idx[:,0]];v=C[idx[:,1]]
 det=a[:,0]*b[:,1]-a[:,1]*b[:,0];ok=abs(det)>1e-12
 a,b,u,v,det=a[ok],b[ok],u[ok],v[ok],det[ok]
 q=np.column_stack(((u*b[:,1]-a[:,1]*v)/det,(a[:,0]*v-u*b[:,0])/det))
 q=q[np.all(q@A.T<=C+1e-7,axis=1)]
 hull=ConvexHull(q);return hull.volume,A,C
worst=0
for sites,polys in zip(cases,out):
 total=0
 for i,poly in enumerate(polys):
  v=np.array(poly);area=ConvexHull(v).volume;total+=area;expected,A,C=reference(sites,i)
  delta=abs(area-expected);worst=max(worst,delta);assert delta<1e-6
  assert np.all(v@A.T<=C+1e-7) and area>0
 assert abs(total-640*420)<1e-6
print(len(cases),'site configurations including boundaries/corners/co-linear/degenerate symmetries and 30 sites; independent all line intersections+SciPy hull; max area error',worst)
