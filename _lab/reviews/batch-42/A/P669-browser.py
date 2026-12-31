from common import *
from importlib.machinery import SourceFileLoader
m=SourceFileLoader('oracle',str(Path(__file__).with_name('P669-independent.py'))).load_module()
for width in [320,1440]:
    with page_at(m.p,width) as pg:
        for ops,w,d,s in [([],2,1,0),([[31,3],[8,100],[0,11],[31,100],[2,6],[8,1]],2,4,7),([[i%32,100] for i in range(300)],128,7,2**32-1)]:
            pg.locator('#w').fill(str(w));pg.locator('#d').fill(str(d));pg.locator('#s').fill(str(s));pg.locator('#a').fill('\n'.join(f'{x} {n}' for x,n in ops));assert '输入已变更' in pg.locator('#result').inner_text();assert not pg.locator('#table').inner_text()
            pg.locator('#go').click();e=m.ref(ops,w,d,s)
            rows=pg.locator('#table tbody tr').evaluate_all('(rows)=>rows.map(r=>[...r.cells].map(c=>+c.textContent))')
            assert rows==[[r['x'],r['truth'],r['standard'],r['conservative']] for r in e['rows']]
            assert pg.locator('#buckets .card').first.inner_text()==f"标准改写 {e['standardWrites']} · 保守改写 {e['writes']}"
            assert pg.locator('#buckets .card').count()==d+1
        pg.locator('#a').fill('1 -1');pg.locator('#go').click();assert pg.locator('#err').inner_text() and not pg.locator('#table').inner_text()
        print('PASS native offline',width,'3 full cases including maximum; stale clearing, error')
