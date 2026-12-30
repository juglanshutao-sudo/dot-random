import os
from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
  browser=p.chromium.launch(executable_path=os.environ.get('CHROME_BIN','/usr/bin/chromium'),args=['--no-sandbox'])
  for w,h in [(1440,900),(320,844)]:
    ctx=browser.new_context(offline=True,viewport={'width':w,'height':h})
    pg=ctx.new_page()
    errors=[]; external=[]
    pg.on('pageerror',lambda e: errors.append(str(e)))
    pg.on('request',lambda r: external.append(r.url) if not r.url.startswith('file:') else None)
    pg.goto(Path('index.html').resolve().as_uri())
    for id,value in [('N','8'),('initial','checker'),('tol',None),('cap','1')]:
      pg.locator('#reset').click()
      assert pg.locator('#result tr').count()==2
      if id=='cap': pg.locator('#cap').fill(value)
      elif id=='tol': pg.locator('#tol').select_option(index=0)
      else: pg.locator('#'+id).select_option(value)
      assert '待重算' in pg.locator('#status').inner_text()
      for x in ['result','trace','j','g']: assert pg.locator('#'+x).inner_html()==''
      pg.locator('#solve').click()
      assert pg.locator('#result tr').count()==2
      assert pg.locator('#trace polyline').count()==2
      assert pg.locator('#j rect').count()>0 and pg.locator('#g rect').count()>0
    assert not errors and not external
    assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth')
    ctx.close()
  print('PASS 4x2 actual parameter changes, stale cells/trace/heatmaps empty then regenerated; offline')
