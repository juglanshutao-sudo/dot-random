import sys,json
from pathlib import Path
from common import page_at,fit,sha
from importlib.machinery import SourceFileLoader
M=SourceFileLoader('M',str(Path(__file__).with_name('P517-independent.py'))).load_module()
p=Path(sys.argv[1]).resolve();P=json.loads((p/'puzzles.json').read_text())
def check(pg,b):
    a=pg.locator('.cell').evaluate_all('(xs)=>xs.map(x=>({yes:x.classList.contains("assigned"),tile:x.style.getPropertyValue("--tile")}))')
    assert [x['yes'] for x in a]==[v>=0 for v in b]
    for i,v in enumerate(b):
        if v>=0:
            hue=(v*137.5)%360
            assert a[i]['tile']==f'hsl({hue:g},32%,76%)'
for width in (320,1440):
    with page_at(p,width) as pg:
        for i,puz in enumerate(P):
            pg.locator('#level').select_option(str(i));pg.locator('#check').click();assert '尚未完成' in pg.locator('#status').inner_text()
            want=M.solve(puz)[0];b=[-1]*16
            for k in map(int,puz['clues']):
                pg.locator(f'[data-clue="{k}"]').click()
                bad=next((a,c) for a in range(16) for c in range(16) if M.place(puz,b,k,a,c) is None)
                pg.locator(f'[data-i="{bad[0]}"]').click();pg.locator(f'[data-i="{bad[1]}"]').click()
                assert '无法放置' in pg.locator('#status').inner_text();check(pg,b)
                cells=[j for j,v in enumerate(want) if v==k]
                pg.locator(f'[data-i="{min(cells)}"]').click();pg.locator(f'[data-i="{max(cells)}"]').click()
                b=M.place(puz,b,k,min(cells),max(cells));check(pg,b)
            pg.locator('#check').click();assert '正确！' in pg.locator('#status').inner_text()
            pg.locator('#undo').click();assert pg.locator('.assigned').count()<16
            pg.locator('#hint').click();pg.locator('#check').click();assert '正确！' in pg.locator('#status').inner_text()
            pg.locator('#reset').click();assert pg.locator('.assigned').count()==0
            fit(pg,width)
    print('PASS',sha(p),width,'four actual full independent exact covers and all tile colors, invalid placements, undo/hint/recheck/reset, offline')
