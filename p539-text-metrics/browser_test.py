import os,pathlib,json,math
from playwright.sync_api import sync_playwright
root=pathlib.Path(__file__).parent; rec=[]
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width in [1440,320]:
  page=b.new_page(viewport={'width':width,'height':900},offline=True);err=[];page.on('pageerror',lambda e:err.append(str(e)));page.goto((root/'index.html').as_uri());page.wait_for_selector('#table tr:nth-child(30)')
  rows=page.evaluate('rows');assert len(rows)==30
  # independent rerasterization: browser canvas pixel rows, not original bounds helper
  for r in rows:
   rr=page.evaluate("""r=>{let c=document.createElement('canvas');c.width=2200;c.height=180;let q=c.getContext('2d');q.font=r.font;q.textBaseline='alphabetic';q.textAlign='left';q.direction='ltr';q.fillText(r.text,80,100);let a=q.getImageData(0,0,c.width,c.height).data;let xs=[],ys=[],count=0;for(let y=0;y<c.height;y++){let lo=c.width,hi=-1;for(let x=0;x<c.width;x++)if(a[(y*c.width+x)*4+3]){lo=Math.min(lo,x);hi=x;count++}if(hi>=0){xs.push(lo,hi);ys.push(y)}}return {x0:Math.min(...xs),x1:Math.max(...xs)+1,y0:Math.min(...ys),y1:Math.max(...ys)+1,count}}""",r)
   assert r['ink']==rr and abs(r['advance']-r['domWidth'])<1,(r,rr)
   assert abs((rr['x1']-rr['x0'])-(r['left']+r['right']))<=3,(r,rr)
   rec.append({'width':width,'result':r,'independent':rr})
  page.locator('#t').fill(' ');assert page.locator('#metrics').inner_text()=='';page.locator('#run').click();assert page.evaluate('last.ink===null')
  page.locator('#t').fill('jiffy');page.locator('#run').click();assert page.evaluate('last.ink!==null')
  assert page.evaluate('document.documentElement.scrollWidth<=innerWidth') and not err
  page.screenshot(path=str(root/'evidence'/('desktop.png' if width==1440 else 'mobile.png')),full_page=True);page.close()
 (root/'evidence/metrics.json').write_text(json.dumps({'browser':b.version,'cases':rec},ensure_ascii=False,indent=2));b.close()
print('60 actual font/text measurements and independent alpha projection; whitespace null, invalidation, dual viewport PASS')
