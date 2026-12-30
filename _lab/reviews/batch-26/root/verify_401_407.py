import json,math,os,sys
from pathlib import Path
from fractions import Fraction as F
import numpy as np
from scipy.spatial import ConvexHull,QhullError
from playwright.sync_api import sync_playwright
root=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[4]
p=next(root.glob('p401-*'));rows=json.loads((p/'evidence/experiment.json').read_text());assert len(rows)==160
maxerr=0
for r in rows:
    q=r['q'];n=r['N'];a=np.sinc(q);assert abs(a-r['amp'])<2e-12
    assert abs(a*a-r['exact'])<2e-12
    for typ,pts in [('mid',(np.arange(n)+.5)/n-.5),('trap',np.linspace(-.5,.5,n+1))]:
        z=np.exp(2j*np.pi*q*pts);est=z.mean() if typ=='mid' else (z.sum()-(z[0]+z[-1])*.5)/n
        d=abs(est-complex(r[typ]['re'],r[typ]['im']));maxerr=max(maxerr,d);assert d<4e-12
        assert abs(abs(est)**2-r[typ]['I'])<5e-12 and abs(abs(est-a)-r[typ]['err'])<5e-12
print('P401 independent complex-array quadrature 160*2 and sinc oracle, max complex discrepancy',maxerr)
p2=next(root.glob('p407-*'));rows=json.loads((p2/'evidence/raw.json').read_text());assert len(rows)==48
def cross(a,b):return a[0]*b[1]-a[1]*b[0]
def sub(a,b):return (a[0]-b[0],a[1]-b[1])
def inside(p,t):
    a=[cross(sub(t[(i+1)%3],t[i]),sub(p,t[i])) for i in range(3)]
    return min(a)>=0 or max(a)<=0
def coverage(t,x,y):
    sq=[(F(x),F(y)),(F(x+1),F(y)),(F(x+1),F(y+1)),(F(x),F(y+1))]
    if cross(sub(t[1],t[0]),sub(t[2],t[0]))==0:return 0.
    cand={u for u in t if x<=u[0]<=x+1 and y<=u[1]<=y+1}|{u for u in sq if inside(u,t)}
    for a,b in zip(t,t[1:]+t[:1]):
      for c,d in zip(sq,sq[1:]+sq[:1]):
        v=sub(b,a);w=sub(d,c);delta=cross(v,w)
        if not delta:continue
        e=sub(c,a);s=cross(e,w)/delta;z=cross(e,v)/delta
        if 0<=s<=1 and 0<=z<=1:cand.add((a[0]+s*v[0],a[1]+s*v[1]))
    if len(cand)<3:return 0.
    try:return float(ConvexHull(np.asarray(list(cand),float)).volume)
    except QhullError:return 0.
cache={};by={}
for r in rows:
    i=r['id'];n=r['n'];t=[tuple(map(F,a)) for a in r['t']]
    if i not in cache:cache[i]=np.array([coverage(t,x,y) for y in range(16) for x in range(16)])
    truth=cache[i];assert np.max(np.abs(truth-r['truth']))<2e-12
    if cross(sub(t[1],t[0]),sub(t[2],t[0]))==0:est=np.zeros(256)
    else:
        est=[]
        for y in range(16):
          for x in range(16):
            est.append(sum(inside((F(x)+F(2*j+1,2*n),F(y)+F(2*k+1,2*n)),t) for j in range(n) for k in range(n))/(n*n))
        est=np.array(est)
    assert np.max(np.abs(est-r['estimate']))<1e-12
    err=np.mean(np.abs(est-truth));assert abs(err-r['mae'])<2e-12
    by.setdefault(n,[]).append(err)
print('P407 independent convex intersection candidate hull & rational subpixels 12288 pixel cases; average MAE',{k:float(np.mean(v)) for k,v in by.items()})
if os.environ.get('RUN_BROWSER'):
 with sync_playwright() as s:
    b=s.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
    for width in [1440,320]:
      q=b.new_page(offline=True,viewport={'width':width,'height':900},accept_downloads=True);err=[];net=[];q.on('pageerror',lambda e:err.append(str(e)));q.on('request',lambda r:net.append(r.url) if r.url.startswith(('http:','https:')) else None)
      q.goto((p/'index.html').as_uri());q.locator('#ratio').fill('30');q.locator('#q').fill('4');q.locator('#N').fill('4');q.locator('#solve').click();assert 'Nyquist' in q.locator('#status').inner_text();assert q.evaluate('document.documentElement.scrollWidth<=innerWidth+1');q.locator('#q').fill('0');assert q.locator('#table tr').count()==0;q.locator('#solve').click();assert float(q.locator('#stats b').first.inner_text())==1
      q.goto((p2/'index.html').as_uri());q.locator('#case').select_option('7');q.locator('#n').select_option('8');assert '样点数 16384' in q.locator('#info').inner_text()
      with q.expect_download() as d:q.locator('#save').click()
      assert d.value.path().read_text()==(p2/'evidence/metrics.csv').read_text().rstrip('\n')
      assert q.evaluate('document.documentElement.scrollWidth<=innerWidth+1');assert not err,err;assert not net,net;q.close();print(width,'P401/P407 actual offline entry PASS')
    b.close()
