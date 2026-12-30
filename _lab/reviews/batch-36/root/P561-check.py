from pathlib import Path
import os,sys,json,hashlib,math
from decimal import Decimal as D,localcontext
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[4]/'p561-newton-rings-sagitta'
rows=json.loads((p/'evidence/experiment.json').read_text());assert len(rows)==120
error=[];delta=[]
with localcontext() as ctx:
 ctx.prec=60
 for r in rows:
  R=D(r['R']);t=(D(r['m'])+(D('.5') if r['type']=='bright' else D(0)))*D(r['lam'])*D('1e-6')/(2*D(r['n']))
  # intersection with circle from implicit x²+(R−t)²=R², verify stable inverse too
  a=(R*R-(R-t)**2).sqrt();b=(2*R*t).sqrt();s=R-((R*R-a*a).sqrt());assert abs(s-t)<D('1e-50')
  rel=(b-a)/a
  error.append(max(abs(float(a)-r['exact']),abs(float(b)-r['para']),abs(float(rel)-r['rel'])))
  delta.append(float(rel)*100)
assert max(error)<1e-11 and min(delta)>0
print('120 decimal-circle intersections max discrepancy',max(error),'relative percent range',min(delta),max(delta))
with sync_playwright() as s:
 b=s.chromium.launch(executable_path=os.getenv('CHROME_BIN','/usr/bin/chromium'),args=['--no-sandbox'])
 for w in [1440,320]:
  pg=b.new_page(viewport={'width':w,'height':900},offline=True);e=[];pg.on('pageerror',lambda x:e.append(str(x)));pg.goto((p/'index.html').as_uri());pg.locator('#R').fill('1');pg.locator('#lam').fill('700');pg.locator('#m').fill('50');pg.locator('#type').select_option('bright');assert pg.locator('#metrics').inner_html()=='';pg.locator('#solve').click()
  v=list(map(float,pg.locator('#metrics b').all_text_contents()));t=50.5*700e-6/2;exact=math.sqrt(2*t-t*t);assert abs(v[0]-exact)<1e-6 and v[1]>v[0] and v[2]>0
  pg.locator('#R').fill('0');pg.locator('#solve').click();assert '超范围' in pg.locator('#status').inner_text() and pg.locator('#rows').inner_html()=='';assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth+1') and not e;pg.close()
 b.close()
print('PASS actual extreme geometry/invalid/stale, dual width SHA',hashlib.sha256((p/'index.html').read_bytes()).hexdigest())
