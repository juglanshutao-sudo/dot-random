import os,pathlib,json,itertools
from playwright.sync_api import sync_playwright
root=pathlib.Path(__file__).parent;cases=[];tabs=[]
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in [1440,320]:
  page=b.new_page(viewport={'width':w,'height':900},offline=True);err=[];page.on('pageerror',lambda e:err.append(str(e)));page.goto((root/'index.html').as_uri())
  for n,k in itertools.product([3,4],range(3)):
   page.locator('#n').select_option(str(n));page.locator('#pattern').select_option(str(k))
   for a in page.evaluate('records'):
    occupied=set();cursor=0
    for x in a['items']:
     span=x['k'];p0=0 if a['id']=='dense' else cursor
     while p0%n+span>n or any(i in occupied for i in range(p0,p0+span)):p0+=1
     occupied.update(range(p0,p0+span));cursor=p0;assert (x['row'],x['col'])==divmod(p0,n),(a,x,p0)
    assert a['dom']==list(range(1,7));cases.append({'viewport':w,'actual':a})
   for mode in ['sparse','dense']:
    page.locator('#'+mode+'1').focus();seen=[page.evaluate('document.activeElement.id')]
    for i in range(5):page.keyboard.press('Tab');seen.append(page.evaluate('document.activeElement.id'))
    assert seen==[mode+str(i) for i in range(1,7)],seen;tabs.append({'viewport':w,'n':n,'pattern':k,'mode':mode,'seen':seen})
  page.locator('#n').select_option('3');page.locator('#pattern').select_option('0');assert page.evaluate('records[1].visual.join()!==records[1].dom.join()')
  page.locator('#dense3').focus();assert 'dense3' in page.locator('#focus').inner_text()
  assert page.evaluate('document.documentElement.scrollWidth<=innerWidth') and not err;page.screenshot(path=str(root/'evidence'/('desktop.png' if w==1440 else 'mobile.png')),full_page=True);page.close()
 (root/'evidence/geometry.json').write_text(json.dumps({'browser':b.version,'cases':cases,'tabs':tabs},indent=2));b.close()
print('24 actual native dense/sparse placement states plus 24 real Tab sequences at dual widths PASS')
