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
vals=['','αβ','Δ','abc','aα','123','中','é','bcd','😀','é']
allowed={'greek':{'αβ','Δ'},'nonascii':{'αβ','Δ','中','é'},'consonant':{'bcd'}}
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in [1440,320]:
  page=b.new_page(viewport={'width':w,'height':820},offline=True);errors=[];page.on('pageerror',lambda e:errors.append(str(e)));page.goto((r/'index.html').as_uri())
  for kind,req,val in itertools.product(['greek','nonascii','consonant','invalid'],[0,1],vals):
   page.evaluate("""v=>{$('kind').value=v.k;$('req').value=v.r;update()}""",dict(k=kind,r=req));page.locator('#field').fill(val);a=page.evaluate('read()')
   missing=req==1 and not val;mismatch=bool(val) and kind!='invalid' and val not in allowed[kind]
   assert a['value']==val and a['missing']==missing and a['mismatch']==mismatch and a['valid']==(not missing and not mismatch) and a['compilesV']==(kind!='invalid'),(a,kind,val,missing,mismatch)
   cases.append(dict(viewport=w,kind=kind,actual=a,expectedMissing=missing,expectedMismatch=mismatch))
   if kind=='greek' and val=='abc':
    try:assert a['valid']
    except AssertionError:negative.append(dict(assumption='intersection acts like union',actual=a))
    else:raise AssertionError('V0 passed')
  page.locator('#kind').select_option('nonascii');page.locator('#req').select_option('1');page.locator('#field').fill('αβ');assert page.evaluate('read().valid');page.locator('#field').fill('abc');assert not page.evaluate('read().valid');assert not errors
  check(page,w);page.close()
 save(b);b.close()
assert len(negative)==4
print(len(cases),'native HTML UnicodeSets v pattern validity cases PASS')
