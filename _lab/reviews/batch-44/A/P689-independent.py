from common import *
import numpy as np
from scipy.special import j1,j0,jn_zeros
from scipy.optimize import brentq
p=Path(sys.argv[1]).resolve(); assert sha(p)=='a73f6ee1391b6348a23568d7d6b1b2c6a2f1f56ce7c1c5c44ae58f6f7490ee01'
def ref(q,n):
    a=1 if q==0 else 2*j1(q)/q
    r=(np.arange(n)+.5)/n
    b=2*np.dot(r,j0(q*r))/n
    return dict(q=q,a=a,b=b,I=a*a,J=b*b)
def tests():
    raw=json.loads((p/'evidence/experiment.json').read_text());rng=random.Random(689)
    cases=[(r['q'],n['n'])for n in raw for r in n['data']]
    cases += [(q,n) for n in (8,16,32,64,128)for q in [0,3.83170597020751,16]+[rng.uniform(0,16)for i in range(20)]]
    actual=candidate(p,'const M=require("./model");console.log(JSON.stringify('+json.dumps(cases)+'.map(c=>M.calc(...c))))')
    errors=[]
    for c,r in zip(cases,actual):
        e=ref(*c);d=max(abs(r[k]-e[k])for k in e);assert d<5e-11;errors.append(d)
    off=0;roots=[]
    for n in raw:
        arr=[ref(r['q'],n['n']) for r in n['data']]
        assert actual[off:off+len(arr)]==n['data'];off+=len(arr)
        a=max(abs(r['a']-r['b'])for r in arr);i=max(abs(r['I']-r['J'])for r in arr);z=brentq(lambda q:ref(q,n['n'])['b'],3,5)
        assert max(abs(a-n['maxA']),abs(i-n['maxI']),abs(z-n['root']))<5e-11;roots.append(z)
    print('PASS',off,'archived +',len(cases)-off,'new, SciPy J0/J1 and roots; max diff',max(errors),'root',jn_zeros(1,1)[0],roots)
if __name__=='__main__':tests()
