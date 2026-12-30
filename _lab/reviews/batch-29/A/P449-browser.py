import sys,math
from pathlib import Path
from common import page_at,fit,sha
from importlib.machinery import SourceFileLoader
M=SourceFileLoader('M',str(Path(__file__).with_name('P449-independent.py'))).load_module()
p=Path(sys.argv[1]).resolve()
def live(pg,n,m,t,critical=False):
    a=M.oracle(n,m,t)
    rows=pg.locator('#rows tr').evaluate_all('(xs)=>xs.map(x=>[...x.cells].map(c=>c.textContent))')
    assert len(rows)==2
    for i,pol in enumerate(('s','p')):
        for j,k in enumerate(('R','T'),1):
            v=float(rows[i][j].strip('%'))/100
            assert abs(v-a[k+pol])<(1e-6 if critical else 5.1e-8)
        v=float(rows[i][3].split('%')[0])/100
        assert abs(v-abs(a['R'+pol]-a['R0']))<(1e-6 if critical else 5.1e-8)
    if not critical:assert a['state'] in pg.locator('#state').inner_text()
    else:assert '临界' in pg.locator('#state').inner_text()
    assert len(pg.locator('#chart polyline').all())==3
    for pts in pg.locator('#chart polyline').evaluate_all('(xs)=>xs.map(x=>x.getAttribute("points"))'):
        assert all(59.99<=float(pt.split(',')[0])<=560.01 and 49.99<=float(pt.split(',')[1])<=235.01 for pt in pts.split())
for w in (320,1440):
    with page_at(p,w) as pg:
        for n,m,t in [(1,3,89.9),(3,1,0),(3,1,50),(1.5,1.5,80),(1.33,1,48)]:
            for id,v in [('n1',n),('n2',m),('theta',t)]:pg.locator('#'+id).fill(str(v));assert pg.locator('#rows tr').count()==0
            pg.locator('#solve').click();live(pg,n,m,t);fit(pg,w)
        pg.locator('#n1').fill('1.5');pg.locator('#n2').fill('1')
        pg.locator('#brew').click();t=float(pg.locator('#theta').input_value());live(pg,1.5,1,t)
        assert abs(float(pg.locator('#rows tr').nth(1).locator('td').nth(1).inner_text().strip('%')))<1e-5
        pg.locator('#crit').click();t=float(pg.locator('#theta').input_value());live(pg,1.5,1,t,True)
        pg.locator('#theta').fill('90');pg.locator('#solve').click();assert pg.locator('#rows tr').count()==0
        pg.locator('#reset').click();assert pg.locator('#rows tr').count()==2
    print('PASS',sha(p),w,'five numerical UI cases, special-angle selectors Brewster/critical, all chart coordinates, invalid/stale/reset, offline')
