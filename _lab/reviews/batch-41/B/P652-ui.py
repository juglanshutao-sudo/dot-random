from native import *
from importlib.machinery import SourceFileLoader
R=SourceFileLoader('R',str(Path(__file__).with_name('P652-oracle.py'))).load_module()
with pages() as b:
 for w,tz in [(1440,'Pacific/Honolulu'),(320,'Asia/Tokyo')]:
  p=b.new_page(viewport={'width':w,'height':844},offline=True,timezone_id=tz);e=[];req=[];p.on('pageerror',lambda x:e.append(str(x)));p.on('request',lambda r:req.append(r.url)if r.url.startswith(('http://','https://'))else None);p.goto(Path('index.html').resolve().as_uri())
  for cfg,idx in [(1,3),(2,10),(3,14),(5,0)]:
   p.select_option('#cfg',value=str(cfg));p.select_option('#sample',value=str(idx));assert p.evaluate('last===null');p.click('#assign')
   c,s,r=p.evaluate('[M.configs[+document.getElementById("cfg").value],M.samples[+document.getElementById("sample").value],last]');R.check(s,c,r)
   p.click('#batch');assert p.locator('#rows tr').count()==15
   for r in p.evaluate('records'):R.check(r['s'],c,r)
  p.fill('#date','2024-02-29');assert p.evaluate('last===null');r,c=p.evaluate('[read(e),M.configs[+document.getElementById("cfg").value]]');R.check('2024-02-29',c,r)
  done(p,e,req,w,f'4 actual assign/batch configs and 60 native values, manual leap day, stale; timezone {tz}')
