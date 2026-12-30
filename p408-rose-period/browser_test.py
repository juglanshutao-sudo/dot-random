import os
from pathlib import Path
from math import gcd
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in (1440,320):
  page=b.new_page(viewport={'width':w,'height':900},accept_downloads=True);errors=[];page.on('pageerror',lambda e:errors.append(str(e)));page.route('http**/*',lambda r:r.abort());page.goto(Path('index.html').resolve().as_uri())
  for u,v in [(1,1),(1,2),(3,5),(4,5),(6,10),(12,11),(11,12),(12,12)]:
   page.select_option('#p',str(u));page.select_option('#q',str(v));g=gcd(u,v);a=u//g;c=v//g;both=a%2 and c%2;period=c if both else 2*c;petals=a if both else 2*a;assert f'周期 {period}π · 花瓣 {petals}' in page.locator('#info').inner_text();assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
   pts=page.locator('polyline').get_attribute('points').split();assert pts[0]==pts[-1]
  page.locator('#progress').fill('427');assert '部分轨迹' in page.locator('#info').inner_text()
  with page.expect_download() as dl:page.click('#save')
  assert '<polyline' in Path(dl.value.path()).read_text()
  page.select_option('#p','5');page.select_option('#q','3');page.locator('#progress').fill('1000')
  page.screenshot(path='evidence/'+('desktop' if w==1440 else 'mobile')+'.png',full_page=True)
  assert not errors,errors;page.close();print(w,'8 ratios, closure, partial, SVG export passed')
 b.close()
