import sys,json,itertools,re
from pathlib import Path
from common import page_at,fit,sha
from importlib.machinery import SourceFileLoader
M=SourceFileLoader('M',str(Path(__file__).with_name('P477-independent.py'))).load_module()
p=Path(sys.argv[1]).resolve()
def live(pg,n,e):
    o=M.oracle(n,e);s=pg.locator('#result').inner_text()
    assert f"固定度序 {o['greedy']['count']} 色 · DSATUR {o['dsatur']['count']} 色 · 最优 {o['opt']} 色" in s
    svgs=pg.locator('#graphs svg');assert svgs.count()==3
    for i,typ in enumerate(('greedy','dsatur','exact')):
        graph=svgs.nth(i);assert graph.locator('line').count()==len(o['edges'])
        txt=graph.locator('text').evaluate_all('(xs)=>xs.map(x=>x.textContent)');assert len(txt)==n
        colors=[int(v.split('/')[1]) for v in txt]
        assert all(colors[u-1]!=colors[v-1] for u,v in o['edges'])
        if typ=='exact':assert max(colors)==o['opt']
        else:assert colors==o[typ]['colors']
    actual=pg.locator('#trace tbody tr').evaluate_all('(xs)=>xs.map(x=>[...x.cells].map(c=>c.textContent))')
    want=[[str(i+1),f"{a['vertex']}/{a['color']}",f"{b['vertex']}/{b['color']}",str(b['saturation']),str(b['uncolored'])] for i,(a,b) in enumerate(zip(o['greedy']['steps'],o['dsatur']['steps']))]
    assert actual==want
for width in (320,1440):
    with page_at(p,width) as pg:
        for n,e in [(1,[]),(9,[]),(9,list(itertools.combinations(range(1,10),2))),(5,[(1,2),(2,3),(3,4),(4,5),(5,1)]),(9,[(1,2),(2,1),(2,3),(1,2)]),(9,M.gen(9,45,442))]:
            pg.locator('#n').fill(str(n));pg.locator('#edges').fill(','.join(f'{u}-{v}' for u,v in e));assert not pg.locator('#graphs svg').count()
            pg.locator('#go').click();live(pg,n,e);fit(pg,width)
        pg.locator('#edges').fill('1-1');pg.locator('#go').click();assert pg.locator('#err').inner_text() and not pg.locator('#graphs svg').count()
        pg.locator('#density').fill('75');pg.locator('#seed').fill('4294967295');pg.locator('#generate').click();e=M.gen(9,75,4294967295)
        assert pg.locator('#edges').input_value()==', '.join(f'{u}-{v}' for u,v in e);live(pg,9,e)
    print('PASS',sha(p),width,'six live graphs incl empty/complete/odd cycle/duplicates; exact independent optimum, actual diagram labels and steps, invalid and generated case, no overflow/network/errors')
