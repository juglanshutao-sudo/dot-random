import csv,math,json,subprocess,itertools
from pathlib import Path
import numpy as np
from scipy.linalg import eigh_tridiagonal
cases=[dict(N=N,C=C,T=T,k=k,eps=eps)for N,C,T,k,eps in itertools.product([8,16,32,64],[.3,.8,1,1.01,1.2],[.02,1.2,4],[1,3],[0,1e-6,.01])]
js="""const M=require('./model');let d=JSON.parse(require('fs').readFileSync(0,'utf8'));console.log(JSON.stringify(d.map(p=>M.run(p))))"""
def run_oracle(p):
 N,C,T,k,eps=[p[x]for x in ['N','C','T','k','eps']]
 steps=math.ceil(T*N/C-1e-12);dt=T/steps;actual=dt*N
 x=np.arange(1,N)/N;low=np.sin(k*np.pi*x);high=np.sin((N-1)*np.pi*x)
 l,V=eigh_tridiagonal(np.full(N-1,-2.),np.ones(N-2))
 init=low+eps*high;u0=V.T@init;A=1+actual**2*l/2
 u1=A*u0;out=[V@u0,V@u1]
 for i in range(2,steps+1):
  u2=2*A*u1-u0;u0,u1=u1,u2;out.append(V@u2)
 return steps,dt,actual,l,x,low,high,out
err=0;frames=0
for start in range(0,len(cases),20):
 rs=json.loads(subprocess.run(['node','-e',js],input=json.dumps(cases[start:start+20]),text=True,check=True,capture_output=True).stdout)
 for a in rs:
  p=a['p'];N,k,eps=p['N'],p['k'],p['eps'];steps,dt,C,l,x,low,high,out=run_oracle(p)
  assert a['steps']==steps and abs(a['dt']-dt)<1e-14 and abs(a['C']-C)<1e-14
  lim=2/math.sqrt(-min(l));assert abs(a['limit']-lim)<1e-12
  for d in a['disp']:
   m=d['m'];z=C*math.sin(m*math.pi/(2*N));v=2*math.asin(z)/(dt*m*math.pi)if z<=1 else None
   assert (d['ratio'] is None and v is None)or abs(d['ratio']-v)<1e-12
  assert len(a['frames'])==steps+1
  for i,(f,u) in enumerate(zip(a['frames'],out)):
   t=p['T']if i==steps else i*dt
   assert abs(f['t']-t)<1e-14
   e=low*np.cos(k*np.pi*t)+eps*high*np.cos((N-1)*np.pi*t);a1=np.array(f['u'])[1:-1]
   assert f['u'][0]==f['u'][-1]==0 and max(abs(np.array(f['e'])[1:-1]-e))<1e-13
   d=a1-e;scale=max(abs(d));r=scale*np.sqrt(np.mean((d/scale)**2))if scale else 0
   assert abs(f['rmse']-r)<1e-10*max(1,r) and f['max']==max(abs(a1))
   if C<=lim or eps>0:
    de=max(abs(a1-u))/max(1,max(abs(a1)));err=max(de,err);assert de<2e-6,(p,i,de)
   frames+=1
print(len(cases),'independent eigensolved properties',frames,'frames, max modal normalized discrepancy',err)
# Original data checked separately when available, to avoid assuming schema.
rows=list(csv.DictReader(Path('evidence/experiment.csv').open()))
assert len(rows)==12
for r in rows:
 N=int(r['N']);p=dict(N=N,C=float(r['C_requested']),T=4,k=2,eps=1e-8)
 steps,dt,C,l,x,lo,hi,out=run_oracle(p)
 rm=[]
 for i,u in enumerate(out):
  t=i*dt if i<steps else 4
  ee=lo*np.cos(2*np.pi*t)+1e-8*hi*np.cos((N-1)*np.pi*t)
  d=u-ee;s=max(abs(d));rm.append(s*np.sqrt(np.mean((d/s)**2))if s else 0)
 expected=[(C,'C_actual'),(dt,'dt'),(steps,'steps'),(2/math.sqrt(-min(l)),'C_limit'),(2*math.asin(C*math.sin(2*math.pi/(2*N)))/(dt*2*math.pi),'phase_ratio'),(rm[-1],'final_rmse'),(max(rm),'max_rmse'),(max(abs(out[-1])),'final_max_abs')]
 for v,k in expected:
  assert abs(v-float(r[k]))<1e-5*max(1,abs(v)),(r,k,v)
print(len(rows),'raw experiment records independently checked')
