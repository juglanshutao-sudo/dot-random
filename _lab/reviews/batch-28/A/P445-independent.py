import sys,json,itertools,collections,math
from pathlib import Path
from common import candidate,sha
p=Path(sys.argv[1]).resolve()
def gen(n,t,s,mode):
    r=[]
    for _ in range(n):
        s=(s*1664525+1013904223)%2**32
        if mode=='uniform':r.append(s*(max(1,t//4)+2)//2**32)
        elif mode=='multiples':r.append((s*(t//6+2)//2**32)*6)
        else:r.append(math.floor(t*.7)+s*(math.floor(t*.7)+2)//2**32)
    return r
def oracle(w,t):
    states={0};u=k=0
    trace=[dict(i=0,weight=None,hex='1',count=1,scalarUpdates=0,shiftRounds=0)]
    for i,x in enumerate(w,1):
        states|={s+x for s in states if s+x<=t}
        if x<=t:u+=t-x+1;k+=1
        bits=sum(2**s for s in states);trace.append(dict(i=i,weight=x,hex=format(bits,'x'),count=len(states),scalarUpdates=u,shiftRounds=k))
    bits=sum(2**s for s in states)
    return dict(scalarHex=format(bits,'x'),bitsetHex=format(bits,'x'),reachable=t in states,count=len(states),scalarUpdates=u,shiftRounds=k,scalarBytes=t+1,packedBytes=(t+8)//8,actualBits=bits.bit_length()),trace
if __name__=='__main__':
    raw=json.loads((p/'evidence/experiment.json').read_text());assert len(raw)==162
    expected=list(itertools.product(['uniform','multiples','nearcap'],[8,32,96],[31,255,2047],range(1,7)))
    assert [(r['mode'],r['n'],r['t'],r['seed']) for r in raw]==expected
    totals=collections.defaultdict(lambda: collections.Counter())
    for r in raw:
        w=gen(r['n'],r['t'],r['seed'],r['mode']);assert w==r['weights']
        o,tr=oracle(w,r['t']);assert all(r[k]==v for k,v in o.items())
        assert r['bruteChecked']==(r['n']==8)
        if r['n']==8:
            b={sum(x for x,v in zip(w,mask) if v) for mask in itertools.product((0,1),repeat=len(w))}
            b={x for x in b if x<=r['t']}
            assert sum(2**x for x in b)==int(o['bitsetHex'],16)
        totals[r['mode']].update(cases=1,reachable=o['reachable'],scalarUpdates=o['scalarUpdates'],shiftRounds=o['shiftRounds'],finalBitsCount=o['count'])
    recorded=json.loads((p/'evidence/experiment-summary.txt').read_text());assert totals==recorded['summary']
    extra=[([],0),([],8192),([0]*96,0),([1]*96,8192),([0,1000000,8192],8192),([8192],8192),([2],4),([2,2],4),([1,2,4,8,16,32,64,128,256,512,1024,2048,4096],8192)]
    extra.extend((gen(96,t,0,mode),t) for t in (0,8192) for mode in ('uniform','multiples','nearcap'))
    actual=candidate(p,'const m=require("./model.js"); console.log(JSON.stringify('+json.dumps(extra)+'.map(([w,t])=>{const r=m.solve(w,t);return {...r,bits:r.bits.toString(16),scalarBits:r.scalarBits.toString(16)}})))')
    for (w,t),r in zip(extra,actual):
        o,tr=oracle(w,t)
        assert r['bits']==r['scalarBits']==o['bitsetHex'] and r['trace']==tr
        assert all(r[k]==o[k] for k in ('reachable','scalarUpdates','shiftRounds','scalarBytes','packedBytes','actualBits'))
    print('PASS',sha(p),'162 archive,54 brute enumerations,',len(extra),'extra full step traces, generator exact and summary',dict(totals))
