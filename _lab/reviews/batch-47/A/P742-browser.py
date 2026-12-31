import sys,runpy
from pathlib import Path
def exercise(page,p):
 def click(q,r):page.locator(f'#p{q}_{r}').click()
 assert page.locator('.cell').count()==61 and page.locator('#swap').is_disabled()
 click(0,0);assert not page.locator('#swap').is_disabled();page.locator('#swap').click();assert '白棋：玩家 2' in page.locator('#owners').inner_text() and page.locator('#swap').is_disabled()
 page.locator('#undo').click();assert '白棋：玩家 1' in page.locator('#owners').inner_text() and not page.locator('#swap').is_disabled()
 page.locator('#reset').click()
 for c in [(-2,0),(0,4),(-1,0),(4,-4),(0,0)]:click(*c)
 assert '玩家 2' in page.locator('#status').inner_text() and '三连' in page.locator('#status').inner_text();assert page.locator('.endline').count()==3
 page.locator('#reset').click()
 for c in [(-2,0),(0,4),(-1,0),(4,-4),(1,0),(-4,4),(0,0)]:click(*c)
 assert '玩家 1' in page.locator('#status').inner_text() and '四连' in page.locator('#status').inner_text();assert page.locator('.endline').count()==4
 click(2,0);assert page.locator('.white').count()==4
 page.locator('#undo').click();assert page.locator('.white').count()==3
runpy.run_path(str(Path(__file__).with_name('browser-helper.py')))['run'](Path(sys.argv[1]),exercise)
