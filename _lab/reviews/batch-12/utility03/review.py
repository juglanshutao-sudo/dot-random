from pathlib import Path
from fractions import Fraction
from collections import Counter,defaultdict
from itertools import product
import json,csv,math,hashlib,os
from playwright.sync_api import sync_playwright
BASE=Path(__file__).resolve().parents[4]
projects={183:('p183-raster-lines','64376a219802ff8df0311fcc5d6ad783fa594d747d311bdfad8c98e3623b3104'),189:('p189-gcd','7d6d6fc7345e4cb219ba3ab5d0ad482417286b52357ea2187698b1de2ac8a096'),190:('p190-dial','13128014cbd8e6749880d2fd893d1179926a3b833b85ba64f2f5c1f1e69d4213')}
def read(i):
 p,sha=projects[i];p=BASE/p
 assert hashlib.sha256((p/'index.html').read_bytes()).hexdigest()==sha
 assert json.loads((p/'project.json').read_text())['version']=='0.1.0'
 return p
def oracle183():
 p=read(183);rows=json.loads((p/'evidence/experiment.json').read_text());cs=list(csv.DictReader(open(p/'evidence/experiment.csv')))
 assert len(rows)==len(cs)==6561
 agg=Counter()
 def st(a):return set(map(tuple,a))
 for r,cr,coords in zip(rows,cs,product(range(9),repeat=4)):
  x,y,X,Y=coords;dx=X-x;dy=Y-y;n=max(abs(dx),abs(dy));assert (r['x'],r['y'],r['X'],r['Y'])==coords
  def nearest(i):
   if not n:return {(x,y)}
   fx=Fraction(x*n+dx*i,n);fy=Fraction(y*n+dy*i,n)
   def close(q):
    lo=q.numerator//q.denominator;frac=q-lo
    return [lo] if frac<Fraction(1,2) else [lo+1] if frac>Fraction(1,2) else [lo,lo+1]
   return set(product(close(fx),close(fy)))
  opts=[nearest(i) for i in range(n+1)]
  assert [st(z) for z in r['nearest']]==opts
  for k,flip in [('d',False),('b',False),('dr',True),('br',True)]:
   points=r[k];a=(X,Y) if flip else (x,y);b=(x,y) if flip else (X,Y)
   assert len(points)==n+1 and len(st(points))==n+1 and tuple(points[0])==a and tuple(points[-1])==b
   assert all(max(abs(u-v) for u,v in zip(i,j))==1 for i,j in zip(points,points[1:]))
   q=opts[::-1] if flip else opts
   assert all(tuple(pt) in z for pt,z in zip(points,q))
  metrics={'count':n+1,'diff':len(st(r['d'])^st(r['b'])),'revD':len(st(r['d'])^st(r['dr'])),'revB':len(st(r['b'])^st(r['br'])),'ties':sum(len(z)>1 for z in opts),'badD':0,'badB':0}
  for k,v in {**metrics,**dict(zip(['x','y','X','Y'],coords))}.items():assert r[k]==int(cr[k])==v;(agg.update({k:int(v>0)}) if k in metrics and k!='count' else None)
 assert agg=={'diff':964,'revD':168,'revB':2000,'ties':2000,'badD':0,'badB':0}
 print('P183 all 6561 ordered endpoint pairs, four sequences exact rational nearest, endpoints/connectivity, JSON/CSV metric totals',dict(agg))
 return agg
def oracle189():
 p=read(189);rows=json.loads((p/'evidence/experiment.json').read_text());assert len(rows)==120;assert len({(r['seed'],r['type']) for r in rows})==120
 sums=defaultdict(Counter)
 for r in rows:
  a,b=map(int,r['input']);g=math.gcd(a,b);assert int(r['euclid']['gcd'])==int(r['stein']['gcd'])==g
  e=r['euclid'];s=r['stein']
  aa,bb=abs(a),abs(b);eu=0
  for t in e['trace']:
   assert t['op']=='mod' and int(t['a'])==aa and int(t['b'])==bb and bb!=0 and int(t['r'])==aa%bb
   aa,bb=bb,aa%bb;eu+=1
  assert bb==0 and aa==g and e['counts']['mod']==eu
  expected=Counter(t['op'] for t in s['trace']);assert all(expected[k]==s['counts'][k] for k in ['shift','subtract','restore'])
  # Reconstruct operations through independent odd-factor reduction and compare snapshots.
  aa,bb=abs(a),abs(b);factor=1;trace=[]
  def snap(op):trace.append((op,aa,bb,factor))
  if aa and bb:
   while not aa%2 and not bb%2:
    aa//=2;snap('shift');bb//=2;factor*=2;snap('shift')
   while not aa%2:aa//=2;snap('shift')
   while bb:
    while not bb%2:bb//=2;snap('shift')
    aa,bb=min(aa,bb),max(aa,bb)-min(aa,bb);snap('subtract')
   if factor>1:aa*=factor;snap('restore')
  assert trace==[(t['op'],int(t['a']),int(t['b']),int(t['factor'])) for t in s['trace']]
  sums[r['type']].update(mod=eu,**s['counts'])
 print('P189 all 120 exact math.gcd, Euclid and Stein operation traces replay, by-type counts',dict(sums))
def bf(n,e,src):
 d=[math.inf]*n;d[src]=0
 for _ in range(n-1):
  old=d[:]
  for u,v,w in e:d[v]=min(d[v],old[u]+w)
  if d==old:break
 return [x if math.isfinite(x) else None for x in d]
