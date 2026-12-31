from pathlib import Path
import sys,runpy,json,numpy as np
def exercise(page,p):
 ns=runpy.run_path(str(Path(__file__).with_name('P823-independent.py')),run_name='review')
 for type_,noise,seed,gain in [('2','24','88','2'),('1','8','21','0.5')]:
  for k,v in [('type',type_),('noise',noise),('seed',seed),('gain',gain)]:page.locator('#'+k).select_option(v)
  with page.expect_download() as dl:page.locator('#export').click()
  e=json.loads(Path(dl.value.path()).read_text())
  assert e['seed']==int(seed) and e['type']==int(type_) and e['noise']==int(noise) and e['gain']==float(gain)
  ns['oracle'](e)
  for k in ['ideal','input','u','l']:
   a=page.locator('#'+k).evaluate('(c)=>Array.from(c.getContext("2d").getImageData(0,0,c.width,c.height).data).filter((v,i)=>i%4===0)')
   np.testing.assert_equal(a,np.floor(np.clip(e[k],0,255)+.5).astype(int))
  print('actual export type',type_,'noise',noise,'seed',seed,'gain',gain,'and all four canvas rasters')
runpy.run_path(str(Path(__file__).with_name('browser-helper.py')))['run'](Path(sys.argv[1]),exercise)
