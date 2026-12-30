import os,sys
from pathlib import Path
from playwright.sync_api import sync_playwright
path=Path(sys.argv[1]).resolve()
with sync_playwright() as s:
 b=s.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in [1440,320]:
  p=b.new_page(viewport={'width':w,'height':844},offline=True);errs=[];p.on('pageerror',lambda e:errs.append(str(e)));p.goto(path.as_uri())
  for n,edges in [(1,'1>1'),(18,','.join(f'{i}>{i}' for i in range(1,19))),(18,','.join(f'{i}>{j}' for i in range(1,19) for j in range(1,19))) ]:
   p.fill('#n',str(n));p.fill('#edges',edges);p.click('#go')
   assert '合法顺序 0 条' in p.locator('#result').inner_text()
   bad=p.evaluate("""()=>{let s=document.querySelector('#graph svg'),v=s.viewBox.baseVal;return [...s.querySelectorAll('circle,text,line,path:not(defs *)')].flatMap(el=>{let r=el.getBBox();return r.x<v.x+1 || r.y<v.y+1 || r.x+r.width>v.x+v.width-1 || r.y+r.height>v.y+v.height-1 ? [[el.tagName,r.x,r.y,r.width,r.height]]:[]})}""")
   assert not bad,(n,w,bad)
   assert p.evaluate('document.documentElement.scrollWidth<=innerWidth')
  assert not errs;print(w,'PASS self-loops all 18 nodes and full 324-edge graph shapes/text bounded; mobile no overflow')
  p.close()
 b.close()
