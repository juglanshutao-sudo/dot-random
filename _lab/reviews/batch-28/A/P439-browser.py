import sys
from pathlib import Path
from common import page_at,fit,sha
from importlib.machinery import SourceFileLoader
M=SourceFileLoader('M',str(Path(__file__).with_name('P439-independent.py'))).load_module()
p=Path(sys.argv[1]).resolve()
for w in (320,1440):
    with page_at(p,w) as pg:
        for n,s in [(2,0),(3,42),(12,31),(24,4294967295)]:
            pg.locator('#size').fill(str(n));pg.locator('#seed').fill(str(s))
            assert pg.locator('#grid svg').count()==0
            pg.locator('#go').click();assert pg.locator('#grid svg').count()==2
            for i,t in enumerate(('dfs','prim')):
                e=M.generate(n,s,t);m,adj=M.audit(n,e)
                a=pg.locator('#grid article').nth(i)
                for label,val in [('死端 ',m['dead']),('3/4 路口 ',f"{m['branch3']}/{m['branch4']}"),('直径 ',m['diameter']),('边 ',len(e)),('连通 ',f'{n*n}/{n*n}')]:
                    assert label+str(val) in a.inner_text()
                pts=a.locator('polyline').get_attribute('points').split()
                path=[]
                for pt in pts:
                    x,y=map(float,pt.split(','));assert x%1==y%1==.5
                    path.append(int(y)*n+int(x))
                assert len(path)==m['diameter']+1 and len(set(path))==len(path)
                assert all(b in adj[a] for a,b in zip(path,path[1:]))
                # SVG wall count equals total rectangular grid walls less tree passages.
                assert a.locator('path').get_attribute('d').count('M')==2*n*(n+1)-len(e)
            fit(pg,w)
        pg.locator('#seed').fill('4294967296');pg.locator('#go').click()
        assert pg.locator('#grid svg').count()==0
        with pg.expect_download() as down:pg.locator('#download').click()
        assert Path(down.value.path()).read_bytes()==(p/'evidence/metrics.csv').read_bytes()
    print('PASS',sha(p),w,'4 independent live graph pairs, metrics, SVG walls and diameter path, stale invalid and CSV')
