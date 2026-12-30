import sys,json
from pathlib import Path
from common import page_at,fit,sha
from importlib.machinery import SourceFileLoader
M=SourceFileLoader('M',str(Path(__file__).with_name('P518-independent.py'))).load_module()
p=Path(sys.argv[1]).resolve();R=json.loads((p/'evidence/replay.json').read_text())
def read(pg):
    return sorted(map(int,pg.locator('.node.hounds').evaluate_all('(xs)=>xs.map(x=>x.dataset.i)'))),int(pg.locator('.node.hare').get_attribute('data-i'))
for width in (320,1440):
    with page_at(p,width) as pg:
        for seq in [R['hare']['moves'],R['hounds']['moves'],M.stall_path()]:
            pg.locator('#reset').click();s=M.initial();prev=[]
            for k,m in enumerate(seq):
                assert read(pg)==(s['h'],s['hare']);assert f"{s['stall']}/10" in pg.locator('#stall').inner_text()
                i,j=m;pg.locator(f'[data-i="{i}"]').click();marked=set(map(int,pg.locator('.node.legal').evaluate_all('(xs)=>xs.map(x=>x.dataset.i)')))
                assert marked=={v for u,v in M.moves(s) if u==i}
                wrong=next((x for x in range(11) if x not in marked and x not in (s['h'] if s['turn']=='hounds' else [s['hare']])),None)
                if wrong is not None:pg.locator(f'[data-i="{wrong}"]').click();assert read(pg)==(s['h'],s['hare'])
                pg.locator(f'[data-i="{j}"]').click();prev.append(s);s=M.apply(s,m)
                assert read(pg)==(s['h'],s['hare']) and pg.locator('#log li').count()==k+1
            assert ('犬方获胜' if s['end']=='hounds' else '兔方获胜') in pg.locator('#status').inner_text()
            pg.locator('#undo').click();assert read(pg)==(prev[-1]['h'],prev[-1]['hare']) and '行动' in pg.locator('#status').inner_text()
            fit(pg,width)
        pg.locator('#reset').click();assert read(pg)==(M.initial()['h'],M.initial()['hare']) and pg.locator('#undo').is_disabled()
    print('PASS',sha(p),width,'both archived live winning replays plus independent 10-stall terminal route, every marker/position/log/invalid and undo/reset, offline')
