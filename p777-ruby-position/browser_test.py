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
  for mode,pos,size in itertools.product(['horizontal-tb','vertical-rl'],['over','under'],[24,32]):
   a=page.evaluate("""v=>{for(let [k,val] of Object.entries(v))$(k).value=val;update();return read()}""",dict(mode=mode,pos=pos,size=size))
   assert a['supported'] and a['position']==pos and a['writingMode']==mode
   x=a['annotation'];d=a['base'];assert x['w']>0 and x['h']>0 and d['w']>0 and d['h']>0
   if mode=='horizontal-tb':
    assert x['y']+x['h']/2<d['y']+d['h']/2 if pos=='over' else x['y']+x['h']/2>d['y']+d['h']/2
   else:
    assert x['x']+x['w']/2>d['x']+d['w']/2 if pos=='over' else x['x']+x['w']/2<d['x']+d['w']/2
   cases.append(dict(viewport=w,actual=a))
   if mode=='horizontal-tb' and pos=='under':
    try:assert x['y']<d['y']
    except AssertionError:negative.append(dict(assumption='ruby annotation always above',actual=a))
    else:raise AssertionError('V0 passed')
  page.locator('#mode').select_option('vertical-rl');page.locator('#pos').select_option('under');assert page.evaluate("read().position")=='under';assert not errors;check(page,w);page.close()
 save(b);b.close()
assert len(negative)==4
print(len(cases),'native ruby position observations PASS')
