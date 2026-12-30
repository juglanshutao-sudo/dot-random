from playwright.sync_api import sync_playwright
from pathlib import Path
import sys
id=int(sys.argv[1])
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
 for w in (320,1440):
  q=b.new_page(offline=True,viewport={'width':w,'height':900});err=[];req=[];q.on('pageerror',lambda e:err.append(str(e)));q.on('request',lambda r:req.append(r.url));q.goto(Path('index.html').resolve().as_uri())
  def fill(k,v):q.locator('#'+k).fill(str(v))
  def click(k):q.locator('#'+k).click()
  def bbox(k):
   data=q.locator('#'+k).evaluate("""s=>{let b=s.getBBox(),v=s.viewBox.baseVal;return [b.x,b.y,b.width,b.height,v.x,v.y,v.width,v.height]}""")
   x,y,bw,bh,vx,vy,vw,vh=data
   assert x>=vx-1 and y>=vy-1 and x+bw<=vx+vw+1 and y+bh<=vy+vh+1,(w,k,data)
  if id==305:
   for Bi,Fo,N in [(5,.05,64),(.01,10,64),(5,.05,1)]:
    for k,v in zip(['Bi','Fo','N'],[Bi,Fo,N]):fill(k,v)
    click('solve');assert q.locator('#result tr').count()==3;bbox('plot')
  if id==314:
   names=['W'*14+str(i).zfill(2) for i in range(60)];fill('graph','\n'.join(n+': '+(names[i-1] if i else '') for i,n in enumerate(names)));fill('a',names[-1]);fill('b',names[-2]);click('run')
   assert q.locator('#diagram circle').count()==60 and names[-2] in q.locator('#bases').inner_text();bbox('diagram')
  if id==317:
   fill('n',2048);fill('k',2047);fill('seed',4294967295);q.locator('#type').select_option('sorted');click('run');q.locator('#policy').select_option('first');assert q.locator('#trace tr').count()>1000
  if id==318:
   fill('data',','.join(['1000000']*33));click('run');assert q.locator('#steps tr').count()==32 and '31000000000000000000' in q.locator('#result').inner_text()
  if id==319:
   fill('text','Z'*256);click('encode');assert q.locator('#table tr').count()==258;click('decode');assert q.locator('#text').input_value()=='Z'*256
  if id==315:
   fill('n',200);fill('seed',4294967295);q.locator('#kind').select_option('skew');click('run');assert '多重集相同' in q.locator('#status').inner_text()
   assert q.locator('#input').evaluate('e=>e.scrollWidth<=e.clientWidth+1')
  if id==320:
   fill('g','.99');fill('s','1');fill('step','-1');fill('n','2000');click('run');assert q.locator('#trace tr').count()==2001
  if id==316:
   fill('source','\n'.join(['A'*24+',10000000,10000000']*200));click('run');assert q.locator('#rows tr').count()==200 and '200 行' in q.locator('#status').inner_text()
  assert q.evaluate('document.documentElement.scrollWidth<=innerWidth') and not err and all(x.startswith(('file:','blob:','data:','about:')) for x in req)
  print(id,w,'PASS max legal')
  q.close()
 b.close()
