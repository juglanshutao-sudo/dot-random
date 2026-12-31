from common import *
from collections import Counter
p=Path(sys.argv[1]).resolve(); assert sha(p)=='2a064ed9a3e62e8f2c1464afc3631a75beef1585b0b2c3a7f22d577681bf2144'
def h(x,j,w,s):
    mask=2**32-1
    v=(((x+1)*0x9e3779b1)^((j+1)*0x85ebca6b)^s)&mask
    for shift,m in [(16,0x7feb352d),(15,0x846ca68b)]:v=((v^(v>>shift))*m)&mask
    return (v^(v>>16))%w
def ref(ops,w,d,s):
    truth=Counter()
    for x,n in ops:truth[x]+=n
    a=[[sum(truth[x] for x in truth if h(x,j,w,s)==i) for i in range(w)] for j in range(d)]
    c=[[0]*w for j in range(d)];writes=0
    for x,n in ops:
        pos=[h(x,j,w,s) for j in range(d)]
        old=tuple(c[j][i] for j,i in enumerate(pos))
        # Unit increments, not author weighted update.
        for _ in range(n):
            minimum=min(c[j][i] for j,i in enumerate(pos))
            for j,i in enumerate(pos):
                if c[j][i]==minimum:c[j][i]+=1
        writes+=sum(c[j][i]!=v for j,(i,v) in enumerate(zip(pos,old)))
    rows=[dict(x=x,truth=truth[x],standard=min(a[j][h(x,j,w,s)] for j in range(d)),conservative=min(c[j][h(x,j,w,s)] for j in range(d))) for x in range(32)]
    assert all(r['truth']<=r['conservative']<=r['standard'] for r in rows)
    return dict(a=a,c=c,rows=rows,standardMAE=sum(r['standard']-r['truth'] for r in rows)/32,conservativeMAE=sum(r['conservative']-r['truth'] for r in rows)/32,writes=writes,standardWrites=len(ops)*d)
def tests():
    raw=json.loads((p/'evidence/experiment.json').read_text())
    rng=random.Random(420669)
    cases=[(r['ops'],r['w'],r['d'],r['seed']) for r in raw]+[([],2,1,0),([[0,100]]*300,128,7,4294967295)]
    cases += [([[rng.randrange(32),rng.randint(1,100)] for _ in range(rng.randrange(301))],rng.randint(2,128),rng.randint(1,7),rng.randrange(2**32)) for _ in range(48)]
    actual=candidate(p,'const {solve}=require("./model");const cases='+json.dumps(cases)+';console.log(JSON.stringify(cases.map(c=>solve(...c))))')
    for k,(case,got) in enumerate(zip(cases,actual)):
        expected=ref(*case);assert got==expected,(k,case,got,expected)
        if k<len(raw):
            for f in ('standardMAE','conservativeMAE','writes','standardWrites'):assert got[f]==raw[k][f]
    bad=[[[[-1,1]],2,1,0],[[[0,0]],2,1,0],[[[0,101]],2,1,0],[[],1,2,0],[[],128,8,0],[[],128,7,2**32],[[[0,1]]*301,2,1,0]]
    assert all(candidate(p,'const {solve}=require("./model");console.log(JSON.stringify('+json.dumps(bad)+'.map(c=>{try{solve(...c);return false}catch(e){return true}})))'))
    print('PASS',len(raw),'archive +',len(cases)-len(raw),'new cases;',sum(len(c[0]) for c in cases),'weighted operations; exact every bucket, query, MAE and write count; 7 rejects')
if __name__=='__main__':tests()
