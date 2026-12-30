from native import *
from importlib.machinery import SourceFileLoader
R=SourceFileLoader('gutter',str(Path(__file__).with_name('P556-oracle.py'))).load_module()
from contextlib import contextmanager
@contextmanager
def visible_pages():
 from playwright.sync_api import sync_playwright
 import os
 with sync_playwright() as pw:
  br=pw.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'],ignore_default_args=['--hide-scrollbars'])
  try:yield br
  finally:br.close()
with visible_pages() as b:
 for w in [1440,320]:
  p,e,req=open_page(b,w)
  def get(i,m):
   return p.evaluate('''a=>{let e=document.querySelector('#c'+a[0]+' .scroller'),x=e.getBoundingClientRect(),y=e.querySelector('.content').getBoundingClientRect();return {mode:a[1],outer:e.offsetWidth,client:e.clientWidth,gutter:e.offsetWidth-e.clientWidth,left:y.x-x.x,content:y.width,scrollHeight:e.scrollHeight,clientHeight:e.clientHeight,css:getComputedStyle(e).scrollbarGutter}}''',[i,m])
  for style in ['custom','native']:
   p.select_option('#style',style);p.select_option('#amount','12');ref=get(0,'auto')['gutter'];print('visible reference',w,style,ref,flush=True)
   for n in [12,2]:
    p.select_option('#amount',str(n))
    for i,m in enumerate(['auto','stable','stable both-edges']):R.check(get(i,m),n,ref)
    assert p.locator('#rows tr').count()==3
   p.select_option('#amount','12');p.locator('#c2 .scroller').evaluate('e=>e.scrollTop=51');assert p.locator('#c2 .scroller').evaluate('e=>e.scrollTop')==51
  done(p,e,req,w,'12 native geometry comparisons across styles/short+long content, independent auto reference and actual scroll')

# Default headless Chromium may suppress scrollbar visibility (different geometry); report the actual diagnostic without pretending zero is proof of overlay.
with pages() as b:
 p,e,req=open_page(b,320)
 p.select_option('#style','native');p.select_option('#amount','12')
 vals=p.evaluate('rows.map(r=>r.gutter)')
 print('default headless diagnostic auto/stable/both',vals,p.locator('#status').inner_text(),flush=True)
 assert len(vals)==3 and vals[2]==2*vals[1]
 done(p,e,req,320,'diagnostic default hidden-scrollbar launch; actual values retained')
