import sys,runpy
from pathlib import Path
def exercise(page,p):
 def setparams(r,t):page.locator('#r').fill(str(r));page.locator('#theta').fill(str(t));page.locator('#solve').click()
 setparams(2,180)
 vals=page.locator('#metrics b').all_text_contents();assert abs(float(vals[0])+2/3)<1e-7;assert float(vals[1])==-.5 and float(vals[2])== .25
 setparams(1e6,90);vals=page.locator('#metrics b').all_text_contents();assert vals==['0','0','不定义','0']
 setparams(1e6,89.999999);vals=page.locator('#metrics b').all_text_contents();assert 3.4e-20<float(vals[0])<3.6e-20
 page.locator('#r').fill('1');page.locator('#solve').click();assert not page.locator('#metrics b').count()
 page.locator('#reset').click();assert page.locator('#r').input_value()=='3'
runpy.run_path(str(Path(__file__).with_name('browser-helper.py')))['run'](Path(sys.argv[1]),exercise)
