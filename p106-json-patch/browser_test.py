from pathlib import Path
import os,json
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parent
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox']);pg=b.new_page(viewport={'width':1280,'height':900},accept_downloads=True);errs=[];req=[]
 pg.on('pageerror',lambda e:errs.append(str(e)));pg.on('request',lambda r:req.append(r.url));pg.goto((root/'index.html').as_uri())
 assert json.loads(pg.locator('#out').inner_text())=={'items':[1,2,3],'meta':{'a/b':'新值'}}
 pg.locator('#pointer').fill('/meta/a~1b');pg.locator('#read').click();assert '旧值' in pg.locator('#pointerResult').inner_text()
 with pg.expect_download() as i:pg.locator('#export').click()
 assert json.loads(Path(i.value.path()).read_text())['items']==[1,2,3]
 pg.locator('#bad').click();assert '第 2 步失败' in pg.locator('#status').inner_text();assert pg.locator('#out').inner_text()=='' and pg.locator('#export').is_disabled()
 assert json.loads(pg.locator('#doc').input_value())['items']==[1,2]
 pg.locator('#patch').fill('[{"op":"move","path":"/items/1","from":"/items/0"}]');pg.locator('#apply').click();assert '仅支持' in pg.locator('#status').inner_text()
 pg.locator('#reset').click();pg.screenshot(path=str(root/'evidence/desktop.png'),full_page=True);pg.set_viewport_size({'width':390,'height':844});assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth');pg.screenshot(path=str(root/'evidence/mobile.png'),full_page=True)
 assert not errs and all(u.startswith(('file:','blob:','data:')) for u in req);print('PASS escaped pointer, patch, atomic failure, export, unsupported, mobile/offline');b.close()
