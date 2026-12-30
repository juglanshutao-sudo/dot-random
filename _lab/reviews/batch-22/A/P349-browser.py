import sys,os
from pathlib import Path
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1])
with sync_playwright() as pw:
 browser=pw.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in [320,1440]:
  ctx=browser.new_context(viewport={'width':w,'height':850},offline=True);pg=ctx.new_page();errors=[];net=[];pg.on('pageerror',lambda e:errors.append(str(e)));pg.on('request',lambda req:net.append(req.url) if req.url.startswith(('http:','https:')) else None)
  pg.goto((p/'index.html').as_uri())
  for x,y,prob,seed,expect in [(1,1,1,0,0),(70,70,0,4294967295,138),(70,1,0,0,69),(70,70,1,1,None)]:
   for id,v in [('w',x),('h',y),('p',prob),('seed',seed)]:
    pg.locator('#'+id).fill(str(v));assert not pg.locator('#result').inner_text()
   pg.locator('#run').click();d=str(expect) if expect is not None else '不可达'
   assert pg.locator('#result').inner_text()==f'单向 {d}；双向 {d}'
   assert pg.locator('#plot rect').count()==x*y
   if expect is not None and expect>0:assert pg.locator('#plot rect[fill="#4ca783"]').count()==expect-1
   else:assert not pg.locator('#plot rect[fill="#4ca783"]').count()
   assert pg.evaluate('document.documentElement.scrollWidth')<=w
  pg.locator('#w').fill('');pg.locator('#run').click();assert '空' in pg.locator('#err').inner_text() and not pg.locator('#plot').inner_html()
  assert not errors and not net;print('Chrome',w,'1×1, 70×70/70×1, seedmax, p0/1, path counts and unreachable, stale/invalid/offline PASS')
  ctx.close()
 browser.close()
