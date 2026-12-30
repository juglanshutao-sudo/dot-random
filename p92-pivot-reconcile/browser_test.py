from pathlib import Path
import os,csv,decimal
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parent
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox']);pg=b.new_page(viewport={'width':1280,'height':900},accept_downloads=True);errs=[];req=[]
 pg.on('pageerror',lambda e:errs.append(str(e)));pg.on('request',lambda r:req.append(r.url));pg.goto((root/'index.html').as_uri())
 assert '核对通过' in pg.locator('#status').inner_text() and pg.locator('#stats b').nth(1).inner_text()=='4.8'
 with pg.expect_download() as i:pg.locator('#export').click()
 data=list(csv.DictReader(Path(i.value.path()).read_text().splitlines()));D=decimal.Decimal
 for scope in ['cell','row_total','col_total','grand']:assert sum(D(r['sum'] or '0') for r in data if r['scope']==scope)==D('4.8')
 pg.locator('#group').select_option('drop');assert pg.locator('#export').is_disabled();pg.locator('#run').click();assert pg.locator('#stats b').nth(1).inner_text()=='5.8'
 pg.locator('#value').select_option('zero');pg.locator('#run').click();assert pg.locator('#stats b').nth(2).inner_text()=='5'
 pg.locator('#tsv').fill('a\tb\tv\nx\ty\t1e3');pg.locator('#run').click();assert '十进制' in pg.locator('#status').inner_text()
 pg.locator('#reset').click();pg.screenshot(path=str(root/'evidence/desktop.png'),full_page=True);pg.set_viewport_size({'width':390,'height':844});assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth');pg.screenshot(path=str(root/'evidence/mobile.png'),full_page=True)
 assert not errs and all(u.startswith(('file:','blob:','data:')) for u in req);print('PASS exact totals via Python Decimal independent sum, missing policies, invalid/stale, mobile/offline');b.close()
