import random,subprocess,json,itertools
rng=random.Random(481)
cases=[]
for _ in range(105):
    n=rng.randrange(0,12)
    jobs=[]
    for i in range(n):
        l=rng.randrange(-8,8); r=l+rng.randrange(1,8)
        jobs.append(dict(id=i,l=l,r=r,w=rng.randrange(-12,25)))
    for mode in ['half','closed']:cases.append([jobs,mode])
js="const M=require('./model');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0,'utf8')).map(x=>M.solve(...x))))"
res=json.loads(subprocess.check_output(['node','-e',js],input=json.dumps(cases).encode()))
for (jobs,mode),r in zip(cases,res):
    def good(s):
        return all(a['r']<=b['l'] if mode=='half' else a['r']<b['l'] for a,b in zip(s,s[1:]))
    def best(jobs):
        return max(sum(x['w'] for x in ss) for k in range(len(jobs)+1) for s in itertools.combinations(jobs,k)
            if good(ss:=sorted(s,key=lambda x:x['l'])))
    assert r['value']==best(jobs)
    assert good(sorted(r['selected'],key=lambda x:x['l'])) and sum(x['w'] for x in r['selected'])==r['value']
    assert all(x in jobs for x in r['selected'])
    for i,x in enumerate(r['jobs']):
        p=max((j for j,t in enumerate(r['jobs'][:i]) if (t['r']<=x['l'] if mode=='half' else t['r']<x['l'])),default=-1)
        assert p==r['prev'][i]
        assert r['dp'][i+1]==best(r['jobs'][:i+1])
print('PASS',len(cases),'weighted interval instances independent exhaustive all subsets and every prefix optimum')
