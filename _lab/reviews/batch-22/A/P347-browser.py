import sys,os,json,gzip
from pathlib import Path
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1])
with sync_playwright() as pw:
 browser=pw.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in [320,1440]:
  ctx=browser.new_context(viewport={'width':w,'height':850},offline=True,accept_downloads=True);pg=ctx.new_page();errors=[];net=[];pg.on('pageerror',lambda e:errors.append(str(e)));pg.on('request',lambda req:net.append(req.url) if req.url.startswith(('http:','https:')) else None)
  pg.goto((p/'index.html').as_uri())
  for seed,n,kind in [(0,1,'repeat'),(4294967295,1024,'unique'),(1,1024,'nullheavy')]:
   for id,v in [('seed',seed),('n',n)]:pg.locator('#'+id).fill(str(v));assert pg.locator('#result').is_hidden() and pg.locator('#download').is_disabled()
   pg.locator('#kind').select_option(kind);pg.locator('#run').click();pg.locator('#result').wait_for(state='visible')
   with pg.expect_download() as d:pg.locator('#download').click()
   z=json.loads(Path(d.value.path()).read_text());assert z['seed']==seed and z['n']==n and z['kind']==kind
   data=z['data'];keys=['group','value','flag','note'];expect=[data,{k:[q[k]for q in data]for k in keys}]
   for k,a in zip(['row','column'],expect):
    raw=json.dumps(a,ensure_ascii=False,separators=(',',':')).encode();b=bytes(z[k]['compressed']);assert gzip.decompress(b)==raw and len(b)==z[k]['gzip'] and len(raw)==z[k]['raw']
   assert pg.evaluate('document.documentElement.scrollWidth')<=w
  # race: start large compression and edit immediately; stale ticket must discard results.
  pg.locator('#n').fill('1024');pg.locator('#run').click();pg.locator('#seed').fill('2');pg.wait_for_timeout(200)
  assert pg.locator('#result').is_hidden() and pg.locator('#download').is_disabled()
  pg.locator('#n').fill('');pg.locator('#run').click();assert pg.locator('#result').is_hidden() and pg.locator('#download').is_disabled()
  assert not errors and not net;print('Chrome',w,'3 actual gzip exports decoded independently, UTF8 bytes and 1024 Unicode/maxseed, stale race/invalid/offline PASS')
  ctx.close()
 browser.close()
