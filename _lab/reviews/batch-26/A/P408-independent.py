import sys,json,math,subprocess,cmath
from pathlib import Path
from fractions import Fraction as F
p=Path(sys.argv[1]);cases=[(a,b)for a in range(1,13)for b in range(1,13)]
rows=json.loads(subprocess.check_output(['node','-e',"const M=require('./core');console.log(JSON.stringify(JSON.parse(process.argv[1]).map(([a,b])=>{let z=M.config(a,b);return{z,trace:[0,.37,1].map(f=>M.trace(z,f))}})))",json.dumps(cases)],cwd=p))
total=0
for (a,b),r in zip(cases,rows):
 q=F(a,b);P,Q=q.numerator,q.denominator
 # two Fourier angular frequencies in units 1/Q; period computed via gcd, includes zero freq.
 m=2*Q//math.gcd(Q+P,Q-P);assert r['z']['m']==m and r['z']['p']==P and r['z']['q']==Q
 # distinct unit-radius tips when cos(kθ)=±1, sign adds π in polar representation.
 tips={(F(j*Q,P)+j)%2 for j in range(m*P//Q)};assert len(tips)==r['z']['petals']
 for f,data in zip([0,.37,1],r['trace']):
  total+=len(data)
  for i,z in enumerate(data):
   t=m*math.pi*f*i/(len(data)-1);a=(cmath.exp(1j*(1+float(q))*t)+cmath.exp(1j*(1-float(q))*t))/2
   assert abs(complex(*z)-a)<3e-13
 assert abs(complex(*r['trace'][-1][-1])-1)<1e-13
print(len(rows),'all rational configs; exact Fourier period/tips, independent complex exponential trace',total,'points PASS')
