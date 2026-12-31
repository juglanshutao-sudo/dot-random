from common import *
from importlib.machinery import SourceFileLoader
m=SourceFileLoader('oracle',str(Path(__file__).with_name('P701-independent.py'))).load_module()
for width in (320,1440):
    with page_at(m.p,width) as pg:
        for seq,k,penalty in [([],1,0),([0,1,2,0,3,0,1,2,3,4,0],3,100),([i%17 for i in range(500)],16,1000)]:
            pg.locator('#a').fill(' '.join(map(str,seq)));pg.locator('#k').fill(str(k));pg.locator('#p').fill(str(penalty));assert not pg.locator('#table').inner_text()
            pg.locator('#go').click();e=m.ref(seq,k,penalty)
            rows=pg.locator('#table tbody tr').evaluate_all('(els)=>els.map(r=>[...r.cells].map(c=>c.textContent))')
            assert len(rows)==len(seq)
            flag=lambda b:'命中'if b else '缺页'
            for row,x in zip(rows,e['rows']):
                expected=[str(x['v']),' '.join(f"{'∅' if f['v'] is None else f['v']}:{f['b']}"for f in x['frames'])+' '+flag(x['hits'][0]),str(x['hand']),str(x['stepScan']),','.join(map(str,x['lru']))+' '+flag(x['hits'][1]),','.join(map(str,x['fifo']))+' '+flag(x['hits'][2])]
                assert row==expected
            assert ' / '.join(map(str,e['miss'])) in pg.locator('#result').inner_text()
        pg.locator('#a').fill('32');pg.locator('#go').click();assert pg.locator('#err').inner_text() and not pg.locator('#table').inner_text()
        print('PASS actual offline',width,'all displayed rows in 3 native cases incl max, empty; stale and invalid')
