import sys,hashlib,json,subprocess,math,cmath,itertools
from pathlib import Path
p=Path(sys.argv[1]);print(hashlib.sha256((p/'index.html').read_bytes()).hexdigest())
def oracle(d,n):
 h=8/n;k=cmath.acosh(1+1j*h*h);j=int(d/h);t=d/h-j
 U=lambda i:cmath.sinh(k*(n-i))/cmath.sinh(k*n)
 v=(1-t)*U(j)+t*U(j+1)
 phase=cmath.phase(v);phase+=2*math.pi*round((-d-phase)/(2*math.pi))
 return abs(v),phase
cases=[dict(a=a,period=P,depth=d,n=n) for a,P in [(.1,1),(.83,37),(10,3600)] for d,n in itertools.product([0,.13,.9,1,2.37,3.14159,4],[16,33,79,160,319,320])]
out=json.loads(subprocess.check_output(['node','-e',"const m=require(process.argv[1]);console.log(JSON.stringify(JSON.parse(process.argv[2]).map(m.solve)))",str((p/'model.js').resolve()),json.dumps(cases)]));mx=0
for q,z in zip(cases,out):
 d,n=q['depth'],q['n'];numer,phase=oracle(d,n);delta=math.sqrt(q['a']*q['period']/math.pi)
 ex=math.exp(-d)
 assert math.isclose(z['values'][0],delta,abs_tol=1e-12,rel_tol=1e-12)
 assert abs(z['values'][1]-ex)<1e-12 and abs(z['values'][2]-numer)<1e-12 and z['values'][3]==-d
 assert abs(z['rows'][1][1]-phase)<1e-11
 for j in range(81):
  expected=oracle(j/20,n)[0];mx=max(mx,abs(z['series'][1][j]-expected));assert abs(z['series'][1][j]-expected)<1e-12
  assert abs(z['series'][0][j]-math.exp(-j/20))<1e-12
print(len(cases),'fresh parameter combinations, all 81 plot coordinates via independent analytic discrete recurrence; max abs diff',mx)
L=8;finite=abs(cmath.sinh((1+1j)*(L-4))/cmath.sinh((1+1j)*L));err=[abs(oracle(4,n)[0]-finite) for n in [16,32,64,128,256]];assert all(a>b for a,b in zip(err,err[1:]));print('finite-boundary amplitude convergence:',err)
import csv
archive=list(csv.DictReader((p/'evidence/reference.csv').open()))
for a in archive:
 d=float(a['depth_delta']);n=int(a['n']);m,phase=oracle(d,n)
 assert abs(m-float(a['scipy_amp']))<1e-11 and abs(phase-float(a['scipy_phase']))<1e-10
 assert abs(abs(m-math.exp(-d))-float(a['analytic_amp_error']))<1e-11
 assert abs(abs(phase+d)-float(a['analytic_phase_error']))<1e-10
print(len(archive),'archived finite-boundary grid records independently verified including truncation error')
