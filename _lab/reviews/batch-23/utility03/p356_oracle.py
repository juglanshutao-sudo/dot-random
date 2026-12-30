from pathlib import Path
import json,subprocess,math,itertools
p=(Path(__file__).resolve().parents[4]/'p356-slot-acceleration')
cases=list(itertools.product([0,2,100],[0,35,90,180,270,360],[-100,0,100],[-4,0,100],[-100,0,100],[-2,0,100]))
cases=cases[::5]+[(2,35,3,1,1,2),(0,90,3,0,1,0)]
script="const M=require('./model.js'),fs=require('fs');console.log(JSON.stringify(JSON.parse(fs.readFileSync(0,'utf8')).map(x=>M.solve(...x))))"
rows=json.loads(subprocess.check_output(['node','-e',script],input=json.dumps(cases),text=True,cwd=p))
for (r,d,w,al,v,a),z in zip(cases,rows):
 e=complex(math.cos(math.radians(d)),math.sin(math.radians(d)))
 # twice differentiate position z(t)=r(t)e^(iθ(t)); complex product rule
 relative=a*e;center=-(w*w)*r*e;euler=1j*al*r*e;cor=2j*w*v*e;total=relative+center+euler+cor
 for k,val in [('relative',relative),('centripetal',center),('euler',euler),('coriolis',cor),('total',total)]:
  assert abs(complex(*z[k])-val)<1e-8,(k,z[k],val)
 assert math.isclose(z['mag'],abs(total),rel_tol=1e-12,abs_tol=1e-8)
print(f'PASS {len(cases)} independent complex product-rule vector derivations incl r0, signed angular, cancellation, extrema')
