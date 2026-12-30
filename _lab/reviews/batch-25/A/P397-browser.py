import sys,os
from pathlib import Path
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1])
with sync_playwright() as pw:
 browser=pw.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox','--disable-gpu','--renderer-process-limit=1'])
 for w in [320,1440]:
  ctx=browser.new_context(viewport={'width':w,'height':850},offline=True);pg=ctx.new_page();errors=[];net=[];pg.on('pageerror',lambda e:errors.append(str(e)));pg.on('request',lambda req:net.append(req.url) if req.url.startswith(('http:','https:')) else None)
  pg.goto((p/'index.html').as_uri(),timeout=120000)
  for L,R,prob,s in [(1,1,0,0),(80,80,1,4294967295),(80,1,1,0),(1,80,1,0),(80,80,0,0)]:
   for id,v in [('l',L),('r',R),('p',prob),('seed',s)]:pg.locator('#'+id).fill(str(v));assert not pg.locator('#result').inner_text()
   pg.locator('#run').click();n=min(L,R)if prob else 0
   assert pg.locator('#result').inner_text()==f'边 {L*R if prob else 0}；DFS匹配 {n}；HK匹配 {n}'
   assert pg.locator('#matches tr').count()==L+1 and f'大小 {n}；覆盖检查 通过'in pg.locator('#cover').inner_text()
   assert pg.evaluate('document.documentElement.scrollWidth')<=w
  pg.locator('#l').fill('');pg.locator('#run').click();assert '空' in pg.locator('#err').inner_text() and not pg.locator('#result').inner_text()
  assert not errors and not net;print('Chrome',w,'80×80 complete/empty, rectangle extremes, cover and all row counts, long output, stale/invalid/offline PASS')
  ctx.close()
 browser.close()
