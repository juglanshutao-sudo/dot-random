from pathlib import Path
import sys,runpy,json,numpy as np
def exercise(page,p):
 ns=runpy.run_path(str(Path(__file__).with_name('P839-independent.py')),run_name='review');audit=ns['audit'];masks=ns['masks']
 for typ,phase,noise,seed in [('2','1','24','88'),('3','0','8','17')]:
  for k,v in [('type',typ),('phase',phase),('noise',noise),('seed',seed)]:page.locator('#'+k).select_option(v)
  with page.expect_download() as dl:page.locator('#export').click()
  d=json.loads(Path(dl.value.path()).read_text());assert [d[k] for k in ['type','phase','noise','seed']]==list(map(int,[typ,phase,noise,seed]));audit(d)
  N=d['n'];M=masks(N);A=np.zeros((N,N,3));A[M]=d['raw']
  for k,x in [('truth',d['truth']),('raw',A.reshape(-1,3)),('linear',d['linear']),('edge',d['edge'])]:
   pix=page.locator('#'+k).evaluate('(c)=>Array.from(c.getContext("2d").getImageData(0,0,c.width,c.height).data)')
   np.testing.assert_equal(np.array(pix).reshape(-1,4)[:,:3],np.floor(np.array(x)+.5).astype(int))
  print(typ,phase,noise,seed,'actual metadata, raw/true/recon rasters and downloadable independent audit')
runpy.run_path(str(Path(__file__).with_name('browser-helper.py')))['run'](Path(sys.argv[1]),exercise)
