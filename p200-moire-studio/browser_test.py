from pathlib import Path
from playwright.sync_api import sync_playwright
import os,math,xml.etree.ElementTree as E
p=Path(__file__).parent
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width,name in [(1440,'desktop'),(320,'mobile')]:
  a=b.new_page(viewport={'width':width,'height':900},accept_downloads=True);err=[];req=[];a.on('pageerror',lambda e:err.append(str(e)));a.on('request',lambda r:req.append(r.url));a.goto((p/'index.html').as_uri());a.screenshot(path=str(p/'evidence'/f'{name}.png'),full_page=True)
  a.locator('#pitch').click();assert math.isclose(float(a.locator('#period').inner_text()),180,rel_tol=1e-5)
  a.locator('#rotate').click();assert math.isclose(float(a.locator('#period').inner_text()),18/(2*math.sin(math.radians(2.5))),rel_tol=5e-5)
  a.locator('#equal').click();assert a.locator('#period').inner_text()=='∞'
  a.locator('#mode').select_option('beat');assert '无有限拍频' in a.locator('#plot').text_content()
  a.locator('#t').fill('-10');assert a.locator('#plot line.guide').count()>0
  a.locator('#mode').select_option('both');assert a.locator('#plot rect.layer-a').count()==1 and a.locator('#plot rect.layer-b').count()==1
  with a.expect_download() as dl:a.locator('#export').click()
  r=E.parse(dl.value.path()).getroot();assert r.attrib['viewBox']=='0 0 600 600';assert len(r.findall('{http://www.w3.org/2000/svg}line'))>0
  assert a.evaluate('document.documentElement.scrollWidth<=innerWidth') and not err and all(x.startswith('file:') for x in req);print(width,'PASS aligned pitch and rotation formula, zero, modes, SVG parse offline')
 b.close()
