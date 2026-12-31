from common import *
from importlib.machinery import SourceFileLoader
m=SourceFileLoader('oracle',str(Path(__file__).with_name('P694-independent.py'))).load_module()
for width in (320,1440):
    with page_at(m.p,width) as pg:
        if not pg.locator('#study').is_checked():pg.locator('#study').check()
        for n in (7,12,16):
            for double in (False,True):
                pg.locator('#n').select_option(str(n));pg.locator('#reset').click();mask=(1<<n)-1;turn=0
                choices=[(0,2)]+[(i,1)for i in range(2,n)]if double else [(i,1)for i in range(n)]
                for i,length in choices:
                    pg.locator('#len').select_option(str(length));pg.locator('#p'+str(i)).click()
                    mask^=((1<<length)-1)<<i;turn=1-turn
                    assert f'SG 值 {m.grundy(mask)}；' in pg.locator('#analysis').inner_text()
                    assert pg.locator('.pin:not(.gone)').count()==mask.bit_count()
                assert f'玩家 {2-turn} 获胜' in pg.locator('#status').inner_text()
                pg.locator('#undo').click();assert '回合' in pg.locator('#status').inner_text()
        pg.locator('#n').select_option('7');pg.locator('#reset').click();pg.locator('#len').select_option('1');pg.locator('#p1').click();pg.locator('#len').select_option('2');assert pg.locator('#p0').is_disabled()
        print('PASS actual offline',width,'6 terminal replays with SG, actual pin states, gap reject, undo/reset')
