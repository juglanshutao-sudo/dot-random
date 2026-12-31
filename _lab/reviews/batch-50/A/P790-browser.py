import sys,runpy
from pathlib import Path
def exercise(page,p):
 def select(q,r):page.locator(f'#p{q}_{r}').click()
 assert page.locator('.cell').count()==61 and page.locator('.black').count()==14 and page.locator('.white').count()==14
 select(0,-2);assert not page.locator('#d5').is_disabled();page.locator('#d5').click();assert '白方行动' in page.locator('#status').inner_text()
 page.locator('#undo').click();assert '黑方行动' in page.locator('#status').inner_text()
 page.locator('#mode').select_option('train');assert page.locator('.black').count()==14 and page.locator('.white').count()==9
 select(3,0);assert page.locator('.selected').count()==0
 select(1,0);select(2,0);assert page.locator('#d0').is_disabled()
 select(0,0);assert not page.locator('#d0').is_disabled();page.locator('#d0').click()
 assert '黑方获胜' in page.locator('#status').inner_text() and '黑推出 6/6' in page.locator('#score').inner_text() and page.locator('.white').count()==8
 assert all(page.locator('#d'+str(i)).is_disabled() for i in range(6))
 page.locator('#undo').click();assert '黑方行动' in page.locator('#status').inner_text() and page.locator('.white').count()==9
 page.locator('#mode').select_option('standard');assert page.locator('.white').count()==14
runpy.run_path(str(Path(__file__).with_name('browser-helper.py')))['run'](Path(sys.argv[1]),exercise)
