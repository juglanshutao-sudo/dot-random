import sys,json,math,csv,subprocess
from pathlib import Path
import numpy as np
from scipy.special import ellipk
p=Path(sys.argv[1])
rows=json.loads((p/'evidence/experiment.json').read_text())
assert len(rows)==105
extra=[(r,a,n) for r in (1.2,1.2000001,1000) for a in (0,0.1,54.735610317245346,89.999,90) for n in (8,4096)]
data=json.loads(subprocess.check_output(['node','-e','const M=require("./model.js");console.log(JSON.stringify('+json.dumps(extra)+'.map(a=>M.solve(...a))))'],cwd=p))
assert len(data)==len(extra)
maxref=maxnum=maxerr=0; win=loss=tie=0
for j,x in enumerate(rows+data):
 r,d,N=x['r'],x['deg'],x['N']; rho=r*math.sin(math.radians(d)); z=0 if d==90 else r*math.cos(math.radians(d)); A=1+r*r+2*rho
 ref=2*ellipk(4*rho/A)/(math.pi*math.sqrt(A))
 # Independent elliptic integral and vectorized direct angular sum, no author model imported for oracle.
 ang=(np.arange(N,dtype=np.longdouble)+.5)*2*np.arccos(np.longdouble(-1))/N
 num=float(np.mean(1/np.sqrt((rho-np.cos(ang))**2+np.sin(ang)**2+z*z)))
 mono=1/r; quad=mono+(1-3*math.cos(math.radians(d))**2)/(4*r**3)
 for k,v in [('ref',ref),('numeric',num),('mono',mono),('quad',quad),('rho',rho),('z',z)]:
  assert math.isclose(x[k],v,rel_tol=1e-13,abs_tol=3e-15),(j,k,x[k],v)
 for k,v in [('numericErr',num),('monoErr',mono),('quadErr',quad)]:
  err=abs((v-ref)/ref); assert abs(x[k]-err)<1e-13,(j,k,x[k],err);maxerr=max(maxerr,abs(x[k]-err))
 maxref=max(maxref,abs(x['ref']-ref)/ref);maxnum=max(maxnum,abs(x['numeric']-num)/num)
 if j<len(rows):
  a=x['monoErr']-x['quadErr']
  if a>1e-13:win+=1
  elif a< -1e-13:loss+=1
  else:tie+=1
with open(p/'evidence/summary.csv') as f:
 c=list(csv.DictReader(f));assert len(c)==len(rows)
 for a,b in zip(c,rows):
  for k,v in a.items():assert float(v)==b[k],(k,v,b[k])
print('PASS archive',len(rows),'extra',len(data),'elliptic ref rel err',maxref,'direct numeric rel err',maxnum,'error column max difference',maxerr,'quad vs mono wins/loss/tie tol1e-13',win,loss,tie)
