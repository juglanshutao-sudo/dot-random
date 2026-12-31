import sys,runpy,re
from pathlib import Path
def exercise(page,p):
 for preset in ['right','acute','obtuse']:
  page.locator('#preset').select_option(preset)
  page.locator('#angle').fill('137');page.locator('#radial').fill('1.6')
  assert '不在' in page.locator('#status').inner_text();v=page.locator('#metrics').inner_text();assert '理论 (1−q²)/4=-3.9000e-1' in v
  page.locator('#on').click();assert '共线' in page.locator('#status').inner_text();assert page.locator('#diagram circle').count()==9
  v=page.locator('#metrics').inner_text();r=float(re.search(r'第三点距离=([^；]+)',v).group(1));assert r<1e-10
 page.locator('#preset').select_option('flat');assert '退化' in page.locator('#status').inner_text() and not page.locator('#metrics').inner_text()
runpy.run_path(str(Path(__file__).with_name('browser-helper.py')))['run'](Path(sys.argv[1]),exercise)
