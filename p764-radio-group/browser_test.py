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
  for req,off,selection in itertools.product([0,1],[0,1],['none','a','b']):
   page.locator('#req').select_option(str(req));page.locator('#off').select_option(str(off));page.locator('#clear').click()
   if selection!='none':
    if selection=='a' and off:page.evaluate("$('a').checked=true;show(read())")
    else:page.locator('#'+selection).check()
   a=page.evaluate('read()');exp_valid=not req or selection!='none';data=[] if selection=='none' or selection=='a' and off else [['choice',selection.upper()]]
   assert a['valid']==exp_valid and a['data']==data,(a,exp_valid,data)
   assert a['otherData']==[['choice','C']] and a['radios']['c']['checked'] and a['radios']['a']['willValidate']==(not off)
   assert a['radios']['b']['missing']==(bool(req) and selection=='none')
   cases.append(dict(viewport=w,mode='script checked only for disabled A; other selections native',actual=a,expectedValid=exp_valid,expectedData=data))
   if selection=='a' and off and req:
    try:assert not a['valid'] or a['data']
    except AssertionError:negative.append(dict(assumption='valid required implies submitted choice',actual=a))
    else:raise AssertionError('V0 passed')
  page.locator('#off').select_option('0');page.locator('#req').select_option('1');page.locator('#a').check();page.locator('#off').select_option('1');assert page.evaluate("read().valid&&read().data.length===0");page.locator('#b').check();assert page.evaluate("read().data[0][1]==='B'&&!read().radios.a.checked")
  assert not errors;check(page,w);page.close()
 save(b);b.close()
assert len(negative)==2
print(len(cases),'native radio validity/FormData observations PASS')
