from common import *
import numpy as np
p=Path(sys.argv[1]).resolve(); assert sha(p)=='ce8f7dad6b8e05cefdaa0c82572ee14d55f0db9731794c7cc6294b8b85ea913c'
def ref(points):
    p=np.array(points,dtype=float);A,B,C=p
    O=np.linalg.solve(2*np.stack([B-A,C-A]),[B@B-A@A,C@C-A@A])
    H=np.linalg.solve(np.stack([C-B,A-C]),[(C-B)@A,(A-C)@B])
    G=np.mean(p,axis=0);N=(O+H)/2;R=np.linalg.norm(A-O)
    mids=[];feet=[];hmid=[]
    for i in range(3):
        a,b,c=p[i],p[(i+1)%3],p[(i+2)%3]
        n=np.array([c[1]-b[1],b[0]-c[0]]);u=c-b
        f=np.linalg.solve(np.stack([n,u]),[n@b,u@a]);mids.append((b+c)/2);feet.append(f);hmid.append((a+H)/2)
    result=dict(O=O,H=H,G=G,N=N,R=R,m=np.array(mids),f=np.array(feet),e=np.array(hmid),points=np.array(mids+feet+hmid))
    return result
def tests():
    rng=np.random.default_rng(680);cases=[]
    for _ in range(300):
        a=rng.uniform(-20,20,(3,2))
        if abs(np.linalg.det(np.stack([a[1]-a[0],a[2]-a[0]])))>.5:cases.append(a.tolist())
    cases+=[[[0,0],[3,0],[0,4]],[[-2,1],[3,1],[-3,5]],[[0,0],[6,0],[3,3*np.sqrt(3)]]]
    got=candidate(p,'const C=require("./core");console.log(JSON.stringify('+json.dumps(cases)+'.map(p=>C.construct(p))))')
    mx=0;residual=0
    for points,r in zip(cases,got):
        e=ref(points)
        for key,v in e.items():
            d=np.max(abs(np.array(r[key])-v));mx=max(mx,d)
            assert np.allclose(r[key],v,rtol=1e-10,atol=1e-9)
        residual=max(residual,np.max(abs(np.linalg.norm(e['points']-e['N'],axis=1)-e['R']/2)))
        assert np.max(abs(e['G']-(2*e['O']+e['H'])/3))<1e-9
    bad=[[[0,0],[1,1],[2,2]],[[0,0],[0,0],[1,2]],[[0,0],[1,0],[.5,1e-10]]]
    assert candidate(p,'const C=require("./core");console.log(JSON.stringify('+json.dumps(bad)+'.map(p=>C.construct(p))))')==[None]*3
    print('PASS',len(cases),'fresh varied triangles; max coordinate diff',mx,'max independent radial residual',residual,'3 degenerate rejects')
if __name__=='__main__':tests()
