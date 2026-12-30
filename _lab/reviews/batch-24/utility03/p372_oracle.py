from pathlib import Path
import json,subprocess,itertools,math
p=(Path(__file__).resolve().parents[4]/'p372-roll-incline')
cases=list(itertools.product([0,15,30,45,60,89],[0,.1,.5,100],[.001,1,1000],[.001,.5,10],[0,2,100]))[::3]
script="const M=require('./model.js'),fs=require('fs');console.log(JSON.stringify(JSON.parse(fs.readFileSync(0,'utf8')).map(x=>M.solve(...x))))"
rows=json.loads(subprocess.check_output(['node','-e',script],input=json.dumps(cases),text=True,cwd=p))
for (d,mu,m,R,s),z in zip(cases,rows):
 q=math.radians(d);g=9.81;N=m*g*math.cos(q);G=m*g*math.sin(q)
 for k,row in zip([.4,.5,1],z['rows']):
  I=k*m*R*R
  # solve translation m*a+f=G, torque R*f=I*a/R
  a=G/(m+I/(R*R));f=I*a/(R*R);v=math.sqrt(2*a*s);w=v/R
  req=f/N
  vals={'acc':a,'friction':f,'required':req,'velocity':v,'omega':w,'trans':.5*m*v*v,'rot':.5*I*w*w}
  for name,val in vals.items():assert math.isclose(row[name],val,rel_tol=2e-12,abs_tol=1e-8),(name,row[name],val)
  if abs(req-mu)>1e-12:assert row['valid']==(f<=mu*N)
  assert math.isclose(row['trans']+row['rot'],G*s,rel_tol=1e-12,abs_tol=1e-8)
 assert math.isclose(z['normal'],N,rel_tol=1e-12)
print(f'PASS {len(rows)} cases ×3 rigid-body force/torque independent model, energy, friction criterion and k values')
