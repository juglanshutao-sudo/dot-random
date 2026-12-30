import os
from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in (1440,320):
  page=b.new_page(viewport={'width':w,'height':1000});errors=[];page.on('pageerror',lambda e:errors.append(str(e)));page.route('http**/*',lambda r:r.abort());page.goto(Path('index.html').resolve().as_uri())
  for t in [0,90,179,180]:
   page.locator('#theta').fill(str(t))
   assert ('无有限像' in page.locator('#info').inner_text())==(t==180)
   for val in [-1,0,1]:
    page.locator('#b').fill(str(val));assert ('直线' in page.locator('#info').inner_text())==(val==0);assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
  page.select_option('#mode','inverse')
  for u,v in [(-10,10),(0,0),(1,0),(10,-10)]:
   page.locator('#u').fill(str(u));page.locator('#v').fill(str(v));assert 'Q=('+str(u)+', '+str(v)+')' in page.locator('#info').inner_text()
  assert not errors,errors;assert page.evaluate('[...document.querySelectorAll("svg")].every(e=>!/NaN|Infinity/.test(e.innerHTML))')
  page.select_option('#mode','forward');page.locator('#theta').fill('110');page.locator('#b').fill('0.5');page.screenshot(path='evidence/'+('desktop' if w==1440 else 'mobile')+'.png',full_page=True);page.close();print(w,'pole, inverse corners, line/circle and finite SVG passed')
 b.close()
