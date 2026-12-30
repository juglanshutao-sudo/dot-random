import sys,json,itertools,subprocess,math,cmath
from pathlib import Path
p=Path(sys.argv[1])
cases=[(t,a) for t in (0,1,45,89,90,91,135,179,180) for a in (0,30,90,180,270,360)]
qcases=list(itertools.product((-10,-1,-.1,0,.1,1,10),repeat=2));bs=[i/10 for i in range(-10,11)]
script='''const M=require('./core.js'),[A,Q,B]=JSON.parse(require('fs').readFileSync(0,'utf8'));console.log(JSON.stringify({angles:A.map(x=>M.angle(...x)), inverse:Q.map(q=>[M.inv(...q),M.forward(...M.inv(...q))]),circles:B.map(b=>M.circle(b))}))'''
d=json.loads(subprocess.check_output(['node','-e',script],input=json.dumps([cases,qcases,bs]).encode(),cwd=p))
def close(a,b):assert math.isclose(a,b,abs_tol=5e-13,rel_tol=1e-12),(a,b)
for (t,a),v in zip(cases,d['angles']):
 th=math.radians(t);phi=math.radians(a)
 xyz=[math.sin(th)*math.cos(phi),math.sin(th)*math.sin(phi),-math.cos(th)]
 for x,y in zip(xyz,v['p']):close(x,y)
 if t==180:assert v['q'] is None
 else:
  q=[xyz[0]/(1-xyz[2]),xyz[1]/(1-xyz[2])]
  for x,y in zip(q,v['q']):close(x,y)
for (u,v),(xyz,back) in zip(qcases,d['inverse']):
 z=complex(u,v);theta=2*math.atan(abs(z));phi=cmath.phase(z)
 expected=[math.sin(theta)*math.cos(phi),math.sin(theta)*math.sin(phi),-math.cos(theta)]
 for x,y in zip(expected,xyz):close(x,y)
 close(sum(x*x for x in xyz),1)
 for x,y in zip((u,v),back):close(x,y)
for b,c in zip(bs,d['circles']):
 if b==0:assert c['line'];continue
 assert not c['line'];close(c['x'],-1/b);close(c['r']**2,1+1/b**2)
 for a in range(360):
  # independent spherical parametrization of plane x+bz=0 with orthonormal basis.
  th=math.radians(a);x=-b*math.cos(th)/math.hypot(1,b);z=math.cos(th)/math.hypot(1,b);y=math.sin(th)
  u=x/(1-z);v=y/(1-z)
  close(math.hypot(u-c['x'],v),c['r'])
print('PASS',len(cases),'spherical angles,',len(qcases),'complex inverse polar coordinate,',len(bs),'great-circle coefficients and',20*360,'projected circle points')
