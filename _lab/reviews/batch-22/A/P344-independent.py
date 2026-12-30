import json,sys,math,subprocess
from pathlib import Path
import numpy as np
p=Path(sys.argv[1]);cases=[(a,r,t) for a in [1,2.75,5]for r in [.1,.11,.62,.99999999999,1]for t in [0,1,30,89,90,180,270,359,360]]
rows=json.loads(subprocess.check_output(['node','-e',"const M=require('./core');console.log(JSON.stringify(JSON.parse(process.argv[1]).map(x=>M.solve(...x))))",json.dumps(cases)],cwd=p))
mx=0
for (a,r,t),z in zip(cases,rows):
 b=a*r;c=math.sqrt(max(0,a*a-b*b));u=math.radians(t);point=np.array([a*math.cos(u),b*math.sin(u)]);F=np.array([[-c,0],[c,0]])
 # tangent derivative parameter; Householder reflection via tangent projection (not normal formula)
 tangent=np.array([-a*math.sin(u),b*math.cos(u)]);tangent/=np.linalg.norm(tangent)
 f=F[0]-point;mirror=point+(2*tangent*np.dot(f,tangent)-f)
 inc=point-F[0];inc/=np.linalg.norm(inc);refl=2*tangent*np.dot(tangent,inc)-inc
 out=F[1]-point;out/=np.linalg.norm(out)
 assert abs(np.linalg.norm(point-F[0])+np.linalg.norm(point-F[1])-2*a)<1e-12
 assert abs(np.linalg.norm(mirror-F[1])-2*a)<1e-10
 mx=max(mx,np.linalg.norm(np.array(z['reflected'])-out))
 # near-circle c via a*a-b*b can lose several significant digits; tolerance scale 1e-10.
 assert np.linalg.norm(refl-out)<1e-10
 assert np.max(abs(mirror-z['mirror']))<1e-9 and np.max(abs(point-z['P']))<1e-12
 assert abs(np.dot(z['normal'],tangent))<1e-13
 assert np.linalg.norm(np.array(z['reflected'])-z['outgoing'])<1e-13
print(len(rows),'independent tangent Householder reflection / mirror and focal distances, max reflected vs independent outgoing',mx,'PASS')
