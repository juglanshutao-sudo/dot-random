import sys,runpy,json
from pathlib import Path
def exercise(page,p):
 for source,target,size in [('ties','bright','64'),('flat','constant','32'),('ramp','uniform','64')]:
  for k,v in [('source',source),('target',target),('size',size)]:page.locator('#'+k).select_option(v)
  with page.expect_download() as dl:page.locator('#download').click()
  d=json.loads(Path(dl.value.path()).read_text());assert d['sourceName']==source and d['targetName']==target and d['n']==int(size)
  assert len(d['matched'])==int(size)**2 and page.locator('canvas').count()==4 and page.locator('#metrics tr').count()==3
  assert page.locator('#chart polyline').count()==4
  for loc,key in zip(page.locator('#chart polyline').all(),['source','target','equalized','matched']):
   pts=[tuple(map(float,v.split(','))) for v in loc.get_attribute('points').split()];assert len(pts)==513
   vals=d[key];total=len(vals)
   for i in [0,1,30,95,140,255]:
    prev=sum(x<i for x in vals);inc=sum(x<=i for x in vals);before,after=pts[1+2*i:3+2*i]
    assert abs(before[0]-(28+1.72*i))<1e-9 and abs(after[0]-before[0])<1e-9 and abs(before[1]-(146-124*prev/total))<1e-9 and abs(after[1]-(146-124*inc/total))<1e-9
  if source=='flat':assert set(d['matched'])=={140} and set(d['equalized'])=={255}
  elif source=='ties':assert len(set(d['matched']))==4 and d['matchMetrics']['w1']>d['eqMetrics']['w1']
  assert page.evaluate("document.querySelector('canvas').getContext('2d').getImageData(0,0,1,1).data[3]===255")
runpy.run_path(str(Path(__file__).with_name('browser-helper.py')))['run'](Path(sys.argv[1]),exercise)
