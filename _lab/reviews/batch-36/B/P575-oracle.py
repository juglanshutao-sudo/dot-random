import json,math,random,itertools,subprocess
def ref(a,b,m,mm,o,e):
 n,k=len(a),len(b);inf=float('-inf');D=[[[inf]*3 for _ in range(k+1)]for _ in range(n+1)];D[0][0][0]=0
 # Maximal gap-run edges: one open + (length−1) extension. Unlike character-by-character recurrence.
 for i in range(n+1):
  for j in range(k+1):
   if i and j:D[i][j][0]=max(D[i-1][j-1])+(m if a[i-1]==b[j-1]else -mm)
   if i:D[i][j][1]=max(max(D[i-l][j][0],D[i-l][j][2])-o-(l-1)*e for l in range(1,i+1))
   if j:D[i][j][2]=max(max(D[i][j-l][0],D[i][j-l][1])-o-(l-1)*e for l in range(1,j+1))
 return D
if __name__=='__main__':
 rng=random.Random(7794);seq=[''.join(x)for n in range(4)for x in itertools.product('AB',repeat=n)]
 cases=[(a,b,2,3,4,1)for a in seq for b in seq]
 cases += [(''.join(rng.choice('ABC')for _ in range(rng.randrange(41))),''.join(rng.choice('ABC')for _ in range(rng.randrange(41))),*[rng.randrange(21)for _ in range(4)])for _ in range(61)]
 cases += [('A','B',0,20,0,0),('','A'*40,0,0,20,0)]
 js="const fs=require('fs'),m=require('./model.js');console.log(JSON.stringify(JSON.parse(fs.readFileSync(0)).map(c=>m.solve(...c))))"
 rs=json.loads(subprocess.run(['node','-e',js],input=json.dumps(cases),capture_output=True,text=True,check=True).stdout)
 for (a,b,m,mm,o,e),z in zip(cases,rs):
  D=ref(a,b,m,mm,o,e)
  assert z['dp']==[[[None if x==float('-inf')else x for x in c]for c in row]for row in D]
  assert z['score']==max(D[-1][-1])
  assert z['top'].replace('-','')==a and z['bottom'].replace('-','')==b
  total=0;prev=0
  for q in z['cols']:
   x,y,t=q['x'],q['y'],q['t'];assert not (x==y=='-')
   assert t==(1 if y=='-' else 2 if x=='-' else 0)
   v=-(e if t==prev else o)if t else m if x==y else -mm
   assert v==q['v'];total+=v;prev=t
  assert total==z['score']
 print('PASS',len(cases),'fresh alignments via independent maximal gap-run edge DP, every state and reconstructed affine score')
