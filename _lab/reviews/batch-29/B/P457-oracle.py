from pathlib import Path
import random,os,re
from playwright.sync_api import sync_playwright
rng=random.Random(457)
cases=[(rng.randint(160,680),rng.randint(160,680))for i in range(45)]+[(360,519),(359,520),(520,359),(680,160)]
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 page=b.new_page(viewport={'width':1440,'height':844},offline=True);page.goto(Path('index.html').resolve().as_uri());errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
 for w in [1440,320,699,700,1099,1100]:
  page.set_viewport_size({'width':w,'height':844});page.wait_for_function("document.getElementById('status').textContent.includes(innerWidth+'px')")
  results=page.evaluate("""cases=>cases.map(([a,b])=>{document.getElementById('a').value=a;document.getElementById('b').value=b;document.getElementById('a').dispatchEvent(new Event('input'));return {panels:['aCQ','aMQ','bCQ','bMQ'].map(k=>{let el=document.getElementById(k),g=el.children[0],x=g.getBoundingClientRect(),r=el.getBoundingClientRect();return [r.width,[...g.children].map(y=>{let c=y.getBoundingClientRect();return [c.x-x.x,c.y-x.y,c.width,c.height]}),getComputedStyle(g).getPropertyValue('--layout').trim()]}),labels:['mA','mB'].map(k=>document.getElementById(k).innerText),doc:document.documentElement.scrollWidth}})""",cases)
  media=1+(w>=700)+(w>=1100)
  for (a,c),z in zip(cases,results):
   expected=[1+(a>=360)+(a>=520),media,1+(c>=360)+(c>=520),media]
   for width,n,(actual,positions,style) in zip([a,a,c,c],expected,z['panels']):
    assert abs(actual-width)<.03 and int(style)==n
    assert len(positions)==3
    # Count actual first-row item starts rather than app's computed template split.
    assert sum(abs(v[1])<.01 for v in positions)==n
    cw=(width-8*(n-1))/n
    for j,(x,y,cellw,cellh) in enumerate(positions):
     assert abs(x-j%n*(cw+8))<.05 and abs(y-(j//n)*70)<.03 and abs(cellw-cw)<.05 and abs(cellh-62)<.03,(w,width,n,positions)
   for width,n,txt in zip([a,c],expected[::2],z['labels']):
    assert txt==f'{width:.1f}px · 容器 {n}列 / 视口 {media}列'
   assert z['doc']<=w
  print(w,'PASS 49 additional width pairs, actual native coordinate geometry / computed CSS var / displayed labels match; responsive viewport resize')
 assert not errors
 b.close()
