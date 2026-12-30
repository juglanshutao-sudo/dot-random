import os
from playwright.sync_api import sync_playwright
from pathlib import Path
import sys, math
id=sys.argv[1];p=next(Path(__file__).resolve().parents[4].glob('p'+id+'-*'))
with sync_playwright() as s:
 b=s.chromium.launch(executable_path=os.environ.get('CHROME_BIN','/usr/bin/chromium'),args=['--no-sandbox'])
 for w in [1440,320]:
  q=b.new_page(offline=True,viewport={'width':w,'height':844},accept_downloads=True);err=[];req=[]
  q.on('pageerror',lambda e:err.append(str(e)));q.on('request',lambda r:req.append(r.url))
  q.goto((p/'index.html').as_uri())
  if id=='335':
   a=','.join(['9'*30]*128);q.locator('#a').fill(a);q.locator('#b').fill(a);q.locator('#run').click()
   assert '逐项相等 是' in q.locator('#result').inner_text()
   assert str(128*(10**30-1)**2) in q.locator('#table').inner_text()
  elif id=='336':
   q.locator('#n').fill('100');q.locator('#r').fill(str(math.factorial(100)-1));q.locator('#unrank').click();assert q.locator('#perm').input_value()==','.join(map(str,range(99,-1,-1)))
   q.locator('#rank').click();assert q.locator('#r').input_value()==str(math.factorial(100)-1)
  elif id=='330':
   r='u+x,'*124+'g=r';q.locator('#initial').fill('000');q.locator('#source').fill(r);q.locator('#run').click();assert q.locator('#mode').inner_text().startswith('140')
  elif id=='331':
   q.locator('#kind').select_option('ties');q.locator('#k').fill('16');q.locator('#n').fill('100');q.locator('#seed').fill('4294967295');q.locator('#run').click()
   with q.expect_download() as d:q.locator('#download').click()
   import json
   x=json.loads(d.value.path().read_text());assert x['heap']['out']==x['pair']['out'] and len(x['heap']['out'])==1600
  elif id=='321':
   q.locator('#i1').fill('1');q.locator('#i2').fill('9');q.locator('#i3').fill('10')
   for i in range(1,4):q.locator('#w'+str(i)).fill('3')
   q.locator('#T').fill('20');q.locator('#N').fill('10000');q.locator('#solve').click()
   assert q.locator('#table tr').count()==2
   assert q.locator('svg text').evaluate_all('(xs)=>xs.every(x=>{let b=x.getBBox(),v=x.ownerSVGElement.viewBox.baseVal;return b.x>=v.x-1 && b.y>=v.y-1&&b.x+b.width<=v.x+v.width+1&&b.y+b.height<=v.y+v.height+1})')
  assert q.evaluate('document.documentElement.scrollWidth<=innerWidth'),(id,w,q.evaluate('document.documentElement.scrollWidth'))
  assert not err and all(x.startswith(('file:','blob:','about:')) for x in req)
  print(id,w,'maximum legal input PASS');q.close()
 b.close()
