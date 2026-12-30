import sys,json,math,itertools
from pathlib import Path
from common import candidate,sha
p=Path(sys.argv[1]).resolve()
def exact_needed(ns):
    # Full exact Python integer recurrence (no modular reductions), retain only queried prefix endpoints.
    wanted={0,1}
    for n in ns:
        bits=bin(n)[2:] if n else ''
        for i in range(1,len(bits)+1):
            k=int(bits[:i],2);wanted.update((k-1,k,k+1))
    out={-1:1};a,b=0,1
    for k in range(max(wanted)+1):
        if k in wanted:out[k]=a
        a,b=b,a+b
    return out
def oracle(n,m,values):
    bits=bin(n)[2:] if n else '';d=[];mt=[]
    for i,ch in enumerate(bits,1):
        k=int(bits[:i],2);f=values[k]%m;g=values[k+1]%m;prev=values[k-1]%m
        ones=bits[:i].count('1')
        d.append(dict(bit=ch,prefix=str(k),f=str(f),g=str(g),add=3*i+ones,mul=3*i))
        mt.append(dict(bit=ch,prefix=str(k),mat=list(map(str,(g,f,f,prev))),add=4*(i+ones),mul=8*(i+ones)))
    value=str(values[n]%m);next_=str(values[n+1]%m);L=len(bits);ones=bits.count('1')
    return dict(n=str(n),m=str(m),bits=bits,doubling=dict(value=value,next=next_,add=3*L+ones,mul=3*L,trace=d),matrix=dict(value=value,next=next_,add=4*(L+ones),mul=8*(L+ones),trace=mt),linear=dict(value=value,next=next_,add=n,mul=0))
if __name__=='__main__':
    R=json.loads((p/'evidence/experiment.json').read_text());assert len(R)==45
    expected=list(itertools.product((0,1,2,7,31,255,1000,10000,100000),(1,2,97,1000000007,10**59+7)))
    assert [(int(r['n']),int(r['m'])) for r in R]==expected
    extra=[(n,m) for n in (0,1,3,997,65535,99999,100000) for m in (1,2**53+1,10**60-1)]
    vals=exact_needed([n for n,m in expected+extra])
    for (n,m),r in zip(expected,R):assert r==oracle(n,m,vals)
    result=candidate(p,'const M=require("./model.js"),a='+json.dumps([[str(n),str(m)] for n,m in extra])+';console.log(JSON.stringify(a.map(([n,m])=>M.run(BigInt(n),BigInt(m))),(_,x)=>typeof x==="bigint"?String(x):x))')
    for (n,m),r in zip(extra,result):assert r==oracle(n,m,vals)
    summary=json.loads((p/'evidence/experiment-summary.txt').read_text());want=[]
    for x in R:
        if x['m']=='97':want.append(dict(n=int(x['n']),**{k:[x[k]['add'],x[k]['mul']] for k in ('doubling','matrix','linear')}))
    assert summary==dict(total=45,exampleMod97=want)
    print('PASS',sha(p),'45 archive plus21 full trace extra incl max modulus/n, independent exact integer recurrence and closed-form bit prefix counts, all binary-prefix matrix/F pair values and summary')
