import sys
from pathlib import Path
from common import page_at,fit,sha
from importlib.machinery import SourceFileLoader
M=SourceFileLoader('M',str(Path(__file__).with_name('P486-independent.py'))).load_module()
p=Path(sys.argv[1]).resolve()
def board(pg,s):
    assert int(pg.locator('.cell .piece:not(.dark)').locator('..').get_attribute('data-i'))==s['p'][0]
    assert int(pg.locator('.cell .piece.dark').locator('..').get_attribute('data-i'))==s['p'][1]
    d=[M.distances(M.graph(s['walls']),goal)[v] for goal,v in zip((0,4),s['p'])]
    assert pg.locator('.wall').count()==len(s['walls'])
    assert f"浅绿墙 {s['stock'][0]} · 深墙 {s['stock'][1]}" in pg.locator('#counts').inner_text() and f'{d[0]}/{d[1]} 步' in pg.locator('#counts').inner_text()
def markers(pg,cls,attr):return set(pg.locator(cls).evaluate_all(f'(xs)=>xs.map(x=>x.getAttribute("{attr}"))'))
for width in (320,1440):
    with page_at(p,width) as pg:
        for seed in (1,7):
            states,final,acts=M.game(seed);pg.locator('#reset').click();s=M.initial()
            for a in acts:
                board(pg,s)
                if a[0]=='step':
                    assert markers(pg,'.cell.legal','data-i')==set(map(str,M.moves(s)))
                    j=a[1];pg.locator(f'[data-i="{j}"]').click();s=M.step(s,j)
                else:
                    o,r,c=a[1:];pg.locator('#'+o).click()
                    expect={f'{rr},{cc}' for oo,rr,cc in M.walls(s) if oo==o}
                    assert markers(pg,'.anchor.available','data-rc')==expect
                    wrong=next((f'{rr},{cc}' for rr in range(4) for cc in range(4) if f'{rr},{cc}' not in expect),None)
                    if wrong is not None:
                        pg.locator(f'[data-rc="{wrong}"]').click();assert '不合法' in pg.locator('#status').inner_text();board(pg,s)
                    pg.locator(f'[data-rc="{r},{c}"]').click();s=M.legalwall(s,o,r,c)
                board(pg,s);fit(pg,width)
            if M.winner(s):assert ('浅绿' if M.winner(s)==1 else '深色')+'获胜' in pg.locator('#status').inner_text()
            pg.locator('#undo').click();board(pg,states[len(acts)-1])
        pg.locator('#reset').click();s=M.initial()
        for j in (17,7,12,17,7,16,2):
            assert j in M.moves(s);assert markers(pg,'.cell.legal','data-i')==set(map(str,M.moves(s)));pg.locator(f'[data-i="{j}"]').click();s=M.step(s,j)
        assert M.winner(s)==1 and '浅绿获胜' in pg.locator('#status').inner_text()
        pg.locator('#undo').click();assert '获胜' not in pg.locator('#status').inner_text()
    print('PASS',sha(p),width,'two independent mixed-wall live sequences, every actual pawn/wall/stock and route path, all wall markers and blocked placements; known jump-to-win and undo/reset, offline')
