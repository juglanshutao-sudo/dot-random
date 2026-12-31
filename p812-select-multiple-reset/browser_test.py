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
order=['B','A','C','D']
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in [1440,320]:
  page=b.new_page(viewport={'width':w,'height':820},offline=True);errors=[];page.on('pageerror',lambda e:errors.append(str(e)));page.goto((r/'index.html').as_uri())
  for disabled,mask in itertools.product([0,1],range(16)):
   page.locator('#off').select_option(str(disabled));sel=[v for i,v in enumerate(order) if (mask>>i)&1];requested=list(reversed(sel))
   if disabled and 'C' in sel:page.evaluate("v=>{for(let o of $('field').options)o.selected=v.includes(o.value);show(read())}",requested)
   else:page.locator('#field').select_option(requested)
   a=page.evaluate('read()');data=[['pick',v] for v in sel if v!='C' or not disabled]
   assert a['selected']==sel and a['formData']==data and [o['value'] for o in a['options'] if o['defaultSelected']]==['B','C'],(a,sel,data)
   cases.append(dict(viewport=w,actual=a,requestedOrder=requested,expectedData=data,mode='script for disabled selected C, otherwise native select_option'))
   if disabled and 'C' in sel:
    try:assert ['pick','C'] in a['formData']
    except AssertionError:negative.append(dict(assumption='every selected option submitted',actual=a))
    else:raise AssertionError('V0 passed')
   page.locator('#reset').click();page.wait_for_function("last.selected.join(',')==='B,C'");a=page.evaluate('read()');assert a['selected']==['B','C'] and a['disabledC']==bool(disabled) and a['formData']==[['pick','B']]+([] if disabled else [['pick','C']])
   cases.append(dict(viewport=w,mode='native reset click',actual=a))
  page.locator('#off').select_option('0');page.locator('#clear').click();page.locator('#field option[value=D]').click();page.locator('#field option[value=A]').click(modifiers=['Control']);assert page.evaluate("read().selected.join(',')")== 'A,D';cases.append(dict(viewport=w,mode='actual D click then Ctrl+A option click',actual=page.evaluate('read()')));page.locator('#reset').click();page.wait_for_function("last.selected.join(',')==='B,C'")
  assert not errors;check(page,w);page.close()
 save(b);b.close()
assert len(negative)==16
print(len(cases),'native multiple select and reset/FormData states PASS')
