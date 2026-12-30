import sys,math
from pathlib import Path
from scipy.special import jn_zeros,jv
from common import page_at,fit,sha
from importlib.machinery import SourceFileLoader
M=SourceFileLoader('M',str(Path(__file__).with_name('P497-independent.py'))).load_module()
p=Path(sys.argv[1]).resolve();R=M.json.loads((p/'evidence/experiment.json').read_text())['data']
for width in (320,1440):
    with page_at(p,width) as pg:
        for m,n in [(0,1),(0,6),(5,1),(5,6),(2,3)]:
            for id,v in [('m',m),('n',n)]:pg.locator('#'+id).fill(str(v));assert pg.locator('#rows tr').count()==0
            pg.locator('#solve').click();r=next(r for r in R if r['m']==m and r['n']==n);a=M.oracle(m,n,r['bracket'])
            vals=pg.locator('#metrics b').all_inner_texts()
            assert math.isclose(float(vals[0]),a['root'],rel_tol=1e-7) and math.isclose(float(vals[1]),a['root']**2,rel_tol=1e-7)
            assert float(vals[2])<1e-10 and int(vals[3])==n-1
            rows=pg.locator('#rows tr').evaluate_all('(xs)=>xs.map(x=>[...x.cells].map(c=>c.textContent))')
            for row,k in zip(rows,('Beta','Corr')):
                assert math.isclose(float(row[1]),a['beta' if k=='Beta' else 'corr'],rel_tol=1e-7) and math.isclose(float(row[2]),a['err'+k],rel_tol=.0006,abs_tol=1e-13)
            conv=pg.locator('#conv tr').evaluate_all('(xs)=>xs.map(x=>[...x.cells].map(c=>c.textContent))')
            for row,q in zip(conv,a['conv']):
                assert int(row[0])==q['N']
                if q['x'] is None:assert '无符号' in row[1]
                else:assert math.isclose(float(row[1]),q['x'],rel_tol=1e-7)
            pts=[tuple(map(float,v.split(','))) for v in pg.locator('#diagram polyline').get_attribute('points').split()]
            assert len(pts)==301
            for i in (0,1,50,100,231,300):
                x,y=pts[i];assert abs(x-(278+235*i/300))<1e-9 and abs(y-(125-85*jv(m,a['root']*i/300)))<1e-9
            assert pg.locator('#diagram path').count()==m
            fit(pg,width)
        pg.locator('#n').fill('7');pg.locator('#solve').click();assert pg.locator('#rows tr').count()==0
        for id in ('reset','first','sixth'):pg.locator('#'+id).click();assert pg.locator('#rows tr').count()==2
    print('PASS',sha(p),width,'5 live modes, independent root/eigenvalues/approximation/low-N brackets and actual radial curve coordinates, invalid/buttons/stale, offline')
