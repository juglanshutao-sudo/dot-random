import json,sys,subprocess
from pathlib import Path
import numpy as np
from scipy.ndimage import convolve
p=Path(sys.argv[1]);z=json.loads(subprocess.check_output(['node','-e',"const M=require('./core');console.log(JSON.stringify([0,1,2,3].map(i=>({l:M.level(i),s:M.solve(M.level(i))[0]}))))"],cwd=p))
S=((np.arange(65536,dtype=np.uint32)[:,None]>>np.arange(16))&1).astype(np.uint8)
C=convolve(S.reshape(-1,4,4),np.ones((1,3,3),dtype=np.uint8),mode='constant',cval=0).reshape(-1,16)
for r in z:
 a=np.array(r['l']['clues']);ix=a>=0;ok=(C[:,ix]==a[ix]).all(1);assert S[ok].tolist()==[r['s']]
(p/'a-solutions.json').write_text(json.dumps(z));print('all 65536 boards via independent convolution 3×3 zero-boundary, four unique PASS')
