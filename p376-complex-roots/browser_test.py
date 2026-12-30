from pathlib import Path
from playwright.sync_api import sync_playwright
import os,cmath,math
p=Path(__file__).parent
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width,name in [(1440,'desktop'),(320,'mobile')]:
  a=b.new_page(viewport={'width':width,'height':900});err=[];req=[];a.on('pageerror',lambda e:err.append(str(e)));a.on('request',lambda r:req.append(r.url));a.goto((p/'index.html').as_uri());a.screenshot(path=str(p/'evidence'/f'{name}.png'),full_page=True)
  for x,y,n in [(1,0,32),(-1,0,2),(0,-10,3),(3,4,7),(-1,1e-9,8),(1e-9,0,1),(100,100,32),(0,0,32)]:
   for id,v in zip(['x','y','n'],[x,y,n]):a.locator('#'+id).fill(str(v))
   assert a.locator('#rows tr').count()==0;a.locator('#solve').click()
   z=complex(x,y);rows=a.locator('#rows tr').all();assert len(rows)==(1 if z==0 else n)
   for j,row in enumerate(rows):
    vals=row.locator('td').all_inner_texts();w=complex(float(vals[1]),float(vals[2]));assert abs(w**n-z)<=max(1e-14,abs(z)*1e-7),(x,y,n,w,w**n)
   a.locator('#branch').select_option(str(len(rows)-1));assert 'k='+str(len(rows)-1) in a.locator('#detail').inner_text()
   assert a.evaluate("Array.from(document.querySelectorAll('svg text')).every(x=>{let b=x.getBBox();return b.x>=0&&b.y>=0&&b.x+b.width<=420&&b.y+b.height<=420})")
  a.locator('#n').fill('33');a.locator('#solve').click();assert a.locator('#rows tr').count()==0
  a.locator('#n').fill('8');a.locator('#unity').click();assert a.locator('#rows tr').count()==8
  a.locator('#zero').click();assert a.locator('#rows tr').count()==1 and '重数 8' in a.locator('#info').inner_text()
  assert a.evaluate('document.documentElement.scrollWidth<=innerWidth') and not err and all(x.startswith('file:') for x in req);print(width,'PASS 8 complex sets, principal branch, zero and invalid')
 b.close()
