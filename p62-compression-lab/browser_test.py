from playwright.sync_api import sync_playwright
from pathlib import Path
import os,json
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ.get('CHROME_BIN','/usr/bin/chromium'),args=['--no-sandbox'])
 for w,h,name in [(1280,900,'desktop'),(390,844,'mobile')]:
  p=b.new_page(viewport={'width':w,'height':h},accept_downloads=True,offline=True);errs=[];p.on('pageerror',lambda e:errs.append(str(e)))
  p.goto(Path('index.html').resolve().as_uri());assert '72组，72组' in p.locator('#expStatus').inner_text()
  raw='编码!\x00😀AAAAAA'.encode()
  p.locator('#rawFile').set_input_files({'name':'input.bin','mimeType':'application/octet-stream','buffer':raw})
  p.locator('#verify').wait_for(state='visible');assert '逐字节一致' in p.locator('#verify').inner_text()
  for t in ['rle','huf']:
   with p.expect_download() as d:p.locator('#'+t).click()
   enc=Path(d.value.path()).read_bytes()
   p.locator('#decodeFile').set_input_files({'name':'encoded.bin','mimeType':'application/octet-stream','buffer':enc})
   p.wait_for_function("!document.getElementById('saveDecoded').disabled")
   with p.expect_download() as q:p.locator('#saveDecoded').click()
   assert Path(q.value.path()).read_bytes()==raw
  p.locator('#decodeFile').set_input_files({'name':'bad.bin','mimeType':'application/octet-stream','buffer':b'bad'})
  p.wait_for_function("document.getElementById('decStatus').innerText.includes('非法')");assert p.locator('#saveDecoded').is_disabled()
  p.locator('#text').fill('abc');assert p.locator('#rle').is_disabled();p.locator('#textRun').click();assert '逐字节' in p.locator('#verify').inner_text()
  p.locator('#gen').click()
  with p.expect_download() as d:p.locator('#export').click()
  assert json.loads(Path(d.value.path()).read_text())==json.loads(Path('evidence/experiment.json').read_text())
  assert p.evaluate('document.documentElement.scrollWidth <= innerWidth+1') and not errs
  p.screenshot(path='evidence/'+name+'.png',full_page=True);p.close();print(name,'PASS')
 b.close()
