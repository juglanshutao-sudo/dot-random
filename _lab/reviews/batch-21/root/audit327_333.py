from pathlib import Path
import numpy as np, json,gzip,hashlib,os
from scipy.ndimage import label
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parents[4]
p=next(root.glob('p327-*'));q=next(root.glob('p333-*'))
raw=gzip.decompress((p/'evidence/raw.json.gz').read_bytes());assert hashlib.sha256(raw).hexdigest() in (p/'evidence/raw.sha256').read_text()
rows=json.loads(raw);assert len(rows)==30;out=[]
for r in rows:
 pix=np.array(r['pixels'],dtype=np.int64);ms=[]
 for method in ['median','kmeans']:
  m=r[method];palette=np.array(m['palette'],dtype=np.int64);assert palette.shape==(r['K'],3) and len(set(map(tuple,palette)))==r['K'];assert (palette>=0).all() and (palette<=255).all()
  d=np.square(pix[:,None,:]-palette[None,:,:]).sum(axis=2);idx=np.argmin(d,axis=1);assert np.array_equal(idx,m['indices']);sse=int(d.min(axis=1).sum());assert sse==m['sse'] and abs(sse/(3*len(pix))-m['mse'])<1e-10;ms.append(sse)
  if method=='kmeans':assert all(a>=b for a,b in zip(m['history'],m['history'][1:])) and m['history'][-1]>=sse
 out.append(np.sign(ms[0]-ms[1]))
print('P327 30 original images, 60 palettes, exact RGB nearest label+SSE, kmeans wins/loss/tie',out.count(1),out.count(-1),out.count(0))
raw2=gzip.decompress((q/'evidence/experiment.json.gz').read_bytes());assert hashlib.sha256(raw2).hexdigest() in (q/'evidence/experiment.sha256').read_text()
ds=json.loads(raw2);assert len(ds)==160
for r in ds:
 n=r['n'];g=np.array(r['g']).reshape(n,n);struct=np.ones((3,3)) if r['mode']==8 else np.array([[0,1,0],[1,1,1],[0,1,0]])
 expected,ct=label(g,structure=struct)
 mp={0:0};flat=[]
 for a in expected.ravel():
  if a not in mp:mp[a]=len(mp)
  flat.append(mp[a])
 for m in ['bfs','uf']:assert r[m]['count']==ct and r[m]['labels']==flat
 z=int(g.sum());assert r['bfs']['pops']==z and r['bfs']['scan']==n*n and r['uf']['scan']==2*n*n and r['bfs']['neighbors']==z*r['mode'] and r['uf']['neighbors']==z*r['mode']//2
 assert r['uf']['provisional']-r['uf']['merges']==ct
print('P333 160 independent scipy.ndimage 4/8 partitions and exact scan/neighbor/pop/merge identities')
with sync_playwright() as z:
 b=z.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width in [320,1440]:
  for proj in [p,q]:
   a=b.new_page(viewport={'width':width,'height':850},offline=True,accept_downloads=True);err=[];req=[];a.on('pageerror',lambda e:err.append(str(e)));a.on('request',lambda r:req.append(r.url) if r.url.startswith(('http:','https:')) else None);a.goto((proj/'index.html').as_uri())
   if proj==p:
    for k in [0,7,18,29]:
     a.locator('#sample').select_option(str(k));r=rows[k]
     assert str(round(r['median']['mse'],3)) in a.locator('#state').inner_text() or ('%.3f'%r['median']['mse']) in a.locator('#state').inner_text()
     pixels=a.locator('#kmeans').evaluate("(c)=>Array.from(c.getContext('2d').getImageData(0,0,16,16).data)")
     assert pixels==[v for i in r['kmeans']['indices'] for v in r['kmeans']['palette'][i]+[255]]
    with a.expect_download() as dl:a.locator('#download').click()
    assert Path(dl.value.path()).read_bytes()==(p/'evidence/experiment.csv').read_bytes()
   else:
    a.locator('#w').fill('3');a.locator('#h').fill('3');a.locator('#type').select_option('checker');a.locator('#mode').select_option('4');assert not a.locator('#result').inner_text();a.locator('#run').click();assert 'BFS 5 组' in a.locator('#result').inner_text();a.locator('#mode').select_option('8');a.locator('#run').click();assert 'BFS 1 组' in a.locator('#result').inner_text()
    a.locator('#seed').fill('');a.locator('#run').click();assert '不可空' in a.locator('#err').inner_text() and not a.locator('#result').inner_text()
   assert a.evaluate('document.documentElement.scrollWidth<=innerWidth+1') and not err and not req,(err,req);a.close();print(proj.name,width,'actual offline UI PASS')
 b.close()
for proj in [p,q]:print(proj.name,'SHA256',hashlib.sha256((proj/'index.html').read_bytes()).hexdigest())
