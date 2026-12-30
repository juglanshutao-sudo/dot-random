import json,math
rows=json.load(open('evidence/experiment.json')); assert len(rows)==120
MASK=2**32-1
def h(x,seed):
    x=x^seed
    x=((x^(x>>16))*0x85ebca6b)&MASK
    x=((x^(x>>13))*0xc2b2ae35)&MASK
    return x^(x>>16)
errs={p:[] for p in (4,6,8)}
for row in rows:
    n,seed,ty=row['n'],row['seed'],row['type'];s=seed;inp=[]
    for i in range(n):
        if ty=='unique':v=i
        else:
            s=(1664525*s+1013904223)&MASK;r=s/2**32
            v=int(r*32) if ty=='repeat' else int(r**3*max(1,n/3))
        inp.append((v+seed*65537)&MASK)
    assert inp==row['input']
    exact=len(set(inp))
    for run in row['runs']:
        p=run['p'];m=2**p;reg=[0]*m;w=32-p
        for v in inp:
            bits=f'{h(v,seed):032b}'
            bucket=int(bits[:p],2)
            tail=int(bits[p:],2)
            rank=w-tail.bit_length()+1
            reg[bucket]=max(reg[bucket],rank)
        alpha={16:.673,32:.697,64:.709}.get(m,.7213/(1+1.079/m))
        raw=alpha*m*m/math.fsum(2.**(-r) for r in reg)
        z=reg.count(0);c=raw<=2.5*m and z>0;e=m*math.log(m/z) if c else raw
        assert run['registers']==reg and run['zeros']==z and run['corrected']==c and run['exact']==exact
        for actual,expected in [(run['raw'],raw),(run['estimate'],e),(run['relative'],(e-exact)/exact)]:
            assert math.isclose(actual,expected,abs_tol=1e-12,rel_tol=1e-14)
        errs[p].append((e-exact)/exact)
for p,es in errs.items():print(p,len(es),'MAE',math.fsum(map(abs,es))/len(es),'RMSE',math.sqrt(math.fsum(e*e for e in es)/len(es)))
print('PASS all 120 generated streams and 360 HLL register arrays, linear correction and exact distinct counts')
