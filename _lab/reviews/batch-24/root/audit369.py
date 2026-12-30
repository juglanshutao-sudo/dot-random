from pathlib import Path
import json,hashlib,os,math
import numpy as np
from scipy.stats import binom,norm
from playwright.sync_api import sync_playwright
p=next(Path(__file__).resolve().parents[4].glob('p369-*'))
ds=json.loads((p/'evidence/experiment.json').read_text());assert len(ds)==45
maxp=maxg=0;totalsteps=0
for d in ds:
 N,S,seed=d['N'],d['S'],d['seed'];xs=np.arange(-N,N+1,2);rows=d['rows'];assert [r['x'] for r in rows]==xs.tolist()
 k=np.arange(N+1);prob=binom.pmf(k,N,.5);sd=np.sqrt(N);lo=(xs-1)/sd;hi=(xs+1)/sd;gauss=np.where(lo>=0,norm.sf(lo)-norm.sf(hi),norm.cdf(hi)-norm.cdf(lo));tail=2*norm.sf((N+1)/sd)
 maxp=max(maxp,max(abs(prob-np.array([r['p'] for r in rows]))));maxg=max(maxg,max(abs(gauss-np.array([r['g'] for r in rows]))))
 ct=np.array([r['count'] for r in rows]);assert ct.sum()==S;emp=ct/S;assert np.allclose(emp,[r['emp'] for r in rows],rtol=0,atol=1e-15)
 # Generate same PRNG stream in vectorized uint64 arithmetic, independently count each path.
 z=(np.arange(1,N*S+1,dtype=np.uint64)*np.uint64(0x6D2B79F5)+seed)&0xffffffff
 t=((z^(z>>15))*(z|np.uint64(1)))&0xffffffff
 t=t^((t+((t^(t>>7))*(t|np.uint64(61))))&0xffffffff)
 u=(t^(t>>14))&0xffffffff
 count=np.bincount((u.reshape(S,N)<2**31).sum(axis=1),minlength=N+1)
 assert np.array_equal(ct,count);totalsteps+=N*S
 mean=float(xs@emp);second=float((xs*xs)@emp)
 for a,b in [(d['sumP'],prob.sum()),(d['sumG'],gauss.sum()),(d['tail'],tail),(d['mean'],mean),(d['second'],second),(d['variance'],second-mean**2),(d['tvSim'],abs(emp-prob).sum()/2),(d['tvG'],(abs(gauss-prob).sum()+tail)/2)]:
  assert abs(a-b)<1e-10,(d['N'],a,b)
assert maxp<1e-13 and maxg<1e-13
print('45 trials',totalsteps,'actual PRNG steps, exact vectorized replay all counts; scipy binomial/Gaussian max',maxp,maxg,'TV/moments all exact within tolerance')
if (p/'index.html').exists():
 with sync_playwright() as w:
  b=w.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
  for width in [320,1440]:
   q=b.new_page(viewport={'width':width,'height':850},offline=True);err=[];net=[];q.on('pageerror',lambda e:err.append(str(e)));q.on('request',lambda r:net.append(r.url) if r.url.startswith(('http:','https:')) else None);q.goto((p/'index.html').as_uri());print(width,q.locator('input').evaluate_all('(es)=>es.map(e=>[e.id,e.value])'),q.locator('button').all_text_contents());q.locator('#N').fill('5');q.locator('#S').fill('100');q.locator('#seed').fill('4294967295');assert q.locator('#table tr').count()==0;q.locator('#solve').click();assert q.locator('#table tr').count()==6;q.locator('#N').fill('256');q.locator('#S').fill('20000');q.locator('#solve').click();assert q.locator('#table tr').count()==257 and '5120000' in q.locator('#status').inner_text();q.locator('#seed').fill('');q.locator('#solve').click();assert q.locator('#table tr').count()==0;assert q.evaluate('document.documentElement.scrollWidth<=innerWidth+1') and not err and not net;q.close()
  b.close()
 print('SHA',hashlib.sha256((p/'index.html').read_bytes()).hexdigest())
