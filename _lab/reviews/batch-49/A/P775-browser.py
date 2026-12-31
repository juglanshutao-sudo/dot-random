import sys,runpy,json
from pathlib import Path
def exercise(page,p):
 for shape,noise,sigma,ran in [('step','0.15','2','0.04'),('box','0.05','1','0.12'),('stripes','0','2','0.35')]:
  for k,v in [('shape',shape),('noise',noise),('sigma',sigma),('range',ran)]:page.locator('#'+k).select_option(v)
  with page.expect_download() as dl:page.locator('#download').click()
  d=json.loads(Path(dl.value.path()).read_text());assert d['shape']==shape and d['noise']==float(noise) and d['sigma']==float(sigma) and d['range']==float(ran)
  assert len(d['image'])==len(d['bilateral'])==1089 and page.locator('#metrics tr').count()==3 and page.locator('canvas').count()==4
  assert page.locator('#chart polyline').count()==4 and len(page.locator('#chart polyline').first.get_attribute('points').split())==33
  if shape=='step':assert d['bilateralMetrics']['rmse']>d['gaussianMetrics']['rmse']
  assert page.evaluate("document.querySelector('canvas').getContext('2d').getImageData(0,0,231,231).data.some(v=>v!==0)")
runpy.run_path(str(Path(__file__).with_name('browser-helper.py')))['run'](Path(sys.argv[1]),exercise)
