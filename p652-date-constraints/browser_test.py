import os,pathlib,json,datetime
from playwright.sync_api import sync_playwright
root=pathlib.Path(__file__).parent;cases=[]
def parse(s):
 try:return datetime.date.fromisoformat(s)
 except:return None
epoch=datetime.date(1970,1,1)
def n(s):
 d=parse(s);return None if d is None else (d-epoch).days*86400000
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w,tz in [(1440,'Asia/Shanghai'),(320,'America/New_York')]:
  page=b.new_page(viewport={'width':w,'height':900},offline=True,timezone_id=tz);err=[];page.on('pageerror',lambda e:err.append(str(e)));page.goto((root/'index.html').as_uri())
  for i in range(6):
   page.locator('#cfg').select_option(value=str(i));r=page.evaluate('records');c=page.evaluate('M.configs[Number(document.getElementById("cfg").value)]')
   for a in r:
    d=n(a['s']);lo=n(c['min']);hi=n(c['max']);base=lo if lo is not None else n(c['base']) if c['base'] else 0
    ex=dict(value=a['s'] if d is not None else '',num=d,valueMissing=d is None and c['required'],rangeUnderflow=d is not None and lo is not None and d<lo,rangeOverflow=d is not None and hi is not None and d>hi,stepMismatch=d is not None and c['step']!='any' and (d-base)%(int(c['step'])*86400000)!=0)
    ex['valid']=not any(ex[k] for k in ['valueMissing','rangeUnderflow','rangeOverflow','stepMismatch']);assert all(a[k]==v for k,v in ex.items()) and not a['badInput'],(a,c,ex)
    assert a['date']==(a['s']+'T00:00:00.000Z' if d is not None else None)
    cases.append({'viewport':w,'timezone':tz,'config':c,'actual':a})
  page.locator('#cfg').select_option(value='1');page.locator('#sample').select_option(value='0');assert page.evaluate('last===null');page.locator('#assign').click();assert page.evaluate('last.valueMissing')
  page.locator('#date').fill('2024-02-29');assert page.evaluate('read(e).num')==n('2024-02-29') and page.evaluate('last===null')
  page.locator('#batch').click();assert page.locator('#rows tr').count()==15
  assert page.evaluate('document.documentElement.scrollWidth<=innerWidth') and not err;page.screenshot(path=str(root/'evidence'/('desktop.png' if w==1440 else 'mobile.png')),full_page=True);page.close()
 (root/'evidence/states.json').write_text(json.dumps({'browser':b.version,'cases':cases},indent=2));b.close()
print('180 actual native date states across 2 timezone/viewport environments, validity and UTC, dual width PASS')
