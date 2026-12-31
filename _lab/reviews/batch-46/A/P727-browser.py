import sys,runpy,json
from pathlib import Path
def exercise(page,p):
 for shape,s,k in [('blob2','2','1.1'),('edge','4','1.6'),('flat','3.5','1.1')]:
  page.locator('#shape').select_option(shape);page.locator('#sigma').select_option(s);page.locator('#ratio').select_option(k)
  assert page.locator('canvas').count()==4 and page.locator('#sweep tr').count()==6
  with page.expect_download() as dl:page.locator('#download').click()
  d=json.loads(Path(dl.value.path()).read_text());assert d['shape']==shape and d['sigma']==float(s) and d['k']==float(k) and len(d['err'])==1089
  if shape=='blob2':assert -.51<d['centerLog']<-.49
  if shape=='flat':assert abs(d['centerLog'])<1e-12 and abs(d['centerDog'])<1e-12
  assert page.locator('#chart polyline').count()==2
  xs=[float(v.split(',')[0]) for v in page.locator('#chart polyline').first.get_attribute('points').split()]
  expected=[1,1.5,2,2.5,3.5,4];assert len(xs)==6
  for xx,scale in zip(xs,expected):assert abs((xx-xs[0])/(xs[-1]-xs[0])-(scale-1)/3)<1e-10
  assert page.evaluate("document.querySelector('canvas').getContext('2d').getImageData(0,0,231,231).data.some(v=>v!==0)")
runpy.run_path(str(Path(__file__).with_name('browser-helper.py')))['run'](Path(sys.argv[1]),exercise)
