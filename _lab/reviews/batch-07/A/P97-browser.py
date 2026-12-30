import sys,os,csv,math
from pathlib import Path
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1])
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width in (320,1440):
  page=b.new_page(viewport={'width':width,'height':900},offline=True,accept_downloads=True);err=[];net=[]
  page.on('pageerror',lambda e:err.append(str(e)));page.on('request',lambda r:net.append(r.url) if r.url.startswith(('http:','https:')) else None)
  page.goto((p/'index.html').resolve().as_uri())
  def run(a,h,T):
   for k,v in [('angle',a),('dt',h),('T',T)]:page.locator('#'+k).fill(str(v))
   assert page.locator('#download').is_disabled();page.locator('#run').click();assert page.locator('#download').is_enabled()
  run(0,.005,.02);assert page.locator('#result').inner_text().count('未定义')==3
  assert 'NaN' not in page.locator('#energy').inner_html()
  run(45,.1,.23);assert '3 个时间步' in page.locator('#status').inner_text()
  with page.expect_download() as d:page.locator('#download').click()
  rows=list(csv.DictReader(open(d.value.path())));assert len(rows)==12
  for k in ['euler','semi','rk4']:
   q=[r for r in rows if r['method']==k];assert [float(x['t']) for x in q]==[0,.1,.2,.23]
   assert all(abs(float(x['E'])-(.5*float(x['omega'])**2+2*math.sin(float(x['theta_rad'])/2)**2))<1e-13 for x in q)
  page.locator('#pos').fill('0');assert '初始能量' in page.locator('#stats').inner_text()
  assert page.locator('#pendula circle').count()==9
  run(170,.005,100);assert '20000 个时间步' in page.locator('#status').inner_text()
  for k in ['energy','angles','result']:assert 'NaN' not in page.locator('#'+k).inner_html() and 'Infinity' not in page.locator('#'+k).inner_html()
  for k in ['angle','dt','T']:
   page.locator('#'+k).fill('');page.locator('#run').click();assert page.locator('#download').is_disabled() and page.locator('#pos').is_disabled()
   run(10,.1,.23)
  assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
  assert not err and not net,(err,net)
  page.close();print(width,'zero energy, shortened final step and all exported energies, max steps, blank invalid, no errors/network/overflow')
 b.close()
