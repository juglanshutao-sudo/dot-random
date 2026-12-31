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
  for k,pseudo in itertools.product(['empty','space','newline','comment','emptytext','child','hidden','text'],['0','1']):
   a=page.evaluate("""v=>{for(let [k,val] of Object.entries(v))$(k).value=val;update();return read()}""",dict(kind=k,pseudo=pseudo))
   expected=k in ['empty','comment','emptytext'];assert a['matches']==expected and a['background']==('rgb(114, 209, 161)' if expected else 'rgb(235, 119, 112)'),(a,expected)
   assert (a['elementCount']==1)==(k in ['child','hidden'])
   assert a['before']==('"伪元素"' if pseudo=='1' else 'none'),a
   cases.append(dict(viewport=w,actual=a,expected=expected))
   if k=='space':
    try:assert a['matches']
    except AssertionError:negative.append(dict(assumption='whitespace means empty',actual=a))
    else:raise AssertionError('V0 passed')
  page.locator('#kind').select_option('comment');page.locator('#pseudo').select_option('1');assert page.evaluate('read().matches');assert not errors;check(page,w);page.close()
 save(b);b.close()
assert len(negative)==4
print(len(cases),'native empty selector and computed styles observations PASS')
