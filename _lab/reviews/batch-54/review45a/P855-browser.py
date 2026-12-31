from pathlib import Path
import sys,runpy,json,numpy as np
def exercise(page,p):
 audit=runpy.run_path(str(Path(__file__).with_name('P855-independent.py')),run_name='review')['audit']
 for typ,shift,noise,k in [('1','-3','12','24'),('2','2','0','8')]:
  for key,v in [('type',typ),('shift',shift),('noise',noise),('k',k)]:page.locator('#'+key).select_option(v)
  page.locator('#mask').uncheck()
  with page.expect_download() as dl:page.locator('#export').click()
  e=json.loads(Path(dl.value.path()).read_text());assert [e[q] for q in ['type','shift','noise','k']]==list(map(int,[typ,shift,noise,k]));audit(e)
  W,H=e['w'],e['h']
  for name,img in [('original',e['img']),('carved',e['carve']['img']),('scaled',e['resize']['img'])]:
   a=np.repeat(np.asarray(img)[:,:,None],3,axis=2)
   if name=='original':a[np.arange(H),e['carve']['history'][0]['path']]=[255,80,70]
   pix=page.locator('#'+name).evaluate('(c)=>Array.from(c.getContext("2d").getImageData(0,0,c.width,c.height).data)')
   np.testing.assert_array_equal(np.array(pix).reshape(*a.shape[:2],4)[:,:,:3],a)
  print(typ,shift,noise,k,'actual export and full pixel rasters')
runpy.run_path(str(Path(__file__).with_name('browser-helper.py')))['run'](Path(sys.argv[1]),exercise)
