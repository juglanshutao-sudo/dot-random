import json,subprocess,random,numpy as np,math
from scipy.special import ellipk
from scipy.integrate import quad,simpson
def ref(a,N):
 t=np.longdouble(a)*np.longdouble(str(math.pi))/180;k=np.sin(t/2);phi=np.linspace(0,np.longdouble(str(math.pi))/2,N+1,dtype=np.longdouble)
 val=1/np.sqrt(1-k*k*np.sin(phi)**2)
 # separate odd/even summation and extended precision.
 I=(val[0]+val[-1]+4*val[1:-1:2].sum()+2*val[2:-1:2].sum())/(3*N)
 theta=float(t)
 s2=1+theta**2/16;s4=s2+11*theta**4/3072;s6=s4+173*theta**6/737280
 return dict(exact=float(I),s0=1,s2=s2,s4=s4,s6=s6)
def true(a):
 t=math.radians(a);m=math.sin(t/2)**2
 return float(2/math.pi*ellipk(m))
def verify(r):
 a,N=r['a'],r['N'];q=ref(a,N);assert all(abs(q[k]-r[k])<2e-10 for k in q),(r,q)
 if N==4096:
  t=true(a); assert abs(r['exact']-t)<1e-9,(a,r['exact'],t)
if __name__=='__main__':
 a=json.load(open('evidence/experiment.json'));assert len(a)==48
 for r in a:verify(r)
 rng=random.Random(657);cases=[[x,4096]for x in [0,1e-5,45,90,179.0,179.5]]+[[rng.uniform(0,179.5),rng.choice([16,64,256,1024,4096])]for _ in range(84)]
 js="const M=require('./model');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0)).map(v=>M.calc(...v))))"
 out=json.loads(subprocess.run(['node','-e',js],input=json.dumps(cases),text=True,capture_output=True,check=True).stdout)
 for r in out:verify(r)
 print('PASS 48 archived+90 fresh Simpson values via longdouble odd/even sum and Taylor series; fine grid vs independent elliptic integral, near-separatrix 179.5 deg')
