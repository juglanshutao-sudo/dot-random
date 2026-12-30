from pathlib import Path
import os,json
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parent
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox']);pg=b.new_page(viewport={'width':1440,'height':950},accept_downloads=True);errs=[];req=[]
 pg.on('pageerror',lambda e:errs.append(str(e)));pg.on('request',lambda r:req.append(r.url));pg.goto((root/'index.html').as_uri())
 assert 'collision' in pg.locator('#issues').inner_text() and 'duplicate-table' in pg.locator('#issues').inner_text()
 pg.locator('#ini').click();assert 'duplicate-key' in pg.locator('#issues').inner_text() and 'duplicate-section' in pg.locator('#issues').inner_text()
 with pg.expect_download() as i:pg.locator('#export').click()
 r=json.loads(Path(i.value.path()).read_text());assert len(r['issues'])==2 and r['mode']=='ini'
 pg.locator('#toml').click();pg.locator('#source').fill('[a.b]\nx=1\n[a]\ny=2');assert pg.locator('#export').is_disabled();pg.locator('#run').click();assert '0 条提示' in pg.locator('#status').inner_text()
 pg.locator('#source').fill('x = [1,2]');pg.locator('#run').click();assert 'unsupported' in pg.locator('#issues').inner_text()
 pg.locator('#toml').click();pg.screenshot(path=str(root/'evidence/desktop.png'),full_page=True);pg.set_viewport_size({'width':320,'height':844});assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth');pg.screenshot(path=str(root/'evidence/mobile.png'),full_page=True)
 assert not errs and all(u.startswith(('file:','blob:','data:')) for u in req);print('PASS TOML collision/implicit table, INI duplicates/JSON, unsupported/stale, 1440/320 offline');b.close()
