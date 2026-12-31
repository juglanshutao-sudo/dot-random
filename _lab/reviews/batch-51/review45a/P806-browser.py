import sys,runpy
from pathlib import Path
def exercise(page,p):
 def click(q,r):page.locator(f'#p{q}_{r}').click()
 assert page.locator('.cell').count()==85
 for q,r in [(-3,0),(3,0),(-2,-1),(2,1),(-1,-2),(1,2),(0,-3),(0,3),(0,-4),(0,4)]:click(q,r)
 assert page.locator('.wr').count()==5 and page.locator('.br').count()==5 and '选择己环' in page.locator('#status').inner_text()
 click(-3,0);click(-2,0);assert page.locator('#p-3_0.wm').count()==1 and '标记池 50' in page.locator('#score').inner_text()
 page.locator('#undo').click();assert page.locator('#p-3_0.wr').count()==1
 page.locator('#mode').select_option('jump');click(-3,0);assert page.locator('#p1_0.dest').count()==1 and page.locator('#p2_0.dest').count()==0
 click(1,0);assert page.locator('#p-1_0.wm').count()==1 and page.locator('#p0_0.bm').count()==1
 page.locator('#mode').select_option('score');click(2,0);click(3,0);assert page.locator('#r0').count()==1
 page.locator('#r0').click();assert '移除己方' in page.locator('#status').inner_text() and '标记池 51' in page.locator('#score').inner_text()
 click(3,0);assert '白方获胜' in page.locator('#status').inner_text() and '3/3' in page.locator('#score').inner_text()
 page.locator('#undo').click();assert '移除己方' in page.locator('#status').inner_text();page.locator('#undo').click();assert page.locator('#r0').count()==1
runpy.run_path(str(Path(__file__).with_name('browser-helper.py')))['run'](Path(sys.argv[1]),exercise)
