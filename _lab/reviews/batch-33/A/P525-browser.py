import sys,json,math
from pathlib import Path
from common import page_at,fit,sha
from importlib.machinery import SourceFileLoader
M=SourceFileLoader('M',str(Path(__file__).with_name('P525-independent.py'))).load_module()
p=Path(sys.argv[1]).resolve()
def live(pg,w):
    a=M.oracle(w);assert pg.locator('#result').inner_text()==f"DP最优 {a['optimal']['cost']} · 中位贪心 {a['median']['cost']} · 差 {a['median']['cost']-a['optimal']['cost']} · {a['enumerated']} 棵形状独立枚举核验"
    rows=pg.locator('#table tbody tr').evaluate_all('(xs)=>xs.map(x=>[...x.cells].map(c=>c.textContent))')
    expected=[[str(x['key']),str(x['frequency']),'→'.join(map(str,x['path'])),str(x['weighted']),'→'.join(map(str,y['path'])),str(y['weighted'])] for x,y in zip(a['optimal']['paths'],a['median']['paths'])]
    assert rows==expected
    for i,k in enumerate(('optimal','median')):
        graph=pg.locator('#graphs svg').nth(i);assert graph.locator('circle').count()==len(w) and graph.locator('line').count()==len(w)-1
        labels=graph.locator('text').evaluate_all('(xs)=>xs.map(x=>x.textContent)')
        assert sorted(map(int,labels[::2]))==list(range(1,len(w)+1)) and all(int(labels[2*i+1][2:])==w[int(labels[2*i])-1] for i in range(len(w)))
        if not sum(w):assert '未定义' in pg.locator('#graphs .card').nth(i).inner_text()
for width in (320,1440):
    with page_at(p,width) as pg:
        for w in ([0],[0]*10,[1,2,1,2],[0,10000,0,0,10000,0,0,1,0,10000],M.gen(10,4294967295,'skew')):
            pg.locator('#w').fill(','.join(map(str,w)));assert not pg.locator('#graphs svg').count()
            pg.locator('#go').click();live(pg,w);fit(pg,width)
        pg.locator('#w').fill('10001');pg.locator('#go').click();assert pg.locator('#err').inner_text() and not pg.locator('#graphs svg').count()
        pg.locator('#n').fill('10');pg.locator('#seed').fill('4294967295');pg.locator('#mode').select_option('sparse');pg.locator('#generate').click();live(pg,M.gen(10,4294967295,'sparse'))
    print('PASS',sha(p),width,'5 actual cases incl all-zero and max10, exhaustive optimum and every path/weighted cost/SVG labels, invalid/generated, offline')
