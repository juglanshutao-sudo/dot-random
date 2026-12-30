import sys,os,json
from pathlib import Path
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1])
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in [320,1440]:
  ctx=b.new_context(viewport={'width':w,'height':850},offline=True,accept_downloads=True)
  pg=ctx.new_page();errors=[];net=[];pg.on('pageerror',lambda e:errors.append(str(e)));pg.on('request',lambda req:net.append(req.url) if req.url.startswith(('http:','https:')) else None)
  pg.goto((p/'index.html').as_uri())
  for n,seed,k in [(1,0,'unique'),(200,4294967295,'skew'),(128,15,'uniform'),(200,0,'disjoint')]:
   pg.locator('#n').fill(str(n));assert pg.locator('#results').is_hidden() and pg.locator('#export').is_disabled()
   pg.locator('#seed').fill(str(seed));pg.locator('#kind').select_option(k);pg.locator('#run').click()
   with pg.expect_download() as d:pg.locator('#export').click()
   z=json.loads(Path(d.value.path()).read_text());assert z['n']==n and z['seed']==seed and z['kind']==k
   truth=[[i,j] for i,a in enumerate(z['a']) for j,b in enumerate(z['b']) if a==b]
   assert sorted(z['hash']['pairs'])==truth and sorted(z['merge']['pairs'])==truth
   assert '输出 '+str(len(truth))+' 对' in pg.locator('#status').inner_text()
   assert pg.evaluate('document.documentElement.scrollWidth')<=w
  pg.locator('#n').fill('');pg.locator('#run').click();assert pg.locator('#results').is_hidden() and pg.locator('#export').is_disabled()
  assert not errors and not net;print('Chrome',w,'4 actual exports incl max skew & long input, all index pairs, stale/invalid, offline PASS')
  ctx.close()
 b.close()
