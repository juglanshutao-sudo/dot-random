import os
from pathlib import Path
from playwright.sync_api import sync_playwright
import random,json,urllib.parse
r=random.Random(93)
with sync_playwright() as s:
 b=s.chromium.launch(executable_path=os.environ.get('CHROME_BIN','/usr/bin/chromium'),args=['--no-sandbox'])
 for w in [1440,320]:
  q=b.new_page(offline=True,viewport={'width':w,'height':844});q.goto(Path('index.html').resolve().as_uri());cases=[]
  for j in range(72):
   cases.append({'title':r.choice(['','汉🙂 *!~+','x'*200]),'note':r.choice(['','\n换\n行','α&=+?','🙂~*']), 'dis':r.choice([True,False]),'red':r.choice([True,False]),'blue':r.choice([True,False]),'mode':r.choice(['fast','slow',None]),'tags':[t for t in ['a','b','x'] if r.randrange(2)],'submit':r.choice(['run','submitA','submitB'])})
  out=q.evaluate("""data=>data.map(z=>{let $=id=>document.getElementById(id);$('title').value=z.title;$('note').value=z.note;$('disable').checked=z.dis;$('disable').dispatchEvent(new Event('input',{bubbles:true}));$('red').checked=z.red;$('blue').checked=z.blue;$('fast').checked=z.mode==='fast';$('slow').checked=z.mode==='slow';[...$('tags').options].forEach(o=>o.selected=z.tags.includes(o.value));$(z.submit).click();return [JSON.parse($('entries').textContent),$('query').textContent,$('check').textContent,document.documentElement.scrollWidth]})""",cases)
  for z,(a,url,status,sw) in zip(cases,out):
   exp=[] if z['dis'] else [['title',z['title']]];exp += [['serial','R-01'],['note',z['note']]]
   exp += [['color',k] for k in ['red','blue'] if z[k]]
   if z['mode']:exp.append(['mode',z['mode']])
   exp += [['tag',k] for k in ['a','b'] if k in z['tags']]
   if z['submit']!='run':exp.append(['action','preview' if z['submit']=='submitA' else 'save'])
   enc=lambda x:urllib.parse.quote_plus(x,safe='*').replace('~','%7E')
   assert a==exp and url=='&'.join(enc(k)+'='+enc(v) for k,v in exp) and '吻合' in status and sw<=w
  print(w,'PASS 72 independent generated native entry/submitter cases and Python percent-encoding');q.close()
 b.close()
