import sys,runpy,json
from pathlib import Path
def exercise(page,p):
 for shape,noise,hi in [('step','0','0.10'),('circle','0.05','0.18'),('slant','0.12','0.25')]:
  page.locator('#shape').select_option(shape);page.locator('#noise').select_option(noise);page.locator('#high').select_option(hi)
  with page.expect_download() as dl:page.locator('#download').click()
  d=json.loads(Path(dl.value.path()).read_text());assert d['shape']==shape and d['noise']==float(noise) and d['high']==float(hi)
  added=d['linkedMetrics']['count']-d['highMetrics']['count'];assert added>0 and f'迟滞新增 {added} 像素' in page.locator('#added').inner_text()
  assert all(a<=b for a,b in zip(d['highMask'],d['linked']))
  assert page.locator('#metrics tr').count()==2 and page.locator('canvas').count()==4
  assert page.evaluate("document.querySelector('canvas').getContext('2d').getImageData(0,0,240,240).data.some(v=>v!==0)")
runpy.run_path(str(Path(__file__).with_name('browser-helper.py')))['run'](Path(sys.argv[1]),exercise)
