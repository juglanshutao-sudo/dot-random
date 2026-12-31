import sys,runpy,json,tempfile
from pathlib import Path
def exercise(page,p):
 assert page.locator('canvas').count()==3
 for shape,angle,noise in [('square','0','0'),('edge','0','0'),('square','45','0.12')]:
  page.locator('#shape').select_option(shape);page.locator('#angle').select_option(angle);page.locator('#noise').select_option(noise)
  page.locator('#x').fill('14');page.locator('#y').fill('10')
  assert '像素 (14,10)' in page.locator('#raw').inner_text()
  with page.expect_download() as dl:page.locator('#download').click()
  D=json.loads(Path(dl.value.path()).read_text())
  assert D['shape']==shape and D['angle']==int(angle) and D['noise']==float(noise)
  assert len(D['h'])==1024 and len(D['shi'])==1024
  if shape=='edge' and noise=='0':assert D['hm']['recall'] is None and D['sm']['recall'] is None
  assert page.locator('#metrics tr').count()==2
  assert page.evaluate("document.querySelector('canvas').getContext('2d').getImageData(0,0,256,256).data.some(v=>v!==0)")
runpy.run_path(str(Path(__file__).with_name('browser-helper.py')))['run'](Path(sys.argv[1]),exercise)
