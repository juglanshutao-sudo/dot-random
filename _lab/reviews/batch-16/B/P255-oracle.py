import random,json,subprocess
rng=random.Random(255);cases=[]
alphabet=list('ab甲😀é')
for _ in range(140):
 text=''.join(rng.choice(alphabet) for _ in range(rng.randrange(0,50)))
 pats=[''.join(rng.choice(alphabet) for _ in range(rng.randrange(1,7))) for _ in range(rng.randrange(1,15))]
 cases.append([text,pats])
cases += [['aaaaa',['a','aa','aaa','aa']],['😀甲😀甲',['😀甲','甲','😀']],['a'*1000,['a'*i for i in range(1,31)]]]
js="const M=require('./model');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0,'utf8')).map(x=>M.solve(...x))))"
out=json.loads(subprocess.check_output(['node','-e',js],input=json.dumps(cases).encode()))
total=0
for (text,pats),r in zip(cases,out):
 expected=[{'id':i,'start':start,'end':start+len(p)} for i,p in enumerate(pats) for start in range(len(text)) if text.startswith(p,start)]
 k=lambda m:(m['end'],m['start'],m['id'])
 assert sorted(r['matches'],key=k)==sorted(expected,key=k)
 prefix=['']*len(r['nodes'])
 for i,node in enumerate(r['nodes']):
  for ch,u in node['edges']:prefix[u]=prefix[i]+ch
 for i,node in enumerate(r['nodes']):
  x=prefix[i]
  f=max((z for z in prefix if len(z)<len(x) and x.endswith(z)),key=len,default='')
  assert prefix[node['fail']]==f
  assert sorted(node['out'])==[i for i,p in enumerate(pats) if x.endswith(p)]
 for j,t in enumerate(r['trace']):
  prefixbest=max((p for p in prefix if text[:j+1].endswith(p)),key=len)
  assert prefix[t['to']]==prefixbest and t['ch']==text[j]
 total+=len(expected)
print('PASS 143 independent codepoint pattern searches',total,'matches incl duplicates/overlap/Unicode/max length, fail links and states')
