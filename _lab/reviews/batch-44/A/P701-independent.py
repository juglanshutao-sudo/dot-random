from common import *
from collections import deque
p=Path(sys.argv[1]).resolve(); assert sha(p)=='0a8ed298429a3025fc7e4374fab1ec4227e99a667f062a830d2ace589e9ce2bc'
def ref(seq,k,penalty):
    # Physical frames mapped by rotating deque; reference bits separate.
    clock=deque(range(k));slots=[None]*k;bits=set();last={};inserted={}
    rows=[];miss=[0,0,0];scan=0
    for t,v in enumerate(seq):
        h=v in slots;step=0
        if h:bits.add(slots.index(v))
        else:
            miss[0]+=1
            while clock[0] in bits:
                bits.remove(clock[0]);clock.rotate(-1);step+=1
            i=clock.popleft();slots[i]=v;bits.add(i);clock.append(i);step+=1;scan+=step
        l=v in last;f=v in inserted
        if not l:
            miss[1]+=1
            if len(last)==k:del last[min(last,key=last.get)]
        last[v]=t
        if not f:
            miss[2]+=1
            if len(inserted)==k:del inserted[min(inserted,key=inserted.get)]
            inserted[v]=t
        rows.append(dict(v=v,frames=[dict(v=q,b=int(i in bits))for i,q in enumerate(slots)],hand=clock[0],lru=sorted(last,key=last.get),fifo=sorted(inserted,key=inserted.get),stepScan=step,hits=[h,l,f]))
    return dict(rows=rows,scan=scan,miss=miss,cost=[m*penalty for m in miss])
def tests():
    raw=json.loads((p/'evidence/experiment.json').read_text());rng=random.Random(701)
    cases=[(r['seq'],r['k'],100)for r in raw]+[([],1,0),([0,1,2]*166+[0,1],1,1000),(list(range(16))*31,16,0)]
    cases += [([rng.randrange(32)for _ in range(rng.randrange(501))],rng.randint(1,16),rng.randint(0,1000))for i in range(40)]
    for off in range(0,len(cases),25):
        actual=candidate(p,'const M=require("./model");console.log(JSON.stringify('+json.dumps(cases[off:off+25])+'.map(c=>M.solve(...c))))')
        for i,(c,r)in enumerate(zip(cases[off:off+25],actual),start=off):
            assert r==ref(*c),(i,c)
            if i<len(raw):assert all(r[k]==raw[i][k]for k in ['miss','scan','cost'])
    print('PASS',len(raw),'archived+',len(cases)-len(raw),'new;',sum(len(c[0])for c in cases),'accesses exact physical frames/bits/pointer/scans/hit/cost')
if __name__=='__main__':tests()
