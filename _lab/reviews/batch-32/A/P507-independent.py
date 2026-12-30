import sys,json,itertools,math,gzip,hashlib
from fractions import Fraction as F
from pathlib import Path
from common import sha
p=Path(sys.argv[1]).resolve()
def continuous(rgb,b,c,order,stage):
    b,c=F(b,100),F(c,100);clip=lambda v:max(F(0),min(F(255),v))
    def f(v,k):return v*b if k=='B' else c*v+F(255,2)*(1-c)
    out=[]
    for x in rgb:
        a=f(x,order[0]);a=clip(a) if stage else a
        out.append(clip(f(a,order[1])))
    return out
def predicted(rgb,b,c,order,stage):return [int(v+F(1,2)) for v in continuous(rgb,b,c,order,stage)]
def agree(got,expected,cont):return all(a==b or abs(a-b)==1 and c.denominator==2 for a,b,c in zip(got,expected,cont))
def error(a,b):return max(abs(x-y) for x,y in zip(a,b))
if __name__=='__main__':
    data=gzip.decompress((p/'evidence/pixels.json.gz').read_bytes());assert hashlib.sha256(data).hexdigest()==(p/'evidence/pixels.sha256').read_text().strip();raw=json.loads(data);R=raw['cases'];assert len(R)==98
    expected=list(itertools.product((1440,320),(0,25,50,100,150,200,300),(0,25,50,100,150,200,300)))
    assert [(x['viewport'],x['b'],x['c']) for x in R]==expected
    counts=[0,0];maxs=[0,0];num=0
    for r in R:
        assert len(r['rows'])==16 and len(r['pixels'])==48
        assert {(x['i'],x['mode']) for x in r['pixels']}==set(itertools.product(range(16),('raw','BC','CB')))
        b,c=r['b'],r['c']
        for x in r['pixels']:
            q=r['rows'][x['i']];mode=x['mode'];rgb=q['rgb']
            if mode=='raw':assert x['pixel']==rgb;continue
            s=predicted(rgb,b,c,mode,True);f=predicted(rgb,b,c,mode,False)
            assert agree(q[mode]['stage'],s,continuous(rgb,b,c,mode,True)) and agree(q[mode]['final'],f,continuous(rgb,b,c,mode,False))
            e=[error(x['pixel'],a) for a in (s,f)]
            assert abs(e[0]-x['stageError'])<=1 and abs(e[1]-x['finalError'])<=1
            assert e[0]<=1
            for i,z in enumerate(e):maxs[i]=max(maxs[i],z);counts[i]+=z>2
            num+=1
    print('PASS',sha(p),'98 archived screenshots,',num,'filtered pixels, independently exact Fraction affine operations and clipping models, stage/final max errors',maxs,'>2 counts',counts)
