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
  for over,display,offset in itertools.product(['clip','hidden'],['block','flow-root'],[0,30,100,-20]):
   a=page.evaluate("""v=>{for(let [k,val] of Object.entries(v))$(k).value=val;update();return read()}""",dict(over=over,display=display,offset=offset))
   value=max(0,min(80,offset)) if over=='hidden' else 0;height=50 if over=='hidden' or display=='flow-root' else 12
   assert a['clientHeight']==60 and a['scrollHeight']==140 and a['scrollTop']==value and a['floatboxHeight']==height and a['floatHeight']==50,(a,value,height)
   cases.append(dict(viewport=w,actual=a,expectedScroll=value,expectedFloatboxHeight=height))
   if over=='clip' and display=='block' and offset==30:
    try:assert a['scrollTop']==offset and a['floatboxHeight']==50
    except AssertionError:negative.append(dict(assumption='clip behaves like hidden',actual=a))
    else:raise AssertionError('V0 passed')
  page.locator('#over').select_option('hidden');page.locator('#offset').select_option('30');page.locator('#apply').click();assert page.evaluate('read().scrollTop')==30
  page.locator('#over').select_option('clip');assert page.evaluate('read().scrollTop')==0;assert not errors;check(page,w);page.close()
 save(b);b.close()
assert len(negative)==2
print(len(cases),'native clip hidden scrollTop and float/BFC states PASS')
