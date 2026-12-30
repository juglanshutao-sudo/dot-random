import os,pathlib,json,itertools,math
from playwright.sync_api import sync_playwright
root=pathlib.Path(__file__).parent;cases=[]
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in [1440,320]:
  page=b.new_page(viewport={'width':w,'height':900},offline=True);err=[];page.on('pageerror',lambda e:err.append(str(e)));page.goto((root/'index.html').as_uri())
  for f,n in itertools.product([72,96,120],[35,60,85]):
   page.locator('#f').select_option(str(f));page.locator('#n').select_option(str(n));r=page.evaluate('records');assert r[0]['rects']==r[1]['rects']
   for a in r:
    assert a['float']==[0,0,f,f] and a['box'][0]==240
    for i,v in enumerate(a['rects']):
     line=round((v[1]-a['rects'][0][1])/24);y=line*24
     expected=0 if y>=f else f if a['mode']!='circle' else f/2+math.sqrt((f/2)**2-max(0,y-f/2,f/2-y-24)**2)
     assert abs(v[0]-expected)<1.5,(a['mode'],f,n,line,v,expected)
    cases.append({'viewport':w,'actual':a})
   assert r[2]['rects'][0][0]<r[0]['rects'][0][0]
  page.locator('#f').select_option('120');page.locator('#n').select_option('60');assert page.evaluate('records[2].rects[0][0]<records[0].rects[0][0]')
  assert page.evaluate('document.documentElement.scrollWidth<=innerWidth') and not err;page.screenshot(path=str(root/'evidence'/('desktop.png' if w==1440 else 'mobile.png')),full_page=True);page.close()
 (root/'evidence/geometry.json').write_text(json.dumps({'browser':b.version,'cases':cases},indent=2));b.close()
print('54 real CSS shape-outside states/text range geometry and dual viewport PASS')
