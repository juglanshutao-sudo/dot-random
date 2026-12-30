from pathlib import Path
import os,sys,json,hashlib,gzip
import numpy as np
from scipy.spatial import cKDTree
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[4]/'p551-jump-flood'
raw=gzip.decompress((p/'evidence/raw.json.gz').read_bytes());assert hashlib.sha256(raw).hexdigest()==(p/'evidence/raw-sha256.txt').read_text().strip()
rows=json.loads(raw);assert len(rows)==72
g={}
for r in rows:
 n=r['n'];m=np.array(r['mask']);coords=np.column_stack([np.arange(n*n)//n,np.arange(n*n)%n]);want=np.zeros(n*n);got=np.array(r['approx']);truth=np.array(r['truth']);lab=np.array(r['labels'])
 for cl in [0,1]:
  ix=np.flatnonzero(m==cl);others=np.flatnonzero(m!=cl);d,_=cKDTree(coords[others]).query(coords[ix]);want[ix]=d*(1-2*cl)
 assert np.max(abs(want-np.array(r['exact'])))<1e-10
 assert np.all(m[lab]!=m) and np.all(m[truth]!=m)
 d=np.linalg.norm(coords-coords[lab],axis=1)*(1-2*m);assert np.max(abs(d-got))<1e-10
 # verify smallest tie label for an independent deterministic subset of pixels
 for i in range(0,n*n,max(1,n//3)):
  c=np.flatnonzero(m!=m[i]);q=np.sum((coords[c]-coords[i])**2,axis=1);assert c[np.argmin(q)]==truth[i]
 err=abs(want-got);g.setdefault(r['extra'],[]).append((int(np.sum(err>1e-12)),float(err.max())))
 assert np.all(abs(d)>=abs(want)-1e-10)
print('72 cKDTree all-pixel queries, witness ties sampled, results',[(k,sum(i for i,j in v),max(j for i,j in v)) for k,v in g.items()])
with sync_playwright() as s:
 b=s.chromium.launch(executable_path=os.getenv('CHROME_BIN','/usr/bin/chromium'),args=['--no-sandbox'])
 for w in [1440,320]:
  pg=b.new_page(viewport={'width':w,'height':900},offline=True);e=[];pg.on('pageerror',lambda x:e.append(str(x)));pg.goto((p/'index.html').as_uri())
  pg.locator('#n').select_option('32');pg.locator('#seed').fill('19');assert pg.locator('#csv').is_disabled();pg.locator('#run').click();assert '1024' in pg.locator('#status').inner_text()
  assert not pg.locator('#csv').is_disabled() and pg.evaluate("document.querySelector('#e').width===32")
  pg.locator('#seed').fill('-1');pg.locator('#run').click();assert pg.locator('#csv').is_disabled();assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth+1') and not e;pg.close()
 b.close()
print('PASS native dual width, raw file exact SHA',hashlib.sha256((p/'index.html').read_bytes()).hexdigest())
