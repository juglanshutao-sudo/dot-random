import os
from playwright.sync_api import sync_playwright
from pathlib import Path
import random,itertools
r=random.Random(78)
with sync_playwright() as s:
 b=s.chromium.launch(executable_path=os.environ.get('CHROME_BIN','/usr/bin/chromium'),args=['--no-sandbox'])
 for w in [1440,320]:
  q=b.new_page(offline=True,viewport={'width':w,'height':844});q.goto(Path('index.html').resolve().as_uri())
  cases=[]
  for mode in ['visible','hidden','clip']:
   for top in [0,1,37,80]:
    for scroll in [0,1,59,60,139,240,319,320,340]+[r.randrange(341) for j in range(5)]:cases.append([mode,top,scroll])
  results=q.evaluate("""data=>data.map(([mode,t,sc])=>{let m=document.querySelector('#mode'),top=document.querySelector('#top'),scroll=document.querySelector('#scroll');m.value=mode;top.value=t;scroll.value=sc;document.querySelector('#run').click();const p=document.querySelector('#port'),e=document.querySelector('#sticky');return [p.scrollTop,e.getBoundingClientRect().top-p.getBoundingClientRect().top,document.querySelector('#pos').innerText,document.documentElement.scrollWidth]})""",cases)
  for (mode,t,sc),(actualScroll,y,txt,sw) in zip(cases,results):
   assert actualScroll==sc and '吻合' in txt and sw<=w
   ref=60-sc+t if mode=='hidden' else min(320-sc,max(t,60-sc))
   assert abs(y-ref)<.03
  q.close();print('PASS',w,len(cases),'independent native scroll coordinates including sticky engagement and lower bound')
 b.close()
