from pathlib import Path
from fractions import Fraction as F
import numpy as np
from scipy.sparse import csr_matrix
import json,gzip,hashlib,os
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parents[4]
p=next(root.glob('p359-*'));q=next(root.glob('p365-*'))
ds=json.loads((p/'evidence/raw.json').read_text());assert len(ds)==228
accept=0;counts=[0,0,0,0,0]
for d in ds:
 a,b,c,e=d['line'];dx=c-a;dy=e-b
 # Intersection of exact segment parameter intervals with closed coordinate slabs.
 lo=F(0);hi=F(1);valid=True
 for x,v,lim in [(a,dx,10),(b,dy,8)]:
  if v==0:
   if not 0<=x<=lim:valid=False
  else:
   t0,t1=sorted([F(-x,v),F(lim-x,v)]);lo=max(lo,t0);hi=min(hi,t1)
  if lo>hi:valid=False
 interval=[lo,hi] if valid else None;accept+=valid
 for k in ['truth','cs','lb']:
  raw=d[k] if k=='truth' else d[k]['interval'];val=None if raw is None else [F(*x) for x in raw];assert val==interval,(d,interval)
 counts[0]+=d['cs']['codes'];counts[1]+=d['cs']['intersections'];counts[2]+=d['cs']['rounds'];counts[3]+=d['lb']['constraints'];counts[4]+=d['lb']['ratios']
print('P359 228 exact rational slab instances, accepted/rejected',accept,len(ds)-accept,'counts codes/intersections/rounds/constraints/ratios',counts)
raw=gzip.decompress((q/'evidence/experiment.json.gz').read_bytes());assert hashlib.sha256(raw).hexdigest() in (q/'evidence/experiment.sha256').read_text();rows=json.loads(raw);assert len(rows)==192
wins=[0,0,0];mul=0;smul=0
for d in rows:
 A=np.array(d['A'],dtype=np.int64);x=np.array(d['x'],dtype=np.int64);m,n=A.shape
 c=csr_matrix(A);truth=A@x;nnz=c.nnz;mul+=m*n;smul+=nnz
 assert np.array_equal(truth,d['dense']) and np.array_equal(c@x,d['sparse'])
 assert c.data.tolist()==d['csr']['data'] and c.indices.tolist()==d['csr']['col'] and c.indptr.tolist()==d['csr']['ptr']
 assert d['denseCount']=={'mul':m*n,'add':m*n} and d['sparseCount']=={'mul':nnz,'add':nnz}
 assert d['denseSlots']==m*n and d['csrSlots']==2*nnz+m+1
 z=d['denseSlots']-d['csrSlots'];wins[0 if z>0 else 1 if z<0 else 2]+=1
print('P365 192 actual matrices scipy CSR reconstruction+exact integer matvec, dense/sparse mul',mul,smul,'CSR slots fewer/more/tie',wins)
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width in [320,1440]:
  for z in [p,q]:
   pg=b.new_page(viewport={'width':width,'height':850},offline=True,accept_downloads=True);errs=[];remote=[];pg.on('pageerror',lambda e:errs.append(str(e)));pg.on('request',lambda r:remote.append(r.url) if r.url.startswith(('http:','https:')) else None);pg.goto((z/'index.html').as_uri())
   if z==p:
    for k in [0,40,99,216,227]:
     pg.locator('#sample').select_option(str(k));r=ds[k]
     assert ('接受' if r['truth'] else '拒绝') in pg.locator('#state').inner_text()
     for name in ['cs','lb']:
      assert ('#e9aa67' in pg.locator('#'+name).inner_html())==bool(r['truth'])
    with pg.expect_download() as dl:pg.locator('#download').click()
    assert Path(dl.value.path()).read_bytes()==(p/'evidence/experiment.csv').read_bytes()
   else:
    for k,v in [('m','64'),('n','1'),('p','0'),('seed','0')]:pg.locator('#'+k).fill(v)
    assert not pg.locator('#result').inner_text();pg.locator('#run').click();assert '非零 0 / 64' in pg.locator('#result').inner_text()
    pg.locator('#p').fill('1');pg.locator('#run').click();assert '逐项输出 一致' in pg.locator('#result').inner_text()
    pg.locator('#seed').fill('');pg.locator('#run').click();assert not pg.locator('#result').inner_text()
   assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth+1') and not errs and not remote;pg.close();print(z.name,width,'actual offline UI PASS')
 b.close()
for z in [p,q]:print(z.name,'SHA256',hashlib.sha256((z/'index.html').read_bytes()).hexdigest())
