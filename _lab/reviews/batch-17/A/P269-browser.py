import sys,os
from pathlib import Path
from playwright.sync_api import sync_playwright
ns={};exec(Path(__file__).with_name('P269-independent.py').read_text().split('raw=gzip.decompress')[0].replace('p=Path(sys.argv[1])',''),ns)
p=Path(sys.argv[1])
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in (320,1440):
  page=b.new_page(viewport={'width':w,'height':900},offline=True);err=[];net=[];page.on('pageerror',lambda e:err.append(str(e)));page.on('request',lambda r:net.append(r.url) if r.url.startswith(('http:','https:')) else None);page.goto((p/'index.html').resolve().as_uri())
  for kind,a,n in [('ergodic',[1,0],1000),('periodic',[1,0],999),('periodic',[.5,.5],0),('reducible',[.2,.3,.5],1000)]:
   page.select_option('#type',kind);page.fill('#start',','.join(map(str,a)));page.fill('#steps',str(n));assert not page.locator('#table tr').count();page.click('#run');rows=page.locator('#table tr').all_inner_texts()[1:];assert len(rows)==n+1
   for t,row in enumerate(rows):
    current,avg,target=ns['closed'](kind,a,t);want=[*current,*avg,sum(abs(current-target))/2,sum(abs(avg-target))/2]
    vals=row.split('\t');assert int(vals[0])==t
    got=[float(v) for field in vals[1:] for v in field.split(',')]
    assert len(got)==len(want) and all(abs(x-y)<.000005001 for x,y in zip(got,want))
   assert page.locator('#plot polyline').count()==2 and page.evaluate('document.documentElement.scrollWidth <= innerWidth')
  for val in ['1,0','-1,1,1','1,1,1','1,,0']:
   page.fill('#start',val);page.click('#run');assert not page.locator('#table tr').count() and page.locator('#err').inner_text()
  page.select_option('#type','periodic');assert not page.locator('#table tr').count() and page.locator('#start').input_value()=='1,0';page.fill('#steps','1001');page.click('#run');assert not page.locator('#table tr').count()
  assert not err and not net
  page.close();print(w,'actual 1000-state table/TV all rows & periodic odd and zero/absorption, stale and invalid')
 b.close()
