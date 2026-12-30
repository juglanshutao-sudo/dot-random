import itertools,math,random,json,subprocess
R=random.Random(88);Q=[]
for n in range(7):
 for i,a in enumerate(itertools.permutations(range(n))):Q.append([list(a),str(i)])
for n in [7,10,25,50,100]:
 for j in range(25):
  a=R.sample(range(n),n) if j else list(range(n-1,-1,-1))
  ref=sum(sum(y<x for y in a[i+1:])*math.factorial(n-1-i) for i,x in enumerate(a))
  Q.append([a,str(ref)])
out=json.loads(subprocess.check_output(['node','-e',"const M=require('./model.js');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0)).map(([a,r])=>[M.rank(a),M.unrank(a.length,BigInt(r))]),(_,x)=>typeof x==='bigint'?x.toString():x))"],input=json.dumps(Q).encode()))
for (a,r),(b,c) in zip(Q,out):
 for d in [b,c]:
  assert d['rank']==r and d['permutation']==a and int(d['total'])==math.factorial(len(a))
  for i,t in enumerate(d['trace']):
   assert t['digit']==sum(y<a[i] for y in a[i+1:])
print('PASS',len(Q),'independent lexicographic enumeration and inversion-count ranks incl 100!−1, empty')
