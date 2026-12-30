import sys,json
from pathlib import Path
from common import page_at,fit,sha
from importlib.machinery import SourceFileLoader
M=SourceFileLoader('M',str(Path(__file__).with_name('P502-independent.py'))).load_module()
p=Path(sys.argv[1]).resolve();replay=json.loads((p/'evidence/replay.json').read_text())['moves']
def read(pg):return [1 if '浅绿' in s else -1 if '深色' in s else 0 for s in pg.locator('.cell').evaluate_all('(xs)=>xs.map(x=>x.getAttribute("aria-label"))')]
def markers(pg):return set(map(int,pg.locator('.cell.legal').evaluate_all('(xs)=>xs.map(x=>x.dataset.i)')))
for width in (320,1440):
    with page_at(p,width) as pg:
        for seq in (replay,M.repetition()):
            pg.locator('#reset').click();s=M.initial();prev=[]
            for k,m in enumerate(seq):
                assert read(pg)==s['board'];opts=M.moves(s['board'],s['turn'])
                assert pg.locator('#pass').is_disabled()==bool(opts)
                if m is None:pg.locator('#pass').click()
                else:
                    i,j=m;pg.locator(f'[data-i="{i}"]').click();marked=markers(pg);assert marked=={v for u,v in opts if u==i}
                    wrong=next((v for v in range(36) if s['board'][v]!=s['turn'] and v not in marked),None)
                    if wrong is not None:pg.locator(f'[data-i="{wrong}"]').click();assert read(pg)==s['board']
                    pg.locator(f'[data-i="{j}"]').click()
                prev.append(s);s=M.apply(s,m);assert read(pg)==s['board'] and pg.locator('#log li').count()==k+1;fit(pg,width)
            result='和棋' if s['end']==3 else '浅绿获胜' if s['end']==1 else '深色获胜';assert result in pg.locator('#status').inner_text()
            pg.locator('#undo').click();assert read(pg)==prev[-1]['board'] and '行动' in pg.locator('#status').inner_text()
        pg.locator('#reset').click();assert read(pg)==M.initial()['board'] and pg.locator('#undo').is_disabled()
    print('PASS',sha(p),width,'complete stored replay independently checked, independent 8-ply triple repetition draw, every marker/board/history/invalid, terminal undo/reset, offline')
