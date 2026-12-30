import sys,json
from pathlib import Path
from common import page_at,fit,sha
from importlib.machinery import SourceFileLoader
M=SourceFileLoader('M',str(Path(__file__).with_name('P445-independent.py'))).load_module()
p=Path(sys.argv[1]).resolve()
for width in (320,1440):
    with page_at(p,width) as pg:
        for w,t in [([],0),([2],4),([2,2],4),([0]*96,0),([1,2,4,8,8192],8192),([0,1000000,8192],8192)]:
            pg.locator('#weights').fill(','.join(map(str,w)));pg.locator('#t').fill(str(t))
            assert pg.locator('#hex').inner_text()=='' and pg.locator('#trace tr').count()==0
            pg.locator('#go').click();o,tr=M.oracle(w,t)
            assert pg.locator('#hex').inner_text()==o['bitsetHex']
            assert ('目标 '+str(t)+(' 可达' if o['reachable'] else ' 不可达')) in pg.locator('#result').inner_text()
            assert [int(x) for x in pg.locator('#metrics b').all_inner_texts()]==[o[k] for k in ('count','scalarUpdates','shiftRounds','scalarBytes','packedBytes','actualBits')]
            actual=pg.locator('#trace tbody tr').evaluate_all('(xs)=>xs.map(x=>[...x.cells].map(c=>c.textContent))')
            expected=[[str(r['i']),str(r['weight']) if r['weight'] is not None else '∅',str(r['count']),str(r['scalarUpdates']),str(r['shiftRounds'])] for r in tr]
            assert actual==expected
            fit(pg,width)
        for w,t in [('-1',4),('1',8193),('1.5',4),('1000001',4)]:
            pg.locator('#weights').fill(w);pg.locator('#t').fill(str(t));pg.locator('#go').click();assert pg.locator('#hex').inner_text()=='' and pg.locator('#err').inner_text()
        pg.locator('#n').fill('96');pg.locator('#seed').fill('4294967295');pg.locator('#mode').select_option('multiples');pg.locator('#t').fill('8192');pg.locator('#generate').click()
        w=M.gen(96,8192,4294967295,'multiples');o,tr=M.oracle(w,8192)
        assert pg.locator('#hex').inner_text()==o['bitsetHex']
        assert list(map(int,pg.locator('#weights').input_value().split(',')))==w
    print('PASS',sha(p),width,'6 exact live cases every row, 4 invalid and full generator boundary, network/error/overflow zero')
