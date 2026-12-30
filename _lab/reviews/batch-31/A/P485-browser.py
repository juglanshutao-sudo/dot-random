import sys,json
from pathlib import Path
from common import page_at,fit,sha
from importlib.machinery import SourceFileLoader
M=SourceFileLoader('M',str(Path(__file__).with_name('P485-independent.py'))).load_module()
p=Path(sys.argv[1]).resolve();R=json.loads((p/'puzzles.json').read_text());loops=M.cycles()
for width in (320,1440):
    with page_at(p,width) as pg:
        for i,x in enumerate(R):
            pg.locator('#level').select_option(str(i));pg.locator('#check').click();assert '尚未形成' in pg.locator('#status').inner_text()
            # Deliberately choose all edges to verify visible incorrect clue markings.
            pg.locator('#on').click()
            for j in range(24):pg.locator(f'[data-e="{j}"]').click()
            pg.locator('#check').click();assert '尚未形成' in pg.locator('#status').inner_text()
            wrong={k for k,v in x['clues'].items() if M.counts([1]*24)[int(k)]!=v}
            assert set(pg.locator('.clue.bad').evaluate_all('(xs)=>xs.map(x=>x.dataset.clue)'))==wrong
            pg.locator('#reset').click();pg.locator('#hint').click();pg.locator('#undo').click();assert pg.locator('.edge.on,.edge.off').count()==0
            b=M.solve(x,loops)[0];pg.locator('#on').click()
            for j,v in enumerate(b):
                if v:pg.locator(f'[data-e="{j}"]').click()
            pg.locator('#check').click();assert '正确！' in pg.locator('#status').inner_text()
            assert set(map(int,pg.locator('.edge.on').evaluate_all('(xs)=>xs.map(x=>x.dataset.e)')))=={j for j,v in enumerate(b) if v}
            pg.locator('#undo').click();pg.locator('#check').click();assert '尚未形成' in pg.locator('#status').inner_text()
            j=max(j for j,v in enumerate(b) if v);pg.locator('#on').click();pg.locator(f'[data-e="{j}"]').click();pg.locator('#check').click();assert '正确！' in pg.locator('#status').inner_text()
            pg.locator('#reset').click();assert pg.locator('.edge.on,.edge.off').count()==0
            fit(pg,width)
    print('PASS',sha(p),width,'four actual complete independent loops, all-edge invalid clues, hint/undo/recheck/reset, offline')
