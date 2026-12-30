from pathlib import Path
import decimal as d, json,hashlib,math,sys,os,collections
from playwright.sync_api import sync_playwright
root=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[4]
p=next(root.glob('p251-*'));rows=json.loads((p/'evidence/experiment.json').read_text());counts=collections.Counter()
def round_mode(x,m):
 mode={'away':d.ROUND_HALF_UP,'even':d.ROUND_HALF_EVEN,'positive':d.ROUND_HALF_UP if x>=0 else d.ROUND_HALF_DOWN,'floor':d.ROUND_FLOOR,'ceil':d.ROUND_CEILING}[m]
 return int(x.to_integral_value(rounding=mode))
with d.localcontext() as ctx:
 ctx.prec=100
 for r in rows:
  digits=r['p'];s=r['source'];m=r['mode'];x=d.Decimal(s)*10**digits;z=d.Decimal.from_float(float(s)*10**digits)
  a=round_mode(x,m);b=round_mode(z,m)
  assert (a,b,a!=b)==(int(r['exactUnits']),int(r['approxUnits']),r['different']),(r,a,b)
  assert abs(x)%1==d.Decimal('.5') if r['tie'] else abs(x)%1!=d.Decimal('.5')
  assert d.Decimal(r['exact'])*10**digits==a and d.Decimal(r['approx'])*10**digits==b
  assert int(r['differenceUnits'])==b-a
  counts[m]+=a!=b
assert len(rows)==1200
print('P251',hashlib.sha256((p/'index.html').read_bytes()).hexdigest(),len(rows),'exact Decimal and exact binary64 scaled integer rounding',dict(counts))
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width in (1440,320):
  c=b.new_context(viewport={'width':width,'height':800},offline=True);pg=c.new_page();err=[];remote=[];pg.on('pageerror',lambda e:err.append(str(e)));pg.on('request',lambda r:remote.append(r.url) if r.url.startswith(('http:','https:')) else None);pg.goto((p/'index.html').as_uri())
  pg.locator('#source').fill('-2.5');pg.locator('#places').fill('0');assert pg.locator('#result').is_hidden()
  for m,e in [('away','-3'),('even','-2'),('positive','-2'),('floor','-3'),('ceil','-2')]:
   pg.locator('#mode').select_option(m);pg.locator('#run').click();assert pg.locator('#exact').inner_text()==e
  pg.locator('#source').fill('9'*30+'.'+'9'*30);pg.locator('#places').fill('10');pg.locator('#run').click();assert pg.locator('#status').evaluate('e=>e.scrollWidth<=e.clientWidth+1')
  with pg.expect_download() as dl:pg.locator('#export').click()
  assert json.loads(Path(dl.value.path()).read_text())==rows
  assert not err and not remote and pg.evaluate('document.documentElement.scrollWidth<=innerWidth+1')
  print(width,'all signed tie rules, maximum legal long input, exact raw export PASS');c.close()
 b.close()
