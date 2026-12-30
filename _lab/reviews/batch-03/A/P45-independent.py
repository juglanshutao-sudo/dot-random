from pathlib import Path
import itertools,sys,json,subprocess,random
import numpy as np
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import maximum_flow
p=Path(sys.argv[1]).resolve()
r=random.Random(502)
cases=[]
for n in range(2,11):
    for i in range(12):
        es=[[u,v,r.randrange(0,8)] for u in range(n) for v in range(n) if u!=v and r.random()<.5]
        cases.append((n,es))
archive=json.loads((p/'evidence/experiment.json').read_text())
assert len(archive)==108
def graph(n,p,s):
    def rand():
        nonlocal s
        s=(s*1664525+1013904223)&0xffffffff
        return s/2**32
    es=[]
    for u in range(n):
        for v in range(n):
            if u!=v and u!=n-1 and v!=0 and rand()<p:
                es.append([u,v,1+int(rand()*20)])
    return es
exp=[(r['n'],graph(r['n'],r['p'],r['seed'])) for r in archive]
cases+=exp
# Execute source solver through actual API against independent random/archived cases
js="const M=require(process.argv[1]);console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0,'utf8')).map(([n,e])=>['ek','dinic'].map(m=>M.solve(n,e,m)))));"
sol=json.loads(subprocess.check_output(['node','-e',js,str(p/'model.js')],input=json.dumps(cases),text=True))
for i,((n,es),results) in enumerate(zip(cases,sol)):
    a=np.zeros((n,n),dtype=np.int64)
    for u,v,c in es: a[u,v]+=c
    exact=maximum_flow(csr_matrix(a),0,n-1).flow_value
    for j,out in enumerate(results):
        assert out['value']==exact and out['valid'] and out['cut']==exact,(i,j,exact,out)
        balance=np.zeros(n,dtype=np.int64)
        for u,v,c,f in out['flow']:
            assert 0<=f<=c
            balance[u]-=f;balance[v]+=f
        assert balance[0]==-exact and balance[n-1]==exact and not balance[1:n-1].any()
        assert sum(c for u,v,c in es if u in out['reach'] and v not in out['reach'])==exact
    if i>=108:
        r=archive[i-108]
        assert len(es)==r['edges'] and exact==r['value'] and r['match']
        assert r['ekScans']==results[0]['scans'] and r['dinicScans']==results[1]['scans']
print('SciPy sparse maximum_flow oracle: 108 independent random networks plus 108 archived experiments, 432 solver runs; all optimum, conservation and cut certificates independently verified')
print('Archived comparison of work scans:',sum(r['dinicScans']<r['ekScans'] for r in archive),'Dinic fewer;',sum(r['dinicScans']==r['ekScans'] for r in archive),'ties')
