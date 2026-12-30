import json,math,gzip,hashlib,os,sys
from pathlib import Path
import numpy as np
import mpmath as mp
from scipy.spatial import cKDTree
from playwright.sync_api import sync_playwright
mp.mp.dps=50
root=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[4]
p=next(root.glob('p385-*'));rows=json.loads((p/'evidence/experiment.json').read_text());assert len(rows)==126
states={}
for r in rows:
    R,n1,n2,u=map(lambda k:mp.mpf(str(r[k])),('R','n1','n2','u'))
    q=n1/n2*u
    states[r['state']]=states.get(r['state'],0)+1
    if q>1:assert r['state']=='TIR';continue
    if n1==n2:assert r['focus'] is None;continue
    angle=mp.asin(q)-mp.asin(u);x=R*(1-mp.sqrt(1-u*u));y=R*u
    f=x-y/mp.tan(angle);ref=n2*R/(n2-n1)
    assert math.isclose(r['focus'],float(f),rel_tol=2e-8,abs_tol=1e-10),(r,float(f))
    assert math.isclose(r['paraxial'],float(ref),rel_tol=2e-8)
    assert math.isclose(r['rel'],float((f-ref)/abs(ref)),rel_tol=2e-7,abs_tol=1e-10)
print('P385 independent 50-digit scalar Snell angle vs vector implementation all 126; states',states)
p2=next(root.glob('p391-*'));raw=gzip.decompress((p2/'evidence/raw.json.gz').read_bytes());assert hashlib.sha256(raw).hexdigest()==(p2/'evidence/raw.sha256').read_text().split()[0]
rows=json.loads(raw);assert len(rows)==24;grid=np.array([(i/20,j/20) for i in range(21) for j in range(21)])
more=better=early=0
for row in rows:
    for label in ['dart','bridson']:
        d=row[label];pts=np.array(d['points']);assert np.all((pts>=0)&(pts<1));t=cKDTree(pts)
        sep=t.query(pts,k=2)[0][:,1].min() if len(pts)>1 else math.inf
        assert sep >= row['r']-1e-12
        ds=t.query(grid)[0];assert abs(ds.max()-d['gridMax'])<1e-12 and abs(ds.mean()-d['gridMean'])<1e-12
        assert d['attempts']<=row['budget']
    more+=len(row['bridson']['points'])>len(row['dart']['points']);better+=row['bridson']['gridMax']<row['dart']['gridMax'];early+=row['bridson']['stop']=='active-empty'
print('P391 independent SciPy nearest-neighbor and fixed grid coverage all 48 datasets, Bridson more/better/early',more,better,early)
if os.environ.get('RUN_BROWSER'):
 with sync_playwright() as s:
    b=s.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
    for width in [1440,320]:
      q=b.new_page(offline=True,viewport={'width':width,'height':900},accept_downloads=True);err=[];net=[];q.on('pageerror',lambda e:err.append(str(e)));q.on('request',lambda r:net.append(r.url) if r.url.startswith(('http:','https:')) else None)
      q.goto((p/'index.html').as_uri());q.locator('#n1').fill('1.75');q.locator('#n2').fill('1');q.locator('#u').fill('.8');q.locator('#solve').click();assert '全反射' in q.locator('#status').inner_text()
      q.locator('#n1').fill('1');q.locator('#n2').fill('1.75');q.locator('#solve').click();assert '全反射' not in q.locator('#status').inner_text()
      assert q.evaluate('document.documentElement.scrollWidth<=innerWidth+1')
      q.goto((p2/'index.html').as_uri());q.locator('#sample').select_option('19');assert '覆盖最大' in q.locator('#binfo').inner_text()
      with q.expect_download() as d:q.locator('#download').click()
      assert d.value.path().read_bytes()==(p2/'evidence/experiment.csv').read_bytes()
      assert q.evaluate('document.documentElement.scrollWidth<=innerWidth+1');assert not err,err;assert not net,net;q.close();print(width,'actual offline P385/P391 PASS')
    b.close()
