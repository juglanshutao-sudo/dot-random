from common import *
from scipy.interpolate import CubicSpline,PchipInterpolator
import numpy as np
def check(d):
    s=np.array(d['samples']); t=s[:,1]; x=np.array(d['x']); y=np.array(d['y']); i=s[:,0].astype(int)
    cs=CubicSpline(x,y,bc_type='natural'); ps=PchipInterpolator(x,y)
    ref=np.stack([cs(t),ps(t)],axis=-1); e=np.max(np.abs(ref-s[:,2:]))
    assert e<1e-10,(d,e)
    lo=np.minimum(y[i],y[i+1]); hi=np.maximum(y[i],y[i+1]); overs=np.max(np.maximum(np.maximum(lo[:,None]-ref,ref-hi[:,None]),0),axis=0)
    return e,overs
if __name__=='__main__':
 p=Path(sys.argv[1]).resolve(); assert sha(p)=='f663ad716c7a04dae9fbc6182c8603980a97938be4bf12e9fd2ed41506fa5dc3'
 raw=json.loads((p/'evidence/raw.json').read_text()); assert len(raw)==6; assert raw==candidate(p,'console.log(JSON.stringify(require("./core").sweep()))')
 rng=random.Random(535); cases=[]
 for k in range(36):
  n=rng.randint(3,12); x=[0];y=[rng.uniform(-3,3)];sign=(-1)**k
  for _ in range(n-1): x.append(x[-1]+rng.uniform(.02,5));y.append(y[-1]+sign*rng.choice([0,0,rng.random()*5]))
  cases.append(dict(x=x,y=y))
 js='const S=require("./core"); const cases='+json.dumps(cases)+';console.log(JSON.stringify(cases.map(d=>{let f=S.curves(d.x,d.y);return {...d,samples:d.x.slice(1).flatMap((b,i)=>Array.from({length:102},(_,k)=>{let t=k===101?b:d.x[i]+(b-d.x[i])*k/101;return [i,t,...f.map(g=>g(t))]}))}})))'
 extra=candidate(p,js); count=0; err=0; over=0
 for d in raw+extra:
  e,o=check(d); count+=len(d['samples']);err=max(err,e);over=max(over,o[1])
 assert over<1e-10
 print('PASS',len(raw),len(extra),'datasets',count,'sample points, max error',err,'PCHIP max local overshoot',over)
