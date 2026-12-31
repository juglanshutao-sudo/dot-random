import json,numpy as np,random,subprocess
from scipy.special import j0,j1,jn_zeros
from scipy.optimize import brentq
def ref(q,n):
 r=(np.arange(n)+.5)/n;A=1.0 if q==0 else 2*j1(q)/q;B=2*np.dot(r,j0(q*r))/n
 return dict(q=q,a=float(A),b=float(B),I=float(A*A),J=float(B*B))
def check(z,n):
 a=ref(z['q'],n);assert all(abs(v-z[k])<2e-11 for k,v in a.items()),(z,a)
if __name__=='__main__':
 rs=json.load(open('evidence/experiment.json'));assert len(rs)==5;total=0
 for r in rs:
  n=r['n'];assert len(r['data'])==161;ex=[ref(z['q'],n)for z in r['data']]
  for z in r['data']:check(z,n);total+=1
  assert abs(r['maxA']-max(abs(x['a']-x['b'])for x in ex))<2e-11
  assert abs(r['maxI']-max(abs(x['I']-x['J'])for x in ex))<2e-11
  t=brentq(lambda q:ref(q,n)['b'],3,5);assert abs(r['root']-t)<2e-11
 rng=random.Random(689);cases=[[float(jn_zeros(1,1)[0]),32],[0,8],[16,128]]+[[rng.uniform(0,16),rng.choice([8,16,32,64,128])]for _ in range(100)]
 js="const M=require('./model');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0)).map(v=>M.calc(...v))))"
 out=json.loads(subprocess.run(['node','-e',js],input=json.dumps(cases),text=True,capture_output=True,check=True).stdout)
 for (q,n),z in zip(cases,out):check(z,n)
 print('PASS',total,'archive +103 fresh radial cases, independent SciPy Bessel J0/J1, midpoint dot product and Brent first zero, amplitude/intensity and max errors')
