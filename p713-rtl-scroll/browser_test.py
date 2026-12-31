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
  for d,s,t in itertools.product(['rtl','ltr'],[160,240],[-999,-160,-80,0,80,160,999]):
   a=page.evaluate("""v=>{for(let [k,val] of Object.entries(v))$(k).value=val;update();return read()}""",dict(dir=d,size=s,target=t))
   m=500-s;x=max(-m,min(0,t)) if d=='rtl' else max(0,min(m,t))
   assert a['width']==s and a['range']==m and a['scroll']==x,(a,x)
   assert (a['right']==-x if d=='rtl' else a['left']==-x),(a,x)
   cases.append(dict(viewport=w,target=t,actual=a,predicted=x))
   if d=='rtl' and t==-80:
    try:assert a['scroll']>=0
    except AssertionError:negative.append(dict(assumption='scrollLeft non-negative',actual=a))
    else:raise AssertionError('V0 unexpectedly passed')
  page.locator('#dir').select_option('rtl');page.locator('#target').fill('-100');page.locator('#apply').click();assert page.evaluate('read().scroll')==-100;assert not errors
  check(page,w);page.close()
 save(b);b.close()
assert len(negative)==4
print(len(cases),'RTL/LTR native readings PASS, V0 negative retained')
