from pathlib import Path
import os,sys,json,hashlib,math
import numpy as np
from playwright.sync_api import sync_playwright
root=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[4]
nums=list(map(int,sys.argv[2:])) or [465,471,477]
def project(n):return next(root.glob(f'p{n}-*'))
def sha(n):return hashlib.sha256((project(n)/'index.html').read_bytes()).hexdigest()
def verify465():
 data=json.loads((project(465)/'evidence/experiment.json').read_text())['data'];mx=0
 x=(np.arange(2048)+.5)/2048-.5
 for r in data:
  d,n=r['d'],r['n'];y=(abs(x)<d/2).astype(float);near=abs(abs(x)-d/2)<=.05
  # Independently calculate rectangular pulse convolution with Dirichlet kernel
  # by exact antiderivative evaluated at integration endpoints.
  k=np.arange(1,n+1)[:,None];B=(np.sin(2*np.pi*k*(x+d/2))-np.sin(2*np.pi*k*(x-d/2)))/(np.pi*k)
  partial=d+np.sum(B,axis=0);fejer=np.mean(np.vstack([np.full_like(x,d),d+np.cumsum(B,axis=0)]),axis=0)
  for a,z in zip([partial,fejer],r['rows']):
   expected=[a.min(),a.max(),np.mean(abs(a[near]-y[near])),np.mean(abs(a[~near]-y[~near])),max(0,a.max()-1,-a.min())]
   actual=[z[i] for i in ['min','max','near','far','overshoot']];mx=max(mx,max(abs(np.array(expected)-actual)));assert np.allclose(expected,actual,atol=5e-12,rtol=0)
  assert r['nearCount']==near.sum()
  for probe in r['probes']:
   idx=round((probe['x']+.5)*2048-.5);assert abs(probe['s']-partial[idx])<1e-11 and abs(probe['f']-fejer[idx])<1e-11
 print('P465 independent Dirichlet antiderivative + arithmetic average of partial sums: 30 configurations, 61440 grid points; max metric delta',mx)
def verify471():
 from fractions import Fraction as F
 data=json.loads((project(471)/'evidence/raw.json').read_text())
 def ccw(p):
  p=[tuple(map(lambda v:F(str(v)),q)) for q in p];a=sum(x[0]*y[1]-x[1]*y[0] for x,y in zip(p,p[1:]+p[:1]));return p if a>=0 else p[::-1]
 def cross(a,b,c):return (b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])
 def halfplanes(p):return [(a[1]-b[1],b[0]-a[0],a[1]*b[0]-a[0]*b[1]) for a,b in zip(p,p[1:]+p[:1])]
 def exact_area(A,B):
  eq=halfplanes(A)+halfplanes(B);points=set()
  for i,(a,b,c) in enumerate(eq):
   for d,e,f in eq[i+1:]:
    det=a*e-d*b
    if not det:continue
    x=(c*e-b*f)/det;y=(a*f-c*d)/det
    if all(g*x+h*y>=j for g,h,j in eq):points.add((x,y))
  if len(points)<3:return 0.
  mx=sum(p[0] for p in points)/len(points);my=sum(p[1] for p in points)/len(points)
  p=sorted(points,key=lambda a:math.atan2(float(a[1]-my),float(a[0]-mx)))
  return float(abs(sum(x[0]*y[1]-x[1]*y[0] for x,y in zip(p,p[1:]+p[:1])))/2)
 mx=0
 for r in data:
  A,B=ccw(r['A']),ccw(r['B']);expected=exact_area(A,B);mx=max(mx,abs(expected-r['exact']));assert abs(expected-r['exact'])<1e-10,(r['id'],expected,r['exact'])
  eq=[tuple(map(float,e)) for e in halfplanes(A)+halfplanes(B)]
  for row in r['rows']:
   n=row['n'];xx,yy=np.meshgrid((np.arange(n)+.5)/n,(np.arange(n)+.5)/n);inside=np.ones((n,n),bool)
   for a,b,c in eq:inside &= a*xx+b*yy>=c-1e-12
   count=int(inside.sum());assert count==row['count'],(r['id'],n,count,row['count']);assert abs(row['area']-count/n**2)<1e-13
 print('P471 exact rational half-plane intersection vertices, independent vectorized half-plane grid count:',len(data),'area cases',sum(len(r['rows']) for r in data),'grids, max area delta',mx)
