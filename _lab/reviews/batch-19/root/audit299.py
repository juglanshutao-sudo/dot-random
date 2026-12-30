from pathlib import Path
from fractions import Fraction as F
import hashlib,json,math,os,sys,collections
from playwright.sync_api import sync_playwright
root=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[4]
p=next(root.glob('p299-*'));rows=json.loads((p/'evidence/experiment.json').read_bytes());assert len(rows)==216;stats=collections.defaultdict(lambda:[0,0,0,0.,0.])
spans={'uniform':[(F(0),F(1),0,1)],'triangle':[(F(0),F(1,2),4,0),(F(1,2),F(1),-4,4)],'mixture':[(F(0),F(1,4),0,2),(F(1,4),F(3,4),0,0),(F(3,4),F(1),0,2)]}
def exact_ise(x,typ,k):
 n=len(x);counts=[0]*k
 for v in x:
  # actual binary64 sample vs exact rational bin boundaries, final endpoint inclusive.
  counts[min(k-1,int(F(float(v))*k))]+=1
 cost=F(0)
 for i,c in enumerate(counts):
  den=F(c*k,n)
  for l,r,m,b in spans[typ]:
   lo=max(F(i,k),l);hi=min(F(i+1,k),r)
   if lo<hi:
    a=den-b
    cost+=a*a*(hi-lo)-a*m*(hi**2-lo**2)+F(m*m,3)*(hi**3-lo**3)
 return counts,cost
for r in rows:
 n=r['n'];typ=r['type'];x=r['xs'];assert len(x)==n
 # Recreate seeded distribution (binary64 may differ last bit in sqrt).
 s=r['seed']
 for v in x:
  s=(1664525*s+1013904223)%2**32;u=s/2**32
  exp=u if typ=='uniform' else (math.sqrt(u/2) if u<.5 else 1-math.sqrt((1-u)/2)) if typ=='triangle' else (u/2 if u<.5 else .75+(u-.5)/2)
  assert abs(exp-v)<1e-15
 a=sorted(x);i1=(n-1)*.25;i3=(n-1)*.75
 def quantile(i):
  t=i-int(i);return a[int(i)]*(1-t)+a[int(i)+1]*t
 iqr=quantile(i3)-quantile(i1);assert math.isclose(iqr,r['iqr'],abs_tol=1e-15)
 st=min(128,max(1,math.ceil(1+math.log2(n))));width=2*iqr/(n**(1/3));fd=min(128,max(1,math.ceil(1/width))) if width>0 else st
 assert (r['st']['k'],r['fd']['k'],r['fallback'])==(st,fd,width<=0)
 costs=[]
 for tag,k in [('st',st),('fd',fd)]:
  counts,cost=exact_ise(x,typ,k);assert counts==r[tag]['counts']
  assert all(abs(float(F(c*k,n))-z)<1e-15 for c,z in zip(counts,r[tag]['dens']))
  assert abs(float(cost)-r[tag]['ise'])<1e-13;costs.append(float(cost))
 t=stats[typ];d=costs[1]-costs[0];t[0 if d<-1e-12 else 1 if d>1e-12 else 2]+=1;t[3]+=costs[0];t[4]+=costs[1]
print('P299',hashlib.sha256((p/'index.html').read_bytes()).hexdigest(),'216 paired exact Fraction polynomial antiderivative and LCG+counts',dict(stats))
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in (320,1440):
  c=b.new_context(viewport={'width':w,'height':850},offline=True,accept_downloads=True);pg=c.new_page();err=[];net=[];pg.on('pageerror',lambda x:err.append(str(x)));pg.on('request',lambda r:net.append(r.url) if r.url.startswith(('http:','https:')) else None);pg.goto((p/'index.html').as_uri())
  pg.locator('#n').fill('4096');pg.locator('#type').select_option('mixture');pg.locator('#seed').fill('4294967295');assert pg.locator('#results').is_hidden();pg.locator('#run').click()
  with pg.expect_download() as dl:pg.locator('#export').click()
  r=json.loads(dl.value.path().read_text());assert r['n']==4096 and r['seed']==4294967295 and r['type']=='mixture'
  for tag in ['st','fd']:
   co,ise=exact_ise(r['xs'],r['type'],r[tag]['k']);assert co==r[tag]['counts'] and abs(float(ise)-r[tag]['ise'])<1e-13
  assert not err and not net and pg.evaluate('document.documentElement.scrollWidth<=innerWidth+1')
  print(w,'actual offline max N, seed, mixture download verified');c.close()
 b.close()
