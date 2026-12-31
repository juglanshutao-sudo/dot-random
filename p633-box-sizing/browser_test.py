import os,pathlib,json,itertools
from playwright.sync_api import sync_playwright
root=pathlib.Path(__file__).parent;cases=[]
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for v in [1440,320]:
  page=b.new_page(viewport={'width':v,'height':900},offline=True);err=[];page.on('pageerror',lambda e:err.append(str(e)));page.goto((root/'index.html').as_uri())
  for i,pad,border in itertools.product(range(4),[0,12,30],[0,4,8]):
   page.locator('#size').select_option(str(i));page.locator('#p').select_option(str(pad));page.locator('#b').select_option(str(border));r=page.evaluate('records')
   for a in r:
    d=[a['w'],a['h']];z=2*(pad+border);content=d if a['mode']=='content-box' else [max(0,x-z) for x in d];outer=[x+z for x in content]
    assert a['content']==content and a['outer']==a['offset']==outer and a['client']==[x+2*pad for x in content],(a,content,outer)
    cases.append({'viewport':v,'actual':a})
  page.locator('#size').select_option('0');page.locator('#p').select_option('30');page.locator('#b').select_option('8');assert page.evaluate('records[1].content')==[0,0] and page.evaluate('records[1].outer')==[76,76]
  assert page.evaluate('document.documentElement.scrollWidth<=innerWidth') and not err;page.screenshot(path=str(root/'evidence'/('desktop.png' if v==1440 else 'mobile.png')),full_page=True);page.close()
 (root/'evidence/geometry.json').write_text(json.dumps({'browser':b.version,'cases':cases},indent=2));b.close()
print('144 actual box sizing dimensions and content probe, overconstrained and percent cases, dual width PASS')
