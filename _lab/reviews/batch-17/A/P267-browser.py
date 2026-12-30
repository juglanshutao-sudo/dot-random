import sys,os,json
from pathlib import Path
from playwright.sync_api import sync_playwright
ns={};exec(Path(__file__).with_name('P267-independent.py').read_text().split('archive=json.loads')[0].replace('p=Path(sys.argv[1]).resolve()',''),ns)
p=Path(sys.argv[1]);archive=json.loads((p/'evidence/experiment.json').read_text())
def frac(r):return r['n'] if r['d']=='1' else r['n']+'/'+r['d']
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in (320,1440):
  page=b.new_page(viewport={'width':w,'height':900},offline=True,accept_downloads=True);err=[];net=[];page.on('pageerror',lambda e:err.append(str(e)));page.on('request',lambda r:net.append(r.url) if r.url.startswith(('http:','https:')) else None);page.goto((p/'index.html').resolve().as_uri())
  for a in [['1e16','1','-1e16'],['1e16','1','1','-1e16'],['0.1','0.2'],['1e-100','1e100','-1e100'],['999999999999999999999999999999.999999999999999999999999999999e100','-1e100','1e-100'],['1e-100']*2048,['0.1']*2048]:
   text=' '.join(a)
   if len(a)>1000:page.locator('#source').evaluate("(el,v)=>{el.value=v;el.dispatchEvent(new InputEvent('input',{bubbles:true,inputType:'insertFromPaste'}))}",text)
   else:page.fill('#source',text)
   assert page.locator('#result').is_hidden();page.click('#run');assert page.locator('#result').is_visible()
   r=ns['ref'](a);assert page.locator('#dec').inner_text()=='十进制真值 '+frac(r['decimal']) and page.locator('#bin').inner_text()=='binary64真值 '+frac(r['binary'])
   for key,row in zip(['naive','kahan','pairwise'],page.locator('#rows .row').all()):
    v=row.inner_text();n,e,ops=v.split(' · ');assert n.startswith(key+'：') and float(n.split('：')[1])==r[key]['value'] and e=='误差 '+frac(r[key]['error']) and ops=='加减 '+str(r[key]['ops'])
    assert ('best' in row.get_attribute('class'))==(key in r['best'])
   assert page.evaluate('document.documentElement.scrollWidth <= innerWidth'),(w,len(a),page.evaluate('document.documentElement.scrollWidth'))
  for bad in ('','1e101','1e-101','NaN',','.join(['1']*2049)):
   if len(bad)>1000:page.locator('#source').evaluate("(el,v)=>{el.value=v;el.dispatchEvent(new Event('input',{bubbles:true}))}",bad)
   else:page.fill('#source',bad)
   page.click('#run');assert page.locator('#result').is_hidden() and page.locator('#error').inner_text()
  with page.expect_download() as d:page.click('#export')
  assert json.loads(Path(d.value.path()).read_text())==archive
  assert not err and not net
  page.close();print(w,'actual cancellation/decimal/tiny-large and max2048 paste, long exact rationals/errors, invalid/stale & full180 JSON')
 b.close()
