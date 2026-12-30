from pathlib import Path
from decimal import Decimal as D,localcontext
import gzip,hashlib,json,math,os,sys,collections,bisect
from playwright.sync_api import sync_playwright
root=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[4]
def find(pid):return next(root.glob('p'+pid+'-*'))
def digest(p):return hashlib.sha256((p/'index.html').read_bytes()).hexdigest()
p=find('241');rows=json.loads((p/'evidence/experiment.json').read_text());count=collections.Counter()
with localcontext() as ctx:
 ctx.prec=80
 for x in rows:
  env=D(str(x['env']));scale=D.from_float(x['scale']);q=D.from_float(x['q'])
  # independently check SI equilibrium scaling from physical inputs, then evaluate exact root for actual binary64 scale.
  phys=D('5.670374419e-8')*D(str(x['eps']))*env**4;assert abs(phys-scale)/phys<D('1e-14')
  count[x['status']]+=1
  if q< -scale:assert x['status']=='impossible' and x['T'] is None;continue
  T=(1+q/scale).sqrt().sqrt()*env;delta=T-env;lin=q*env/(4*scale);error=lin-delta
  assert math.isclose(x['T'],float(T),rel_tol=1e-12,abs_tol=1e-12)
  assert math.isclose(x['delta'],float(delta),rel_tol=2e-12,abs_tol=1e-15)
  assert math.isclose(x['error'],float(error),rel_tol=2e-12,abs_tol=1e-25)
  if delta:assert math.isclose(x['relativeDeltaError'],float(error/abs(delta)),rel_tol=2e-12)
  else:assert x['relativeDeltaError'] is None
assert len(rows)==108
print('P241',digest(p),len(rows),dict(count),'80 digit independent root and increment error')
q=find('253');raw=gzip.decompress((q/'evidence/experiment.json.gz').read_bytes());rows=json.loads(raw);mask=(1<<32)-1
def rng(seed):
 s=seed
 def nextval(n):
  nonlocal s
  while True:
   s=(s+0x9e3779b9)&mask;x=s;x=((x^(x>>16))*0x21f0aaad)&mask;x=((x^(x>>15))*0x735a2d97)&mask;x=(x^(x>>15))&mask
   if x<(1<<32)-((1<<32)%n):return x%n
 return nextval
total_draws=0;agg=collections.Counter()
for r in rows:
 w=r['w'];n=len(w);total=sum(w);t=r['table'];cdf=[];s=0
 for x in w:s+=x;cdf.append(s)
 assert cdf==t['cdf'] and total==t['total']
 mass=[0]*n
 for i,(cut,a) in enumerate(zip(t['cut'],t['alias'])):
  assert 0<=cut<=total and 0<=a<n;mass[i]+=cut;mass[a]+=total-cut
 assert mass==[n*x for x in w]
 ar=rng(r['seed']);cr=rng(r['seed']^0xe37d19a3);a=[];c=[];cmp=0
 for _ in range(r['k']):
  col=ar(n);v=ar(total);a.append(col if v<t['cut'][col] else t['alias'][col])
  v=cr(total);idx=bisect.bisect_right(cdf,v);c.append(idx)
  l,h=0,n-1
  while l<h:
   mid=(l+h)//2;cmp+=1
   if v<cdf[mid]:h=mid
   else:l=mid+1
  assert l==idx
 for k,seq,comparisons,ints in [('alias',a,r['k'],2*r['k']),('cdf',c,cmp,r['k'])]:
  counts=[0]*n
  for i in seq:counts[i]+=1
  assert (seq,counts,comparisons,ints)==(r[k]['samples'],r[k]['counts'],r[k]['comparisons'],r[k]['randomInts']);assert not any(x==0 and y for x,y in zip(w,counts))
  total_draws+=len(seq);agg[k+' compare']+=comparisons;agg[k+' randomInts']+=ints
assert len(rows)==144
print('P253',digest(q),len(rows),total_draws,'samples exact integer/rejection and column mass',dict(agg),'raw SHA',hashlib.sha256(raw).hexdigest())
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width in (1440,320):
  for project in (p,q):
   c=b.new_context(viewport={'width':width,'height':800},offline=True);pg=c.new_page();err=[];remote=[];pg.on('pageerror',lambda e:err.append(str(e)));pg.on('request',lambda r:remote.append(r.url) if r.url.startswith(('http:','https:')) else None);pg.goto((project/'index.html').as_uri())
   if project==p:
    pg.locator('#small').click();assert float(pg.locator('#stats b').nth(2).inner_text())>0
    pg.locator('#negative').click();assert '0K数学极限' in pg.locator('#status').inner_text()
    pg.locator('#q').fill('-10000000');assert pg.locator('#stats b').count()==0;pg.locator('#solve').click();assert '无非负' in pg.locator('#status').inner_text()
   else:
    pg.locator('#data').fill('0,100,0');assert pg.locator('#result').inner_text()=='';pg.locator('#run').click();assert '1.00000' in pg.locator('#table').inner_text()
    pg.locator('#data').fill(','.join(['0']*127+['1000000']));pg.locator('#run').click();assert '1.00000' in pg.locator('#table').inner_text()
   assert not err and not remote and pg.evaluate('document.documentElement.scrollWidth<=innerWidth+1'),(project.name,width,pg.evaluate('document.documentElement.scrollWidth'))
   print(project.name,width,'actual offline PASS');c.close()
 b.close()
