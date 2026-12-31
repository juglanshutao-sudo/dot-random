from common import *
from importlib.machinery import SourceFileLoader
m=SourceFileLoader('oracle',str(Path(__file__).with_name('P677-independent.py'))).load_module()
for width in (320,1440):
    with page_at(m.p,width) as pg:
        for i,l in enumerate(m.levels):
            pg.locator('#level').select_option(str(i));pg.locator('#reset').click()
            a,b=l['b'][:2]
            pg.locator('#p'+str(a)).click();pg.locator('#p'+str(b)).click();assert '不能连接' in pg.locator('#status').inner_text();pg.locator('#reset').click()
            for a,b in m.solve(l)[0]:
                pg.locator('#p'+str(a)).click();pg.locator('#p'+str(b)).click()
            assert '完成' in pg.locator('#status').inner_text() and pg.locator('#board .link').count()==5
            pg.locator('#undo').click();assert pg.locator('#board .link').count()==4
            pg.locator('#reset').click();assert not pg.locator('#board .link').count()
        print('PASS actual offline',width,'4 unique solutions, native invalid same-color, undo/reset')
