import json,sys,subprocess,math,random
from pathlib import Path
import numpy as np
p=Path(sys.argv[1]);rng=random.Random(3)
def vec(a):
 lon,lat=np.radians(a);return np.array([np.cos(lat)*np.cos(lon),np.cos(lat)*np.sin(lon),np.sin(lat)])
cases=[([-180,0],[180,0]),([0,0],[180,0]),([0,90],[90,90]),([0,90],[180,-90]),([0,0],[179,0]),([0,0],[1,0]),([0,89],[179,89]),([-179,10],[179,10]),([0,90],[0,89])]
cases += [([rng.randrange(-180,181),rng.randrange(-90,91)],[rng.randrange(-180,181),rng.randrange(-90,91)]) for _ in range(200)]
rows=json.loads(subprocess.check_output(['node','-e',"const M=require('./core'); console.log(JSON.stringify(JSON.parse(process.argv[1]).map(([a,b])=>{try{let z=M.solve(a,b);return {...z,points:[0,.25,.5,.75,1].map(t=>z.point(t*z.theta)),full:[0,1,2,3,4,5,6].map(t=>z.point(t))}}catch(e){return {error:e.message}}})));",json.dumps(cases)],cwd=p))
mx=0;bad=0
for (a,b),r in zip(cases,rows):
 x,y=vec(a),vec(b);d=np.linalg.norm(np.cross(x,y));dp=float(x@y)
 if d<1e-12:assert 'error'in r and ('重合' if dp>0 else '对跖') in r['error'];bad+=1;continue
 # independent haversine with atan2, general spherical linear interpolation, and dot/norm check.
 lon,lat=np.radians(a);ll,bb=np.radians(b);h=np.sin((lat-bb)/2)**2+np.cos(lat)*np.cos(bb)*np.sin((lon-ll)/2)**2
 theta=2*math.atan2(math.sqrt(max(0,h)),math.sqrt(max(0,1-h)));assert abs(theta-r['theta'])<2e-12
 for t,z in zip([0,.25,.5,.75,1],r['points']):
  e=x*math.sin((1-t)*theta)/math.sin(theta)+y*math.sin(t*theta)/math.sin(theta)
  delta=np.linalg.norm(e-z);mx=max(mx,delta);assert delta<1e-10
 for z in r['full']:
  assert abs(np.linalg.norm(z)-1)<1e-13 and abs(np.dot(r['normal'],z))<1e-13
 assert abs(np.dot(r['normal'],x))<1e-13 and abs(np.dot(r['normal'],y))<1e-13
print(len(rows),'cases',bad,'degenerate rejected, independent spherical linear interpolation max',mx,'PASS')
