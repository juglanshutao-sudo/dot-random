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
from urllib.parse import parse_qs
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in [1440,320]:
  page=b.new_page(viewport={'width':w,'height':820},offline=True);errors=[];page.on('pageerror',lambda e:errors.append(str(e)));page.goto((r/'index.html').as_uri());requests=[]
  def handler(route):
   requests.append(dict(method=route.request.method,postData=route.request.post_data,url=route.request.url));route.fulfill(status=200,content_type='text/html',body='local synthetic response')
  page.route('https://example.invalid/submit',handler)
  page.evaluate("window.allowNativeTest=true;let f=$('form');f.method='post';f.action='https://example.invalid/submit'")
  for val,action in itertools.product(['','LOCAL'],['normal','skip','reqNormal','reqSkip','reqNone','direct']):
   page.locator('#field').fill(val);valid=bool(val);bypass=action in ['skip','reqSkip','direct'];success=valid or bypass;submitter='normal' if action in ['normal','reqNormal'] else 'skip' if action in ['skip','reqSkip'] else None
   before=len(requests)
   if success:
    with page.expect_request('https://example.invalid/submit') as req:page.locator('#'+action).click()
    req.value.response();assert len(requests)==before+1
    request=requests[-1];expected={'message':[val]}; 
    if submitter:expected['action']=[submitter]
    assert parse_qs(request['postData'],keep_blank_values=True)==expected,(action,val,request,expected)
   else:
    page.locator('#'+action).click();page.wait_for_timeout(50);assert len(requests)==before;request=None
   a=page.evaluate('read()')
   if not success:expectedEvents=[{'type':'invalid','id':'field'}]
   elif action=='direct':expectedEvents=[]
   else:expectedEvents=[{'type':'submit','submitter':submitter,'data':[['message',val]]+([['action',submitter]] if submitter else [])}]
   assert a['events']==expectedEvents,(a,expectedEvents,action)
   cases.append(dict(viewport=w,input=val,method=action,actual=a,request=request,expectedEvents=expectedEvents))
   if action=='direct' and not val:
    try:assert request is None
    except AssertionError:negative.append(dict(assumption='all submit methods validate required',actual=a,request=request))
    else:raise AssertionError('V0 passed')
  page.evaluate("window.allowNativeTest=false;let f=$('form');f.action='about:blank';f.removeAttribute('method')")
  page.locator('#field').fill('LOCAL');page.locator('#reqSkip').click();assert page.evaluate("read().events[0].submitter")=='skip' and not errors;check(page,w);page.close()
 save(b);b.close()
assert len(negative)==2
print(len(cases),'native requestSubmit, submitter and offline intercepted POST states PASS')
