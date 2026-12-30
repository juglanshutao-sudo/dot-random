from pathlib import Path
from playwright.sync_api import sync_playwright
import os,math,xml.etree.ElementTree as E
p=Path(__file__).parent
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width,name in [(1440,'desktop'),(320,'mobile')]:
  a=b.new_page(viewport={'width':width,'height':900},accept_downloads=True);err=[];req=[];a.on('pageerror',lambda e:err.append(str(e)));a.on('request',lambda r:req.append(r.url));a.goto((p/'index.html').as_uri());a.screenshot(path=str(p/'evidence'/f'{name}.png'),full_page=True)
  for btn,e in [('ellipse',.65),('parabola',1),('hyperbola',1.5)]:
   a.locator('#'+btn).click()
   for branch in ([0] if e==1 else [0,1]):
    a.locator('#branch').select_option(str(branch));a.locator('#frac').fill('0.6');assert math.isclose(float(a.locator('[data-k=ratio]').inner_text()),e,rel_tol=1e-6);assert abs(float(a.locator('[data-k=residual]').inner_text()))<1e-8
  a.locator('#e').fill('0.95');a.locator('#branch').select_option('1');a.locator('#fit').click();a.locator('#frac').fill('0');assert math.isclose(float(a.locator('[data-k=ratio]').inner_text()),.95,rel_tol=1e-6)
  with a.expect_download() as dl:a.locator('#export').click()
  r=E.parse(dl.value.path()).getroot();assert len(r.findall('.//{http://www.w3.org/2000/svg}polyline'))==2
  assert a.evaluate('document.documentElement.scrollWidth<=innerWidth') and not err and all(x.startswith('file:') for x in req);print(width,'PASS three conics, both branches, distance ratio, zoom, SVG export offline')
 b.close()
