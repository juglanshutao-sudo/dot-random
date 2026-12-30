from pathlib import Path
from decimal import Decimal as D,getcontext
import json,subprocess,math,itertools
getcontext().prec=65
p=(Path(__file__).resolve().parents[4]/'p404-catenary-sag')
cases=[(float(L),float(L*r),float(w)) for L,r,w in itertools.product(map(D,['.01','2','100','1000']),map(D,['.000001','.00001','.01','.2','1','2']),map(D,['.001','3','1000000']))]
script="const M=require('./model.js'),fs=require('fs');console.log(JSON.stringify(JSON.parse(fs.readFileSync(0,'utf8')).map(x=>M.solve(...x))))"
rows=json.loads(subprocess.check_output(['node','-e',script],cwd=p,input=json.dumps(cases),text=True))
for vals,z in zip(cases,rows):
 L,s,w=map(lambda v:D(str(v)),vals)
 # direct catenary y=a(cosh(L/2a)-1), solve in physical scale via geometric brackets
 lo=L/100;hi=L*D('1e7')
 def cosh(x):return (x.exp()+(-x).exp())/2
 def sinh(x):return (x.exp()-(-x).exp())/2
 for _ in range(260):
  a=(lo+hi)/2
  if a*(cosh(L/(2*a))-1)>s:lo=a
  else:hi=a
 a=(lo+hi)/2;u=L/(2*a);length=2*a*sinh(u);H=w*a;end=H*cosh(u);vert=w*length/2
 for k,v in [('a',a),('u',u),('length',length),('H',H),('end',end),('vertical',vert),('parabolicH',w*L*L/(8*s))]:
  assert math.isclose(z[k],float(v),rel_tol=2e-10,abs_tol=1e-10),(vals,k,z[k],v)
 assert abs(z['residual'])<max(1e-12,float(s)*1e-11)
print(f'PASS {len(cases)} Decimal direct physical catenary root, shallow/deep boundary, lengths and tensions')
