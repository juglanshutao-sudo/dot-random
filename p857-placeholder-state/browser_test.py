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
  for hint in ['示例占位','','none']:
   page.locator('#hint').select_option(hint);page.locator('#defEmpty').click();page.locator('#reset').click();page.wait_for_function("last.value===''")
   def record(label,val,default):
    a=page.evaluate('read()');match=not val and hint!='none'
    assert a['value']==val and a['defaultValue']==default and a['matches']==match and a['background']==('rgb(130, 216, 176)' if match else 'rgb(229, 151, 142)'),(a,label,val,default,match)
    cases.append(dict(viewport=w,step=label,hint=hint,actual=a,expected=match))
    return a
   record('pristine reset','','');page.locator('#defSeed').click();record('pristine attr updates current','SEED','SEED')
   page.locator('#valueClear').click();record('script clears dirty value','','SEED');page.locator('#defEmpty').click();record('dirty attr clear','','');page.locator('#defSeed').click();a=record('dirty attr seed ignored','','SEED')
   if hint=='示例占位':
    try:assert not a['matches']
    except AssertionError:negative.append(dict(assumption='placeholder-shown depends on default value',actual=a))
    else:raise AssertionError('V0 passed')
   page.locator('#reset').click();page.wait_for_function("last.value==='SEED'");record('native reset','SEED','SEED')
   page.locator('#field').fill('USER');record('real edit','USER','SEED');page.locator('#defEmpty').click();record('attr ignored after user edit','USER','');page.locator('#field').fill('');record('real clear','','')
   page.locator('#defSeed').click();record('dirty survives real clear','','SEED');page.locator('#reset').click();page.wait_for_function("last.value==='SEED'");record('native reset again','SEED','SEED')
  page.locator('#hint').select_option('示例占位');page.locator('#valueClear').click();assert not errors;check(page,w);page.close()
 save(b);b.close()
assert len(negative)==2
print(len(cases),'native placeholder and inferred dirty/reset states PASS')
