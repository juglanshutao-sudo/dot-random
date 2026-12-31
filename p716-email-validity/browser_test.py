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
# Explicit fixture expectations; no broad email regex or deliverability inference.
values=['','a@example.invalid','A@example.invalid','bad','a@example.invalid,b@example.invalid',' a@example.invalid ','a@example.invalid, bad','a@example.invalid,','a+tag@example.invalid']
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in [1440,320]:
  page=b.new_page(viewport={'width':w,'height':820},offline=True);errors=[];page.on('pageerror',lambda e:errors.append(str(e)));page.goto((r/'index.html').as_uri())
  for multiple,required,pattern,idx in itertools.product([0,1],[0,1],[0,1],range(len(values))):
   page.evaluate("""v=>{for(let [k,val] of Object.entries(v))$(k).value=val;update()}""",dict(multiple=multiple,required=required,pattern=pattern))
   page.locator('#field').fill(values[idx]);a=page.evaluate('read()')
   missing=(idx==0 and bool(required));type_mismatch=idx in [3,6,7] or (idx==4 and not multiple)
   pattern_mismatch=bool(pattern) and idx not in [0,1,5] and not (idx in [4,7] and multiple)
   exp=(missing,type_mismatch,pattern_mismatch,not(missing or type_mismatch or pattern_mismatch))
   actual=tuple(a[k] for k in ['valueMissing','typeMismatch','patternMismatch','valid'])
   assert actual==exp,(idx,multiple,required,pattern,a,exp)
   cases.append(dict(viewport=w,input=values[idx],actual=a,expected=exp))
   if multiple and pattern and idx==4:
    try:assert a['patternMismatch']
    except AssertionError:negative.append(dict(assumption='whole list must match single pattern',actual=a))
    else:raise AssertionError('V0 unexpectedly passed')
  page.locator('#multiple').select_option('1');page.locator('#required').select_option('1');page.locator('#pattern').select_option('1');page.locator('#good').click();assert page.evaluate('read().valid');page.locator('#field').fill('');page.locator('#field').press_sequentially('a@example.invalid,b@example.invalid');assert page.evaluate('read().valid');assert not errors
  check(page,w);page.close()
 save(b);b.close()
assert len(negative)==4
print(len(cases),'email native validity states PASS, actual keyboard input PASS')
