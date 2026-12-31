import sys,runpy,re
from pathlib import Path
def exercise(page,p):
 for preset in ['right','acute','obtuse','equilateral']:
  page.locator('#preset').select_option(preset)
  st=page.locator('#status').inner_text();text=page.locator('#metrics').inner_text()
  assert abs(float(re.search(r'外−内−原=([^；]+)',text)[1]))<1e-8
  if preset=='equilateral':assert '重合' in st
  else:assert '各构成等边' in st
  page.locator('#show').select_option('outer');assert page.locator('#diagram polygon').count()==5
  page.locator('#show').select_option('inner');assert page.locator('#diagram polygon').count()==(4 if preset=='equilateral' else 5)
  page.locator('#show').select_option('both')
 page.locator('#preset').select_option('flat');assert '退化' in page.locator('#status').inner_text() and not page.locator('#metrics').inner_text()
 page.locator('#preset').select_option('right');page.locator('#ax').fill('');assert not page.locator('#metrics').inner_text()
runpy.run_path(str(Path(__file__).with_name('browser-helper.py')))['run'](Path(sys.argv[1]),exercise)
