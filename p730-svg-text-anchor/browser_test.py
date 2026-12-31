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
  for d,anchor,sample in itertools.product(['ltr','rtl'],['start','middle','end'],['ABCD','אבגד','1234']):
   a=page.evaluate("""v=>{for(let [k,val] of Object.entries(v))$(k).value=val;update();return read()}""",dict(dir=d,anchor=anchor,sample=sample))
   x=a['bbox']['x'];ww=a['bbox']['w'];length=a['length'];assert ww>0 and length>0 and a['anchor']==anchor and a['direction']==d
   # Logical start/end depend on direction; middle is geometric midpoint.
   expected=124-length/2 if anchor=='middle' else 124 if (anchor=='start')==(d=='ltr') else 124-length
   assert abs(x-expected)<1.5,(a,expected)
   assert abs(ww-length)<1.5,(a,expected)
   cases.append(dict(viewport=w,actual=a,expectedX=expected,residual=x-expected))
   if d=='rtl' and anchor=='start':
    try:assert abs(x-124)<1.5
    except AssertionError:negative.append(dict(assumption='start always physical left',actual=a))
    else:raise AssertionError('V0 unexpectedly passed')
  page.locator('#dir').select_option('rtl');page.locator('#anchor').select_option('start');page.locator('#sample').select_option('אבגד');assert page.evaluate('read().bbox.x')<124;assert not errors
  check(page,w);page.close()
 save(b);b.close()
assert len(negative)==6
print(len(cases),'native SVG bbox readings PASS')
