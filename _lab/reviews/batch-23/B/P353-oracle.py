from pathlib import Path
import json,gzip,mpmath as mp,math
mp.mp.dps=45
p=Path('evidence/experiment.json');R=json.loads(p.read_text() if p.exists() else gzip.decompress(Path(str(p)+'.gz').read_bytes()))
assert len(R)==180
delta=0;wins=loss=ties=0
for d in R:
 L,x,r,I=[mp.mpf(str(d[k])) for k in ['L','x','r','I']];N=d['N'];a=-L/2-x;b=L/2-x;h=L/N;c=mp.mpf('1e-7')*I
 f=lambda t:r/(r*r+t*t)**mp.mpf('1.5')
 e=c/r*(b/mp.sqrt(b*b+r*r)-a/mp.sqrt(a*a+r*r))
 m=c*h*mp.fsum(f(a+(mp.mpf(i)+mp.mpf('.5'))*h) for i in range(N))
 t=c*h*(mp.fsum(f(a+i*h) for i in range(1,N))+(f(a)+f(b))/2)
 for k,v in [('exact',e),('mid',m),('trap',t)]:
  de=abs(d[k]-v)/max(abs(v),mp.mpf('1e-50'));delta=max(delta,float(de));assert de<mp.mpf('1e-11'),(d,k,de)
 assert abs(d['midRel']-abs((m-e)/e))<1e-11 and abs(d['trapRel']-abs((t-e)/e))<1e-11
 wins+=abs(m-e)<abs(t-e);loss+=abs(m-e)>abs(t-e);ties+=abs(m-e)==abs(t-e)
print('PASS all 180 45-digit independent quadrature and analytic wire integral, max rel delta',delta,'mid wins/loss/ties',wins,loss,ties)
