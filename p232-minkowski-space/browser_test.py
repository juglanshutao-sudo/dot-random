from pathlib import Path
from playwright.sync_api import sync_playwright
import os,xml.etree.ElementTree as E
p=Path(__file__).parent
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width,name in [(1440,'desktop'),(320,'mobile')]:
  a=b.new_page(viewport={'width':width,'height':900},accept_downloads=True);err=[];req=[];a.on('pageerror',lambda e:err.append(str(e)));a.on('request',lambda r:req.append(r.url));a.goto((p/'index.html').as_uri());a.screenshot(path=str(p/'evidence'/f'{name}.png'),full_page=True)
  a.locator('#A').select_option('0');a.locator('#B').select_option('0')
  for x,y,hit in [(0,0,True),(10,0,True),(11,0,False),(10,6,True),(11,6,False),(-15,-15,False)]:
   a.locator('#x').fill(str(x));a.locator('#y').fill(str(y));s=a.locator('#status').inner_text();assert ('接触或重叠' in s)==hit;assert '一致' in s
  a.locator('#mode').select_option('sum')
  with a.expect_download() as dl:a.locator('#export').click()
  r=E.parse(dl.value.path()).getroot();poly=r.find('{http://www.w3.org/2000/svg}polygon');assert len(poly.attrib['points'].split())==4
  a.locator('#A').select_option('2');a.locator('#B').select_option('4');a.locator('#mode').select_option('obs');assert a.locator('#result polygon').count()==1
  assert a.evaluate('document.documentElement.scrollWidth<=innerWidth') and not err and all(x.startswith('file:') for x in req);print(width,'PASS exact rectangle touching, disjoint, shape modes, SVG parsed, offline')
 b.close()
