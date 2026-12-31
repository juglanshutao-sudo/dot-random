from common import *
from importlib.machinery import SourceFileLoader
m=SourceFileLoader('oracle',str(Path(__file__).with_name('P678-independent.py'))).load_module()
replays=json.loads(Path(__file__).with_name('P678-replays.json').read_text())
for width in (320,1440):
    with page_at(m.p,width) as pg:
        for size,outcomes in replays.items():
            h,w=map(int,size.split(','))
            for winner,path in outcomes.items():
                pg.locator('#size').select_option(size);pg.locator('#reset').click()
                assert pg.locator('#c0-0').is_disabled()
                for r,c,n in path:
                    pg.locator(f'#c{r}-{c}').click()
                    for i,v in enumerate(n['rows']):assert pg.locator(f'[id^="c{i}-"]:not(.empty)').count()==v
                assert f"玩家 {int(winner)+1} 获胜" in pg.locator('#status').inner_text()
                pg.locator('#undo').click();assert '回合' in pg.locator('#status').inner_text()
        print('PASS actual offline',width,'all six winner replays, poison disabled, undo and reset')
