import sys,runpy,json
from pathlib import Path
def exercise(page,p):
 def click(i):page.locator('#p'+str(i)).click()
 click(12);assert not page.locator('.selected').count();click(0);assert page.locator('.dest').count()==2
 page.locator('#undo').click();assert not page.locator('.selected').count()
 fixtures=json.loads((p/'fixtures.json').read_text())
 for key,seq in fixtures.items():
  for i,j in seq:
   click(i);assert 'dest' in page.locator('#p'+str(j)).get_attribute('class');click(j)
  st=page.locator('#status').inner_text();assert '方胜' in st and page.locator('.win').count()==5
  assert ('己方五连' in st) if key=='own' else ('对手成线' in st)
  page.locator('#undo').click();assert '方胜' not in page.locator('#status').inner_text()
  page.locator('#reset').click();assert page.locator('.cross').count()==0 and page.locator('.circle').count()==0
runpy.run_path(str(Path(__file__).with_name('browser-helper.py')))['run'](Path(sys.argv[1]),exercise)
