import sys
from pathlib import Path
from common import page_at,fit,sha
from importlib.machinery import SourceFileLoader
M=SourceFileLoader('M',str(Path(__file__).with_name('P470-independent.py'))).load_module()
p=Path(sys.argv[1]).resolve()
def read(pg):return [1 if '浅绿' in s else -1 if '深蓝' in s else 2 if '封锁' in s else 0 for s in pg.locator('.cell').evaluate_all('(xs)=>xs.map(x=>x.getAttribute("aria-label"))')]
def markers(pg,cls):return set(map(int,pg.locator(cls).evaluate_all('(xs)=>xs.map(x=>x.dataset.i)')))
def click(pg,i):pg.locator(f'[data-i="{i}"]').click()
for width in (320,1440):
    with page_at(p,width) as pg:
        # Explicit origin seal and pending cancellation/undo.
        click(pg,21);click(pg,6);assert read(pg)==M.move(M.INIT,1,21,6);pg.locator('#cancel').click();assert read(pg)==M.INIT
        click(pg,21);click(pg,6);pg.locator('#undo').click();assert read(pg)==M.INIT
        click(pg,21);click(pg,6);click(pg,21);assert read(pg)==M.apply(M.INIT,1,21,6,21);pg.locator('#undo').click();assert read(pg)==M.INIT
        for seed in (7,31):
            steps,end,t=M.game(seed);pg.locator('#reset').click()
            for k,(b,turn,i,j,h) in enumerate(steps):
                assert read(pg)==b and markers(pg,'.source')==set(M.sources(b,turn))
                click(pg,i);assert markers(pg,'.legal')==set(M.rays(b,i))
                wrong=next(v for v in range(25) if b[v]!=turn and v not in M.rays(b,i));click(pg,wrong);assert read(pg)==b
                click(pg,j);c=M.move(b,turn,i,j);assert read(pg)==c and '选择封锁格' in pg.locator('#status').inner_text()
                assert markers(pg,'.legal')==set(M.rays(c,j))
                wrong=next(v for v in range(25) if v not in M.rays(c,j));click(pg,wrong);assert read(pg)==c
                click(pg,h);assert read(pg)==M.apply(b,turn,i,j,h) and pg.locator('#log li').count()==k+1 and pg.locator('.stone').count()==k+1
            assert read(pg)==end and ('浅绿' if M.winner(end,t)==1 else '深蓝')+'获胜' in pg.locator('#status').inner_text()
            click(pg,0);assert read(pg)==end
            pg.locator('#undo').click();assert read(pg)==steps[-1][0] and '获胜' not in pg.locator('#status').inner_text()
            fit(pg,width)
        pg.locator('#reset').click();assert read(pg)==M.INIT and pg.locator('#undo').is_disabled()
    print('PASS',sha(p),width,'two complete independent games and every actual board/marker, origin seal, both pending cancel/undo, terminal and illegal move rejection, offline')
