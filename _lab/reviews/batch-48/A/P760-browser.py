import sys,runpy,re
from pathlib import Path
def exercise(page,p):
 for preset in ['right','equilateral','obtuse']:
  page.locator('#preset').select_option(preset)
  text=page.locator('#metrics').inner_text();assert '内三角 D/E/F：60.0000° / 60.0000° / 60.0000°' in text
  r=float(re.search(r'相对边长极差=([^；]+)',text)[1]);assert r<1e-8
  assert page.locator('#diagram polygon').count()==2 and page.locator('#diagram line').count()==6 and page.locator('#diagram circle').count()==6
 page.locator('#preset').select_option('flat');assert '停止计算' in page.locator('#status').inner_text() and not page.locator('#metrics').inner_text()
 page.locator('#preset').select_option('right');page.locator('#ax').fill('');assert not page.locator('#metrics').inner_text()
runpy.run_path(str(Path(__file__).with_name('browser-helper.py')))['run'](Path(sys.argv[1]),exercise)
