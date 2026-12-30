import json,random,subprocess,itertools
rng=random.Random(9);tokens=['a','A','猫','🐈','👩','\u0301','é','e','\u200d','ß']
cases=[]
for i in range(70):
 words=[''.join(rng.choices(tokens,k=rng.randrange(1,8)))for _ in range(50)]
 ops=[]
 for j in range(120):
  op=rng.choice(['add','remove','has','prefix']);w=rng.choice(words)
  if op=='prefix':w=w[:rng.randrange(len(w)+1)]
  ops.append([op,w])
 cases.append(ops)
js="""const M=require('./model');let d=JSON.parse(require('fs').readFileSync(0,'utf8'));function tree(n){return {end:n.end,children:[...n.children].map(([k,v])=>[k,tree(v)])}}console.log(JSON.stringify(d.map(ops=>{let t=new M.Trie();return ops.map(([op,w])=>{let result=t[op](w),node=t.walk(w,true);return{result,all:t.prefix(''),size:t.size,tree:tree(t.root),path:node.path}})})))"""
o=json.loads(subprocess.run(['node','-e',js],input=json.dumps(cases),text=True,check=True,capture_output=True).stdout)
def walk(node,p,terms,branches):
 if node['end']:terms.add(p)
 c=node['children']
 assert len({k for k,v in c})==len(c)
 if p and not node['end']:assert c
 for k,v in c:assert len(k)==1;branches.add(p+k);walk(v,p+k,terms,branches)
for ops,out in zip(cases,o):
 S=set()
 for (op,w),r in zip(ops,out):
  if op=='add':exp=w not in S;S.add(w)
  elif op=='remove':exp=w in S;S.discard(w)
  elif op=='has':exp=w in S
  else:exp=sorted(s for s in S if s.startswith(w))
  assert r['result']==exp and r['size']==len(S) and r['all']==sorted(S)
  terms=set();branches={''};walk(r['tree'],'',terms,branches)
  assert terms==S and branches=={''}|{s[:i]for s in S for i in range(1,len(s)+1)}
  assert r['path']==[w[:i]for i in range(len(w)+1)if w[:i]in branches]
print(sum(len(x)for x in cases),'random Unicode trie operations; exact sorted Python set, terminal flags, prefix paths, every branch necessary')
