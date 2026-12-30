import sys,os,math,xml.etree.ElementTree as ET
from pathlib import Path
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1])
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in (320,1440):
  page=b.new_page(viewport={'width':w,'height':900},offline=True,accept_downloads=True);err=[];net=[];page.on('pageerror',lambda e:err.append(str(e)));page.on('request',lambda r:net.append(r.url) if r.url.startswith(('http:','https:')) else None);page.goto((p/'index.html').resolve().as_uri())
  for btn,ev,label in [('ellipse',.65,'椭圆'),('parabola',1,'抛物线'),('hyperbola',1.5,'双曲线')]:
   page.click('#'+btn);assert page.locator('#type').inner_text()==label
   for j in range(1 if ev==1 else 2):
    page.select_option('#branch',str(j));page.locator('#frac').focus();page.keyboard.press('End')
    assert abs(float(page.locator('#metrics [data-k="ratio"]').inner_text())-ev)<1e-5
    page.click('#fit');z=float(page.locator('#zoom').input_value());d=float(page.locator('#d').input_value())
    with page.expect_download() as f:page.click('#export')
    tree=ET.parse(f.value.path()).getroot();ns='{http://www.w3.org/2000/svg}';lines=tree.findall('.//'+ns+'polyline')
    assert len(lines)==(1 if ev==1 else 2)
    for line in lines:
     pts=[tuple(map(float,p.split(','))) for p in line.get('points').split()];assert len(pts)==601
     for px,py in pts:
      x=(px-250)*z/230;y=(250-py)*z/230
      assert abs(math.hypot(x,y)-ev*abs(x-d))<1e-8*max(1,abs(x))
   assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
  assert not err and not net
  page.close();print(w,'three conic presets, branch, end slider, fit/export, all601 SVG points per branch checked focus/directrix ratio')
 b.close()
