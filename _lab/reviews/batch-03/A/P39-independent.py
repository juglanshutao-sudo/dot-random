from pathlib import Path
import json,sys, numpy as np,subprocess
p=Path(sys.argv[1]).resolve()
archive=json.loads((p/'evidence/experiment.json').read_text())
rules={'Life':([3],[2,3]),'HighLife':([3,6],[2,3]),'Seeds':([2],[])}
def initial(seed,q,n=24):
    x=seed; out=[]
    for _ in range(n*n):
        x=(1664525*x+1013904223)%(2**32)
        out.append(int(x/2**32<q))
    return np.array(out,dtype=np.uint8).reshape(n,n)
def step(g,rule):
    birth,stay=rules[rule]
    count=sum(np.roll(np.roll(g,dy,0),dx,1) for dy in range(-1,2) for dx in range(-1,2) if dy or dx)
    return np.where(g,np.isin(count,stay),np.isin(count,birth)).astype(np.uint8)
for row in archive['rows']:
    g=initial(row['seed'],row['p'],row['n'])
    assert int(g.sum())==row['initial']
    extinct=0 if g.sum()==0 else None
    for i in range(1,row['t']+1):
        g=step(g,row['rule'])
        if extinct is None and g.sum()==0:extinct=i
    assert int(g.sum())==row['final'] and extinct==row['extinct'],row
assert len(archive['rows'])==192
life={(r['seed'],r['p']):r['final'] for r in archive['rows'] if r['rule']=='Life'}
high={(r['seed'],r['p']):r['final'] for r in archive['rows'] if r['rule']=='HighLife'}
delta={k:high[k]-life[k] for k in life}
assert sum(d>0 for d in delta.values())==42 and sum(d<0 for d in delta.values())==22
assert life[(103,.15)]==70 and high[(103,.15)]==37
assert sum(r['extinct'] is not None for r in archive['rows'] if r['rule']=='Seeds' and r['p']==.6)==6
# Independently generate 36 arbitrary 8x8 grid states, verify all next cells
rng=np.random.default_rng(456); cases=[(r,rng.integers(0,2,(8,8),dtype=np.uint8)) for r in rules for _ in range(12)]
data=[[r,g.flatten().tolist()] for r,g in cases]
js='const M=require(process.argv[1]);console.log(JSON.stringify(JSON.parse(process.argv[2]).map(([r,g])=>Array.from(M.step(Uint8Array.from(g),8,M.RULES.find(x=>x.name===r))))));'
got=json.loads(subprocess.check_output(['node','-e',js,str(p/'core.js'),json.dumps(data)],text=True))
for (r,g),x in zip(cases,got):assert step(g,r).flatten().tolist()==x
print('NumPy roll independent synchronous 8-neighbor toroidal replay: 192 archive rows exact; 64 matched pairs 42 higher /22 lower /0 ties; witness 103,.15 70 vs37, Seeds .6 extinction6/16; 36 independent random state transitions pass')
