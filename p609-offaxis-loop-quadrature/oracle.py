import json,csv
from pathlib import Path
import mpmath as mp
mp.mp.dps=60
p=Path(__file__).resolve().parent/'evidence';rows=json.loads((p/'experiment.json').read_text());refs={};out=[]
for a in rows:
 r,z=a['rho'],a['z'];key=(r,z)
 if key not in refs:
  x=mp.mpf(r);y=mp.mpf(z);D=lambda t:(1+x*x+y*y-2*x*mp.cos(t))**mp.mpf('1.5')
  s=[0,mp.pi/4,mp.pi/2,mp.pi,mp.pi*3/2,mp.pi*7/4,2*mp.pi]
  br=mp.quad(lambda t:y*mp.cos(t)/D(t),s);bz=mp.quad(lambda t:(1-x*mp.cos(t))/D(t),s)
  if x:
   d=(1-x)**2+y*y;P=mp.sqrt((1+x)**2+y*y);m=4*x/(P*P);K=mp.ellipk(m);E=mp.ellipe(m)
   er=2*y/(x*P)*(-K+(1+x*x+y*y)/d*E);ez=2/P*(K+(1-x*x-y*y)/d*E)
   assert abs(er-br)<mp.mpf('1e-48') and abs(ez-bz)<mp.mpf('1e-48')
  refs[key]=(br,bz)
 br,bz=refs[key];e=mp.sqrt((a['br']-br)**2+(a['bz']-bz)**2);fine=mp.sqrt((a['refBr']-br)**2+(a['refBz']-bz)**2)
 assert fine<1e-10
 if a['N']>=256:assert e<1e-9
 out.append([r,z,a['N'],float(br),float(bz),float(e),float(fine)])
with (p/'reference.csv').open('w') as f:
 w=csv.writer(f);w.writerow(['rho','z','N','refBr','refBz','absolute_vector_error','fine_error']);w.writerows(out)
print('PASS',len(out),'independent samples,',len(refs),'60 digit integrals, elliptic check; maxima by N',[(n,max(r[5] for r in out if r[2]==n)) for n in [16,64,256,1024]],'fine max',max(r[6] for r in out))
