from pathlib import Path
from fractions import Fraction as F
import json,subprocess,math,itertools
p=(Path(__file__).resolve().parents[4]/'p388-cart-collision')
cases=list(itertools.product([.001,1,1000],[.001,2,1000],[-100,-1e-9,0,1e-9,100],[-100,0,100],[0,.5,1]))[::2]
script="const M=require('./model.js'),fs=require('fs');console.log(JSON.stringify(JSON.parse(fs.readFileSync(0,'utf8')).map(x=>M.solve(...x))))"
rows=json.loads(subprocess.check_output(['node','-e',script],input=json.dumps(cases),text=True,cwd=p))
for vals,z in zip(cases,rows):
 a,b,u,v,e=map(lambda n:F(str(n)),vals);P=a*u+b*v;E=(a*u*u+b*v*v)/2;cm=P/(a+b)
 if u>v:
  # rest frame reverses individual CM-relative velocities by coefficient e
  x=cm-e*(u-cm);y=cm-e*(v-cm)
 else:x,y=u,v
 Ea=(a*x*x+b*y*y)/2;refs={'v1':x,'v2':y,'Pbefore':P,'Pafter':a*x+b*y,'Ebefore':E,'Eafter':Ea,'loss':E-Ea,'cm':cm,'separation':y-x}
 for k,ref in refs.items():assert math.isclose(z[k],float(ref),rel_tol=3e-12,abs_tol=2e-8),(k,z[k],ref,vals)
 assert z['state']==('collision' if u>v else 'no collision')
print(f'PASS {len(rows)} exact Fraction center-of-mass reference, energy/momentum, approach/no collision and signed max/min velocities')
