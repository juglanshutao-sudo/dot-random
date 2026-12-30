import json,decimal,math
from decimal import Decimal as D
decimal.getcontext().prec=60
def calc(R,lam,n,m,t):
 R,L,N,M=(D(str(x))for x in [R,lam,n,m]);T=(M+(D('.5')if t=='bright'else D(0)))*L/(D(2)*N*D(10**6))
 para=(D(2)*R*T).sqrt();exact=(D(2)*R*T-T*T).sqrt();rel=para/exact-1
 angle=math.degrees(math.atan2(float(exact),float(R-T)))
 return float(T),float(exact),float(para),float(rel),angle
if __name__=='__main__':
 r=json.load(open('evidence/experiment.json'))
 maxrel=0
 for a in r:
  vals=calc(*(a[k]for k in ['R','lam','n','m','type']))
  for k,v in zip(['t','exact','para','rel','angle'],vals):assert math.isclose(a[k],v,rel_tol=2e-13,abs_tol=1e-15),(a,k,v)
  assert a['para']>=a['exact'];maxrel=max(maxrel,a['rel'])
 print('PASS',len(r),'archived spherical radius via 60-digit Decimal sagitta and independent angle arctan; maximum rel',maxrel)
