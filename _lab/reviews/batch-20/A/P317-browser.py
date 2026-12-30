import sys,os
from pathlib import Path
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1])
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in [320,1440]:
  ctx=b.new_context(viewport={'width':w,'height':850},offline=True)
  pg=ctx.new_page();errors=[];net=[];pg.on('pageerror',lambda e:errors.append(str(e)));pg.on('request',lambda req:net.append(req.url) if req.url.startswith(('http:','https:')) else None)
  pg.goto((p/'index.html').as_uri())
  for n,k,seed,t in [(1,0,0,'duplicate'),(2048,2047,4294967295,'sorted'),(512,0,1,'reverse')]:
   for id,v in [('n',n),('k',k),('seed',seed)]:
    pg.locator('#'+id).fill(str(v));assert not pg.locator('#result').inner_text()
   pg.locator('#type').select_option(t);pg.locator('#run').click()
   assert pg.locator('#table tr').count()==4
   for pol in ['first','random','median3']:
    pg.locator('#policy').select_option(pol)
    assert pg.locator('#trace tr').count()>1
    assert pg.evaluate('document.documentElement.scrollWidth')<=w
   text=pg.locator('#result').inner_text();assert text.split('统计值 ')[1].split('，')[0]==text.split('核对 ')[1]
  pg.locator('#k').fill('');pg.locator('#run').click();assert '空' in pg.locator('#err').inner_text() and not pg.locator('#trace').inner_html()
  assert not errors and not net;print('Chrome',w,'n1/n2048, extreme rank/seed, 3 traces, stale, invalid, offline PASS')
  ctx.close()
 b.close()
