from pathlib import Path
import os
from playwright.sync_api import sync_playwright
r=Path(__file__).resolve().parent
(r/'evidence').mkdir(exist_ok=True)
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w,name in [(1440,'desktop'),(320,'mobile')]:
  pg=b.new_page(viewport={'width':w,'height':900})
  err=[];req=[]
  pg.on('pageerror',lambda x:err.append(str(x)))
  pg.on('request',lambda x:req.append(x.url))
  pg.context.set_offline(True)
  pg.goto((r/'index.html').as_uri())
  assert pg.locator('#H').inner_text()=='75.00'
  assert pg.locator('#reaction').inner_text()=='30.00'
  before=pg.locator('#cable').inner_html()
  pg.locator('#cut').fill('0.5')
  assert pg.locator('#tension').inner_text()=='75.00' and pg.locator('#angle').inner_text()=='0.0°'
  assert pg.locator('#cable').inner_html()!=before
  pg.locator('#sag').fill('1.5')
  assert pg.locator('#H').inner_text()=='150.00'
  pg.locator('#reset').click();assert pg.locator('#H').inner_text()=='75.00'
  assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth')
  assert pg.locator('svg text').evaluate_all('(xs)=>xs.every(x=>{let b=x.getBBox(),v=x.ownerSVGElement.viewBox.baseVal;return b.x>=v.x-1&&b.x+b.width<=v.x+v.width+1&&b.y>=v.y-1&&b.y+b.height<=v.y+v.height+1})')
  pg.screenshot(path=str(r/f'evidence/{name}.png'),full_page=True)
  assert not err,err
  assert all(x.startswith('file:') for x in req),req
  pg.close()
 b.close()
 print('PASS actual offline 1440/320; input/presets, results, SVG text bounds, no external requests')
