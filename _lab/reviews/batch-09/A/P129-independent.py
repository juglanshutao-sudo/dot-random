import sys,json,subprocess,math,csv,itertools
from pathlib import Path
import numpy as np
from scipy.special import erf
p=Path(sys.argv[1]);arc=list(csv.DictReader((p/'evidence/experiment.csv').open()));assert len(arc)==48
cases=[dict(shape=s,N=N,C=C,T=1) for s,N,C in itertools.product(['gauss','square'],[32,64,128],[.5,.9,1,1.1])]
cases+=[dict(shape=s,N=N,C=C,T=T) for s,N,C,T in [('square',16,.2,.02),('gauss',16,1.1,.02),('square',19,.93,.37),('gauss',19,.93,.37),('gauss',128,.2,2),('square',128,1.1,2),('gauss',128,1.1,2),('square',17,1,1),('gauss',17,1,1)]]
def ref(n,t,s):
 center=(.3+t)%1;edges=np.linspace(0,1,n+1);lo=edges[:-1];hi=edges[1:]
 if s=='square':
  return n*sum(np.maximum(0,np.minimum(hi,center+.15+k)-np.maximum(lo,center-.15+k)) for k in [-1,0,1])
 # Analytic Gaussian integration (not author's 8-point quadrature)
 return n*.06*math.sqrt(math.pi/2)*sum(erf((hi-center-k)/(.06*math.sqrt(2)))-erf((lo-center-k)/(.06*math.sqrt(2))) for k in [-2,-1,0,1,2])
def evolve(a,C,key):
 l=np.roll(a,1);r=np.roll(a,-1)
 if key=='up':return (1-C)*a+C*l
 return a-C/2*(r-l)+C*C/2*(r-2*a+l)
js="const m=require(process.argv[1]);let a=JSON.parse(require('fs').readFileSync(0));console.log(JSON.stringify(a.map(x=>m.run(x))))"
# Batches to limit memory for thousands of frames.
worst=0;exact_worst=0
for a in range(0,len(cases),4):
 data=json.loads(subprocess.check_output(['node','-e',js,str((p/'model.js').resolve())],input=json.dumps(cases[a:a+4]).encode()))
 for case,d in zip(cases[a:a+4],data):
  n,C,T,shape=(case[k] for k in ['N','C','T','shape']);steps=math.ceil(T*n/C-1e-12);dt=T/steps;c=dt*n
  assert d['steps']==steps and abs(d['C']-c)<1e-13 and abs(d['dt']-dt)<1e-13
  assert len(d['frames'])==steps+1
  initial=ref(n,0,shape)
  assert abs(np.mean(initial)-d['initialMass'])<1e-12
  prev={}
  globalref={k:initial.copy() for k in ['up','lw']}
  for j,z in enumerate(d['frames']):
   t=z['t'];e=ref(n,t,shape);exact_worst=max(exact_worst,float(np.max(abs(e-np.asarray(z['exact'])))))
   assert np.max(abs(e-np.asarray(z['exact'])))<1e-12
   for k in ['up','lw']:
    r=z[k];arr=np.array(r['a'],dtype=float)
    if j:
     local=evolve(prev[k],c,k);scale=max(1,np.max(abs(local)))
     assert np.max(abs(local-arr))<1e-12*scale
     globalref[k]=evolve(globalref[k],c,k)
    if c<=1+1e-12:
     err=np.max(abs(arr-globalref[k]));worst=max(worst,float(err));assert err<1e-10 and abs(r['drift'])<1e-12
    # Floating summation order can vary significantly during unstable cancellation, use magnitude scaled bound.
    vals={'mass':arr.mean(),'drift':arr.mean()-d['initialMass'],'L1':np.mean(abs(arr-e)),'over':max(0,np.max(arr)-1),'under':max(0,-np.min(arr))}
    for key,value in vals.items():assert abs(value-r[key])<1e-12*max(1,np.max(abs(arr))), (case,j,k,key,value,r[key])
    prev[k]=arr
  if a+data.index(d)<24:
   for k in ['up','lw']:
    row=next(r for r in arc if r['shape']==shape and int(r['N'])==n and float(r['C_requested'])==C and r['method']==k)
    tail=d['frames'][-1][k]
    for key,v in [('C_actual',c),('steps',steps),('final_L1',tail['L1']),('final_mass_drift',tail['drift']),('final_over',tail['over']),('final_under',tail['under']),('max_abs_mass_drift',max(abs(z[k]['drift']) for z in d['frames'])),('max_over',max(z[k]['over'] for z in d['frames'])),('max_under',max(z[k]['under'] for z in d['frames']))]:assert abs(float(row[key])-v)<1e-11*max(1,abs(v))
print('48 archived method trajectories + 18 extra; independent analytic cell averages, formula stencil, conservation/stability, local/global comparison. max stable global abs',worst,'max reference',exact_worst)
