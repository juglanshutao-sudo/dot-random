from common import *
from importlib.machinery import SourceFileLoader
m=SourceFileLoader('oracle',str(Path(__file__).with_name('P693-independent.py'))).load_module()
for width in (320,1440):
    with page_at(m.p,width) as pg:
        for idx,l in enumerate(m.levels):
            pg.locator('#level').select_option(str(idx));pg.locator('#check').click();assert '完成' not in pg.locator('#status').inner_text()
            i,d=l['clues'][0];pg.locator('#p'+str(i)).click()
            actual=set(int(x[1:])for x in pg.locator('.ray').evaluate_all('(els)=>els.map(e=>e.id)'))
            expected={j for j in range(16)if (j%4==i%4 and abs(j//4-i//4)==d)or(j//4==i//4 and abs(j%4-i%4)==d)}
            assert actual==expected
            pg.evaluate('(s)=>s.forEach(i=>document.getElementById("p"+i).click())',l['solution'])
            pg.locator('#check').click();assert '完成' in pg.locator('#status').inner_text();assert pg.locator('.black').count()==len(l['solution'])
            pg.locator('#undo').click();assert pg.locator('.black').count()==len(l['solution'])-1
            pg.locator('#reset').click();assert not pg.locator('.black').count()
        print('PASS actual offline',width,'four unique solutions, exact clue rays, undo/reset/check')
