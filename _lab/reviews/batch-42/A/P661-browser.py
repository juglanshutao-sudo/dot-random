from common import *
from importlib.machinery import SourceFileLoader
m=SourceFileLoader('oracle',str(Path(__file__).with_name('P661-independent.py'))).load_module()
for width in [320,1440]:
    with page_at(m.p,width) as pg:
        for i,l in enumerate(m.levels):
            pg.locator('#level').select_option(str(i));s=m.solutions(l)[0]
            pg.locator('#check').click();assert '尚不满足' in pg.locator('#status').inner_text()
            pg.evaluate('(s)=>s.forEach(i=>document.getElementById("c"+i).click())',s)
            assert '恭喜' in pg.locator('#status').inner_text() and pg.locator('.cell.black').count()==8
            pg.locator('#undo').click();assert pg.locator('.cell.black').count()==7
            pg.locator('#hint').click();pg.locator('#check').click();assert '恭喜' in pg.locator('#status').inner_text()
            pg.locator('#reset').click();assert not pg.locator('.cell.black').count()
        print('PASS offline actual',width,'all 4 unique solutions, undo/hint/check/reset')
