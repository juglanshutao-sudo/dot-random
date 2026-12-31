import sys,runpy,json
from pathlib import Path
def exercise(page,p):
 for shape,grade,noise,w in [('strokes','0','0','9'),('blocks','140','28','25'),('strokes','80','12','15')]:
  for k,v in [('shape',shape),('grade',grade),('noise',noise),('window',w)]:page.locator('#'+k).select_option(v)
  with page.expect_download() as dl:page.locator('#download').click()
  d=json.loads(Path(dl.value.path()).read_text());assert d['shape']==shape and d['grade']==int(grade) and d['noise']==int(noise) and d['w']==int(w)
  assert 'Otsu 全局阈值：'+str(d['threshold']) in page.locator('#threshold').inner_text()
  assert len(d['image'])==len(d['truth'])==len(d['local'])==2304
  assert page.locator('#metric tr').count()==2 and page.locator('canvas').count()==5
  assert page.evaluate("document.querySelector('canvas').getContext('2d').getImageData(0,0,240,240).data.some(v=>v!==0)")
runpy.run_path(str(Path(__file__).with_name('browser-helper.py')))['run'](Path(sys.argv[1]),exercise)
