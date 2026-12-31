from pathlib import Path
import sys,runpy,json,numpy as np
def exercise(page,p):
 audit=runpy.run_path(str(Path(__file__).with_name('P871-independent.py')),run_name='review')['audit']
 for theta,noise,seed,tol in [('45','60','77','2'),('23','20','5','12')]:
  for k,v in [('theta',theta),('noise',noise),('seed',seed),('tol',tol)]:page.locator('#'+k).select_option(v)
  with page.expect_download() as dl:page.locator('#export').click()
  e=json.loads(Path(dl.value.path()).read_text());assert [e[k] for k in ['theta','noise','seed','tolerance']]==list(map(int,[theta,noise,seed,tol]));audit(e)
  for cid,key in [('fheat','full'),('gheat','guided')]:
   z=e[key];A=np.asarray(z['A']).T;v=np.floor(A*255/(z['peak']['votes'] if z['peak'] else 1)+.5).astype(int);C=np.stack([np.floor(.4*v+.5),v,v,np.full_like(v,255)],axis=-1)
   if z['peak']:C[z['peak']['rho']+z['R'],z['peak']['theta']//5]=[255,92,65,255]
   pix=page.locator('#'+cid).evaluate('(c)=>Array.from(c.getContext("2d").getImageData(0,0,c.width,c.height).data)')
   np.testing.assert_array_equal(np.array(pix).reshape(C.shape),C)
  print(theta,noise,seed,tol,'actual export and both complete accumulator heatmaps')
runpy.run_path(str(Path(__file__).with_name('browser-helper.py')))['run'](Path(sys.argv[1]),exercise)
