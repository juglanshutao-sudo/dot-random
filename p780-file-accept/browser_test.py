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
im=Image.new('RGB',(1,1),(40,160,220));buf=io.BytesIO();im.save(buf,format='PNG')
fixtures={'png':{'name':'fixture.png','mimeType':'image/png','buffer':buf.getvalue()},'txt':{'name':'fixture.txt','mimeType':'text/plain','buffer':b'local synthetic test'}}
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in [1440,320]:
  page=b.new_page(viewport={'width':w,'height':820},offline=True);errors=[];page.on('pageerror',lambda e:errors.append(str(e)));page.goto((r/'index.html').as_uri())
  for acc,req,key in itertools.product(['image/png','text/plain','.txt',''],[0,1],['none','png','txt']):
   page.locator('#acc').select_option(acc);page.locator('#req').select_option(str(req));page.locator('#field').set_input_files([] if key=='none' else fixtures[key]);a=page.evaluate('read()')
   exp=not(req and key=='none');assert a['valid']==exp and a['missing']==(not exp) and not a['typeMismatch'] and a['accept']==acc
   info=dict(name='',size=0,type='application/octet-stream') if key=='none' else dict(name=fixtures[key]['name'],size=len(fixtures[key]['buffer']),type=fixtures[key]['mimeType'])
   assert a['files']==([] if key=='none' else [info]) and a['formData']==[['upload',info]],(a,info)
   cases.append(dict(viewport=w,fixture=key,actual=a,expected=info,expectedValid=exp))
   if acc=='image/png' and key=='txt':
    try:assert not a['valid']
    except AssertionError:negative.append(dict(assumption='accept mismatch invalidates input',actual=a))
    else:raise AssertionError('V0 passed')
  page.locator('#acc').select_option('image/png');page.locator('#req').select_option('1');page.locator('#field').set_input_files(fixtures['txt']);assert page.evaluate('read().valid');page.locator('#clear').click();assert page.evaluate('read().missing');page.locator('#field').set_input_files(fixtures['png']);assert page.evaluate('read().valid')
  assert not errors;check(page,w);page.close()
 save(b);b.close()
assert len(negative)==4
print(len(cases),'native synthetic file input validity/FormData observations PASS')
