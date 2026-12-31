from native import *
from importlib.machinery import SourceFileLoader
R=SourceFileLoader('R',str(Path(__file__).with_name('P668-oracle.py'))).load_module()
with pages() as b:
 for w,tz in [(1440,'Pacific/Honolulu'),(320,'Europe/Berlin')]:
  p=b.new_page(viewport={'width':w,'height':844},offline=True,timezone_id=tz);e=[];req=[];p.on('pageerror',lambda x:e.append(str(x)));p.on('request',lambda x:req.append(x.url)if x.url.startswith(('http://','https://'))else None);p.goto(Path('index.html').resolve().as_uri())
  for i,j in [(1,10),(3,15),(5,11),(4,2)]:
   p.select_option('#cfg',value=str(i));p.select_option('#sample',value=str(j));assert p.evaluate('last===null');p.click('#assign')
   c,s,r=p.evaluate('[M.configs[+document.getElementById("cfg").value],M.samples[+document.getElementById("sample").value],last]');R.check(s,c,r)
   assert p.locator('#clock .allowed').count()==(2 if i==1 else 1);p.click('#batch');assert p.locator('#rows tr').count()==16
   for r in p.evaluate('records'):R.check(r['s'],c,r)
  p.select_option('#cfg',value='1');p.fill('#time','23:45');assert p.evaluate('last===null');r,c=p.evaluate('[read(e),M.configs[+document.getElementById("cfg").value]]');R.check('23:45',c,r)
  done(p,e,req,w,f'4 actual assign/batch configs 64 native values, wrapped midnight range spans, manual 23:45; timezone {tz}')
