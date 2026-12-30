import random,subprocess,json
rng=random.Random(446);alphabet='abcd甲乙丙😀🌿é\u0301'
cases=[(''.join(rng.choices(alphabet,k=rng.randrange(0,30))),''.join(rng.choices(alphabet,k=rng.randrange(0,30)))) for _ in range(240)]
cases += [('','abc'),('汉'*200,'汉'*200),('ab'*100,'ba'*100),('A'*200,'B'*200),('😀'*200,'😀'*100+'🌿'*100),('x','xxx')]
code="const m=require('./model.js');const x=JSON.parse(require('fs').readFileSync(0,'utf8'));console.log(JSON.stringify(x.map(a=>m.solve(...a))));"
results=json.loads(subprocess.check_output(['node','-e',code],input=json.dumps(cases).encode()))
def row(a,b):
 x=[0]*(len(b)+1)
 for c in a:
  y=[0]
  for i,d in enumerate(b):y.append(x[i]+1 if c==d else max(x[i+1],y[-1]))
  x=y
 return x
for (a,b),r in zip(cases,results):
 assert r['a']==list(a) and r['b']==list(b)
 L=row(a,b)[-1]
 assert r['length']==r['oracle']==L==len(r['pairs'])==len(r['witness'])
 assert r['fullCells']==(len(a)+1)*(len(b)+1)
 assert ''.join(a[i] for i,j in r['pairs'])==r['witness']==''.join(b[j] for i,j in r['pairs'])
 assert all(x<i and y<j for (x,y),(i,j) in zip(r['pairs'],r['pairs'][1:]))
 cells=0
 for s in r['splits']:
  l,m,z,q,k,h=[s[k] for k in ('l','m','r','q','k','z')]
  assert l<m<z and q<=k<=h
  f=row(a[l:m],b[q:h]);g=row(a[m:z][::-1],b[q:h][::-1])[::-1]
  scores=[i+j for i,j in zip(f,g)]
  assert f==s['forward'] and g==s['backward'] and scores==s['scores']
  assert s['best']==max(scores) and k==q+scores.index(max(scores))
  cells+=(z-l)*(h-q)
 assert cells==r['rowCells']
print('PASS 246 independent Unicode LCS full-length/witness and every recursive split row, leftmost tie rule and examined cell count')
