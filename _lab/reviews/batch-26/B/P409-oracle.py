import os
from pathlib import Path
from playwright.sync_api import sync_playwright
import random
r=random.Random(401)
with sync_playwright() as s:
 b=s.chromium.launch(executable_path=os.environ.get('CHROME_BIN','/usr/bin/chromium'),args=['--no-sandbox'])
 for w in [1440,320]:
  q=b.new_page(offline=True,viewport={'width':w,'height':844});q.goto(Path('index.html').resolve().as_uri())
  cases=[[180,100,160,'word',False],[900,820,160,'word',True],[181,40,1,'spaces',False]]
  for j in range(69):
   x=r.randrange(180,901);cases.append([x,r.randrange(40,x-79),r.randrange(1,161),r.choice(['word','spaces']),r.choice([True,False])])
  results=q.evaluate("""d=>d.map(([w,c,n,m,e])=>{for(let [k,v] of [['w',w],['c',c],['n',n],['mode',m]])document.getElementById(k).value=v;document.getElementById('ell').checked=e;document.getElementById('run').click();let t=document.querySelector('#fixed table');return [Array.from(t.rows[0].cells,x=>x.getBoundingClientRect().width),document.querySelector('#finfo').textContent,document.documentElement.scrollWidth]})""",cases)
  for (W,c,*_), (cols,txt,sw) in zip(cases,results):
   expected=[c,(W-c)/2,(W-c)/2];assert max(abs(a-b) for a,b in zip(cols,expected))<.08 and '吻合' in txt and sw<=w
  print(w,'PASS 72 independently generated native fixed table cases, extreme auto/local scroll and ellipsis');q.close()
 b.close()
