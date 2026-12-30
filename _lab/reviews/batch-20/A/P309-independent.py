import json,sys,subprocess,itertools
from pathlib import Path
import numpy as np
p=Path(sys.argv[1]);d=json.loads(subprocess.check_output(['node','-e',"const M=require('./core');console.log(JSON.stringify([0,1,2,3].map(i=>({l:M.level(i),s:M.solve(M.level(i))}))))"],cwd=p))
total=0;sol=[]
for z in d:
 n=z['l']['n'];tiles=np.array(z['l']['tiles']);N=n*n
 # All permutations in a batch matrix, shape (n!,n,n). Simultaneous horizontal and vertical match, unlike author backtracking.
 a=np.array(list(itertools.permutations(range(N))),dtype=np.int16).reshape(-1,n,n);total+=len(a)
 b=tiles[a];ok=(b[:,:,:-1,1]==b[:,:,1:,3]).all((1,2))&(b[:,:-1,:,2]==b[:,1:,:,0]).all((1,2))
 s=a[ok].reshape(-1,N).tolist();assert len(s)==1 and s==z['s'];sol.append(s[0])
(p/'a-solutions.json').write_text(json.dumps(sol));print(total,'exhaustive permutations, four unique',sol)
