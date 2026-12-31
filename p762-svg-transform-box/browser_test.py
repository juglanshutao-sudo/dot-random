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
import math
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in [1440,320]:
  page=b.new_page(viewport={'width':w,'height':820},offline=True);errors=[];page.on('pageerror',lambda e:errors.append(str(e)));page.goto((r/'index.html').as_uri())
  for box,org,angle in itertools.product(['fill-box','view-box'],['0% 0%','50% 50%'],[0,90,180]):
   a=page.evaluate("""v=>{for(let [k,val] of Object.entries(v))$(k).value=val;update();return read()}""",dict(box=box,origin=org,angle=angle))
   ox,oy=({'fill-box':{'0% 0%':(40,24),'50% 50%':(75,42)},'view-box':{'0% 0%':(0,0),'50% 50%':(120,75)}}[box][org])
   c=math.cos(math.radians(angle));s=math.sin(math.radians(angle));expected=[c,s,-s,c,ox-c*ox+s*oy,oy-s*ox-c*oy]
   assert a['box']==box and max(abs(x-y) for x,y in zip(a['ctm'],expected))<1e-5,(a,expected)
   corner=[c*40-s*24+expected[4],s*40+c*24+expected[5]];assert max(abs(x-y) for x,y in zip(a['corner'],corner))<1e-5
   cases.append(dict(viewport=w,actual=a,pivot=[ox,oy],expectedCTM=expected,expectedCorner=corner))
   if box=='fill-box' and org=='0% 0%' and angle==90:
    try:assert abs(a['ctm'][4])<1e-5 and abs(a['ctm'][5])<1e-5
    except AssertionError:negative.append(dict(assumption='0% origin always SVG zero',actual=a))
    else:raise AssertionError('V0 passed')
  page.locator('#box').select_option('fill-box');page.locator('#origin').select_option('50% 50%');page.locator('#angle').select_option('90');assert not errors;check(page,w);page.close()
 save(b);b.close()
assert len(negative)==2
print(len(cases),'native SVG CTM observations PASS')
