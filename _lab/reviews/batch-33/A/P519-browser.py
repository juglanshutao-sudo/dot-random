import sys,math,re
from pathlib import Path
from common import page_at,fit,sha
from importlib.machinery import SourceFileLoader
M=SourceFileLoader('M',str(Path(__file__).with_name('P519-independent.py'))).load_module()
p=Path(sys.argv[1]).resolve()
def pts(s):return [tuple(map(float,x.split(','))) for x in re.findall(r'[ML]([^ML]+)',s)]
for width in (320,1440):
    with page_at(p,width) as pg:
        for r,x,d in [(2.5,.99,1e-12),(4,.5,1e-7),(3.999999,.001,.001),(3.83,.9,1e-7),(3.57,.5,.0001)]:
            for id,v in zip(('r','x','d'),(r,x,d)):
                pg.locator('#'+id).fill(str(v));assert not pg.locator('#grid svg').count()
            pg.locator('#run').click();a=M.oracle(r,x,d);v=pg.locator('#metrics span').all_inner_texts()
            if a['lyap'] is None:assert '−∞' in v[0]
            else:assert abs(float(v[0].split()[-1])-a['lyap'])<=.000000500001
            for s,k in zip(v[1:3],('period','first')):assert s.split()[-1]==('未检出' if a[k] is None else str(a[k]))
            assert math.isclose(float(v[3].split()[-1]),a['tailDiff'],rel_tol=.0006,abs_tol=1e-15) and int(v[4].split()[-1])==a['zeros']
            svgs=pg.locator('#grid svg');assert svgs.count()==2
            for j,k in enumerate(('x','y'),1):
                P=pts(svgs.first.locator('path').nth(j).get_attribute('d'));assert len(P)==81
                for i in (0,1,19,41,80):assert abs(P[i][0]-(45+i*330/80))<=.000500001 and abs(P[i][1]-(225-195*a[k][i]))<=.000500001
            P=pts(svgs.nth(1).locator('path').last.get_attribute('d'));assert len(P)==769
            for i in (0,1,80,300,768):
                y=225-195*(math.log10(max(abs(a['x'][i]-a['y'][i]),1e-16))+16)/16
                assert abs(P[i][1]-y)<=.000500001
            fit(pg,width)
        pg.locator('#d').fill('0');pg.locator('#run').click();assert not pg.locator('#grid svg').count()
        with pg.expect_download() as down:pg.locator('#csv').click()
        assert Path(down.value.path()).read_bytes()==(p/'evidence/metrics.csv').read_bytes()
    print('PASS',sha(p),width,'five live cases incl r4 critical orbit, independent finite metrics and actual trajectory coordinates, invalid/stale/CSV, offline')
