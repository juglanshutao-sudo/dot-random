import sys,os,json
from pathlib import Path
from playwright.sync_api import sync_playwright
ns={};exec(Path(__file__).with_name('P283-independent.py').read_text().split('archive=json.loads')[0].replace('p=Path(sys.argv[1])',''),ns)
p=Path(sys.argv[1]);archive=json.loads((p/'evidence/experiment.json').read_text())
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in (320,1440):
  page=b.new_page(viewport={'width':w,'height':900},offline=True,accept_downloads=True);err=[];net=[];page.on('pageerror',lambda e:err.append(str(e)));page.on('request',lambda r:net.append(r.url) if r.url.startswith(('http:','https:')) else None);page.goto((p/'index.html').resolve().as_uri())
  example=next(r for r in archive if not r['lastCost'] and r['optimal']['cost']<r['greedy']['cost'])
  for words,width,last in [(example['words'],example['width'],False),(example['words'],example['width'],True),(['x'*80]*200,80,False),(['x']*200,5,True),(['abcdefgh','a','b','ccccccc'],10,True)]:
   txt=' '.join(words)
   if len(txt)>1000:page.locator('#source').evaluate("(el,v)=>{el.value=v;el.dispatchEvent(new InputEvent('input',{bubbles:true,inputType:'insertFromPaste'}))}",txt)
   else:page.fill('#source',txt)
   page.fill('#width',str(width));page.select_option('#last','cost' if last else 'free');assert page.locator('#result').is_hidden();page.click('#run');assert page.locator('#result').is_visible()
   r=ns['reference'](words,width,last)
   for key in ['greedy','optimal']:
    expected=[' '.join(l['words'])+f" | 余 {width-l['length']} · 代价 {l['cost']}" for l in r[key]['lines']]
    assert page.locator('#'+key+' .row').all_inner_texts()==expected
   assert page.locator('#status').inner_text()==f"Greedy {r['greedy']['cost']} / DP {r['optimal']['cost']}；减少 {r['greedy']['cost']-r['optimal']['cost']}；检查 {r['greedy']['checks']} / {r['optimal']['checks']}"
   assert page.evaluate('document.documentElement.scrollWidth <= innerWidth'),(w,width,len(words),page.evaluate('document.documentElement.scrollWidth'))
  for s,width in [('',5),('abcdef',5),('中文',5),('x',81),(' '.join(['a']*201),5)]:
   page.fill('#source',s);page.fill('#width',str(width));page.click('#run');assert page.locator('#result').is_hidden() and page.locator('#error').inner_text()
  with page.expect_download() as d:page.click('#export')
  assert json.loads(Path(d.value.path()).read_text())==archive
  assert not err and not net
  page.close();print(w,'actual greedy counterexample, last rule, 200x80 legal words paste, width5/invalid/stale, full432 JSON')
 b.close()
