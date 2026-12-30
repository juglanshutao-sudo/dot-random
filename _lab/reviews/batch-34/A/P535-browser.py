from common import *
from importlib.machinery import SourceFileLoader
import csv,io,numpy as np
check=SourceFileLoader('R',str(Path(__file__).with_name('P535-independent.py'))).load_module().check
p=Path(sys.argv[1]).resolve();raw=json.loads((p/'evidence/raw.json').read_text())
for w in [320,1440]:
 with page_at(p,w) as pg:
  for k in [3,1,4,0,5,2]:
   pg.locator('#sel').select_option(str(k));assert pg.locator('#csv').is_disabled() and pg.locator('#plot path').count()==0 and pg.locator('#metrics').inner_text()==''
   pg.locator('#run').click();assert pg.locator('#plot circle').count()==len(raw[k]['x'])
   with pg.expect_download() as dl: pg.locator('#csv').click()
   rows=list(csv.reader(dl.value.path().read_text().splitlines()));assert rows[0]==['interval','x','natural','pchip']
   d={**raw[k],'samples':[[float(v) for v in row] for row in rows[1:]]}; assert len(d['samples'])==len(raw[k]['samples']);e,o=check(d)
   shown=[float(x) for x in pg.locator('#metrics b').all_inner_texts()];assert np.allclose(shown,o,rtol=5e-5,atol=1e-13)
  print('PASS actual offline',w,'six selections, stale cleared, nodes+metrics+real CSV checked')
