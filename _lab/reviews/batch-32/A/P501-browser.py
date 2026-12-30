import sys,json,itertools
from pathlib import Path
from common import page_at,fit,sha
from importlib.machinery import SourceFileLoader
M=SourceFileLoader('M',str(Path(__file__).with_name('P501-independent.py'))).load_module()
p=Path(sys.argv[1]).resolve();P=json.loads((p/'puzzles.json').read_text())
for width in (320,1440):
    with page_at(p,width) as pg:
        for i,x in enumerate(P):
            pg.locator('#level').select_option(str(i));pg.locator('#check').click();assert '待定' in pg.locator('#status').inner_text()
            free=[j for j in range(x['w']*x['h']) if str(j) not in x['clues']];pg.locator('#ne').click()
            for j in free:pg.locator(f'[data-i="{j}"]').click()
            b=[-1 if str(j) in x['clues'] else 1 for j in range(x['w']*x['h'])]
            pg.locator('#check').click()
            bad=sum(M.clue(x,b,int(k))!=v for k,v in x['clues'].items())
            assert f'数字不符合 {bad} 个' in pg.locator('#status').inner_text()
            assert ('矩形条件 符合' if M.rectangle(x,b,M.geom(x['w'],x['h'])) else '矩形条件 不符合') in pg.locator('#status').inner_text()
            pg.locator('#reset').click();pg.locator('#hint').click();pg.locator('#undo').click();assert pg.locator('.cell.white,.cell.tri').count()==0
            want=M.solve(x)[0]
            for j in free:
                v=want[j];pg.locator('#'+['white','ne','se','sw','nw'][v]).click();pg.locator(f'[data-i="{j}"]').click()
                if v:
                    pts=pg.locator(f'[data-i="{j}"] polygon').get_attribute('points')
                    actual={tuple(map(int,q.split(','))) for q in pts.split()}
                    corners=[(0,0),(100,0),(100,100),(0,100)]
                    assert actual=={corners[(v-1)%4],corners[v%4],corners[(v+1)%4]}
            pg.locator('#check').click();assert '正确！' in pg.locator('#status').inner_text()
            pg.locator('#undo').click();pg.locator('#check').click();assert '待定' in pg.locator('#status').inner_text()
            pg.locator('#hint').click();pg.locator('#check').click();assert '正确！' in pg.locator('#status').inner_text()
            pg.locator('#reset').click();assert pg.locator('.cell.white,.cell.tri').count()==0;fit(pg,width)
    print('PASS',sha(p),width,'four actual independently solved puzzles, actual triangle orientations, wrong full assignment diagnostics, hint undo reset, offline')