def verify477():
 data=json.loads((project(477)/'evidence/experiment.json').read_text());comparisons=[0,0,0]
 for r in data:
  n=r['n'];E=[(a-1,b-1) for a,b in r['edges']];adj=[set() for _ in range(n)]
  for a,b in E:adj[a].add(b);adj[b].add(a)
  # Color classes are independent sets. Partition all vertex subsets using DP
  # over independent submasks containing the least vertex, not color permutation search.
  indep=[not any((m>>a&1) and (m>>b&1) for a,b in E) for m in range(1<<n)];dp=[0]+[n+1]*((1<<n)-1)
  for m in range(1,1<<n):
   low=m&-m;s=m
   while s:
    if s&low and indep[s]:dp[m]=min(dp[m],1+dp[m^s])
    s=(s-1)&m
  assert dp[-1]==r['exact']['count']
  for mode in ['greedy','dsatur','exact']:
   z=r[mode];assert max(z['colors'])==z['count'] and all(z['colors'][a]!=z['colors'][b] for a,b in E)
   if mode=='exact':continue
   colors={}
   for step in z['steps']:
    opts=set(range(n))-colors.keys()
    def order(v):
     return (-len(adj[v]),v) if mode=='greedy' else (-len({colors[w] for w in adj[v] if w in colors}),-len(adj[v]-colors.keys()),v)
    v=min(opts,key=order);available=set(range(1,n+1))-{colors[w] for w in adj[v] if w in colors};c=min(available)
    assert (v+1,c)==(step['vertex'],step['color']);colors[v]=c
  diff=r['dsatur']['count']-r['greedy']['count'];comparisons[(diff>0)-(diff<0)+1]+=1
 print('P477 independent-set subset partition DP exact chromatic number, both traces and all witnesses:',len(data),'graphs DSATUR less/tie/more',comparisons)
def browser(n):
 with sync_playwright() as p:
  b=p.chromium.launch(executable_path=os.environ.get('CHROME_BIN','/usr/bin/chromium'),args=['--no-sandbox'])
  for width in (1440,320):
   c=b.new_context(viewport={'width':width,'height':950},offline=True,accept_downloads=True);q=c.new_page();errors=[];remote=[];q.on('pageerror',lambda e:errors.append(str(e)));q.on('request',lambda x:remote.append(x.url) if x.url.startswith(('https:','http:')) else None);q.goto((project(n)/'index.html').as_uri())
   if n==465:
    q.locator('#d').fill('.9');q.locator('#n').fill('64');assert q.locator('#rows tr').count()==0;q.locator('#solve').click();assert q.locator('#rows tr').count()==2
    q.locator('#d').fill('.99');q.locator('#solve').click();assert q.locator('#rows tr').count()==0;q.locator('#reset').click();assert q.locator('#rows tr').count()==2
   elif n==471:
    for ix in [0,2,3,8,19]:
     q.select_option('#case',str(ix));q.select_option('#n','128');assert q.locator('#rows tr').count()==4;assert q.locator('canvas').count()==1
    with q.expect_download() as got:q.click('#csv')
    assert Path(got.value.path()).read_bytes()==(project(n)/'evidence/metrics.csv').read_bytes()
   elif n==477:
    q.locator('#n').fill('5');q.locator('#edges').fill('1-2,2-3,3-4,4-5,5-1');assert '输入已变更' in q.locator('#result').inner_text();q.locator('#go').click();assert '最优 3 色' in q.locator('#result').inner_text();q.locator('#edges').fill('');q.locator('#go').click();assert '最优 1 色' in q.locator('#result').inner_text();q.locator('#edges').fill('2-7');q.locator('#go').click();assert q.locator('#err').inner_text()
   assert q.evaluate('document.documentElement.scrollWidth<=innerWidth+1'),(n,width);assert not errors,errors;assert not remote,remote;c.close();print('P'+str(n),width,'independent actual interaction / offline / no overflow PASS')
  b.close()
for n in nums:
 globals()[f'verify{n}']();browser(n);print('P'+str(n),'PASS SHA256',sha(n),flush=True)
