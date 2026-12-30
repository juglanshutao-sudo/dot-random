from native import *
from importlib.machinery import SourceFileLoader
import csv
R=SourceFileLoader('splinecheck',str(Path(__file__).with_name('P535-oracle.py'))).load_module()
with pages() as b:
 for w in [1440,320]:
  p,e,req=open_page(b,w)
  for i in [1,3,4]:
   p.select_option('#sel',str(i));assert p.locator('#csv').is_disabled() and not p.locator('#metrics').inner_text()
   p.click('#run');assert p.locator('#plot path').count()>5
   with p.expect_download() as dl:p.click('#csv')
   z=list(csv.reader(open(dl.value.path())));assert z[0]==['interval','x','natural','pchip']
   d=p.evaluate('S.datasets['+str(i)+']');assert len(z)-1==201*(len(d['x'])-1)
   R.check(d['x'],d['y'],[[float(v) for v in a] for a in z[1:]])
  done(p,e,req,w,'3 fresh dataset switches, actual CSV data independently solved, stale and plot')
