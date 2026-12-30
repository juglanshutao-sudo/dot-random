import sys,json,math,subprocess
from pathlib import Path
p=Path(sys.argv[1]).resolve(); MASK=(1<<32)-1
def mix(x):
    x=(x^(x>>16))*0x85ebca6b&MASK
    x=(x^(x>>13))*0xc2b2ae35&MASK
    return x^(x>>16)
def positions(s,m,k,seed):
    for i in range(1,k+1):
        h=mix(seed^((i*0x9e3779b9)&MASK))
        units=s.encode('utf-16-le')
        for j in range(0,len(units),2):
            ch=int.from_bytes(units[j:j+2],'little')
            h=(h^ch)*16777619&MASK
        yield mix(h)%m
archive=json.loads((p/'evidence/experiment.json').read_text())
assert len(archive)==96
max_err=0
for row in archive:
    m,k,n,q,s=(row[x] for x in ('m','k','n','queries','seed'))
    bits=set()
    for i in range(n): bits.update(positions(f'in/{s}/{i}',m,k,s))
    def check(t):return all(x in bits for x in positions(t,m,k,s))
    fn=sum(not check(f'in/{s}/{i}') for i in range(n))
    fp=sum(check(f'out/{s}/{i}') for i in range(q))
    assert fn==row['falseNegatives']==0
    assert fp==row['falsePositives']
    assert abs(row['fill']-len(bits)/m)<1e-12
    assert abs(row['observed']-fp/q)<1e-12
    approx=(1-math.exp(-k*n/m))**k
    assert abs(row['approx']-approx)<1e-12
    max_err=max(max_err,abs(fp/q-approx))
# Independent boundary and deterministic verification against source API
js='''const M=require(process.argv[1]), b=M.filter(32,16,4294967295);
console.log(JSON.stringify([b.has('雪🐧'),b.positions('雪🐧'),(()=>{b.add('雪🐧'); b.add('雪🐧');return [b.count,b.has('雪🐧'),b.fill]})(),M.trial(32,16,0,100,0),...[[31,1,1],[32,0,1],[32,1,-1],[32,1,1.5]].map(args=>{try{M.filter(...args);return 'accepted'}catch(e){return 'rejected'}})]));'''
r=json.loads(subprocess.check_output(['node','-e',js,str(p/'model.js')],text=True))
assert r[0] is False and r[1]==list(positions('雪🐧',32,16,4294967295))
assert r[2]==[1,True,len(set(r[1]))/32]
assert r[3]['falsePositives']==0 and r[3]['falseNegatives']==0
assert r[4:]==['rejected']*4
print('Independent Python bit-set/hash oracle:',len(archive),'groups,',sum(x['queries'] for x in archive),'negative queries, all exact archive counts; false negative 0; worst abs observed-formula=',round(max_err,4),'; Unicode/duplicates/legal seed/invalid boundaries passed')
