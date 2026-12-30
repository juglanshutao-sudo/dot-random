import sys,os,collections
from pathlib import Path
from playwright.sync_api import sync_playwright
ns={};exec(Path(__file__).with_name('P205-independent.py').read_text().split('archive=json.loads')[0].replace('p=Path(sys.argv[1]).resolve()',''),ns)
p=Path(sys.argv[1])
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width in (320,1440):
  page=b.new_page(viewport={'width':width,'height':900},offline=True);err=[];net=[];page.on('pageerror',lambda e:err.append(str(e)));page.on('request',lambda r:net.append(r.url) if r.url.startswith(('http:','https:')) else None);page.goto((p/'index.html').resolve().as_uri())
  def check(n,ops):
   page.fill('#n',str(n));text='\n'.join(f"{x['op']} {x['u']} {x['v']}" for x in ops)
   if len(ops)>1000:page.locator('#ops').evaluate("(el,v)=>{el.value=v;el.dispatchEvent(new InputEvent('input',{bubbles:true,inputType:'insertFromPaste'}))}",text)
   else:page.fill('#ops',text)
   assert not page.locator('#check').inner_text();page.click('#run');a,b=ns['ref'](n,ops)
   assert page.locator('#check').inner_text()==f"全部 {len(a['answers'])} 次查询一致：是"
   assert page.locator('#answers tr').all_inner_texts()[1:]==[f"{x['t']}\t{x['u']}—{x['v']}\t"+('连通' if x['connected'] else '不连通') for x in a['answers']]
   assert page.locator('#intervals tr').all_inner_texts()[1:]==[f"{x['u']}—{x['v']}\t[{x['l']},{x['r']})" for x in a['intervals']]
   assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
  check(1,[]);check(1,[dict(op='?',u=0,v=0)]);check(64,ns['generate'](64,2000,0))
  for bad in ['+ 0 1\n+ 1 0','- 0 1','+ 0 0','? 0 64']:
   page.fill('#ops',bad);page.click('#run');assert not page.locator('#check').inner_text() and page.locator('#err').inner_text()
  page.fill('#seed','0');page.click('#generate');assert '次查询一致：是' in page.locator('#check').inner_text()
  assert not err and not net and page.evaluate('document.documentElement.scrollWidth <= innerWidth')
  page.close();print(width,'actual max2000 events/64 vertices, independent answer/interval tables, singleton/empty/invalid/stale/generator')
 b.close()
