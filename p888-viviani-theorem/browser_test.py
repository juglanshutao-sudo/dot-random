from playwright.sync_api import sync_playwright
from pathlib import Path
import os
root=Path(__file__).resolve().parent
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ.get('CHROME_BIN'),args=['--no-sandbox'])
 for w in (1440,320):
  p=b.new_page(viewport={'width':w,'height':900});errs=[];p.on('pageerror',lambda e:errs.append(str(e)));p.route('http**/*',lambda r:r.abort());p.goto((root/'index.html').as_uri())
  p.click('#outside');assert p.locator('#h').inner_text()==p.locator('#total').inner_text();assert float(p.locator('#absolute').inner_text())>float(p.locator('#total').inner_text())
  p.click('#center');assert p.locator('#h').inner_text()==p.locator('#absolute').inner_text();assert p.locator('#d0').inner_text()==p.locator('#d1').inner_text()==p.locator('#d2').inner_text()
  p.click('#vertex');assert p.locator('#d0').inner_text()=='0.000';assert p.locator('#d2').inner_text()=='0.000'
  p.click('#outside');p.screenshot(path=str(root/'evidence'/('desktop.png' if w==1440 else 'mobile.png')),full_page=True)
  p.click('#toggle');assert p.locator('#toggle').get_attribute('aria-pressed')=='false';p.click('#toggle')
  assert not errs,errs;assert p.evaluate('document.documentElement.scrollWidth<=innerWidth')
  print(w,'inside/outside/centroid/vertex and signed sum check, area toggle, width pass');p.close()
 b.close()
