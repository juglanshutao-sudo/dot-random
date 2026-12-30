import sys,json
from pathlib import Path
from common import page_at,fit,sha
from importlib.machinery import SourceFileLoader
M=SourceFileLoader('M',str(Path(__file__).with_name('P453-independent.py'))).load_module()
p=Path(sys.argv[1]).resolve();P=json.loads((p/'puzzles.json').read_text())
for width in (320,1440):
    with page_at(p,width) as pg:
        for i,x in enumerate(P):
            pg.locator('#level').select_option(str(i));pg.locator('#check').click();assert '待定' in pg.locator('#status').inner_text()
            if i==0:
                pg.locator('#black').click()
                for j in range(25):pg.locator(f'[data-i="{j}"]').click()
                pg.locator('#check').click();assert '尚未满足' in pg.locator('#status').inner_text()
                pg.locator('#reset').click()
            want=M.solve(x)[0][0]
            for j,v in enumerate(want):
                pg.locator('#black' if v else '#white').click();pg.locator(f'[data-i="{j}"]').click()
            actual=pg.locator('#counts span').all_inner_texts()
            kinds=[M.kind([j for j,v in enumerate(want) if v and x['regions'][j]==g],5) for g in range(4)]
            assert actual==[f'区域 {g+1}：4/4 {k}' for g,k in enumerate(kinds)]
            pg.locator('#check').click();assert '正确！' in pg.locator('#status').inner_text()
            pg.locator('#undo').click();pg.locator('#check').click();assert '待定' in pg.locator('#status').inner_text()
            pg.locator('#hint').click();pg.locator('#check').click();assert '正确！' in pg.locator('#status').inner_text()
            pg.locator('#reset').click();assert pg.locator('.cell.black,.cell.white').count()==0
            fit(pg,width)
    print('PASS',sha(p),width,'all4 independent full puzzle solutions and region types; invalid full board, undo/hint/reset and no errors/network/overflow')
