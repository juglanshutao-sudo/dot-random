from common import *
from decimal import Decimal as D,localcontext
import math,numpy as np
def ref(R,lam,n,m,typ):
 with localcontext() as ctx:
  ctx.prec=75;R=D(str(R));t=(D(m)+(D('.5') if typ=='bright' else D(0)))*D(str(lam))*D('1e-6')/(D(2)*D(str(n)))
  # exact intersection of the circle with plane shifted by t
  re=(R**2-(R-t)**2).sqrt();pa=(D(2)*R*t).sqrt();rel=(pa-re)/re
  return list(map(float,[t,re,pa,rel]))+[math.degrees(math.asin(float(re/R)))]
def check(d):
 vals=ref(*(d[k] for k in ['R','lam','n','m','type']));got=[d[k] for k in ['t','exact','para','rel','angle']]
 e=np.abs(np.array(got)/vals-1);assert np.max(e)<1e-13 and d['rel']>0
 return np.max(e)
if __name__=='__main__':
 p=Path(sys.argv[1]).resolve();assert sha(p)=='cbd1429988cccacfe76c7700e7ea7aabdc20142bea0b02e81165db2cece6ba80'
 raw=json.loads((p/'evidence/experiment.json').read_text());assert len(raw)==120 and raw==candidate(p,'console.log(JSON.stringify(require("./model").experiment()))')
 rng=random.Random(561);cases=[[rng.uniform(1,1000),rng.uniform(400,700),rng.uniform(1,1.5),rng.randrange(1,51),rng.choice(['dark','bright'])] for _ in range(48)]
 extra=candidate(p,'const M=require("./model");console.log(JSON.stringify('+json.dumps(cases)+'.map(x=>M.calc(...x))))')
 errs=[check(d) for d in raw+extra];print('PASS 120 archive+48 random refractive-index cases, 75-digit Decimal difference, max relative error',max(errs))
