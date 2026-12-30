from pathlib import Path
import sys
from common import page_at,fit,sha
from importlib.machinery import SourceFileLoader
M=SourceFileLoader('M',str(Path(__file__).with_name('P461-independent.py'))).load_module()
p=Path(sys.argv[1]).resolve()
for width in (320,1440):
    with page_at(p,width) as pg:
        for s,pat,q in [('', 'a',3),('a','ab',17),('aaaa','aa',3),('猫a猫a🌿x🌿','🌿',101),('abcde'*20,'abc',3),('a🌿'*1024,'a🌿'*64,1000003)]:
            for id,v in [('text',s),('pat',pat)]:pg.locator('#'+id).fill(v)
            pg.locator('#q').select_option(str(q));assert not pg.locator('#positions').inner_text()
            pg.locator('#go').click();o=M.oracle(s,pat,q)
            assert pg.locator('#positions').inner_text()=='匹配起点：'+(', '.join(map(str,o['positions'])) if o['positions'] else '无')
            assert [int(x) for x in pg.locator('#metrics b').all_inner_texts()]==[o[k] for k in ('patternHash','hashChecks','rolls','candidates','verifications','prefixComparisons','searchComparisons')]
            t=pg.locator('#table tbody tr').evaluate_all('(xs)=>xs.map(x=>[...x.cells].map(c=>c.textContent))')
            expected=[[str(r['i']),str(r['hash']),str(r['checks']),{'miss':'不同','collision':'碰撞拒绝','match':'匹配'}[r['state']]] for r in o['rows']]
            assert t==expected
            assert pg.locator('#strip i').count()==o['hashChecks']
            fit(pg,width)
        pg.locator('#pat').fill('');pg.locator('#go').click();assert pg.locator('#err').inner_text() and not pg.locator('#positions').inner_text()
        pg.locator('#n').fill('2048');pg.locator('#m').fill('128');pg.locator('#seed').fill('4294967295');pg.locator('#mode').select_option('nearhit');pg.locator('#generate').click()
        s,pat=M.generate(2048,128,4294967295,'nearhit');assert pg.locator('#text').input_value()==s and pg.locator('#pat').input_value()==pat
        o=M.oracle(s,pat,1000003);assert [int(x) for x in pg.locator('#metrics b').all_inner_texts()]==[o[k] for k in ('patternHash','hashChecks','rolls','candidates','verifications','prefixComparisons','searchComparisons')]
    print('PASS',sha(p),width,'six exact native cases incl full Unicode 2048/128, every table window, stale/invalid, max generated, no overflow/network/errors')
