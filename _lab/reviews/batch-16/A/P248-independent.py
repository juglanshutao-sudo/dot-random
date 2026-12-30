import sys,json,subprocess,itertools,math
from pathlib import Path
import numpy as np
import mpmath as mp
p=Path(sys.argv[1]);mp.mp.dps=65
cases=[[R,[x,y],r] for R in [.5,3,6] for x,y in [(0,0),(3,4),(-3,-4),(.25,0),(8,8),(.25,1)] for r in [.25,1,5,8]]
js="const M=require('./core');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0,'utf8')).map(([R,c,r])=>({image:M.circle(R,c,r),points:[0,1,45,90,135,180,270,359].map(t=>{let p=M.sample(c,r,t);return {t,p,im:Math.hypot(...p)===0?null:M.inv(R,p)}})}))))"
out=json.loads(subprocess.check_output(['node','-e',js],cwd=p,text=True,input=json.dumps(cases)));mx=0.
for (R,c,r),q in zip(cases,out):
 D=c[0]**2+c[1]**2-r*r;image=q['image'];assert image['type']==('line' if D==0 else 'circle')
 if D:
  fac=mp.mpf(R)**2/mp.mpf(D);C=np.array([float(fac*x) for x in c]);radius=float(abs(fac*r))
  assert np.max(abs(C-image['center']))<1e-12 and abs(radius-image['radius'])<1e-12
 else:
  assert image['normal']==c and image['offset']==R*R/2
  assert abs(np.dot(image['foot'],c)-image['offset'])<1e-12
 for row in q['points']:
  t=row['t'];A=mp.mpf(t)*mp.pi/180;z=mp.mpc(c[0],c[1])+r*mp.exp(mp.j*A)
  xy=np.array([float(z.real),float(z.imag)]);assert np.max(abs(xy-row['p']))<1e-12
  if row['im'] is None:assert abs(z)<mp.mpf('1e-50');continue
  # invert actual rounded input (independent reciprocal complex arithmetic)
  o=mp.mpc(*row['p']);v=R**2/mp.conj(o);uv=np.array([float(v.real),float(v.imag)])
  err=np.max(abs(uv-row['im']));mx=max(mx,err);assert err<1e-10*max(1,np.linalg.norm(uv))
  if D:assert abs(np.linalg.norm(uv-C)-radius)<1e-9*max(1,radius)
  else:assert abs(np.dot(uv,c)-R*R/2)<1e-9
print(len(cases),'circle configurations x8 angles; independent complex reciprocal, implicit transformed circle/line equation, max discrepancy',mx)
