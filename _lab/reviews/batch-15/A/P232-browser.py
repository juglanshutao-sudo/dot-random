import sys,os,subprocess,json,xml.etree.ElementTree as ET
from pathlib import Path
from playwright.sync_api import sync_playwright
import numpy as np
ns={};s=Path(__file__).with_name('P232-independent.py').read_text();exec(s[s.index('def hull'):s.index('for row in data:')],ns:={'np':np,'itertools':__import__('itertools'),'ConvexHull':__import__('scipy.spatial',fromlist=['ConvexHull']).ConvexHull})
p=Path(sys.argv[1]);sh=json.loads(subprocess.check_output(['node','-e',"console.log(JSON.stringify(require('./core').shapes))"],cwd=p,text=True))
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in (320,1440):
  page=b.new_page(viewport={'width':w,'height':900},offline=True,accept_downloads=True);err=[];net=[];page.on('pageerror',lambda e:err.append(str(e)));page.on('request',lambda r:net.append(r.url) if r.url.startswith(('http:','https:')) else None);page.goto((p/'index.html').resolve().as_uri())
  for i,j in [(0,0),(1,2),(4,3),(2,1)]:
   page.select_option('#A',str(i));page.select_option('#B',str(j));A,B=sh[i]['p'],sh[j]['p']
   for m in ['obs','sum']:
    page.select_option('#mode',m)
    for kind in ['Home','End']:
     page.locator('#x').focus();page.keyboard.press(kind);page.locator('#y').focus();page.keyboard.press(kind);t=[int(page.locator('#x').input_value()),int(page.locator('#y').input_value())]
     col=ns['direct'](A,B,np.array([t]))[0];assert ('接触或重叠' if col else '分离') in page.locator('#status').inner_text() and '一致' in page.locator('#status').inner_text()
     h,_=ns['hull'](A,B,-1 if m=='obs' else 1);with_points=page.locator('#result polygon').get_attribute('points')
     got={(round((float(x)-200)/9),round((200-float(y))/9)) for x,y in [a.split(',') for a in with_points.split()]}
     assert got=={tuple(a) for a in h};assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    with page.expect_download() as d:page.click('#export')
    tree=ET.parse(d.value.path()).getroot();poly=tree.find('{http://www.w3.org/2000/svg}polygon')
    assert poly is not None and poly.get('points')==with_points
   # Reset translated sliders to 0 by home then 15 keyboard steps (real slider interaction).
   for id in ['x','y']:
    page.locator('#'+id).focus();page.keyboard.press('Home')
    for _ in range(15):page.keyboard.press('ArrowRight')
   assert '接触或重叠' in page.locator('#status').inner_text()
  assert not err and not net
  page.close();print(w,'4 shape pairs/both modes actual polygon and SVG downloads, slider separation & collision, no overflow')
 b.close()
