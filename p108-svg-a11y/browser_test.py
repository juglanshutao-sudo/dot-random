from pathlib import Path
import os,json
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parent
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox']);pg=b.new_page(viewport={'width':1280,'height':900},accept_downloads=True);errs=[];req=[]
 pg.on('pageerror',lambda e:errs.append(str(e)));pg.on('request',lambda r:req.append(r.url));pg.goto((root/'index.html').as_uri())
 assert '0 条提示' in pg.locator('#status').inner_text();assert '原创几何图' in pg.locator('#summary').inner_text();assert pg.locator('svg').count()==0
 pg.locator('#bad').click();assert 'duplicate-id' in pg.locator('#issues').inner_text() and 'missing-ref' in pg.locator('#issues').inner_text()
 with pg.expect_download() as i:pg.locator('#export').click()
 assert any(x['code']=='external-ref' for x in json.loads(Path(i.value.path()).read_text())['issues'])
 pg.locator('#svg').fill('<svg xmlns="http://www.w3.org/2000/svg" onload="window.__dotSvgExecuted=1"><script>window.__dotSvgExecuted=2</script><image href="https://example.invalid/evil"/></svg>');pg.locator('#run').click();assert 'active-markup' in pg.locator('#issues').inner_text();assert pg.locator('svg').count()==0 and pg.evaluate('window.__dotSvgExecuted===undefined')
 pg.locator('#svg').fill('<!DOCTYPE svg><svg/>');pg.locator('#run').click();assert pg.locator('#export').is_disabled()
 pg.locator('#reset').click();pg.screenshot(path=str(root/'evidence/desktop.png'),full_page=True);pg.set_viewport_size({'width':390,'height':844});assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth');pg.screenshot(path=str(root/'evidence/mobile.png'),full_page=True)
 assert not errs and all(u.startswith(('file:','blob:','data:')) for u in req);print('PASS name/reference/duplicates/JSON/inert script and external href/doctype rejection/mobile/offline');b.close()
