import os
from pathlib import Path
import sys
from playwright.sync_api import sync_playwright
id=int(sys.argv[1])
cases={
 234:({'length':'600','offset':'-1000','pattern':'1,1,1,1,1,1,1,1'},'#run','#result'),
 235:({'source':'\n'.join(['x'*2000]*200),'query':'x'*2000},'#run','#result'),
 238:({'n':'32','src':'0','data':'\n'.join(f'{i},{i+1},1000000' for i in range(31))},'#run','#result'),
 239:({'grammar':'\n'.join(f'{a}->a|SS' for a in 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'),'word':'a'*24},'#run','#result'),
 240:({'n':'24','data':'\n'.join('0,0' for i in range(160))},'#run','#result')
}
params,button,result=cases[id]
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ.get('CHROME_BIN','/usr/bin/chromium'),args=['--no-sandbox'])
 for w in (320,1440):
  q=b.new_page(offline=True,viewport={'width':w,'height':900});err=[];req=[]
  q.on('pageerror',lambda e:err.append(str(e)));q.on('request',lambda r:req.append(r.url))
  q.goto(Path('index.html').resolve().as_uri())
  for k,v in params.items():q.locator('#'+k).fill(v)
  q.locator(button).click();assert q.locator(result).is_visible() and q.locator(result).inner_text()
  assert q.evaluate('document.documentElement.scrollWidth<=innerWidth') and not err and all(x.startswith(('file:','blob:','data:')) for x in req)
  print(id,w,'PASS maximum legal case',q.locator(result).inner_text()[:70])
  q.close()
 b.close()
