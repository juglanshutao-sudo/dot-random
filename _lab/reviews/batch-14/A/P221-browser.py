import sys,os,math
from pathlib import Path
from playwright.sync_api import sync_playwright
ns={};exec(Path(__file__).with_name('P221-independent.py').read_text().split('archive=json.loads')[0].replace('p=Path(sys.argv[1]).resolve()',''),ns)
p=Path(sys.argv[1])
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in (320,1440):
  page=b.new_page(viewport={'width':w,'height':900},offline=True);err=[];net=[];page.on('pageerror',lambda e:err.append(str(e)));page.on('request',lambda r:net.append(r.url) if r.url.startswith(('http:','https:')) else None);page.goto((p/'index.html').resolve().as_uri())
  for n,k,s,t in [(1,1,0,'ramp'),(2000,2000,4294967295,'step'),(2000,1,4294967295,'periodic'),(120,12,0,'periodic')]:
   for a,v in [('n',n),('k',k),('seed',s)]:page.fill('#'+a,str(v))
   page.select_option('#type',t);assert not page.locator('#table').inner_text() and not page.locator('#plot line').count();page.click('#run')
   exact=ns['reference'](n,k,t,s);runs=[ns['reference'](n,k,t,i) for i in range(100)]
   rows=page.locator('#table tr').all_inner_texts()[1:];assert len(rows)==4
   for i,(row,m) in enumerate(zip(rows,exact['methods'])):
    vals=row.split('\t');es=[r['methods'][i]['error'] for r in runs]
    assert vals[0]==m['name'];want=[m['mean'],m['error'],sum(es)/100,math.sqrt(sum(x*x for x in es)/100)]
    assert all(abs(float(x)-v)<=.00050001 for x,v in zip(vals[1:],want))
   # exact marks x and y represent selected sample indexes and method.
   lines=page.locator('#plot line[stroke="#276f60"]').evaluate_all('(els)=>els.map(e=>[+e.getAttribute("x1"),+e.getAttribute("y1")])')
   assert len(lines)==4*k
   for i,m in enumerate(exact['methods']):
    assert [round((x-160)*n/480-.5) for x,y in lines[i*k:(i+1)*k]]==m['ids']
   assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
  for id,v in [('n','240'),('k','24'),('seed','1'),('type','step')]:
   page.click('#run');assert page.locator('#table tr').count()==5
   if id=='type':page.select_option('#'+id,v)
   else:page.fill('#'+id,v)
   assert not page.locator('#table').inner_text() and page.locator('#plot line').count()==0
  for val in ('','0','7'):
   page.fill('#k',val);page.click('#run');assert not page.locator('#table').inner_text() and page.locator('#err').inner_text()
  assert not err and not net
  page.close();print(w,'actual singleton/full2000/one sample, exact plot sample IDs & 100seed summary, stale/invalid')
 b.close()
