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
  page=b.new_page(viewport={'width':w,'height':820},offline=True);errors=[];page.on('pageerror',lambda e:errors.append(str(e)));page.goto((r/'index.html').as_uri());obs={}
  for mode,ori,size in itertools.product(['vertical-rl','horizontal-tb'],['mixed','upright'],[24,32]):
   a=page.evaluate("""v=>{for(let [k,val] of Object.entries(v))$(k).value=val;update();return read()}""",dict(mode=mode,ori=ori,size=size))
   assert a['writingMode']==mode and a['orientation']==ori and a['fontSize']==f'{size}px'
   rs=a['chars'];axis='y' if mode=='vertical-rl' else 'x';dim='h' if axis=='y' else 'w'
   assert all(abs(rs[i+1][axis]-rs[i][axis]-rs[i][dim])<.2 for i in range(4)),(a,axis,dim)
   assert abs(rs[0][dim]-rs[3][dim])<.1 and abs(rs[1][dim]-rs[4][dim])<.1
   obs[(mode,ori,size)]=a;cases.append(dict(viewport=w,actual=a))
   if mode=='vertical-rl' and ori=='mixed':
    assert rs[0]['h']>rs[1]['h']+4
    try:assert abs(rs[0]['h']-rs[1]['h'])<.1
    except AssertionError:negative.append(dict(assumption='all vertical Latin advance equal',actual=a))
    else:raise AssertionError('V0 passed')
  for size in [24,32]:
   u=obs[('vertical-rl','upright',size)]['chars'];m=obs[('vertical-rl','mixed',size)]['chars'];assert abs(u[0]['h']-u[1]['h'])<.2 and m[0]['h']-m[1]['h']>4
   for i in range(5):assert abs(obs[('horizontal-tb','mixed',size)]['chars'][i]['w']-obs[('horizontal-tb','upright',size)]['chars'][i]['w'])<.1
  page.locator('#mode').select_option('vertical-rl');page.locator('#ori').select_option('upright');assert page.evaluate("read().orientation")=='upright';assert not errors;check(page,w);page.close()
 save(b);b.close()
assert len(negative)==4
print(len(cases),'native vertical orientation geometry observations PASS')
