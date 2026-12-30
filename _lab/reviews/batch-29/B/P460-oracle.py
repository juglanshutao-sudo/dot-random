from pathlib import Path
import os,random
from playwright.sync_api import sync_playwright
rng=random.Random(460);cases=[]
while len(cases)<100:
 w,l,r,g=rng.randint(320,680),rng.randint(80,160),rng.randint(60,100),rng.randint(0,32)
 if w-l-r-2*g>=48:cases.append([w,l,r,g,rng.choice(['inherit','0','8','24','32'])])
cases += [[320,160,80,16,'8'],[680,81,61,31,'0'],[540,120,80,21,'32'],[321,120,100,26,'normal' if False else 'inherit']]
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width in [1440,320]:
  q=b.new_page(viewport={'width':width,'height':844},offline=True);q.goto(Path('index.html').resolve().as_uri())
  out=q.evaluate("""cases=>cases.map(a=>{['width','left','right','gap','child'].forEach((k,i)=>document.getElementById(k).value=a[i]);document.getElementById('width').dispatchEvent(new Event('input'));let p=document.getElementById('parent'),x=p.getBoundingClientRect().x;return {rows:[Array.from(p.children).slice(0,3),Array.from(document.getElementById('sub').children),Array.from(document.getElementById('ind').children)].map(row=>row.map(y=>{let r=y.getBoundingClientRect();return [r.x-x,r.right-x,r.width]})),table:Array.from(document.querySelectorAll('#table tr')).map(tr=>Array.from(tr.children).slice(1).map(y=>Number(y.innerText))),wide:document.documentElement.scrollWidth,actual:p.getBoundingClientRect().width}})""",cases)
  for (w,l,r,g,h0),z in zip(cases,out):
   h=g if h0=='inherit' else int(h0)
   # shared subgrid gap midpoint line positions stay fixed even when gap changes
   centers=[l+g/2,w-r-g/2]
   E=[[(0,l),(l+g,w-r-g),(w-r,w)],[(0,centers[0]-h/2),(centers[0]+h/2,centers[1]-h/2),(centers[1]+h/2,w)],[(i*(w+h)/3,i*(w+h)/3+(w-2*h)/3) for i in range(3)]]
   assert abs(z['actual']-w)<.025
   for i,(row,ex) in enumerate(zip(z['rows'],E)):
    for j,((a,c,s),(x,y)) in enumerate(zip(row,ex)):
     assert max(abs(a-x),abs(c-y),abs(s-(y-x)))<.06,(w,l,r,g,h0,row,ex)
     t=z['table'][3*i+j];assert max(abs(v-k) for v,k in zip(t,[a,s,c,a-z['rows'][0][j][0]]))<.011
   assert z['wide']<=width
  # Invalid integer and inadequate central track should hide stale outputs.
  q.fill('#width','320');q.fill('#left','160');q.fill('#right','100');q.fill('#gap','32');assert q.locator('#out').is_hidden() and q.locator('#table tr').count()==0
  q.locator('#reset').click();assert q.locator('#out').is_visible() and q.locator('#table tr').count()==9
  print(width,'PASS 104 independent half-gap midpoint/track geometry cases (936 rects) incl odd gaps and child 8px, table parity, invalid middle track stale clear')
  q.close()
 b.close()
