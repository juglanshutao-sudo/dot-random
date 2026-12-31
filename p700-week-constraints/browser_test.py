import json,pathlib,itertools,os
from playwright.sync_api import sync_playwright
r=pathlib.Path(__file__).parent;cases=[];interactions=[]
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width,tz in itertools.product([1440,320],['Asia/Shanghai','America/New_York']):
  page=b.new_page(viewport={'width':width,'height':820},timezone_id=tz,offline=True);err=[];page.on('pageerror',lambda e:err.append(str(e)));page.goto((r/'index.html').as_uri());assert page.evaluate("e.type==='week'")
  for i,s in itertools.product(range(4),range(17)):
   a,pred=page.evaluate("""v=>{$('cfg').value=v[0];$('sample').value=v[1];cfg();assign();return [last,M.pred(last.s,last.i)]}""",[i,s])
   for k in pred:assert a[k]==pred[k],(a,pred,k)
   cases.append(dict(viewport=width,timezone=tz,actual=a))
  page.locator('#cfg').select_option('1');page.locator('#sample').select_option('8');page.locator('#assign').click();assert page.evaluate('last.valid')
  page.locator('#number').fill('2021-W02');assert page.evaluate("last===null&&read(e).value==='2021-W02'");interactions.append(dict(viewport=width,timezone=tz,actual=page.evaluate('read(e)')))
  assert not err and page.evaluate('document.documentElement.scrollWidth<=innerWidth')
  if tz=='Asia/Shanghai':page.screenshot(path=str(r/'evidence'/('desktop.png' if width==1440 else 'mobile.png')),full_page=True)
  page.close()
 (r/'evidence/native.json').write_text(json.dumps(dict(browser=b.version,cases=cases,interactions=interactions)));b.close()
print(len(cases),'native week cases',len(interactions),'real input interactions PASS')
