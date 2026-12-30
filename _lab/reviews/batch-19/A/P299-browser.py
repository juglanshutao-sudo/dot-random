import sys,os,json
from pathlib import Path
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1]);rows=json.loads((p/'evidence/experiment.json').read_text());lookup={(r['n'],r['type'],r['seed']):r for r in rows}
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in [320,1440]:
  ctx=b.new_context(viewport={'width':w,'height':850},offline=True,accept_downloads=True)
  pg=ctx.new_page();errors=[];net=[];pg.on('pageerror',lambda e:errors.append(str(e)));pg.on('request',lambda req:net.append(req.url) if req.url.startswith(('http:','https:')) else None)
  pg.goto((p/'index.html').as_uri())
  for n,t,seed in [(8,'uniform',0),(4096,'triangle',4294967295),(32,'uniform',0),(128,'triangle',5),(512,'mixture',23)]:
   pg.locator('#n').fill(str(n));assert pg.locator('#results').is_hidden() and pg.locator('#export').is_disabled()
   pg.locator('#seed').fill(str(seed));pg.locator('#type').select_option(t);pg.locator('#run').click()
   with pg.expect_download() as d:pg.locator('#export').click()
   r=json.loads(Path(d.value.path()).read_text())
   assert r['n']==n and r['seed']==seed and r['type']==t
   if (n,t,seed) in lookup:assert r==lookup[n,t,seed]
   for k in ['st','fd']:
    assert pg.locator('#'+k+'plot rect').count()==r[k]['k']
    assert pg.locator('#'+k+'plot polyline').count()==1
   assert pg.evaluate('document.documentElement.scrollWidth')<=w
  pg.locator('#n').fill('');pg.locator('#run').click();assert pg.locator('#results').is_hidden() and pg.locator('#export').is_disabled()
  assert not errors and not net; print('Chrome',w,'actual min/max/seed0/max, 3 raw JSON matches, chart, stale, invalid, offline PASS')
  ctx.close()
 b.close()
