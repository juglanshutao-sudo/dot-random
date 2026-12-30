from pathlib import Path
import os,csv,itertools
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parent
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox']);pg=b.new_page(viewport={'width':1280,'height':900},accept_downloads=True);errs=[];req=[]
 pg.on('pageerror',lambda e:errs.append(str(e)));pg.on('request',lambda r:req.append(r.url));pg.goto((root/'index.html').as_uri())
 assert '100.00%' in pg.locator('#summary').inner_text()
 with pg.expect_download() as i:pg.locator('#export').click()
 rows=list(csv.reader(Path(i.value.path()).read_text().splitlines()))[1:];assert len(rows)<36
 for a,bidx in itertools.combinations(range(4),2):
  assert len({(r[a],r[bidx]) for r in rows})==[3,2,2,3][a]*[3,2,2,3][bidx]
 pg.locator('#fixture').fill('|'.join(rows[0]));assert pg.locator('#export').is_disabled();pg.locator('#check').click();assert pg.locator('#missing tr').count()>0
 pg.locator('#params').fill('x:a,a\ny:b,c');pg.locator('#generate').click();assert '非法' in pg.locator('#status').inner_text()
 pg.locator('#reset').click();pg.screenshot(path=str(root/'evidence/desktop.png'),full_page=True);pg.set_viewport_size({'width':390,'height':844});assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth');pg.screenshot(path=str(root/'evidence/mobile.png'),full_page=True)
 assert not errs and all(u.startswith(('file:','blob:','data:')) for u in req);print('PASS complete pairwise via Python set oracle, CSV, partial missing, invalid/stale, mobile/offline');b.close()
