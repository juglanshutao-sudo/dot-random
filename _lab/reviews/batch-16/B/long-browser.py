from playwright.sync_api import sync_playwright
from pathlib import Path
import sys,datetime
id=int(sys.argv[1])
cases={
249:{'w1':'3839','w2':'3840','s1':'511.9999999999','s2':'1.0000000001'},
250:{'start':'20240101T000000Z','interval':'1','minutes':'1440','days':'MO,TU,WE,TH,FR,SA,SU','end':'100','except':'\n'.join((datetime.datetime(2024,1,1)+datetime.timedelta(days=i)).strftime('%Y%m%dT%H%M%SZ') for i in range(50))},
254:{'n':'40','data':'\n'.join(f'{i},{(i+1)%39}' for i in range(39))},
255:{'text':'a'*1000,'patterns':'\n'.join(['a'*64]+[chr(65+i)*64 for i in range(26)]+['b'*64,'😀'*64,'甲'*64])},
256:{'data':'\n'.join('-1000000,1000000' for i in range(160)),'l':'-1000000','r':'1000000'}
}
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
 for w in (320,1440):
  q=b.new_page(offline=True,viewport={'width':w,'height':900});err=[];req=[];q.on('pageerror',lambda e:err.append(str(e)));q.on('request',lambda r:req.append(r.url))
  q.goto(Path('index.html').resolve().as_uri())
  if id==250:q.locator('#stop').select_option('count')
  for k,v in cases[id].items():q.locator('#'+k).fill(v)
  q.locator('#run').click()
  if id==249:assert q.locator('#result').is_visible() and q.locator('#rows tr').count()>=3
  if id==250:assert '候选 100 · 实际 50 · 排除 50' in q.locator('#summary').inner_text()
  if id==254:assert '奇圈长度 39' in q.locator('#result').inner_text()
  if id==255:assert '命中 937 次' in q.locator('#result').inner_text()
  if id==256:assert '命中 160 项' in q.locator('#result').inner_text()
  assert q.evaluate('document.documentElement.scrollWidth<=innerWidth') and not err and all(x.startswith(('file:','blob:','data:','about:')) for x in req)
  print(id,w,'PASS extreme legal content')
  q.close()
 b.close()
