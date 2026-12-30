import os,pathlib,itertools
from playwright.sync_api import sync_playwright
root=pathlib.Path(__file__).parent
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in [1440,320]:
  page=b.new_page(viewport={'width':w,'height':900},offline=True);page.goto((root/'index.html').as_uri());errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
  for c,h,n,a in itertools.product([2,4],[60,100,240],[1,7,16],[False,True]):
   r=page.evaluate('([c,h,n,a])=>{let v=Model.config(c,h,n,a);return [render("auto",v),render("balance",v)]}',[c,h,n,a])
   for x in r:
    assert len(x['groups'])==n and x['fragments']>=n and x['columns']>=1
    assert all(abs(sum(z['h'] for z in g)-60)<.01 for g in x['groups']),x
   if a: assert r[0]['split']==r[1]['split']==0,(c,h,n,a,r)
   if h==60 and n>c: assert r[0]['columns']>c and r[0]['scroll']>520
  page.locator('#height').fill('0');assert page.locator('#out').is_hidden()
  page.locator('#height').fill('100');page.locator('#cards').fill('16');assert page.locator('#out').is_visible()
  assert page.evaluate('document.documentElement.scrollWidth<=innerWidth') and not errors
  page.screenshot(path=str(root/'evidence'/('desktop.png' if w==1440 else 'mobile.png')),full_page=True);page.close()
 b.close()
print('144 actual auto/balance layouts; fragment height and overflow, dual width PASS')
