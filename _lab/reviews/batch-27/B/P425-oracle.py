import os
from playwright.sync_api import sync_playwright
from pathlib import Path
import random
r=random.Random(1234)
with sync_playwright() as s:
 b=s.chromium.launch(executable_path=os.environ.get('CHROME_BIN','/usr/bin/chromium'),args=['--no-sandbox'])
 for w in [1440,320]:
  q=b.new_page(offline=True,viewport={'width':w,'height':844});q.goto(Path('index.html').resolve().as_uri())
  data=[[2,60,16,True],[4,60,16,False],[2,61,16,False],[3,239,16,True]]
  data += [[r.randrange(2,5),r.randrange(60,241),r.randrange(1,17),bool(r.randrange(2))] for _ in range(80)]
  z=q.evaluate("""arr=>arr.map(c=>{['columns','height','cards'].forEach((k,i)=>document.getElementById(k).value=c[i]);document.getElementById('avoid').checked=c[3];document.getElementById('cards').dispatchEvent(new Event('input'));return ['auto','balance'].map(k=>{let p=document.getElementById(k);let cards=[...p.children].map(card=>[...card.children].map(span=>{let r=span.getBoundingClientRect();return [r.x,r.height]}));return [cards,document.getElementById('stat-'+k).textContent,p.scrollWidth,document.documentElement.scrollWidth]})})""",data)
  import re
  for (columns,height,n,avoid),spec in zip(data,z):
   for cards,txt,scroll,sw in spec:
    assert len(cards)==n and all(len(c)==3 for c in cards)
    xgroups=[set(round(x,2) for x,h in card) for card in cards]
    assert all(h==20 for card in cards for x,h in card)
    occupied=len(set().union(*xgroups));frag=sum(map(len,xgroups));split=sum(len(group)>1 for group in xgroups)
    nums=list(map(int,re.findall(r'\d+',txt)));assert nums==[occupied,frag,split,scroll],(txt,nums,occupied,frag,split,scroll)
    if avoid:assert split==0
    assert sw<=w
  print(w,'PASS 84 independent card child-span fragment/occupied-column counts, mode pairs and overflow, 168 native layout measurements');q.close()
 b.close()
