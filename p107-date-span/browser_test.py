from pathlib import Path
import os,datetime
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parent
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox']);pg=b.new_page(viewport={'width':1280,'height':950});errs=[];req=[]
 pg.on('pageerror',lambda e:errs.append(str(e)));pg.on('request',lambda r:req.append(r.url));pg.goto((root/'index.html').as_uri())
 assert [x for x in pg.locator('#stats b').all_inner_texts()]==['2','2','3','1','1']
 pg.locator('#shift').click();assert '2000-03-01' in pg.locator('#shiftStatus').inner_text()
 pg.locator('#swap').click();assert pg.locator('#stats b').first.inner_text()=='-2'
 pg.locator('#century').click();assert pg.locator('#stats b').first.inner_text()=='1'
 for x,y in [('0001-01-01','9999-12-31'),('1980-01-01','2027-01-01')]:
  pg.locator('#start').fill(x);pg.locator('#end').fill(y);pg.locator('#run').click()
  assert int(pg.locator('#stats b').first.inner_text())==(datetime.date.fromisoformat(y)-datetime.date.fromisoformat(x)).days
 pg.locator('#start').fill('1900-02-29');pg.locator('#run').click();assert '无效' in pg.locator('#status').inner_text()
 pg.locator('#start').fill('2000-02-28');pg.locator('#end').fill('2000-03-01');pg.locator('#run').click();pg.screenshot(path=str(root/'evidence/desktop.png'),full_page=True);pg.set_viewport_size({'width':390,'height':844});assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth');pg.screenshot(path=str(root/'evidence/mobile.png'),full_page=True)
 assert not errs and all(u.startswith(('file:','blob:','data:')) for u in req);print('PASS endpoints, leap, offset, centuries, Python ordinal oracle, invalid, mobile/offline');b.close()
