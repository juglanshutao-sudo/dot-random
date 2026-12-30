import sys,json,math,subprocess
from pathlib import Path
import numpy as np
p=Path(sys.argv[1]);cases=[(R,s,a,w)for R in [1,5]for s in [10,45,90,170]for a in [0,73,180,360]for w in [.5,1,1.5]]
data=json.loads(subprocess.check_output(['node','-e',"const M=require('./core');console.log(JSON.stringify(JSON.parse(process.argv[1]).map(z=>{let g=M.solve(...z);return{g,pts:[0,.01,.2,.5,.77,1].map(t=>M.point(g,t))}})))",json.dumps(cases)],cwd=p))
mx=0
for (R,s,a,w),r in zip(cases,data):
 alpha=math.radians(s/2);theta=math.radians(a);rot=np.array([[math.cos(theta),-math.sin(theta)],[math.sin(theta),math.cos(theta)]])
 # construct in symmetric frame, interpolate homogeneous by two de Casteljau lerps
 P=np.array([[R*math.cos(alpha),-R*math.sin(alpha)],[R/math.cos(alpha),0],[R*math.cos(alpha),R*math.sin(alpha)]])@rot.T
 weights=np.array([1,math.cos(alpha)*w,1]);H=np.column_stack((P*weights[:,None],weights))
 assert np.allclose(P,r['g']['p'],atol=1e-13)
 for t,v in zip([0,.01,.2,.5,.77,1],r['pts']):
  A=(1-t)*H[:-1]+t*H[1:];B=(1-t)*A[0]+t*A[1];expected=B[:2]/B[2];e=np.linalg.norm(expected-v);mx=max(mx,e);assert e<1e-13
  if w==1:assert abs(np.linalg.norm(v)-R)<1e-13
  if t==.5 and w!=1:assert (np.linalg.norm(v)-R)*(w-1)>0
print(len(cases),'independent homogeneous de Casteljau cases including exact circle & perturbed weights, max diff',mx,'PASS')
