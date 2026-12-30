from pathlib import Path
from playwright.sync_api import sync_playwright
import os,math,xml.etree.ElementTree as E
p=Path(__file__).parent
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width,name in [(1440,'desktop'),(320,'mobile')]:
  a=b.new_page(viewport={'width':width,'height':900},accept_downloads=True);err=[];req=[];a.on('pageerror',lambda e:err.append(str(e)));a.on('request',lambda r:req.append(r.url));a.goto((p/'index.html').as_uri());a.screenshot(path=str(p/'evidence'/f'{name}.png'),full_page=True)
  for btn,txt in [('through','直线'),('outside','圆')]:
   a.locator('#'+btn).click();assert txt in a.locator('#type').inner_text();a.locator('#fit').click()
   for t in [0,45,90,180,270]:
    a.locator('#angle').fill(str(t));assert '距离乘积' in a.locator('#metrics').inner_text();st=a.locator('#metrics .stat').all_inner_texts();vals=dict(x.split('\n',1) for x in st);assert math.isclose(float(vals['距离乘积']),9,abs_tol=1e-9);assert abs(float(vals['像方程残差']))<1e-8
  a.locator('#center').click();assert '无有限像' in a.locator('#status').inner_text();a.locator('#x').fill('0.25');a.locator('#R').fill('6');a.locator('#fit').click();assert '已计算' in a.locator('#status').inner_text()
  with a.expect_download() as dl:a.locator('#export').click()
  r=E.parse(dl.value.path()).getroot();assert r.attrib['viewBox']=='0 0 500 500'
  assert a.evaluate('document.documentElement.scrollWidth<=innerWidth') and not err and all(x.startswith('file:') for x in req);print(width,'PASS point/circle/line, reciprocal metrics, origin exception and fit, SVG parsed')
 b.close()
