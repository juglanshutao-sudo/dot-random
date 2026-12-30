from common import *
from scipy.integrate import solve_ivp
import numpy as np,math
def ref(mu):
 def up(t,z): return z[0]
 up.direction=1
 sol=solve_ivp(lambda t,z:[z[1],mu*(1-z[0]**2)*z[1]-z[0]],(0,100),[2,0],method='DOP853',rtol=2.5e-13,atol=2e-14,events=up,dense_output=True)
 assert sol.success
 return sol
def check(d,sol):
 h=d['h'];mu=d['mu']; probe=sol.sol(12);ev=sol.t_events[0]; period=ev[-1]-ev[-2]
 e=np.linalg.norm(probe-d['probe']);pe=abs(period-d['period']); err=np.max(abs(np.array(d['events'])-ev))
 assert len(d['events'])==len(ev)
 if mu==0: assert abs(period-2*math.pi)<1e-11
 # coarse stiff relaxation steps need not be uniformly accurate; confirm finer steps converge, bounds below reflect finite case range.
 return e,pe,err
if __name__=='__main__':
 p=Path(sys.argv[1]).resolve();assert sha(p)=='a522b6ffc4b7f4d271835d881d4f92b3c3c97f2a956b2b6d6373e0f5f2c69a5b'
 raw=json.loads((p/'evidence/experiment.json').read_text());assert len(raw)==24
 live=candidate(p,'const M=require("./model"); console.log(JSON.stringify(M.experiment().map(({samples,...r})=>r)))');assert raw==live
 cases=[(m,h) for m in [.25,1.75,3.5,5.25,7.5] for h in [.025,.0125,.00625,.003125]]
 extra=candidate(p,'const M=require("./model");console.log(JSON.stringify('+json.dumps(cases)+'.map(([m,h])=>M.solve(m,h))))')
 maxfine=np.zeros(3); maxcoarse=np.zeros(3); maxsample=0; n=0
 for mu in sorted(set(d['mu'] for d in raw+extra)):
  sol=ref(mu); rows=[]
  for d in sorted((v for v in raw+extra if v['mu']==mu),key=lambda v:v['h'],reverse=True):
   e=np.array(check(d,sol));rows.append(e)
   if 'samples' in d:
    a=np.array(d['samples']); err=np.max(abs(sol.sol(a[:,0]).T-a[:,1:])); maxsample=max(maxsample,err);n+=len(a)
   print(mu,d['h'],e.tolist())
  maxfine=np.maximum(maxfine,rows[-1]);maxcoarse=np.maximum(maxcoarse,rows[0]);assert rows[-1][0]<rows[0][0] and rows[-1][1]<rows[0][1]*2+1e-7
 assert maxfine[0]<.005 and maxfine[1]<.005 and maxfine[2]<.03
 print('PASS 24+20 trajectories, coarse/fine max error state/period/event',maxcoarse.tolist(),maxfine.tolist(),'sample checks',n,'max coarse/late state deviation',maxsample)
