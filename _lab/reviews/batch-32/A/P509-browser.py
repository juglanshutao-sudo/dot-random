import sys,math
from pathlib import Path
from common import page_at,fit,sha
from importlib.machinery import SourceFileLoader
M=SourceFileLoader('M',str(Path(__file__).with_name('P509-independent.py'))).load_module()
p=Path(sys.argv[1]).resolve();cases=[(0,1),(1,97),(31,97),(1000,2**53+1),(100000,10**60-1)];vals=M.exact_needed([n for n,m in cases])
for width in (320,1440):
    with page_at(p,width) as pg:
        for n,m in cases:
            for id,v in [('n',n),('m',m)]:pg.locator('#'+id).fill(str(v));assert not pg.locator('#cards .card').count()
            pg.locator('#go').click();a=M.oracle(n,m,vals)
            assert pg.locator('#result').inner_text()==f"三算法完全一致 · F({n}) mod {m} = {a['doubling']['value']}"
            for k,card in zip(('doubling','matrix','linear'),pg.locator('#cards .card').all_inner_texts()):
                r=a[k];assert f"模加减 {r['add']}" in card and f"模乘 {r['mul']}" in card and r['next'] in card
            for k in ('doubling','matrix'):
                pg.locator('#which').select_option(k)
                rows=pg.locator('#trace tbody tr').evaluate_all('(xs)=>xs.map(x=>[...x.cells].map(c=>c.textContent))')
                expected=[[x['bit'],x['prefix'],(x['f']+' / '+x['g']) if k=='doubling' else ', '.join(x['mat']),str(x['add']),str(x['mul'])] for x in a[k]['trace']]
                assert rows==expected
            fit(pg,width)
        pg.locator('#n').fill('100001');pg.locator('#go').click();assert pg.locator('#err').inner_text() and not pg.locator('#cards .card').count()
        pg.locator('#n').fill('100');pg.locator('#m').fill('0');pg.locator('#go').click();assert pg.locator('#err').inner_text()
    print('PASS',sha(p),width,'five live cases incl 100000,60-digit modulus, all actual visible trace rows and operation counts, invalid/stale, offline')
