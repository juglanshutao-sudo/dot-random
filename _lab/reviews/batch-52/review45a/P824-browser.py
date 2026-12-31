from pathlib import Path
import sys,runpy,re
def exercise(page,p):
 def rangev(id,v):
  page.locator('#'+id).fill(str(v))
 rangev('x',1.7);rangev('y',3.1)
 assert '定理适用' in page.locator('#warn').inner_text()
 page.locator('#best').click();assert '差 0.0000' in page.locator('#metric').inner_text()
 assert page.locator('#diagram polygon').count()==3
 rangev('y',.5);assert page.locator('#best').is_disabled() and '不作最短保证' in page.locator('#warn').inner_text()
 rangev('y',0);assert '退化' in page.locator('#warn').inner_text() and page.locator('#diagram polygon').count()==2
 page.locator('#reset').click();assert not page.locator('#best').is_disabled()
runpy.run_path(str(Path(__file__).with_name('browser-helper.py')))['run'](Path(sys.argv[1]),exercise)
