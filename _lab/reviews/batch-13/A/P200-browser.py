import sys,os
from pathlib import Path
from playwright.sync_api import sync_playwright
ns={};exec(Path(__file__).with_name('P200-independent.py').read_text().split('cases=')[0].replace('p=Path(sys.argv[1]).resolve();',''),ns)
p=Path(sys.argv[1])
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in (320,1440):
  page=b.new_page(viewport={'width':w,'height':900},offline=True,accept_downloads=True);err=[];net=[];page.on('pageerror',lambda e:err.append(str(e)));page.on('request',lambda r:net.append(r.url) if r.url.startswith(('http:','https:')) else None);page.goto((p/'index.html').resolve().as_uri())
  for btn,a,b1,t in [('equal',18,18,0),('rotate',18,18,5),('pitch',18,20,0)]:
   page.click('#'+btn)
   for mode in ('grid','both','beat','first','second'):
    page.select_option('#mode',mode)
    with page.expect_download() as d:page.click('#export')
    ns['checksvg'](Path(d.value.path()).read_text(),a,b1,t,mode)
    if btn=='equal':assert page.locator('#period').inner_text()=='∞' and page.locator('#angle').inner_text()=='无定义'
   assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
  page.locator('#p').focus();page.keyboard.press('Home');assert float(page.locator('#p').input_value())==8
  page.locator('#q').focus();page.keyboard.press('End');assert float(page.locator('#q').input_value())==40
  page.locator('#t').focus();page.keyboard.press('Home');assert float(page.locator('#t').input_value())==-30
  page.select_option('#mode','both')
  with page.expect_download() as d:page.click('#export')
  ns['checksvg'](Path(d.value.path()).read_text(),8,40,-30,'both')
  assert not err and not net
  page.close();print(w,'three presets x five modes actual downloads, slider extrema, no error/network/overflow')
 b.close()
