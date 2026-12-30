from pathlib import Path
import sys
from common import page_at,fit,sha
from importlib.machinery import SourceFileLoader
M=SourceFileLoader('M',str(Path(__file__).with_name('P438-independent.py'))).load_module()
p=Path(sys.argv[1]).resolve()
def read(pg):
    names=pg.locator('#board .cell').evaluate_all('(xs)=>xs.map(x=>x.getAttribute("aria-label"))')
    return [1 if '碧绿' in s else -1 if '深灰' in s else 0 for s in names]
for width in (320,1440):
    with page_at(p,width) as pg:
        for seed in (17,101):
            steps,b,t=M.game(seed);assert any(a[j]==-t for a,t,i,j in steps)
            pg.locator('#reset').click();assert read(pg)==M.INIT
            for k,(a,turn,i,j) in enumerate(steps):
                assert read(pg)==a
                status=pg.locator('#status').inner_text();assert str(len(M.moves(a,turn)))+' 个合法移动' in status
                pg.locator(f'[data-i="{i}"]').click()
                expected={y for x,y in M.moves(a,turn) if x==i}
                actual=set(map(int,pg.locator('#board .legal').evaluate_all('(xs)=>xs.map(x=>x.dataset.i)')))
                assert actual==expected
                wrong=next((v for v in range(25) if a[v]!=turn and v not in expected),None)
                if wrong is not None:
                    pg.locator(f'[data-i="{wrong}"]').click();assert read(pg)==a
                pg.locator(f'[data-i="{j}"]').click()
                assert read(pg)==M.apply(a,turn,i,j)
                assert pg.locator('#log li').count()==k+1
                if a[j]==-turn:assert '吃子' in pg.locator('#log li').last.inner_text()
            assert read(pg)==b and ('碧绿' if M.end(b,t)==1 else '深灰')+'方获胜' in pg.locator('#status').inner_text()
            pg.locator('[data-i="12"]').click();assert read(pg)==b
            pg.locator('#undo').click();assert read(pg)==steps[-1][0] and pg.locator('#log li').count()==len(steps)-1
            assert '合法移动' in pg.locator('#status').inner_text()
            fit(pg,width)
        pg.locator('#reset').click();assert read(pg)==M.INIT and pg.locator('#undo').is_disabled()
    print('PASS',sha(p),width,'two independent complete live games, all legal target markers, illegal rejection and capture logs, terminal freeze undo reset')
