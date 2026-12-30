import sys,os,math,xml.etree.ElementTree as ET
from pathlib import Path
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1]);ns='{http://www.w3.org/2000/svg}'
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in (320,1440):
  page=b.new_page(viewport={'width':w,'height':900},offline=True,accept_downloads=True);err=[];net=[];page.on('pageerror',lambda e:err.append(str(e)));page.on('request',lambda r:net.append(r.url) if r.url.startswith(('http:','https:')) else None);page.goto((p/'index.html').resolve().as_uri())
  for btn,typ in [('through','圆 → 直线'),('outside','圆 → 圆'),('center','点 → 点')]:
   page.click('#'+btn);assert page.locator('#type').inner_text()==typ;R=float(page.locator('#R').input_value())
   if btn=='center':assert '无有限像' in page.locator('#status').inner_text()
   else:
    page.click('#fit');z=float(page.locator('#zoom').input_value());c=[float(page.locator('#'+id).input_value()) for id in ['x','y']];r=float(page.locator('#r').input_value());D=sum(a*a for a in c)-r*r
    stat={s:float(x) for s,x in [q.split('\n') for q in page.locator('#metrics .stat').all_inner_texts()]}
    assert abs(stat['距离乘积']-R**2)<1e-4 and abs(stat['复反演误差'])<1e-8 and abs(stat['像方程残差'])<1e-8
    if D:assert abs(stat['像圆半径']-abs(r*R**2/D))<1e-5
    else:assert abs(stat['直线常数']-R**2/2)<1e-5
   with page.expect_download() as d:page.click('#export')
   tree=ET.parse(d.value.path()).getroot();assert tree.get('viewBox')=='0 0 500 500'
   assert tree.find('.//'+ns+'clipPath/'+ns+'rect').get('width')=='460'
   for el in tree.iter():
    for k,v in el.attrib.items():
     if k in ['x','y','cx','cy','x1','y1','x2','y2','r','width','height']:assert math.isfinite(float(v))
   assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
  # Closest positive point at UI step .25 and max radius: image distance 144.
  page.click('#center');page.locator('#x').focus();page.keyboard.press('ArrowRight');page.locator('#R').focus();page.keyboard.press('End');assert '像超出' in page.locator('#status').inner_text() or float(page.locator('#zoom').input_value())>=144
  page.click('#fit');assert float(page.locator('#zoom').input_value())>=150
  assert not err and not net and page.evaluate('document.documentElement.scrollWidth <= innerWidth')
  page.close();print(w,'line/circle/origin, near central .25 image and fit, offset/radius/reciprocal residual, actual SVG clip and finite attrs')
 b.close()
