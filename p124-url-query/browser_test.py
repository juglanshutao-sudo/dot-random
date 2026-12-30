from pathlib import Path
import os,json
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parent
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox']);pg=b.new_page(viewport={'width':1280,'height':900},accept_downloads=True);errs=[];req=[]
 pg.on('pageerror',lambda e:errs.append(str(e)));pg.on('request',lambda r:req.append(r.url));pg.goto((root/'index.html').as_uri())
 assert 'https://example.com/docs?' in pg.locator('#parts').inner_text()
 assert '"hello+world"' in pg.locator('#rfc').inner_text() and '"hello world"' in pg.locator('#form').inner_text()
 assert 'bare&empty=' in pg.locator('#rfcEncoded').inner_text() and 'bare=&empty=' in pg.locator('#formEncoded').inner_text()
 with pg.expect_download() as i:pg.locator('#export').click()
 d=json.loads(Path(i.value.path()).read_text());assert d['query']['form'][1]['value']=='hello+world'
 pg.locator('#querySample').click();assert pg.locator('#rfc tr').count()==7 and pg.locator('#form tr').count()==5
 pg.locator('#bad').click();assert 'UTF-8' in pg.locator('#status').inner_text() and pg.locator('#export').is_disabled()
 pg.locator('#reset').click();pg.screenshot(path=str(root/'evidence/desktop.png'),full_page=True);pg.set_viewport_size({'width':390,'height':844});assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth');pg.screenshot(path=str(root/'evidence/mobile.png'),full_page=True)
 assert not errs and all(u.startswith(('file:','blob:','data:')) for u in req);print('PASS normalization/plus/duplicates/bare/empty/UTF8 error, JSON, mobile/offline/no navigation');b.close()
