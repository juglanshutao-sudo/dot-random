from pathlib import Path
import json, gzip,base64,hashlib,os
from playwright.sync_api import sync_playwright
p=next(Path(__file__).resolve().parents[4].glob('p347-*'))
raw=gzip.decompress((p/'evidence/experiment.json.gz').read_bytes());assert hashlib.sha256(raw).hexdigest() in (p/'evidence/experiment-original.sha256').read_text()
ds=json.loads(raw);assert len(ds)==108
keys=['group','value','flag','note']
def gen(seed,n,kind):
 s=seed
 def rng():
  nonlocal s;s=(1664525*s+1013904223)%2**32;return s
 out=[]
 for i in range(n):
  a,b,c,d=[rng() for _ in range(4)]
  z=dict(group='组'+format(a,'x')+'-'+str(i) if kind=='unique' else '组'+str(a*4//2**32),value=None if kind=='nullheavy' and b/2**32<.8 else b*100000000//2**32 if kind=='unique' else b*10//2**32,flag=c<2**31,note=None if kind=='nullheavy' and d/2**32<.8 else '记录'+format(d,'x')+'🙂' if kind=='unique' else '重复'+str(d*3//2**32))
  out.append(z)
 return out
enc=lambda z:json.dumps(z,ensure_ascii=False,separators=(',',':')).encode()
def confirm(r,stored=True):
 truth=gen(r['seed'],r['n'],r['kind']);assert truth==r['data']
 cols={k:[x[k] for x in truth] for k in keys}
 for mode,ref in [('row',truth),('column',cols)]:
  z=r[mode];c=base64.b64decode(z['base64'],validate=True) if stored else bytes(z['compressed']);a=gzip.decompress(c)
  assert a==enc(ref) and len(a)==z['raw'] and len(c)==z['gzip']
  if mode=='column':assert [dict(zip(keys,v)) for v in zip(*(json.loads(a)[k] for k in keys))]==truth
 if not stored:assert r['encoded']['row'].encode()==enc(truth) and r['encoded']['column'].encode()==enc(cols)
 return r['row']['gzip']-r['column']['gzip']
win=[0,0,0];n=0
for r in ds:
 d=confirm(r);win[0 if d>0 else 1 if d<0 else 2]+=1;n+=r['n'];assert r['column']['raw']<r['row']['raw']
print('108 same-table comparisons,',n,'rows, 216 actual gzip streams exact UTF8 decode, independent seed generation/inverse; column/row/tie',win)
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width in [320,1440]:
  q=b.new_page(offline=True,accept_downloads=True,viewport={'width':width,'height':850});errors=[];req=[];q.on('pageerror',lambda e:errors.append(str(e)));q.on('request',lambda r:req.append(r.url) if r.url.startswith(('http:','https:')) else None);q.goto((p/'index.html').as_uri());q.locator('#result').wait_for(state='visible')
  q.locator('#kind').select_option('nullheavy');q.locator('#n').fill('1024');q.locator('#seed').fill('4294967295');assert q.locator('#result').is_hidden();q.locator('#run').click();q.locator('#result').wait_for(state='visible')
  with q.expect_download() as dl:q.locator('#download').click()
  r=json.loads(dl.value.path().read_text());assert r['n']==1024 and r['seed']==4294967295;confirm(r,False)
  q.locator('#run').click();q.locator('#seed').fill('');q.wait_for_timeout(200);assert q.locator('#result').is_hidden() and q.locator('#download').is_disabled();q.locator('#run').click();assert q.locator('#result').is_hidden() and q.locator('#download').is_disabled()
  assert q.evaluate('document.documentElement.scrollWidth<=innerWidth+1') and not errors and not req;q.close();print(width,'actual offline max/null/uint32/export/stale async PASS')
 b.close()
print('SHA256',hashlib.sha256((p/'index.html').read_bytes()).hexdigest())
