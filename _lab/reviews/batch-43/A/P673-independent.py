from common import *
import mpmath as mp,math
p=Path(sys.argv[1]).resolve(); assert sha(p)=='4bde365515660088ec5725d11094cb6e0a5633fdd192e42506b6cf7a24d2b725'
mp.mp.dps=50
def ref(x):
    z=mp.mpf(x);omega=lambda z:mp.sqrt(z*mp.tanh(z))
    w=omega(z);cp=w/z;cg=mp.diff(omega,z);sh=1;deep=mp.sqrt(1/z)
    return dict(x=x,w=float(w),cp=float(cp),cg=float(cg),sh=sh,deep=float(deep),shP=float((sh-cp)/cp),shG=float((sh-cg)/cg),dpP=float((deep-cp)/cp),dpG=float(abs(deep/2-cg)/cg))
def tests():
    raw=json.loads((p/'evidence/experiment.json').read_text())
    rng=random.Random(673);xs=[r['x']for r in raw]+[.01,20,.012,1,3,10]+[.01*2000**rng.random() for _ in range(90)]
    actual=candidate(p,'const G=require("./model");console.log(JSON.stringify('+json.dumps(xs)+'.map(x=>G.calc(x))))')
    diffs=[]
    for i,(x,r)in enumerate(zip(xs,actual)):
        e=ref(x);d=max(abs(r[k]-e[k])for k in e);diffs.append(d);assert d<1e-12,(x,r,e)
        if i<len(raw): assert r==raw[i]
        assert .5<=r['cg']/r['cp']<=1
    print('PASS',len(raw),'archived and',len(xs)-len(raw),'new; arbitrary precision numerical derivative max difference',max(diffs))
if __name__=='__main__':tests()
