from common import *
import numpy as np
if __name__=='__main__':
 p=Path(sys.argv[1]).resolve();assert sha(p)=='78d60676e987cfb2850e439f655a564655310c9bd836cae950be2bf23a9a0277'
 raw=json.loads((p/'evidence/metrics.json').read_text())['cases']; assert len(raw)==60
 err=[]; ink=[]
 for d in raw:
  a=d['result'];assert a['ink']==d['independent']
  err.append(abs(a['advance']-a['domWidth']));ink.append(abs(a['left']+a['right']-(a['ink']['x1']-a['ink']['x0'])))
 assert max(err)<1 and max(ink)<=3
 rng=random.Random(539);cases=[]
 for k in range(80):
  w=rng.randint(1,9);h=rng.randint(1,8);pixels=[rng.choice([0,0,0,1,2,255]) for _ in range(w*h)]
  if k==0:pixels=[0]*len(pixels)
  rgba=np.zeros((h,w,4),dtype=int);rgba[:,:,0]=200;rgba[:,:,3]=np.array(pixels).reshape(h,w)
  ids=np.argwhere(rgba[:,:,3]>0)
  expected=None if not len(ids) else dict(x0=int(ids[:,1].min()),x1=int(ids[:,1].max()+1),y0=int(ids[:,0].min()),y1=int(ids[:,0].max()+1),count=len(ids))
  cases.append([w,h,rgba.flatten().tolist(),expected])
 got=candidate(p,'const M=require("./model");console.log(JSON.stringify('+json.dumps(cases)+'.map(([w,h,a])=>M.bounds(a,w,h))))')
 assert got==[c[-1] for c in cases]
 print('PASS 60 archived, max dom diff',max(err),'ink difference',max(ink),'80 independent numpy random rgba masks incl fully transparent and RGB>0')
