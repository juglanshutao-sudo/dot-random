import json,sys,subprocess,random,math
from pathlib import Path
import numpy as np
from fractions import Fraction as F
p=Path(sys.argv[1]);rng=random.Random(42)
pairs=[([-95,0],[95,0]),([0,0],[95,0]),([95,31],[95,30]),([70,71],[71,70]),([-91,-40],[90,40]),([1,1],[1,2]),([93,36],[92,39])]
valid=lambda a:sum(x*x for x in a)<10000 and max(map(abs,a))<=95
while len(pairs)<200:
 a=[rng.randint(-95,95),rng.randint(-95,95)];b=[rng.randint(-95,95),rng.randint(-95,95)]
 if valid(a) and valid(b) and a!=b:pairs.append((a,b))
pairs=[(a,b) for a,b in pairs if valid(a) and valid(b) and a!=b]
rows=json.loads(subprocess.check_output(['node','-e',"const M=require('./core');console.log(JSON.stringify(JSON.parse(process.argv[1]).map(([a,b])=>{let g=M.solve(a,b);return {...g,points:[-1,-.5,0,g.rho/2,g.rho,1].map(t=>g.point(t))}})));",json.dumps(pairs)],cwd=p))
maxerr=0
for (a,b),r in zip(pairs,rows):
 z=complex(*[v/100 for v in a]);w=complex(*[v/100 for v in b])
 dist=math.acosh(1+2*abs(z-w)**2/((1-abs(z)**2)*(1-abs(w)**2)));assert abs(dist-r['distance'])<2e-11
 det=a[0]*b[1]-a[1]*b[0]
 if det==0:assert r['type']=='diameter'
 else:
  assert r['type']=='circle'
  A,B=[F(x,100) for x in a];C,D=[F(x,100) for x in b]
  s=(1+A*A+B*B)/2;t=(1+C*C+D*D)/2
  center=complex(float((s*D-t*B)/(A*D-B*C)),float((A*t-C*s)/(A*D-B*C)))
  assert abs(complex(*r['center'])-center)<1e-9
  assert abs(r['radius']-math.sqrt(abs(center)**2-1))<1e-9
 # independent complex algebra and disk isometry
 v=(w-z)/(1-z.conjugate()*w);rho=abs(v);assert abs(rho-r['rho'])<2e-14
 for u,pt in zip([-1,-.5,0,rho/2,rho,1],r['points']):
  q=u*v/rho;expected=(q+z)/(1+z.conjugate()*q);e=abs(complex(*pt)-expected);maxerr=max(maxerr,e);assert e<2e-12
  assert abs(complex(*pt))<=1+1e-12
 assert abs(abs(complex(*r['points'][0]))-1)<1e-12 and abs(abs(complex(*r['points'][-1]))-1)<1e-12
print(len(rows),'cases, exact rational orthogonal circle, acosh distance, 6 complex points max',maxerr,'PASS')
