import sys,os,json
from pathlib import Path
from playwright.sync_api import sync_playwright
ns={};exec(Path(__file__).with_name('P219-independent.py').read_text().split('archive=json.loads')[0].replace("p=Path(sys.argv[1]).resolve();",""),ns)
p=Path(sys.argv[1]);archive=json.loads((p/'evidence/experiment.json').read_text())
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in (320,1440):
  page=b.new_page(viewport={'width':w,'height':900},offline=True,accept_downloads=True);err=[];net=[];page.on('pageerror',lambda e:err.append(str(e)));page.on('request',lambda r:net.append(r.url) if r.url.startswith(('http:','https:')) else None);page.goto((p/'index.html').resolve().as_uri())
  for s,base in [('1000000000000000000000',10),('1152921504606846976',3),('9007199254740993',10),('1/97',10),('-0.1',2),('0.5',2),('999999999999999999999999999999',2)]:
   page.fill('#source',s);page.fill('#base',str(base));assert page.locator('#result').is_hidden();page.click('#run');assert page.locator('#result').is_visible()
   q=abs(ns['Fraction'](s));i=int(float(q.numerator)/float(q.denominator));encoded=ns['encode'](i,base)
   status=page.locator('#status').inner_text();assert ('整数部分 '+('-' if s.startswith('-') and q else '')+encoded) in status
   assert ('整数一致' if i==q.numerator//q.denominator else '整数不同') in status
   pref=page.locator('#prefix').inner_text();assert len(pref)==32 and int(pref,base)==(q.numerator%q.denominator*base**32)//q.denominator
   af=page.locator('#approx span').all_text_contents();bad=[j for j,c in enumerate(af) if c!=pref[j]]
   assert page.locator('#approx .bad').count()==len(bad)
   assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
  for s,base in [('1/0',10),('',3),('1/2',1),('1e2',10)]:
   page.fill('#source',s);page.fill('#base',str(base));page.click('#run');assert page.locator('#result').is_hidden() and page.locator('#error').inner_text()
  with page.expect_download() as d:page.click('#export')
  assert json.loads(Path(d.value.path()).read_text())==archive
  assert not err and not net
  page.close();print(w,'actual representable 10^21 and 2^60 vs unrepresentable 2^53+1, exact prefix/invalid/stale and full504 JSON download')
 b.close()
