import os,json,pathlib,itertools
from playwright.sync_api import sync_playwright
r=pathlib.Path(__file__).parent;cases=[];typed=[]
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width in [1440,320]:
  page=b.new_page(viewport={'width':width,'height':820},offline=True);err=[];page.on('pageerror',lambda e:err.append(str(e)));page.goto((r/'index.html').as_uri())
  for i,s in itertools.product(range(5),range(19)):
   got=page.evaluate("""v=>{$('cfg').value=v[0];$('sample').value=v[1];cfg();assign();return [last,M.pred(last.s,last.i)]}""",[i,s]);a,pred=got
   for k in pred:assert a[k]==pred[k],(a,pred,k)
   cases.append({'viewport':width,'actual':a})
  page.locator('#cfg').select_option('1');page.locator('#sample').select_option('8');page.locator('#assign').click();assert page.evaluate('last.valid')
  for keys in ['-','1e','1e-','0.3']:
   field=page.locator('#number');field.fill('');field.focus();field.press_sequentially(keys);a=page.evaluate('read(e)');typed.append(dict(viewport=width,keys=keys,actual=a));assert a['badInput']==(keys!='0.3'),(keys,a)
  assert page.evaluate('last===null') and not err and page.evaluate('document.documentElement.scrollWidth<=innerWidth');page.screenshot(path=str(r/'evidence'/('desktop.png' if width==1440 else 'mobile.png')),full_page=True);page.close()
 (r/'evidence/native.json').write_text(json.dumps(dict(browser=b.version,cases=cases,typed=typed)));b.close()
print(len(cases),'native assigned validity states and',len(typed),'real typed cases PASS')
