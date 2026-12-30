import sys,json,math
from pathlib import Path
import numpy as np
from common import page_at,fit,sha
from importlib.machinery import SourceFileLoader
M=SourceFileLoader('M',str(Path(__file__).with_name('P503-independent.py'))).load_module()
p=Path(sys.argv[1]).resolve();R=json.loads((p/'evidence/raw.json').read_text())
for width in (320,1440):
    with page_at(p,width) as pg:
        for i,n in [(0,0),(1,6),(3,4),(4,6),(7,2)]:
            pg.locator('#case').select_option(str(i));pg.locator('#iter').select_option(str(n));P=R[i]['p'];a=M.oracle(P,n)
            metric=pg.locator('#metrics span').all_inner_texts()
            assert int(metric[0].split()[-1])==a['vertices']
            for s,k in zip(metric[1:3],('area','target')):assert abs(float(s.split()[-1])-a[k])<=5.1e-9
            for s,k in zip(metric[3:],('err','gap')):assert math.isclose(float(s.split()[-1]),a[k],rel_tol=.00006,abs_tol=1e-13)
            rows=pg.locator('#rows tr').evaluate_all('(xs)=>xs.map(x=>[...x.cells].map(c=>c.textContent))');assert len(rows)==7
            for j,r in enumerate(rows):
                z=M.oracle(P,j);assert int(r[0])==j and int(r[1])==z['vertices']
                for v,k in zip(r[2:],('err','gap')):assert math.isclose(float(v),z[k],rel_tol=.00006,abs_tol=1e-13)
            pts=pg.locator('#figure polygon').evaluate_all('(xs)=>xs.map(x=>x.getAttribute("points"))')
            for s,q in zip(pts,[P,a['ref'],a['poly']]):
                xy=np.array([tuple(map(float,x.split(','))) for x in s.split()]);expected=np.array(q)*[400,-400]+[0,400]
                np.testing.assert_allclose(xy,expected,rtol=0,atol=.000050001)
            fit(pg,width)
        with pg.expect_download() as down:pg.locator('#csv').click()
        assert Path(down.value.path()).read_bytes()==(p/'evidence/metrics.csv').read_bytes()
    print('PASS',sha(p),width,'5 actual UI cases all7 rows, actual three SVG polygons coordinates, area/distance proxy metrics and CSV, offline')
