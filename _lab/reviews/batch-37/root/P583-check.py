from pathlib import Path
import sys,json,gzip,hashlib,os,collections,math,numpy as np
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[4]/'p583-sphere-tetra'
raw=gzip.decompress((p/'evidence/raw.json.gz').read_bytes());assert hashlib.sha256(raw).hexdigest()==(p/'evidence/raw-sha256.txt').read_text().strip()
maxres=0.;maxvol=0.;counts=0
for d in json.loads(raw):
 n,r=d['n'],d['r'];t=np.array(d['tris']);h=3.2/n;off=np.array([-1.51,-1.53,-1.57]);coords=(t.reshape(-1,3)-off)/h
 # Freudenthal piecewise-linear interpolant: sort fractional coordinates descending,
 # tetra vertices cumulative sorted increments. Field on each triangle vertex must vanish.
 base=np.floor(coords+1e-10);f=coords-base;order=np.argsort(-f,axis=1);sf=np.take_along_axis(f,order,axis=1);weights=np.column_stack([1-sf[:,0],sf[:,0]-sf[:,1],sf[:,1]-sf[:,2],sf[:,2]])
 k=np.zeros_like(base);vertices=[base.copy()];ii=np.arange(len(base))
 for j in range(3):k[ii,order[:,j]]=1;vertices.append(base+k)
 fs=np.stack([np.sum((off+v*h)**2,axis=1)-r*r for v in vertices],axis=1);rr=np.max(np.abs(np.sum(fs*weights,axis=1)));assert rr<2e-9;maxres=max(maxres,rr)
 # Surface flux through facets; topological Euler and signed edge cancellations.
 norm=np.cross(t[:,1]-t[:,0],t[:,2]-t[:,0]);cent=t.mean(axis=1);flux=np.sum(np.sum(cent*norm,axis=1))/6;maxvol=max(maxvol,abs(flux-d['volume']));assert abs(flux-d['volume'])<1e-9 and 0<flux<4*math.pi*r**3/3
 assert np.all(np.sum(norm*cent,axis=1)>0);assert np.max(np.linalg.norm(t,axis=2))<=r+1e-10
 V=set();E=collections.Counter();direct=collections.Counter()
 for tr in t:
  a=[tuple(np.round(x,9)) for x in tr];V.update(a)
  for i,j in [(0,1),(1,2),(2,0)]:E[tuple(sorted((a[i],a[j])))]+=1;direct[(a[i],a[j])]+=1
 assert set(E.values())=={2};assert all(direct[(v,u)]==c for (u,v),c in list(direct.items()));assert len(V)-len(E)+len(t)==2
 counts+=len(t)
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width in [1440,320]:
  c=b.new_context(viewport={'width':width,'height':900},offline=True,accept_downloads=True);tab=c.new_page();errors=[];tab.on('pageerror',lambda e:errors.append(str(e)));tab.goto((p/'index.html').as_uri());tab.locator('#n').select_option('8');assert tab.locator('#obj').is_disabled();tab.locator('#r').select_option('1.2');tab.locator('#run').click();assert not tab.locator('#obj').is_disabled()
  with tab.expect_download() as dl:tab.locator('#obj').click()
  s=Path(dl.value.path()).read_text();v=[l for l in s.splitlines() if l.startswith('v ')];f=[l for l in s.splitlines() if l.startswith('f ')];assert len(v)==3*len(f) and len(f)>100;assert 'vault' not in s and not errors;assert tab.evaluate('document.documentElement.scrollWidth<=innerWidth+1');c.close()
 b.close()
print('12 raw meshes',counts,'faces; independent Freudenthal interpolant residual',maxres,'surface flux volume error',maxvol,'closed oriented Euler2; actual export/dirty/dual viewport PASS',hashlib.sha256((p/'index.html').read_bytes()).hexdigest())
