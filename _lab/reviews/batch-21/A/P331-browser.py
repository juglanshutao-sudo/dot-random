import sys,os,json
from pathlib import Path
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1])
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in [320,1440]:
  ctx=b.new_context(viewport={'width':w,'height':850},offline=True,accept_downloads=True);pg=ctx.new_page();errors=[];net=[];pg.on('pageerror',lambda e:errors.append(str(e)));pg.on('request',lambda req:net.append(req.url) if req.url.startswith(('http:','https:')) else None)
  pg.goto((p/'index.html').as_uri())
  for seed,k,n,kind in [(0,1,1,'uneven'),(4294967295,16,100,'ties'),(0,16,100,'disjoint'),(3,5,64,'interleaved')]:
   for id,v in [('seed',seed),('k',k),('n',n)]:
    pg.locator('#'+id).fill(str(v));assert pg.locator('#result').is_hidden() and pg.locator('#download').is_disabled()
   pg.locator('#kind').select_option(kind);pg.locator('#run').click()
   with pg.expect_download() as d:pg.locator('#download').click()
   z=json.loads(Path(d.value.path()).read_text());assert z['seed']==seed and z['n']==n and z['k']==k and z['kind']==kind
   expect=sorted([t,i,j]for i,s in enumerate(z['shards'])for j,t in enumerate(s))
   assert z['heap']['out']==expect and z['pair']['out']==expect
   assert pg.evaluate('document.documentElement.scrollWidth')<=w
  pg.locator('#n').fill('');pg.locator('#run').click();assert pg.locator('#result').is_hidden() and pg.locator('#download').is_disabled()
  assert not errors and not net;print('Chrome',w,'4 actual complete outputs; k16*n100/long/ties/seedmax, stale/invalid/offline PASS')
  ctx.close()
 b.close()
