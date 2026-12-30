import sys,math
from pathlib import Path
from common import page_at,fit,sha
from importlib.machinery import SourceFileLoader
M=SourceFileLoader('M',str(Path(__file__).with_name('P455-independent.py'))).load_module()
p=Path(sys.argv[1]).resolve()
for width in (320,1440):
    with page_at(p,width) as pg:
        for k,s,it in [(4,0,0),(32,4294967295,12),(18,42,5)]:
            for id,v in [('count',k),('seed',s),('steps',it)]:pg.locator('#'+id).fill(str(v));assert pg.locator('#grid canvas').count()==0
            pg.locator('#run').click(); assert pg.locator('#grid canvas').count()==2
            rows=pg.locator('#rows tr').evaluate_all('(xs)=>xs.map(x=>[...x.cells].map(c=>c.textContent))')
            assert len(rows)==it+1
            c=M.init(k,s)
            for i,r in enumerate(rows):
                b,c=M.calc(c);assert int(r[0])==i
                assert abs(float(r[1])-math.sqrt(b['mse']))<.5e-6+1e-12
                assert abs(float(r[2])-b['cv'])<.5e-6+1e-12
                assert r[3]==f"{min(b['counts'])}/{max(b['counts'])}"
            imgs=pg.locator('#grid canvas').evaluate_all('(xs)=>xs.map(x=>x.toDataURL())')
            assert all(len(p)>1000 for p in imgs)
            pg.locator('#run').click();assert pg.locator('#grid canvas').evaluate_all('(xs)=>xs.map(x=>x.toDataURL())')==imgs
            fit(pg,width)
        pg.locator('#steps').fill('13');pg.locator('#run').click();assert pg.locator('#grid canvas').count()==0 and pg.locator('#trajectory').is_hidden()
        with pg.expect_download() as down:pg.locator('#csv').click()
        assert Path(down.value.path()).read_bytes()==(p/'evidence/metrics.csv').read_bytes()
    print('PASS',sha(p),width,'three live cases every row against independent centroid replay, deterministic canvas, stale invalid, exact CSV, no errors/network/overflow')
