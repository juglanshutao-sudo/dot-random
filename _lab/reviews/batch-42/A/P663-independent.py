from common import *
import numpy as np, gzip, math
from scipy.signal import correlate2d
p=Path(sys.argv[1]).resolve(); assert sha(p)=='f2894d58b4c2883118e70e177e4d05aecc6e68756bcfca1c2a5c0bc8748274fb'
def ref(deg,width,noise,seed):
    t=math.radians(deg); c,s=math.cos(t),math.sin(t)
    xy=np.arange(40)-19.5
    dist=np.add.outer(xy*s,xy*c)-.23
    states=[]
    for _ in range(1600):
        seed=(1664525*seed+1013904223)%2**32;states.append(seed)
    rng=np.array(states).reshape(40,40)/2**32
    a=128+90*np.tanh(dist/width)+noise*(2*rng-1)
    mask=np.abs(dist[1:-1,1:-1])<=1.5
    ids=np.arange(1600).reshape(40,40)[1:-1,1:-1][mask]
    out=[]
    for k in (np.array([[-1,0,1],[-2,0,2],[-1,0,1]])/8,np.array([[-3,0,3],[-10,0,10],[-3,0,3]])/32):
        gx=correlate2d(a,k,mode='valid')[mask];gy=correlate2d(a,k.T,mode='valid')[mask]
        err=np.abs(np.angle((gx+1j*gy)*np.exp(-1j*t),deg=True))
        out.append(np.column_stack([ids,gx,gy,err]))
    return a,dist,out
def tests():
    data=gzip.decompress((p/'evidence/raw.json.gz').read_bytes())
    assert hashlib.sha256(data).hexdigest()==(p/'evidence/raw-sha256.txt').read_text().strip()
    archive=json.loads(data); assert len(archive)==96
    actual=candidate(p,'const G=require("./core");const cases='+json.dumps([[r[k]for k in ('deg','width','noise','seed')]for r in archive])+';console.log(JSON.stringify(cases.map(c=>G.run(...c))))')
    maximum=0;total=0;wins=Counter() if False else [0,0,0]
    for r,g in zip(archive,actual):
        a,d,out=ref(*(r[k]for k in ('deg','width','noise','seed')))
        assert r==g
        assert np.max(np.abs(a.ravel()-r['a']))<2e-12 and np.max(np.abs(d.ravel()-r['dist']))<2e-12
        for k,arr in zip(['sobel','scharr'],out):
            x=np.asarray(r[k]['samples']); assert np.array_equal(arr[:,0],x[:,0])
            diff=np.max(np.abs(arr[:,1:]-x[:,1:]));maximum=max(maximum,diff); assert diff<1e-10
            e=arr[:,3]; assert abs(e.mean()-r[k]['mean'])<1e-10 and abs(np.sort(e)[math.ceil(.95*len(e))-1]-r[k]['p95'])<1e-10 and abs(e.max()-r[k]['max'])<1e-10
            assert r[k]['zero']==0;total+=len(arr)
        diff=r['scharr']['mean']-r['sobel']['mean']; wins[0 if diff<-1e-10 else 1 if diff>1e-10 else 2]+=1
    print('PASS',len(archive),'all discrete choices;',total,'operator samples; max diff',maximum,'Scharr better/worse/tie',wins)
if __name__=='__main__':tests()
