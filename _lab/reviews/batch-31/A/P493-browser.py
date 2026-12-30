import sys,json
from pathlib import Path
from common import page_at,fit,sha
from importlib.machinery import SourceFileLoader
M=SourceFileLoader('M',str(Path(__file__).with_name('P493-independent.py'))).load_module()
p=Path(sys.argv[1]).resolve()
def verify(pg,a):
    z=M.oracle(a);assert '稳定性均核对一致' in pg.locator('#result').inner_text()
    cards=pg.locator('#counts .card').all_inner_texts()
    for txt,k in zip(cards,('radix','merge')):
        v=z[k]
        for label,key in [('记录读取','reads'),('记录写入','writes')]:
            assert f'{label} {v[key]}' in txt
        if k=='radix':
            for label,key in [('记录比较','comparisons'),('桶前缀迭代','bucketIterations'),('统计桶增量','countIncrements'),('分配游标增量','scatterIncrements')]:assert f'{label} {v[key]}' in txt
        else:assert '键比较 '+str(v['comparisons']) in txt
        pg.locator('#which').select_option(k)
        trace=v['trace']
        assert pg.locator('#pass option').count()==len(trace)
        for i,row in enumerate(trace):
            pg.locator('#pass').select_option(str(i))
            assert pg.locator('#items .chip').all_inner_texts()==[f"{r['key']}#{r['id']}" for r in row['records']]
            if k=='radix':
                actual=pg.locator('#hist tbody tr').evaluate_all('(xs)=>xs.map(x=>[...x.cells].map(c=>Number(c.textContent)))')
                assert actual==[[i,n] for i,n in enumerate(row['histogram']) if n]
        if not trace:assert pg.locator('#items .chip').all_inner_texts()==[f"{r['key']}#{r['id']}" for r in v['records']]
for width in (320,1440):
    with page_at(p,width) as pg:
        for a in [[],[0],[-2147483648,2147483647,-1,0,0,-2147483648],[-1,0,255,256,-257,-256]*3,M.generate(17,4294967295,'duplicates'),M.generate(2048,1,'reverse')]:
            pg.locator('#keys').fill(','.join(map(str,a)));assert not pg.locator('#items .chip').count()
            pg.locator('#go').click();verify(pg,a);fit(pg,width)
        pg.locator('#keys').fill('2147483648');pg.locator('#go').click();assert pg.locator('#err').inner_text() and not pg.locator('#items .chip').count()
        pg.locator('#n').fill('33');pg.locator('#seed').fill('4294967295');pg.locator('#mode').select_option('duplicates');pg.locator('#generate').click();verify(pg,M.generate(33,4294967295,'duplicates'))
    print('PASS',sha(p),width,'six actual cases incl full2048 records, every pass stable record/byte histogram/counters, invalid and generated, no errors/network/overflow')
