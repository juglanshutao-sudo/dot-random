from native import *
from importlib.machinery import SourceFileLoader
R=SourceFileLoader('R',str(Path(__file__).with_name('P700-oracle.py'))).load_module()
with pages()as b:
 for w,tz in [(1440,'Pacific/Honolulu'),(320,'Europe/Berlin')]:
  p=b.new_page(viewport={'width':w,'height':844},offline=True,timezone_id=tz);e=[];req=[];p.on('pageerror',lambda x:e.append(str(x)));p.on('request',lambda x:req.append(x.url)if x.url.startswith(('http://','https://'))else None);p.goto(Path('index.html').resolve().as_uri());assert p.evaluate("e.type==='week'")
  for cfg,s in [(0,5),(1,9),(1,13),(2,12),(3,15),(3,16)]:
   p.select_option('#cfg',value=str(cfg));p.select_option('#sample',value=str(s));assert p.evaluate('last===null');p.click('#assign');a=p.evaluate('last');assert a['i']==cfg and p.evaluate('+document.getElementById("sample").value')==s;R.check(a,a['s'],cfg)
  p.select_option('#cfg',value='1');p.fill('#number','2021-W02');assert p.evaluate('last===null');R.check(p.evaluate('read(e)'),'2021-W02',1)
  done(p,e,req,w,f'6 actual week config/sample assignments incl week53/epoch/step and input, timezone {tz}')
