from playwright.sync_api import sync_playwright
from pathlib import Path
import os,json
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ.get('CHROME_BIN','/usr/bin/chromium'),args=['--no-sandbox'])
 for w,h,name in [(1280,900,'desktop'),(390,844,'mobile')]:
  p=b.new_page(viewport={'width':w,'height':h},accept_downloads=True,offline=True);errs=[];p.on('pageerror',lambda e:errs.append(str(e)))
  p.goto(Path('index.html').resolve().as_uri());assert 'A → B → D' in p.locator('#path').inner_text()
  with p.expect_download() as d:p.locator('#save').click()
  x=json.loads(Path(d.value.path()).read_text());assert x['duration']==9 and x['path']==['A','B','D']
  p.locator('#tasks').fill('A,1\nB,2,A');assert p.locator('#save').is_disabled() and not p.locator('#table tr').count()
  p.locator('#run').click();assert 'A → B' in p.locator('#path').inner_text()
  p.locator('#cycle').click();assert '检测到' in p.locator('#error').inner_text() and 'A → B → C → A' in p.locator('#diagnosis').inner_text()
  assert p.locator('#save').is_disabled()
  p.locator('#tasks').fill('A,1,Unknown');p.locator('#run').click();assert '不存在' in p.locator('#error').inner_text()
  p.locator('#sample').click();assert p.locator('#save').is_enabled()
  assert p.evaluate('document.documentElement.scrollWidth <= innerWidth+1') and not errs
  p.screenshot(path='evidence/'+name+'.png',full_page=True);p.close();print(name,'PASS')
 b.close()
