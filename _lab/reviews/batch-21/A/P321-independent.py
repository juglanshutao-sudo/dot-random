import sys,json,math,subprocess,csv
from pathlib import Path
import numpy as np
from scipy.integrate import solve_ivp
p=Path(sys.argv[1]);rows=json.loads((p/'evidence/experiment.json').read_text())
# Euler's vector equation Iωdot = (Iω) × ω, independent cross product formulation.
def check(r):
 I=np.array(r['I']);x=np.array(r['initial']);h=r['h'];fn=lambda y:np.cross(I*y,y)/I
 def d(y):
  y=np.asarray(y,dtype=np.longdouble);z=np.cross(I*y,y)/I;z[...,np.roll(I,-1)==np.roll(I,1)]=0;return z
 A=np.array([[0,0,0,0],[.5,0,0,0],[0,.5,0,0],[0,0,1,0]])
 b=np.array([1,2,2,1])/6
 def step(x):
  x=np.asarray(x,dtype=np.longdouble)
  if r['m']=='Euler':return x+h*d(x)
  k=[]
  for i in range(4):
   y=x+sum((h*A[i,j]*k[j] for j in range(i)),start=0)
   k.append(d(y))
  return x+h*sum((b[i]*k[i] for i in range(4)),start=0)
 W=np.array([z['w'] for z in r['rows']]);E=(I*x)@x/2;L=(I*x)@(I*x)
 ee=(np.sum(I*W*W,axis=1)/2-E)/E;ll=(np.sum((I*W)**2,axis=1)-L)/L
 for i,z in enumerate(r['rows']):
  assert abs(z['t']-i*h)<1e-13 and np.max(abs(W[i]))<=1e6
  assert abs(z['de']-ee[i])<1e-12*(1+abs(ee[i])) and abs(z['dl']-ll[i])<1e-12*(1+abs(ll[i]))
 if len(W)>1:
  pred=step(W[:-1]);assert np.allclose(pred,W[1:],rtol=1e-11,atol=1e-10),(r['I'],r['initial'],r['m'],np.max(abs(pred-W[1:])))

 assert np.allclose(W[0],x,atol=0,rtol=0) and np.array_equal(W[-1],r['last'])
 for k,z in [('E',E),('L',L),('maxE',max(abs(ee))),('maxL',max(abs(ll)))]:assert abs(r[k]-z)<1e-12*(1+abs(z))
 if r['status']=='complete':assert len(W)==r['N']+1
 else:assert len(W)<=r['N'] and np.max(abs(step(W[-1])))>1e6
for r in rows:check(r)
for a,r in zip(csv.DictReader((p/'evidence/summary.csv').open()),rows):
 assert int(a['case'])==r['case'] and a['method']==r['m'] and int(a['N'])==r['N'] and a['completed']==r['status'] and float(a['max_rel_energy'])==r['maxE'] and float(a['max_rel_L_squared'])==r['maxL']
cases=[dict(I=I,initial=w,T=T,N=N,m=m) for I,w in [([1,1,2],[3,-3,3]),([10,10,1],[-3,2,1]),([1,1,1],[3,0,-3]),([2,3,4],[.001,0,0])] for T,N in [(.1,10),(20,10),(20,10000)] for m in ['Euler','RK4']]
extra=json.loads(subprocess.check_output(['node','-e',"const M=require('./model');console.log(JSON.stringify(JSON.parse(process.argv[1]).map(z=>({...M.run(z.I,z.initial,z.T,z.N,z.m),initial:z.initial}))))",json.dumps(cases)],cwd=p))
for r in extra:check(r)
# high-accuracy DOP853 independent continuous reference; compare the archived Taylor oracle if format permits.
print('40 archives +',len(extra),'extra; total states',sum(len(r['rows']) for r in rows+extra),'stopped',sum(r['status']=='stopped' for r in rows+extra),'PASS')
print('independent DOP853 fixed cases endpoints:')
for case in range(4):
 r=next(r for r in rows if r['case']==case);I=np.array(r['I']);sol=solve_ivp(lambda t,y:np.cross(I*y,y)/I,[0,r['T']],r['initial'],method='DOP853',rtol=2e-13,atol=1e-14)
 print(case,sol.y[:,-1].tolist())
oracle=json.loads((p/'evidence/oracle.json').read_text())
for a in oracle:
 case=a['case'];r=next(r for r in rows if r['case']==case);I=np.array(r['I'])
 sol=solve_ivp(lambda t,y:np.cross(I*y,y)/I,[0,r['T']],r['initial'],method='DOP853',rtol=2e-13,atol=1e-14).y[:,-1]
 ref=np.array(list(map(float,a['reference'])));assert max(abs(sol-ref))<2e-10
 for z in a['errors']:
  b=next(r for r in rows if r['case']==case and r['m']==z['method'] and r['N']==z['N'])
  assert abs(max(abs(np.array(b['last'])-ref))-float(z['endpoint_inf']))<1e-13
print('Taylor archive independent DOP853 endpoints, all 40 endpoint errors match')
