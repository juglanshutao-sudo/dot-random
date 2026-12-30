from pathlib import Path
import json,sys
from common import page_at,fit,sha
from importlib.machinery import SourceFileLoader
M=SourceFileLoader('M',str(Path(__file__).with_name('P437-independent.py'))).load_module()
p=Path(sys.argv[1]).resolve();P=json.loads((p/'puzzles.json').read_text())
for width in (320,1440):
    with page_at(p,width) as pg:
        for k,x in enumerate(P):
            pg.locator('#level').select_option(str(k));pg.locator('#check').click();assert '待定格' in pg.locator('#status').inner_text()
            free=[i for i in range(x['n']**2) if str(i) not in x['clues']]
            for i in free:
                pg.locator('#black').click();pg.locator(f'[data-i="{i}"]').click()
            pg.locator('#check').click()
            b=[int(i in free) for i in range(x['n']**2)]
            wrong={i for i,v in M.totals(x['n'],b,x['clues']).items() if v!=x['clues'][i]}
            assert wrong
            assert set(pg.locator('.clue.bad').evaluate_all('(xs)=>xs.map(x=>x.dataset.i)'))==wrong
            pg.locator('#reset').click();assert pg.locator('.cell.black,.cell.white').count()==0
            pg.locator('#hint').click();assert pg.locator('.cell.black,.cell.white').count()==1;pg.locator('#undo').click()
            want=M.solve(x)[0]
            for i in free:
                pg.locator('#black' if want[i] else '#white').click();pg.locator(f'[data-i="{i}"]').click()
            pg.locator('#check').click();assert '解答正确' in pg.locator('#status').inner_text()
            pg.locator('#undo').click();pg.locator('#check').click();assert '待定格' in pg.locator('#status').inner_text()
            pg.locator('#hint').click();pg.locator('#check').click();assert '解答正确' in pg.locator('#status').inner_text()
            fit(pg,width)
    print('PASS',sha(p),width,'all four puzzles independently solved, all-black bad clues verified, stale/undo/hint/reset, no overflow/network/errors')
