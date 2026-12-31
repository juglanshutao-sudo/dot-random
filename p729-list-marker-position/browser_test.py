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
  for pos,kind,size in itertools.product(['inside','outside'],['disc','decimal','square'],[128,168]):
   a=page.evaluate("""v=>{for(let [k,val] of Object.entries(v))$(k).value=val;update();return read()}""",dict(pos=pos,kind=kind,size=size))
   rs=a['words'];x=rs[0]['x'];y=rs[0]['y'];cont=next(r for r in rs if r['y']>y)
   assert a['width']==size and a['position']==pos and a['type']==kind
   assert abs(cont['x'])<.1
   assert (x>0 if pos=='inside' else abs(x)<.1),(a,cont)
   cases.append(dict(viewport=w,actual=a,firstX=x,continuationX=cont['x']))
   if pos=='inside':
    try:assert abs(x-cont['x'])<.1
    except AssertionError:negative.append(dict(assumption='first and next line same origin',actual=a))
    else:raise AssertionError('V0 unexpectedly passed')
  page.locator('#pos').select_option('inside');page.locator('#kind').select_option('decimal');assert page.evaluate("read().type")=='decimal';assert not errors
  check(page,w);page.close()
 save(b);b.close()
assert len(negative)==12
print(len(cases),'native marker layout readings PASS')
