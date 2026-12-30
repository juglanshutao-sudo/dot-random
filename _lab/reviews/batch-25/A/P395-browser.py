import json,sys,os
from pathlib import Path
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1])
def enc(v):
 def head(t,n):
  if n<24:return bytes([32*t+n])
  k=next(k for k in [1,2,4,8]if n<256**k);return bytes([32*t+{1:24,2:25,4:26,8:27}[k]])+n.to_bytes(k,'big')
 if v is None:return b'\xf6'
 if isinstance(v,bool):return b'\xf5'if v else b'\xf4'
 if isinstance(v,int):return head(0,v)if v>=0 else head(1,-v-1)
 if isinstance(v,str):x=v.encode();return head(3,len(x))+x
 if isinstance(v,list):return head(4,len(v))+b''.join(map(enc,v))
 return head(5,len(v))+b''.join(enc(k)+enc(x)for k,x in v.items())
with sync_playwright() as pw:
 browser=pw.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox','--disable-gpu','--renderer-process-limit=1'])
 for w in [320,1440]:
  ctx=browser.new_context(viewport={'width':w,'height':850},offline=True,accept_downloads=True);pg=ctx.new_page();errors=[];net=[];pg.on('pageerror',lambda e:errors.append(str(e)));pg.on('request',lambda req:net.append(req.url) if req.url.startswith(('http:','https:')) else None)
  pg.goto((p/'index.html').as_uri(),timeout=120000)
  for n,seed,profile in [(1,0,'numbers'),(256,4294967295,'text'),(256,0,'nested')]:
   for id,v in [('n',n),('seed',seed)]:pg.locator('#'+id).fill(str(v));assert pg.locator('#result').is_hidden() and pg.locator('#download').is_disabled()
   pg.locator('#profile').select_option(profile);pg.locator('#run').click()
   with pg.expect_download()as d:pg.locator('#download').click()
   r=json.loads(Path(d.value.path()).read_text());assert r['n']==n and r['seed']==seed and r['profile']==profile
   assert enc(r['data'])==bytes(r['bytes']) and len(r['bytes'])==r['cborBytes']
   assert len(json.dumps(r['data'],ensure_ascii=False,separators=(',',':')).encode())==r['jsonBytes']
   assert pg.evaluate('document.documentElement.scrollWidth')<=w
  pg.locator('#n').fill('');pg.locator('#run').click();assert pg.locator('#result').is_hidden() and pg.locator('#download').is_disabled()
  assert not errors and not net;print('Chrome',w,'3 actual max256/multilingual/seedmax exports byte exact, stale/invalid/offline PASS')
  ctx.close()
 browser.close()
