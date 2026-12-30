from playwright.sync_api import sync_playwright
from pathlib import Path
import random,os
rng=random.Random(473)
cases=[[rng.randint(80,640),[rng.randint(30,260)for i in range(rng.randint(1,6))],rng.choice([False,True])]for _ in range(100)]
cases += [[80,[260]*6,True],[640,[260]*6,False],[80,[30,50,30],True],[170,[80,90,80,90],True]]
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in [1440,320]:
  q=b.new_page(viewport={'width':w,'height':844},offline=True);q.goto(Path('index.html').resolve().as_uri())
  z=q.evaluate("""cases=>cases.map(([w,a,wrap])=>{document.getElementById('parent').value=w;document.getElementById('atoms').value=a.join(',');document.getElementById('wrap').checked=wrap;document.getElementById('atoms').dispatchEvent(new Event('input'));return {rows:['min','max','fit'].map(k=>{let el=document.getElementById(k),r=el.getBoundingClientRect();return [r.width,r.height,[...el.querySelectorAll('.atom')].map(c=>{let s=c.getBoundingClientRect();return [s.x-r.x,s.y-r.y,s.width,s.height]})]}),metrics:['mMin','mMax','mFit'].map(k=>document.getElementById(k).innerText),doc:document.documentElement.scrollWidth}})""",cases)
  for (width,a,wrap),r in zip(cases,z):
   mx=sum(a);mn=max(a)if wrap else mx;fit=min(mx,max(mn,width))
   for actual,e,txt in zip(r['rows'],[mn,mx,fit],r['metrics']):
    W,H,rects=actual;assert abs(W-e)<.03 and len(rects)==len(a)
    x=y=0
    for v,(rx,ry,rw,rh) in zip(a,rects):
     if x and x+v>e:x=0;y+=32
     assert max(abs(rx-x),abs(ry-y),abs(rw-v),abs(rh-32))<.03;x+=v
    assert abs(H-(y+32))<.03 and txt==f'{W:.2f} × {H:.2f}px · {1+y//32} 行'
   assert r['doc']<=w
  print(w,'PASS 104 additional native intrinsic sizing cases, all min/max/fit dimension and greedy line positions, metric text and no whole-page overflow')
  q.close()
 b.close()
