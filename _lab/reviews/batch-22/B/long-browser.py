import os
from pathlib import Path
from playwright.sync_api import sync_playwright
import sys,random
id=sys.argv[1];p=next(Path(__file__).resolve().parents[4].glob('p'+id+'-*'))
with sync_playwright() as s:
 b=s.chromium.launch(executable_path=os.environ.get('CHROME_BIN','/usr/bin/chromium'),args=['--no-sandbox'])
 for w in [1440,320]:
  q=b.new_page(offline=True,viewport={'width':w,'height':844});err=[];requests=[]
  q.on('pageerror',lambda e:err.append(str(e)));q.on('request',lambda r:requests.append(r.url));q.goto((p/'index.html').as_uri())
  if id=='350':
   n=12;a=10**30-1;v='\n'.join(','.join(str(a if i==j else 0) for j in range(n)) for i in range(n))
   q.locator('#data').fill(v);q.locator('#run').click();assert q.locator('#result').inner_text()=='det = '+str(a**n)
   assert q.locator('#result').evaluate('(x)=>x.scrollWidth<=x.clientWidth')
  elif id=='345':
   for vals in [[-100,200,47,2,.25,-80,80],[200,-100,-278,.25,2,80,-80],[200,200,180,2,2,-80,-80]]:
    for k,v in zip(['ox','oy','deg','sx','sy','tx','ty'],vals):q.locator('#'+k).fill(str(v))
    q.locator('#run').click();assert '吻合' in q.locator('#status').inner_text()
    assert q.locator('#plot > *').evaluate_all('(xs)=>xs.every(x=>{let b=x.getBBox(),v=x.ownerSVGElement.viewBox.baseVal;return b.x>=v.x-1&&b.y>=v.y-1&&b.x+b.width<=v.x+v.width+1&&b.y+b.height<=v.y+v.height+1})')
  elif id=='337':
   q.locator('#h').fill('10');q.locator('#ratio').fill('.0001');q.locator('#N').fill('5000');q.locator('#solve').click();assert '均已捕获' in q.locator('#status').inner_text()
   assert q.locator('#chart text').evaluate_all('(xs)=>xs.every(x=>{let b=x.getBBox(),v=x.ownerSVGElement.viewBox.baseVal;return b.x>=v.x-1&&b.y>=v.y-1&&b.x+b.width<=v.x+v.width+1&&b.y+b.height<=v.y+v.height+1})')
  elif id=='351':
   q.locator('#data').fill(','.join(['-1000000']*1001+['1000000']*999));q.locator('#run').click();assert '严格多数 -1000000' in q.locator('#result').inner_text()
   assert q.locator('#table tr').count()==2001
  elif id=='352':
   a=list(range(-10000,-9872))+list(range(9873,10001));q.locator('#data').fill(','.join(map(str,a)));q.locator('#l').fill('0');q.locator('#r').fill('256');q.locator('#k').fill('255');q.locator('#v').fill('-10000');q.locator('#run').click()
   assert q.locator('#result').inner_text()=='kth 10000；值 -10000 出现 1 次'
  elif id=='348':
   q.locator('#a').fill(','.join(['-10000000']*200));q.locator('#b').fill(','.join(['10000000']*200));q.locator('#run').click()
   assert 'UNION ALL (400行)' in q.locator('#outputs').inner_text() and 'EXCEPT ALL (200行)' in q.locator('#outputs').inner_text()
  elif id=='346':
   e='"'+'x'*4094+'"';q.locator('#etag').fill(e);q.locator('#inm').fill(e);q.locator('#run').click();assert q.locator('#code').inner_text().startswith('304')
  assert q.evaluate('document.documentElement.scrollWidth<=innerWidth'), (id,w,q.evaluate('document.documentElement.scrollWidth'))
  assert not err and all(x.startswith(('file:','about:','blob:')) for x in requests)
  print(id,w,'maximum legal input PASS');q.close()
 b.close()
