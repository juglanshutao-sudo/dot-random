from common import *
from importlib.machinery import SourceFileLoader
m=SourceFileLoader('oracle',str(Path(__file__).with_name('P685-independent.py'))).load_module()
for width in [320,1440]:
    with page_at(m.p,width) as pg:
        for seq,k in [([],1),([0,1,2,3,0,0,1,2,1,0],2),([x%32 for x in range(500)],32)]:
            pg.locator('#a').fill(' '.join(map(str,seq)));pg.locator('#k').fill(str(k));assert not pg.locator('#table').inner_text()
            pg.locator('#go').click();e=m.ref(seq,k)
            rows=pg.locator('#table tbody tr').evaluate_all('(els)=>els.map(r=>[...r.cells].map(c=>c.textContent))')
            for row,r in zip(rows,e['rows']):
                ss=f"未留存 [0,{e['absentBound']}]" if r['ss'] is None else f"{r['ss']} [{r['ss']-r['error']},{r['ss']}]"
                assert row==list(map(str,[r['x'],r['truth'],ss,r['mg'],r['mg']+e['decrements']])),(row,r)
        pg.locator('#a').fill('-1');pg.locator('#go').click();assert pg.locator('#err').inner_text() and not pg.locator('#table').inner_text()
        print('PASS actual offline',width,'3 native cases including max and empty, all 32 intervals, invalid/stale')
