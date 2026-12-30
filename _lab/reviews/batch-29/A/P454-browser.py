import sys
from pathlib import Path
from common import page_at,fit,sha
from importlib.machinery import SourceFileLoader
M=SourceFileLoader('M',str(Path(__file__).with_name('P454-independent.py'))).load_module()
p=Path(sys.argv[1]).resolve()
def read(pg):
    return [1 if '黑石' in s else -1 if '白石' in s else 0 for s in pg.locator('.cell').evaluate_all('(es)=>es.map(e=>e.getAttribute("aria-label"))')]
def marked(pg,selector):
    return set(map(int,pg.locator(selector).evaluate_all('(es)=>es.map(e=>e.dataset.i)')))
for width in (320,1440):
    with page_at(p,width) as pg:
        seeds=[]
        for i in range(50):
            steps,s=M.game(i)
            if any(len(m['captured'])==2 for b,m in steps):seeds.append(i)
            if len(seeds)==2:break
        for seed in seeds:
            steps,end=M.game(seed);pg.locator('#reset').click()
            for i,(s,m) in enumerate(steps):
                assert read(pg)==s['board']
                moves=M.legal(s);expected={x['to'] for x in moves if x['from_']==m['from_']}
                if s['phase']==2:
                    assert marked(pg,'.source')=={x['from_'] for x in moves}
                    pg.locator(f'[data-i="{m["from_"]}"]').click()
                assert marked(pg,'.legal')==expected
                wrong=next((j for j in range(36) if j not in expected and (s['phase']<2 or s['board'][j]!=s['turn'])),None)
                if wrong is not None:
                    pg.locator(f'[data-i="{wrong}"]').click();assert read(pg)==s['board']
                pg.locator(f'[data-i="{m["to"]}"]').click()
                assert read(pg)==M.apply(s,m)['board'] and pg.locator('#log li').count()==i+1
                if s['phase']==2:assert ('吃 '+str(len(m['captured']))) in pg.locator('#log li').last.inner_text()
            assert read(pg)==end['board'] and ('黑石' if M.end(end)==1 else '白石')+'获胜' in pg.locator('#status').inner_text()
            pg.locator('[data-i="0"]').click();assert read(pg)==end['board']
            pg.locator('#undo').click();assert read(pg)==steps[-1][0]['board'] and '行动' in pg.locator('#status').inner_text()
            fit(pg,width)
        pg.locator('#reset').click();assert read(pg)==M.initial()['board'] and pg.locator('#undo').is_disabled()
    print('PASS',sha(p),width,'two full independent games both multi jumps, exact legal markers/board/capture/illegal/terminal/undo/reset, offline')
