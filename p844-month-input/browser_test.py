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
values=['1970-01','1969-12','2024-10','2024-11','2025-02','2025-06','2025-07','2025-13','']
def month(s):
 if not s:return None
 y,m=map(int,s.split('-'));return (y-1970)*12+m-1 if 1<=m<=12 else None
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in [1440,320]:
  page=b.new_page(viewport={'width':w,'height':820},offline=True);errors=[];page.on('pageerror',lambda e:errors.append(str(e)));page.goto((r/'index.html').as_uri())
  for mn,mx,step,val in itertools.product(['','2024-11'],['','2025-06'],['1','2','3','any'],values):
   a=page.evaluate("""v=>{$('min').value=v.mn;$('max').value=v.mx;$('step').value=v.step;update();$('sample').value=v.val;$('assign').click();return read()}""",dict(mn=mn,mx=mx,step=step,val=val))
   n=month(val);lo=month(mn);hi=month(mx);base=lo if lo is not None else 0
   under=n is not None and lo is not None and n<lo;over=n is not None and hi is not None and n>hi;mismatch=n is not None and step!='any' and (n-base)%int(step)!=0
   assert a['type']=='month' and a['valueAsNumber']==n and a['value']==(val if n is not None else '') and a['underflow']==under and a['overflow']==over and a['mismatch']==mismatch and a['valid']==(not under and not over and not mismatch) and not a['badInput'],(a,n,under,over,mismatch)
   cases.append(dict(viewport=w,input=val,actual=a,expectedNumber=n,expectedUnder=under,expectedOver=over,expectedMismatch=mismatch))
   if val=='1969-12' and not mn and not mx and step=='1':
    try:assert a['valueAsNumber']==-2678400000
    except AssertionError:negative.append(dict(assumption='month valueAsNumber gives Unix milliseconds',actual=a))
    else:raise AssertionError('V0 passed')
  page.locator('#min').select_option('2024-11');page.locator('#step').select_option('3');page.locator('#field').fill('2025-02');a=page.evaluate('read()');assert a['valid'] and a['valueAsNumber']==month('2025-02');cases.append(dict(viewport=w,mode='actual input via fill',actual=a));assert not errors;check(page,w);page.close()
 save(b);b.close()
assert len(negative)==2
print(len(cases),'native month valueAsNumber and constraint states PASS')
