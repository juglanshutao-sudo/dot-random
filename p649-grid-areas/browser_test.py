import os,pathlib,json
from playwright.sync_api import sync_playwright
root=pathlib.Path(__file__).parent;cases=[]
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in [1440,320]:
  page=b.new_page(viewport={'width':w,'height':900},offline=True);err=[];page.on('pageerror',lambda e:err.append(str(e)));page.goto((root/'index.html').as_uri())
  for i in range(7):
   page.locator('#preset').select_option(value=str(i));r=page.evaluate('record');good=i not in [2,3,4];assert r['supports']==good and bool(r['accepted'])==good
   wanted=r['c'] if good else ['a a b','c c b'];assert r['computed']==' '.join('"'+x+'"' for x in wanted),(r,wanted)
   for item in r['items']:
    pts=[(x,y) for y,rr in enumerate(wanted) for x,k in enumerate(rr.split()) if k==item['name']];xs,ys=zip(*pts);x0,y0=min(xs),min(ys);nx,ny=max(xs)-x0+1,max(ys)-y0+1
    assert item['rect']==[66*x0,48*y0,60*nx+6*(nx-1),42*ny+6*(ny-1)]
   cases.append({'viewport':w,'actual':r})
  page.locator('#preset').select_option(value='0');assert page.evaluate('record.supports');page.locator('#preset').select_option(value='2');assert not page.evaluate('record.supports')
  assert page.evaluate('document.documentElement.scrollWidth<=innerWidth') and not err;page.screenshot(path=str(root/'evidence'/('desktop.png' if w==1440 else 'mobile.png')),full_page=True);page.close()
 (root/'evidence/geometry.json').write_text(json.dumps({'browser':b.version,'cases':cases},indent=2));b.close()
print('14 actual grid-template-areas parsing/fallback states and named item rectangles, dual width PASS')
