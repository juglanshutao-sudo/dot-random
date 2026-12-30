import sys,os,json
from pathlib import Path
from playwright.sync_api import sync_playwright
ns={};exec(Path(__file__).with_name('P235-independent.py').read_text().split('archive=json.loads')[0].replace('p=Path(sys.argv[1]).resolve();',''),ns)
p=Path(sys.argv[1]);archive=json.loads((p/'evidence/experiment.json').read_text())
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in (320,1440):
  page=b.new_page(viewport={'width':w,'height':900},offline=True,accept_downloads=True);err=[];net=[];page.on('pageerror',lambda e:err.append(str(e)));page.on('request',lambda r:net.append(r.url) if r.url.startswith(('http:','https:')) else None);page.goto((p/'index.html').resolve().as_uri())
  def check(a,q):
   page.fill('#source','\n'.join(a));page.fill('#query',q);assert page.locator('#result').is_hidden();page.click('#run');assert page.locator('#result').is_visible();z=ns['audit'](a,q)
   want=[]
   for f in ns['forms']:
    matches=', '.join(map(str,z['matches'][f])) or '无';groups=' '.join('['+','.join(map(str,g))+']' for g in z['groups'][f][:20]) or '无'
    want.append(f"{f} · 唯一 {z['unique'][f]} / {len(a)} · 重复组 {len(z['groups'][f])} · 匹配行 {matches} · 重复行组 {groups}")
   assert page.locator('#rows .row').all_inner_texts()==want
   assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
  check(['é','e\u0301','①','1','A','a',' ','\u00a0'],'é')
  check(['é' if i%2 else 'e\u0301' for i in range(200)],'é')
  check(['😀'*1000,'😀'*999],'😀'*1000)
  check(['']*3,'')
  page.fill('#source','x\n'*200+'x');page.click('#run');assert page.locator('#result').is_hidden() and page.locator('#error').inner_text()
  page.click('#all');assert page.locator('#result').is_visible()
  with page.expect_download() as d:page.click('#export')
  assert json.loads(Path(d.value.path()).read_text())==archive
  assert page.evaluate('document.documentElement.scrollWidth <= innerWidth') and not err and not net
  page.close();print(w,'actual 200 canonically matching lines, max2000 UTF16, empty lines, invalid count/stale and full84 JSON export')
 b.close()
