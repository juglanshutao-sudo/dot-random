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
# Native user insertion: input whole strings and observe constrained Unicode boundary.
values=[('A😀B',4,3,3),('éx',3,3,2),('👨‍👩‍👧‍👦',11,7,1),('ABCD',4,4,4)]
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in [1440,320]:
  page=b.new_page(viewport={'width':w,'height':820},offline=True);errors=[];page.on('pageerror',lambda e:errors.append(str(e)));page.goto((r/'index.html').as_uri());field=page.locator('#field')
  for limit,(s,units,points,clusters) in itertools.product([3,4,8],values):
   page.locator('#max').select_option(str(limit));page.evaluate("v=>{$('field').value=v;show(read())}",s);a=page.evaluate('read()')
   assert a['utf16']==units==len(s.encode('utf-16-le'))//2 and a['codePoints']==points==len(s) and a['graphemes']==clusters
   assert a['value']==s and not a['tooLong'] and a['valid']
   cases.append(dict(viewport=w,mode='script',input=s,actual=a))
   if units>limit:
    try:assert a['tooLong']
    except AssertionError:negative.append(dict(assumption='script over max always tooLong',actual=a))
    else:raise AssertionError('V0 unexpectedly passed')
   page.locator('#clear').click();field.focus();page.keyboard.insert_text(s);a=page.evaluate('read()')
   assert a['utf16']<=limit and a['utf16']==len(a['value'].encode('utf-16-le'))//2 and not a['tooLong'] and a['valid']
   if units<=limit:assert a['value']==s,(s,limit,a)
   else:assert s.startswith(a['value']),(s,limit,a)
   cases.append(dict(viewport=w,mode='native insert',input=s,actual=a))
  page.locator('#max').select_option('8');page.locator('#clear').click();field.focus();page.keyboard.insert_text('A😀B');page.locator('#max').select_option('3');a=page.evaluate('read()');assert a['tooLong'] and not a['valid'] and a['utf16']==4
  cases.append(dict(viewport=w,mode='user then lower maxlength',actual=a));page.locator('#clear').click();page.locator('#assign').click();assert page.evaluate("read().utf16===4&&!read().tooLong")
  assert not errors;check(page,w);page.close()
 save(b);b.close()
assert negative
print(len(cases),'native textarea validity and Unicode cases PASS')
