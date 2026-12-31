import sys,runpy,json
from pathlib import Path
def exercise(page,p):
 for shape,noise,grid,factor in [('flat','5','4','4'),('shadow','15','2','8'),('bands','0','4','2')]:
  for k,v in [('shape',shape),('noise',noise),('grid',grid),('factor',factor)]:page.locator('#'+k).select_option(v)
  with page.expect_download() as dl:page.locator('#download').click()
  d=json.loads(Path(dl.value.path()).read_text());assert d['shape']==shape and d['noise']==int(noise) and d['grid']==int(grid) and d['factor']==int(factor)
  assert len(d['tiles'])==int(grid)**2 and len(d['clahe'])==2304
  assert page.locator('#hist path').count()==2 and page.locator('#metrics tr').count()==3 and page.locator('canvas').count()==4
  assert f"每级计数上限 {d['tiles'][0]['limit']}" in page.locator('#cap').inner_text()
  if shape=='flat':assert d['globalMetrics']['noiseRMSE']>100 and d['claheMetrics']['noiseRMSE']<20 and d['claheMetrics']['noiseRMSE']>d['inputMetrics']['noiseRMSE']
  assert page.evaluate("document.querySelector('canvas').getContext('2d').getImageData(0,0,240,240).data.some(v=>v!==0)")
runpy.run_path(str(Path(__file__).with_name('browser-helper.py')))['run'](Path(sys.argv[1]),exercise)