def oracle190():
 p=read(190);rows=json.loads((p/'evidence/experiment.json').read_text());assert len(rows)==96;assert len({(r['seed'],r['type'],r['n'],r['w']) for r in rows})==96
 sums=defaultdict(Counter)
 for r in rows:
  n,e=r['n'],r['e'];assert len({(u,v) for u,v,w in e})==len(e) and all(0<=u<n and 0<=v<n and 0<=w<=r['w'] for u,v,w in e)
  dist=bf(n,e,0)
  for mode in ['heap','dial']:
   s=r[mode];assert s['dist']==dist
   reached={i for i,d in enumerate(dist) if d is not None};seq=s['finalized'];assert set(seq)==reached and len(seq)==len(reached)
   assert [dist[i] for i in seq]==sorted(dist[i] for i in reached)
   stats=s['stats'];assert stats['edge']==sum(u in reached for u,v,w in e)
   # Independent list priority queue simulation of tie order, lazy stale entries and operation totals.
   tentative=[math.inf]*n;tentative[0]=0;active=[(0,0,0)];serial=1;final=[];cnt=Counter(push=1);maxpop=0;used=set()
   while active:
    j=min(range(len(active)),key=lambda j:(active[j][0], active[j][1] if mode=='heap' else -active[j][2]))
    d,u,z=active.pop(j);cnt['pop']+=1;maxpop=max(maxpop,d)
    if u in used or d!=tentative[u]:cnt['stale']+=1;continue
    used.add(u);final.append(u)
    for v,w in [(v,w) for a,v,w in e if a==u]:
     cnt['edge']+=1
     if v not in used and d+w<tentative[v]:
      tentative[v]=d+w;cnt['relax']+=1;cnt['push']+=1;active.append((d+w,v,serial));serial+=1
   assert final==seq;assert all(cnt[k]==stats[k] for k in ['push','pop','stale','edge','relax'])
   assert stats['bucketAdvance']==(maxpop if mode=='dial' else 0)
   assert s['bucketCount']==((n-1)*max([w for u,v,w in e] or [0])+1 if mode=='dial' else 0)
   assert stats['heapCompare']>=0 and (mode!='dial' or stats['heapCompare']==0)
  sums[(r['type'],r['w'])].update(heapCompare=r['heap']['stats']['heapCompare'],bucketAdvance=r['dial']['stats']['bucketAdvance'])
 print('P190 all 96 graphs independent Bellman-Ford, list queue replay, order/lazy statistics; heap comparison count aggregate from evidence',dict(sums))
def browser(agg):
 with sync_playwright() as p:
  b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
  for i in projects:
   folder=read(i)
   for w in [1440,320]:
    page=b.new_page(viewport={'width':w,'height':900},offline=True,accept_downloads=True);errors=[];req=[]
    page.on('pageerror',lambda e:errors.append(str(e)));page.on('request',lambda r:req.append(r.url));page.goto((folder/'index.html').as_uri())
    if i==183:
     for k,v in agg.items():assert int(page.locator('#summary [data-k="'+k+'"]').inner_text())==v
     for k,v in zip(['x','y','X','Y'],[-12,5,12,-7]):page.locator('#'+k).fill(str(v))
     assert page.locator('#metrics [data-k="count"]').inner_text()=='25'
     assert page.locator('#metrics [data-k="ties"]').inner_text()=='12'
     page.locator('#reverse').click();assert page.locator('#x').input_value()=='12'
     page.locator('#y').fill('13');assert not page.locator('#metrics b').count()
     with page.expect_download() as f: page.locator('#export').click()
     assert Path(f.value.path()).read_bytes()==(folder/'evidence/experiment.csv').read_bytes()
    elif i==189:
     for a,z in [(-2**255,2**250),(0,0),(0,-19),(144,89)]:
      page.locator('#a').fill(str(a));page.locator('#b').fill(str(z));page.locator('#run').click();assert 'GCD '+str(math.gcd(a,z))+'；' in page.locator('#result').inner_text()
     page.locator('#a').fill('1e3');page.locator('#run').click();assert not page.locator('#result').inner_text()
     page.locator('#type').select_option('power');page.locator('#seed').fill('7');page.locator('#generate').click()
     assert 'GCD '+str(math.gcd(int(page.locator('#a').input_value()),int(page.locator('#b').input_value())))+'；' in page.locator('#result').inner_text()
    else:
     for n,wgt,src in [(1,0,0),(11,0,3),(20,64,9)]:
      page.locator('#n').fill(str(n));page.locator('#w').fill(str(wgt));page.locator('#start').fill(str(src));page.locator('#seed').fill('1729');page.locator('#type').select_option('dense');page.locator('#run').click()
      edges=[list(map(int,row.inner_text().split())) for row in page.locator('#edges tr').all()[1:]]
      dist=bf(n,edges,src)
      for j,row in enumerate(page.locator('#dist tr').all()[1:]):
       x=['∞' if dist[j] is None else str(dist[j])]*2
       assert row.inner_text().split()==[str(j)]+x
     page.locator('#start').fill('20');page.locator('#run').click();assert not page.locator('#check').inner_text()
    assert page.evaluate('document.documentElement.scrollWidth<=innerWidth') and not errors and all(x.startswith(('file:','blob:','data:')) for x in req),(i,w,errors,req)
    page.screenshot(path=str(Path(__file__).parent/f'P{i}-{w}.png'),full_page=True);page.close();print(f'P{i} actual offline Chromium {w} PASS')
  b.close()
agg=oracle183();oracle189();oracle190();browser(agg)
