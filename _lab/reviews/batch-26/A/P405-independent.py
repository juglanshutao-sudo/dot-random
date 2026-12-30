import json,sys,itertools,subprocess
from pathlib import Path
import numpy as np
p=Path(sys.argv[1]);d=json.loads(subprocess.check_output(['node','-e',"const M=require('./core');console.log(JSON.stringify(M.levels));"],cwd=p))
v=np.array(list(itertools.product([-1,0,1],repeat=8)));allsol=[]
for l in d:
 b=np.zeros((len(v),16),dtype=np.int8)
 for k,(a,c)in enumerate(l['pairs']):b[:,a]=v[:,k];b[:,c]=-v[:,k]
 B=b.reshape(-1,4,4);sameR=(B[:,:,1:]==B[:,:,:-1])&(B[:,:,1:]!=0);sameC=(B[:,1:,:]==B[:,:-1,:])&(B[:,1:,:]!=0)
 counts=np.concatenate([np.stack(((B==1).sum(2),(B==-1).sum(2)),axis=2),np.stack(((B==1).sum(1),(B==-1).sum(1)),axis=2)],axis=1)
 ok=(~sameR.any((1,2)))&(~sameC.any((1,2)))&(counts==np.array(l['clues'])).all((1,2))
 assert v[ok].tolist()==[l['sol']];allsol.append(l)
(p/'a-solutions.json').write_text(json.dumps(allsol));print('all 3^8 ternary domino assignments for each layout, independent NumPy polarity adj/row/col, four unique PASS')
