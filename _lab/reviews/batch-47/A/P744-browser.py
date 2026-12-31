import sys,runpy,re
from pathlib import Path
def exercise(page,p):
 for preset in ['right','equilateral','obtuse']:
  page.locator('#preset').select_option(preset)
  text=page.locator('#metrics').inner_text();assert '面积比=6.04600e-1' in text
  vals=[float(re.search(k+'=([^；（]+)',text).group(1)) for k in ['长半轴','短半轴','中点方程最大残差','切线平行最大误差']]
  assert vals[0]>=vals[1]>0 and vals[2]<1e-8 and vals[3]<1e-8
  assert page.locator('#diagram circle[transform]').count()==1
  if preset=='equilateral':assert abs(vals[0]-vals[1])<1e-6 and abs(vals[0]-1.15470)<1e-6
 page.locator('#preset').select_option('flat');assert '停止计算' in page.locator('#status').inner_text() and not page.locator('#metrics').inner_text()
 page.locator('#preset').select_option('right');page.locator('#ax').fill('');assert not page.locator('#metrics').inner_text()
runpy.run_path(str(Path(__file__).with_name('browser-helper.py')))['run'](Path(sys.argv[1]),exercise)
