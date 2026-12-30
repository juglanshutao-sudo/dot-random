import sys,json
from pathlib import Path
from common import page_at,fit,sha
from importlib.machinery import SourceFileLoader
M=SourceFileLoader('M',str(Path(__file__).with_name('P469-independent.py'))).load_module()
p=Path(sys.argv[1]).resolve();P=json.loads((p/'puzzles.json').read_text())
for width in (320,1440):
    with page_at(p,width) as pg:
        for i,x in enumerate(P):
            pg.locator('#level').select_option(str(i));pg.locator('#check').click();assert '待定' in pg.locator('#status').inner_text()
            free=[j for j in range(16) if str(j) not in x['clues']]
            pg.locator('#black').click()
            for j in free:pg.locator(f'[data-i="{j}"]').click()
            pg.locator('#check').click();b=[int(j in free) for j in range(16)]
            wrong={j for j,v in x['clues'].items() if M.sight(b,int(j))!=v}
            assert set(pg.locator('.clue.bad').evaluate_all('(xs)=>xs.map(x=>x.dataset.i)'))==wrong
            assert ('均符合' if M.top(b) else '尚未满足') in pg.locator('#status').inner_text()
            pg.locator('#reset').click()
            want=M.solve(x)[0]
            for j in free:
                pg.locator('#black' if want[j] else '#white').click();pg.locator(f'[data-i="{j}"]').click()
            pg.locator('#check').click();assert '正确！' in pg.locator('#status').inner_text()
            pg.locator('#undo').click();pg.locator('#check').click();assert '待定' in pg.locator('#status').inner_text()
            pg.locator('#hint').click();pg.locator('#check').click();assert '正确！' in pg.locator('#status').inner_text()
            pg.locator('#reset').click();assert pg.locator('.cell.black,.cell.white').count()==0
            fit(pg,width)
    print('PASS',sha(p),width,'four unique live puzzle solutions, all-black invalid clue set and topology diagnostics, undo/hint/reset, no errors/network/overflow')
