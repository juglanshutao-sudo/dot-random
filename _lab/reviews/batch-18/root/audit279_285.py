from pathlib import Path
from fractions import Fraction as F
from collections import Counter
import hashlib,json,gzip,math,sys,os
from playwright.sync_api import sync_playwright
root=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[4]
p=next(root.glob('p279-*'));q=next(root.glob('p285-*'))
def sha(p):return hashlib.sha256((p/'index.html').read_bytes()).hexdigest()
rows=json.loads((p/'evidence/raw.json').read_bytes()); stats=Counter();ties=[]
for i,r in enumerate(rows):
 a,b,c,d=map(F,r['v']);B=b-a;C=d-a;D=a-b+c-d
 # Rational function y(x) = -(a+B*x)/(C+D*x), with pole separating branches.
 xt=-a/B;xb=-d/(c-d);yr=-b/(c-b);yl=-a/(d-a);pole=-C/D
 if a+B*pole==0:truth='cross';ties.append(i)
 else:truth='A' if not min(xt,F(1))<pole<max(xt,F(1)) else 'B'
 assert r['truth']==truth==r['decider']
 for actual,ex in zip(r['cross'],[(xt,0),(1,yr),(xb,1),(0,yl)]):
  assert all(abs(float(x)-y)<1e-15 for x,y in zip(ex,actual))
 assert abs(r['saddleValue']-float(a+B*pole))<1e-12
 stats[truth]+=1;stats['fixed_correct']+=r['fixed']==truth
assert len(rows)==156 and len(ties)==7
print('P279',sha(p),'all exact rational curve pole/connectivity, intercepts and saddle',dict(stats),'ties indices',ties)
raw=gzip.decompress((q/'evidence/experiment.json.gz').read_bytes());assert hashlib.sha256(raw).hexdigest()==(q/'evidence/experiment.sha256').read_text().split()[0]
rows=json.loads(raw);stats=Counter();max_errors={k:0 for k in ('naive','welford')}
for r in rows:
 a=list(map(lambda x:F(float(x)),r['data']));n=len(a);assert n==r['n']==128
 # Independent centered exact expression using first sample, rather than uncentered bit-sum implementation.
 z=[x-a[0] for x in a];mu=sum(z)/n;true=sum((x-mu)**2 for x in z)/n
 assert F(int(r['fraction']['num']),int(r['fraction']['den']))==true
 assert math.isclose(float(true),r['exact'],rel_tol=3e-16)
 s=sq=mean=M2=0.
 for i,y in enumerate(r['data'],1):
  s+=y;sq+=y*y;delta=y-mean;mean+=delta/i;M2+=delta*(y-mean)
 # Ordered recurrence, tolerate JS pow last-bit difference relative to squared mean.
 naive=sq/n-(s/n)*(s/n);w=M2/n
 assert math.isclose(naive,r['naive'],abs_tol=math.ulp((s/n)*(s/n))) and w==r['welford']
 for k in ('naive','welford'):
  e=abs(r[k]-r['exact'])
  assert e==r[k+'Abs'];assert (r[k+'Rel'] is None if not true else math.isclose(r[k+'Rel'],e/r['exact'],rel_tol=3e-16))
  max_errors[k]=max(max_errors[k],e)
 ea=abs(F(float(r['naive']))-true);eb=abs(F(float(r['welford']))-true)
 stats['Welford better' if eb<ea else 'naive better' if ea<eb else 'tie']+=1
 stats['negative naive']+=r['naive']<0
assert len(rows)==135
print('P285',sha(q),len(rows),'exact input centered fractions + recurrences',dict(stats),'absolute max',max_errors)
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for p0 in (p,q):
  for w in (320,1440):
   c=b.new_context(viewport={'width':w,'height':850},offline=True);pg=c.new_page();err=[];net=[]
   pg.on('pageerror',lambda x:err.append(str(x)));pg.on('request',lambda r:net.append(r.url) if r.url.startswith(('http:','https:')) else None)
   pg.goto((p0/'index.html').as_uri())
   if p0==p:
    for i in (0,1,ties[0],ties[-1]):
     pg.locator('#sample').select_option(str(i))
     assert pg.locator('#decider line').count()==(4 if i in ties else 2)
   else:
    pg.locator('#offset').fill('1000000000000');pg.locator('#scale').fill('0.000000001');pg.locator('#n').fill('2');pg.locator('#run').click()
    assert '不定义' in pg.locator('#table').inner_text();print('zero variance case',w,pg.locator('#result').inner_text()[:160])
    pg.locator('#n').fill('1');pg.locator('#offset').fill('5.27864054311067e-10');pg.locator('#seed').fill('0');pg.locator('#run').click();assert not pg.locator('#err').inner_text() and '不定义' in pg.locator('#table').inner_text();print('legal tiny cancellation sample PASS',w)
    pg.locator('#seed').fill('');assert pg.locator('#result').inner_text()=='';pg.locator('#run').click();assert pg.locator('#err').inner_text()
   assert not err and not net and pg.evaluate('document.documentElement.scrollWidth<=innerWidth+1')
   print(p0.name,w,'offline state tests PASS');c.close()
 b.close()
