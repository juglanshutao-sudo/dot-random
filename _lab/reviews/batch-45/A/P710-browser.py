import sys,runpy
from pathlib import Path
def exercise(page,p):
 def click(i):page.locator('#p'+str(i)).click()
 # B square win on move 7, ignore post-victory
 for i in [0,10,1,12,5,14,6]:click(i)
 assert '黑方获胜' in page.locator('#status').inner_text();assert page.locator('.win').count()==4
 click(24);assert page.locator('.red').count()==3
 page.locator('#undo').click();assert '落子 7/8' in page.locator('#status').inner_text()
 page.locator('#reset').click()
 for i in [0,2,7,4,11,14,20,24]:click(i)
 assert page.locator('.ink').count()==4 and page.locator('.red').count()==4
 click(0);click(19);assert page.locator('#p0').get_attribute('class').find('ink')>=0
 click(6);assert 'ink' in page.locator('#p6').get_attribute('class')
 page.locator('#undo').click();assert 'ink' in page.locator('#p0').get_attribute('class')
 page.once('dialog',lambda d:d.accept());page.locator('#draw').click();assert '和棋' in page.locator('#status').inner_text()
runpy.run_path(str(Path(__file__).with_name('browser-helper.py')))['run'](Path(sys.argv[1]),exercise)
