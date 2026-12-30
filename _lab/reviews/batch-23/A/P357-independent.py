import json,sys,subprocess
from pathlib import Path
import numpy as np
p=Path(sys.argv[1]);d=json.loads(subprocess.check_output(['node','-e',"const M=require('./core');console.log(JSON.stringify([0,1,2,3].map(i=>({l:M.level(i),w:M.wet(M.level(i),M.solve(M.level(i))[0])}))));"],cwd=p))
S=((np.arange(65536)[:,None]>>np.arange(16))&1)
G=S.reshape(-1,4,4)
for z in d:
 l=z['l'];r=l['rooms']
 ok=(G.sum(1)==l['cols']).all(1)&(G.sum(2)==l['rows']).all(1)
 for i in range(16):
  for j in range(16):
   if r[i]==r[j] and j//4>=i//4:ok&=S[:,i]<=S[:,j]
 assert S[ok].tolist()==[z['w']]
 for k in set(r):
  g={i for i,v in enumerate(r)if v==k};seen={min(g)}
  while True:
   nxt=seen|{u for u in g if any(abs(u//4-v//4)+abs(u%4-v%4)==1 for v in seen)}
   if nxt==seen:break
   seen=nxt
  assert seen==g
(p/'a-solutions.json').write_text(json.dumps(d));print('all 65536 bitmaps for each of 4 cases, room connectivity and unique row/col+hydrostatic constraints PASS')
