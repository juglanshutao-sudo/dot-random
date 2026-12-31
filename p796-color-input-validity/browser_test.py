import os,pathlib,json,itertools,io,gzip,hashlib
from PIL import Image
from playwright.sync_api import sync_playwright
r=pathlib.Path(__file__).resolve().parent;cases=[];negative=[]
def save(b):
 raw=json.dumps(dict(browser=b.version,cases=cases,negative=negative),ensure_ascii=False).encode()
 (r/'evidence/raw.json.gz').write_bytes(gzip.compress(raw));(r/'evidence/raw.sha256').write_text(hashlib.sha256(raw).hexdigest()+'\n')
def check(page,w,extra=''):
 assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
 page.screenshot(path=str(r/'evidence'/('desktop.png' if w==1440 else 'mobile.png')),full_page=True)
import re
values=['#12abEF','#123456','#ABC','red','rgba(1,2,3,0.5)','color(display-p3 1 0 0)','','not-a-color']
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in [1440,320]:
  page=b.new_page(viewport={'width':w,'height':820},offline=True);errors=[];page.on('pageerror',lambda e:errors.append(str(e)));page.goto((r/'index.html').as_uri());oracles={}
  for req,val in itertools.product([0,1],values):
   page.locator('#req').select_option(str(req));page.locator('#sample').select_option(val);page.locator('#assign').click();a=page.evaluate('read()')
   assert a['lastAssigned']==val and a['required']==bool(req) and a['formData']==[['color',a['value']]] and a['valid'] and not a['badInput'] and not a['missing']
   assert re.fullmatch(r'#[0-9a-f]{6}',a['value']),(val,a)
   if val in ['#12abEF','#123456']:assert a['value']==val.lower()
   if val in ['', 'not-a-color']:assert a['value']=='#000000'
   if req:assert oracles[val]==a['value']
   else:oracles[val]=a['value']
   cases.append(dict(viewport=w,actual=a,cssRecognizes=page.evaluate("v=>CSS.supports('color',v)",val),classification='legacy fallback' if a['value']=='#000000' and val.lower()!='#000000' else 'sanitized value'))
   if val=='not-a-color':
    try:assert not a['valid']
    except AssertionError:negative.append(dict(assumption='invalid source means invalid native control',actual=a))
    else:raise AssertionError('V0 passed')
  page.locator('#field').fill('#55aacc');assert page.evaluate("read().value==='#55aacc'&&read().lastAssigned===null")
  a=page.evaluate('read()');cases.append(dict(viewport=w,actual=a,interaction='native input events via locator.fill; chooser not tested'))
  assert not errors;check(page,w);page.close()
 save(b);b.close()
assert len(negative)==4
print(len(cases),'native color input validity/sanitization/FormData observations PASS')
