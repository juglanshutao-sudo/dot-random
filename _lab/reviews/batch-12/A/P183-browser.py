import sys,os,csv
from pathlib import Path
from playwright.sync_api import sync_playwright
# Use independent geometry function without script main side effects
ns={};exec(Path(__file__).with_name('P183-independent.py').read_text().split('archive=json.loads')[0].replace('p=Path(sys.argv[1]).resolve()',''),ns)
p=Path(sys.argv[1])
archive=list(csv.DictReader(open(p/'evidence/experiment.csv')))
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width in (320,1440):
  page=b.new_page(viewport={'width':width,'height':900},offline=True,accept_downloads=True);err=[];net=[];page.on('pageerror',lambda e:err.append(str(e)));page.on('request',lambda r:net.append(r.url) if r.url.startswith(('http:','https:')) else None);page.goto((p/'index.html').resolve().as_uri())
  for args in [(0,0,2,1),(-12,12,12,-11),(12,12,-12,-12),(0,0,0,0),(11,1,-12,0)]:
   for k,v in zip(['x','y','X','Y'],args):page.fill('#'+k,str(v))
   def check(coords):
    d,h,q=ns['lines'](*coords);dr,hr,_=ns['lines'](*coords[2:],*coords[:2]);diff=lambda a,b:len(set(a)^set(b))
    vals=dict(count=len(d),diff=diff(d,h),revD=diff(d,dr),revB=diff(h,hr),ties=sum(len(o)>1 for o in q),badD=sum(v not in o for v,o in zip(d,q)),badB=sum(v not in o for v,o in zip(h,q)))
    for k,v in vals.items():assert int(page.locator(f'#metrics [data-k="{k}"]').inner_text())==v
    colors={'#358569':set(d)&set(h),'#557cb6':set(d)-set(h),'#e39249':set(h)-set(d)}
    for c,expected in colors.items():
     actual=set(tuple(round((float(a)+9-260)/20) for a in xy) for xy in page.locator(f'#plot rect[fill="{c}"]').evaluate_all('(els)=>els.map(e=>[e.getAttribute("x"),e.getAttribute("y")])'))
     assert actual==expected
   check(args);page.click('#reverse');check(args[2:]+args[:2]);assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
  page.fill('#x','');assert not page.locator('#metrics').inner_text() and not page.locator('#plot rect').count()
  page.fill('#x','13');assert not page.locator('#plot rect').count()
  page.fill('#x','-12');assert page.locator('#plot rect').count()>1
  with page.expect_download() as file:page.click('#export')
  assert list(csv.DictReader(open(file.value.path())))==archive
  assert not err and not net and page.evaluate('document.documentElement.scrollWidth <= innerWidth')
  page.close();print(width,'actual SVG pixel groups match independent oracle, reverse/singleton/max/bad/clear, all 6561 CSV rows')
 b.close()
