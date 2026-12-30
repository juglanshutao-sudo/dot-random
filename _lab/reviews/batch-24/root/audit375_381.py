from pathlib import Path
import numpy as np
from numpy.polynomial import Polynomial as P
import json,gzip,hashlib,os
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parents[4]
p=next(root.glob('p375-*'));q=next(root.glob('p381-*'))
ds=json.loads((p/'evidence/raw.json').read_text());assert len(ds)==36
maxd=0;gap=0;wins=[0,0,0]
for d in ds:
 a,b,c,e=np.array(d['p'],float);v=np.array(d['q']);co=[a-v,3*(b-a),3*(a-2*b+c),-a+3*b-3*c+e]
 x=P([z[0] for z in co]);y=P([z[1] for z in co]);dist=x*x+y*y;der=dist.deriv()
 roots=[t.real for t in der.roots() if abs(t.imag)<1e-7 and 0<t.real<1];candidates=[0,1]+roots
 # evaluate Bernstein directly (avoids cancellation in squared polynomial at near-zero)
 def coord(t):return (1-t)**3*a+3*t*(1-t)**2*b+3*t*t*(1-t)*c+t**3*e
 def dis(t):return np.linalg.norm(coord(t)-v)
 truth=min(dis(t) for t in candidates);maxd=max(maxd,abs(truth-d['truth']['d']));assert abs(truth-d['truth']['d'])<1e-8
 for m in ['uniform','bounded']:assert abs(dis(d[m]['t'])-d[m]['d'])<1e-10
 assert abs(min(dis(t/64) for t in range(65))-d['uniform']['d'])<1e-10
 z=d['bounded'];assert z['d']+1e-8>=truth and z['d']-truth<=z['gap']+1e-8
 if z['converged']:assert z['gap']<=1e-4+1e-12
 gap=max(gap,z['gap'])
 dif=z['d']-d['uniform']['d'];wins[0 if dif<-1e-12 else 1 if dif>1e-12 else 2]+=1
print('P375 all36 independent polynomial derivative root candidates, max oracle delta',maxd,'max bound gap',gap,'bounded lower/higher/tie distances',wins)
raw=gzip.decompress((q/'evidence/experiment.json.gz').read_bytes());assert hashlib.sha256(raw).hexdigest() in (q/'evidence/experiment.sha256').read_text();rows=json.loads(raw);assert len(rows)==162
wins=[0,0,0];total=0;counts=0
for d in rows:
 n=d['n'];g=np.array(d['g'],dtype=np.int64).reshape(n,n);S=np.pad(g.cumsum(0).cumsum(1),((1,0),(1,0)))
 assert np.array_equal(S,d['S']);assert len(d['qs'])==len(d['results'])==d['q']
 ops=0
 for (x,y,x1,y1),r in zip(d['qs'],d['results']):
  area=(x1-x)*(y1-y);s=int(g[y:y1,x:x1].sum());assert r['rect']==[x,y,x1,y1] and r['area']==area and r['sum']==r['direct']==s and s==S[y1,x1]-S[y1,x]-S[y,x1]+S[y,x]
  ops+=area
 assert d['buildOps']==2*n*n and d['queryOps']==3*d['q'] and d['directOps']==ops
 diff=ops-d['buildOps']-d['queryOps'];wins[0 if diff>0 else 1 if diff<0 else 2]+=1;total+=d['q'];counts+=ops
print('P381 162 cases',total,'queries',counts,'direct additions; numpy prefix and slices exact; integral total lower/higher/tie',wins)
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width in [320,1440]:
  for z in [p,q]:
   pg=b.new_page(viewport={'width':width,'height':850},offline=True,accept_downloads=True);err=[];req=[];pg.on('pageerror',lambda e:err.append(str(e)));pg.on('request',lambda r:req.append(r.url) if r.url.startswith(('http:','https:')) else None);pg.goto((z/'index.html').as_uri())
   if z==p:
    for i in [0,8,17,35]:
     pg.locator('#sample').select_option(str(i));d=ds[i]
     assert ('达到距离间隙' if d['bounded']['converged'] else '未收敛') in pg.locator('#info').inner_text()
     assert pg.locator('#bounded path').count()==2 and pg.locator('#uniform path').count()==2
    with pg.expect_download() as dl:pg.locator('#download').click()
    assert Path(dl.value.path()).read_bytes()==(p/'evidence/experiment.csv').read_bytes()
   else:
    for k,v in [('w','64'),('h','1'),('q','0'),('seed','0')]:pg.locator('#'+k).fill(v)
    assert not pg.locator('#result').inner_text();pg.locator('#run').click();assert '查询 0' in pg.locator('#result').inner_text() and '直接 0' in pg.locator('#result').inner_text()
    pg.locator('#q').fill('200');pg.locator('#run').click();assert '逐项 一致' in pg.locator('#result').inner_text()
    pg.locator('#seed').fill('');pg.locator('#run').click();assert not pg.locator('#result').inner_text()
   assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth+1') and not err and not req;pg.close();print(z.name,width,'offline UI PASS')
 b.close()
for z in [p,q]:print(z.name,'SHA',hashlib.sha256((z/'index.html').read_bytes()).hexdigest())
