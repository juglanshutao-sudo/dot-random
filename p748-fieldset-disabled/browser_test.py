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
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in [1440,320]:
  page=b.new_page(viewport={'width':w,'height':820},offline=True);errors=[];page.on('pageerror',lambda e:errors.append(str(e)));page.goto((r/'index.html').as_uri())
  for off,solo,checked in itertools.product([0,1],[0,1],[0,1]):
   page.locator('#off').select_option(str(off));page.locator('#solo').select_option(str(solo));page.evaluate("v=>{$('opt').checked=!!v;show(read())}",checked);a=page.evaluate('read()')
   expected={'first':bool(solo),'body':bool(off),'second':bool(off),'opt':bool(off),'outer':False}
   assert {k:c['effective'] for k,c in a['controls'].items()}==expected,(a,expected)
   data=[['first','A']] if not solo else []
   if not off:data.extend([['body','B'],['second','C']]);data.extend([['opt','yes']] if checked else [])
   data.append(['outer','D']);assert a['formData']==data,(a,data)
   cases.append(dict(viewport=w,actual=a,expectedDisabled=expected,expectedFormData=data))
   if off and not solo:
    try:assert a['controls']['first']['effective']
    except AssertionError:negative.append(dict(assumption='every descendant disabled',actual=a))
    else:raise AssertionError('V0 passed')
  page.locator('#off').select_option('1');page.locator('#solo').select_option('0');page.locator('#first').fill('X');assert page.evaluate("read().formData[0][1]")== 'X' and page.locator('#body').is_disabled()
  page.locator('#off').select_option('0');page.locator('#opt').uncheck();assert not any(x[0]=='opt' for x in page.evaluate('read().formData'))
  page.locator('#off').select_option('1');assert not errors;check(page,w);page.close()
 save(b);b.close()
assert len(negative)==4
print(len(cases),'fieldset native disabled/actual FormData states PASS')
