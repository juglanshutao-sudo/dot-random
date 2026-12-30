from pathlib import Path
import os,itertools
from playwright.sync_api import sync_playwright
modes=['direct','desc','next','later','strong','where','invalid','pseudo']
# relative specificity, independently count .card plus parameter's maximum specificity;
# shared .fixture prefix cancels and later equal-strength rival rule wins.
weights={'direct':(0,2,0),'desc':(0,2,0),'next':(0,3,0),'later':(0,3,0),'strong':(1,1,0),'where':(0,1,0),'invalid':None,'pseudo':None}
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ.get('CHROME_BIN',os.environ.get('CHROME_BIN','/usr/bin/chromium')),args=['--no-sandbox'])
 for width in [1440,320]:
  page=b.new_page(viewport={'width':width,'height':844},offline=True);page.goto(Path('index.html').resolve().as_uri())
  corpus=[[m,list(f),v] for m,f,v in itertools.product(modes,itertools.product([False,True],repeat=3),[False,True])]
  results=page.evaluate("""cases=>cases.map(([m,f,v])=>{document.getElementById('mode').value=m;['a','b','c'].forEach((x,i)=>document.getElementById(x).checked=f[i]);document.getElementById('rival').checked=v;document.getElementById('mode').dispatchEvent(new Event('input'));let cards=Array.from(document.getElementById('fixture').children);return {flags:cards.map(x=>[...x.querySelectorAll('span')].some(y=>y.classList.contains('flag'))),direct:cards.map(x=>[...x.children].some(y=>y.classList.contains('flag'))),color:cards.map(x=>getComputedStyle(x).color),text:cards.map(x=>x.querySelector('.result').innerText),weights:document.getElementById('weights').innerText,rules:document.getElementById('liveStyles').innerText,wide:document.documentElement.scrollWidth}})""",corpus)
  for (m,flags,rival),r in zip(corpus,results):
   assert r['flags']==flags and r['direct']==[flags[0],False,flags[2]]
   W=weights[m]
   if W is None:expected=[None]*3;assert '无效' in r['weights'] and 'color: rgb(91, 58, 168)' not in r['rules']
   else:
    assert '–'.join(map(str,W)) in r['weights']
    if m=='direct':expected=r['direct']
    elif m=='next':expected=flags[1:]+[False]
    elif m=='later':expected=[any(flags[i+1:]) for i in range(3)]
    else:expected=flags
   for i,e in enumerate(expected):
    win='target' if e and (not rival or W>(0,2,0)) else ('rival' if rival else 'base')
    color={'target':'rgb(91, 58, 168)','rival':'rgb(179, 74, 18)','base':'rgb(65, 72, 85)'}[win]
    msg={'target':'目标规则获胜','rival':'竞争规则获胜','base':'基准规则'}[win]
    pref={None:'无有效选择器',True:'匹配',False:'未匹配'}[e]
    assert r['color'][i]==color and r['text'][i]==pref+' · '+msg,(m,flags,rival,r)
   assert r['wide']<=width
  print(width,'PASS 128 actual state combinations, independently inspected tree relations, computed CSS color, labels and specificity, 384 cards')
  page.close()
 b.close()
