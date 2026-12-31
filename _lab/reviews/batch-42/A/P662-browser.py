from common import *
from importlib.machinery import SourceFileLoader
m=SourceFileLoader('oracle',str(Path(__file__).with_name('P662-independent.py'))).load_module()
replays=json.loads(Path(__file__).with_name('P662-replays.json').read_text())
for width in [320,1440]:
    with page_at(m.p,width) as pg:
        for outcome,path in replays.items():
            pg.locator('#reset').click()
            result=pg.evaluate('''(path)=>{let errors=[];for(let [q,s] of path){let [i,j,k]=q;if(i>=0)document.getElementById("c"+i).click();let dest=document.getElementById("c"+j);if(!dest.classList.contains("target")||dest.classList.contains("capture")!==(k>=0))errors.push(["target",q]);dest.click();let b=[...document.getElementById("board").children].map(e=>e.querySelector(".p1")?1:e.querySelector(".p2")?2:0);if(b.join("")!==s.b.join(""))errors.push(["board",q]);}return errors}''',path)
            assert not result,result
            status=pg.locator('#status').inner_text();assert ('和棋' if outcome=='3' else '虎方获胜' if outcome=='1' else '羊方获胜') in status
            pg.locator('#undo').click();assert '获胜' not in pg.locator('#status').inner_text() and '和棋' not in pg.locator('#status').inner_text()
        print('PASS actual offline',width,'full reachable terminal replays', {k:len(v)for k,v in replays.items()},'undo/reset')
