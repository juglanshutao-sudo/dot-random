import json,math,os,sys,itertools,statistics
from pathlib import Path
import numpy as np
from scipy.special import ellipk
from playwright.sync_api import sync_playwright
root=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[4]
p=next(root.glob('p417-*'));rows=json.loads((p/'evidence/experiment.json').read_text());assert len(rows)==105
err=0;bet=0
for a in rows:
    r,deg,N=a['r'],a['deg'],a['N'];s=math.sin(math.radians(deg));c=math.cos(math.radians(deg));rho=r*s;D=1+r*r+2*rho;exact=2*ellipk(4*rho/D)/(math.pi*math.sqrt(D));err=max(err,abs(a['ref']/exact-1))
    assert abs(a['ref']/exact-1)<5e-14
    v=np.mean(1/np.sqrt(1+r*r-2*rho*np.cos(2*np.pi*(np.arange(N)+.5)/N)))
    mono=1/r;quad=mono+(1-3*c*c)/(4*r**3)
    assert abs(a['numeric']-v)<3e-14 and abs(a['mono']-mono)<3e-14 and abs(a['quad']-quad)<3e-14
    assert abs(a['numericErr']-abs(v-exact)/exact)<3e-13
    bet+=abs(quad-exact)<abs(mono-exact)
print('P417 closed-form scipy complete elliptic integral independent oracle and NumPy quadrature, 105 cases, max relative ref error',err,'quad better',bet)
p2=next(root.glob('p423-*'));rows=json.loads((p2/'evidence/raw.json').read_text());assert len(rows)==18
def count(edges,order):
    pos={x:i for i,x in enumerate(order)}
    return sum((a-c)*(pos[b]-pos[d])<0 for (a,b),(c,d) in itertools.combinations(edges,2))
stats={k:[0,0,0] for k in ('bary','median')}
for row in rows:
    e=row['edges'];assert len(e)==len(set(map(tuple,e)))
    initial=row['initial']['count'];opt=row['optimal']['count']
    assert opt==min(count(e,o) for o in itertools.permutations(range(6)))
    for k in ['initial','bary','median','optimal']:
      order=row[k]['order'];assert sorted(order)==list(range(6));v=count(e,order);assert v==row[k]['count']
      if k in stats:stats[k][0 if v<initial else 1 if v==initial else 2]+=1
print('P423 independent pair sign product exact all 12960 permutations, wins/ties/losses',stats)
if os.environ.get('RUN_BROWSER'):
 with sync_playwright() as s:
    b=s.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
    for width in [1440,320]:
      q=b.new_page(offline=True,viewport={'width':width,'height':900},accept_downloads=True);err=[];net=[];q.on('pageerror',lambda e:err.append(str(e)));q.on('request',lambda r:net.append(r.url) if r.url.startswith(('http:','https:')) else None)
      q.goto((p/'index.html').as_uri());q.locator('#r').fill('2');q.locator('#deg').fill('60');q.locator('#N').fill('64');q.locator('#solve').click();assert q.locator('#table tr').count()==3;assert q.evaluate('document.documentElement.scrollWidth<=innerWidth+1')
      q.locator('#r').fill('1.0');q.locator('#solve').click();assert q.locator('#stats b').count()==0
      q.goto((p2/'index.html').as_uri());q.locator('#sample').select_option('12');assert q.locator('#grid svg').count()==4
      with q.expect_download() as d:q.locator('#download').click()
      assert d.value.path().read_text()==(p2/'evidence/metrics.csv').read_text()
      assert q.evaluate('document.documentElement.scrollWidth<=innerWidth+1');assert not err,err;assert not net,net;q.close();print(width,'P417/P423 actual offline entry PASS')
    b.close()
