import sys,hashlib,json,subprocess,math,itertools
from pathlib import Path
import numpy as np
from scipy.special import fresnel
from scipy.integrate import simpson
p=Path(sys.argv[1]);print(hashlib.sha256((p/'index.html').read_bytes()).hexdigest())
def oracle(x,n):
 t=np.linspace(0,x,n+1);a=np.exp(0.5j*np.pi*t*t)
 q=simpson(a,x=t)
 pos=(np.arange(n)+.5)*x/n;m=np.exp(.5j*np.pi*pos*pos).sum()*x/n
 I=lambda z: abs(z+(1+1j)*.5)**2/2
 return q,I(q),I(m)
cases=[dict(u=u,n=n) for u,n in itertools.product([-6,-4.23,-1,-.01,0,.124,1,2.73,5.999,6],[16,18,50,128,512,1024])]
out=json.loads(subprocess.check_output(['node','-e',"const m=require(process.argv[1]);console.log(JSON.stringify(JSON.parse(process.argv[2]).map(m.solve)))",str((p/'model.js').resolve()),json.dumps(cases)]));mx=0;maxfine=0
for q,a in zip(cases,out):
 u,n=q['u'],q['n'];z,s,m=oracle(u,n);s2=oracle(u,n*2)[1]
 assert abs(a['values'][0]-s)<1e-12 and abs(a['values'][1]-m)<1e-12
 assert a['values'][2]==(0 if u<0 else 1 if u>0 else None)
 assert abs(a['rows'][0][1]-z.real)<1e-12 and abs(a['rows'][1][1]-z.imag)<1e-12 and abs(a['rows'][2][1]-s2)<1e-12
 for j in range(121):
  x=(j-60)/10;s,m=oracle(x,n)[1:]
  d=max(abs(a['series'][0][j]-s),abs(a['series'][1][j]-m));mx=max(mx,d);assert d<1e-12
 if n==1024:
  ds,dc=fresnel(u);truth=.5*((.5+dc)**2+(.5+ds)**2);maxfine=max(maxfine,abs(a['values'][0]-truth));assert abs(a['values'][0]-truth)<1e-6
print(len(cases),'fresh cases, all 121*2 chart points via scipy.simpson/complex quadrature. max diff',mx,'fine vs exact scipy special',maxfine)
import csv
archive=list(csv.DictReader((p/'evidence/reference.csv').open()))
for r in archive:
 x=float(r['u']);n=int(r['N']);s,c=fresnel(x);truth=.5*((.5+c)**2+(.5+s)**2);z,a,b=oracle(x,n)
 assert max(abs(c-float(r['scipy_C'])),abs(s-float(r['scipy_S'])),abs(truth-float(r['scipy_I'])),abs(a-float(r['simpson_I'])),abs(b-float(r['midpoint_I'])))<1e-12
 assert abs(abs(a-truth)-float(r['simpson_error']))<1e-12 and abs(abs(b-truth)-float(r['midpoint_error']))<1e-12
print(len(archive),'archived quadrature/analytic records independently verified')
