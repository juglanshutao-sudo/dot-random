import json,subprocess,itertools,random
from collections import deque
def oracle(s):
 n=len(s);dist=[None]*(n+1);dist[0]=0;q=deque([0])
 while q:
  i=q.popleft()
  for j in range(i+1,n+1):
   v=s[i:j]
   if v==v[::-1] and dist[j] is None:dist[j]=dist[i]+1;q.append(j)
 return dist
if __name__=='__main__':
 rng=random.Random(844)
 cases=[''.join(x)for n in range(9)for x in itertools.product('ab',repeat=n)]
 cases += [''.join(rng.choice('a中🐱é')for _ in range(rng.randrange(81)))for _ in range(64)]+['🐱'*80,'a'*80,'e\u0301e','', 'ab'*40]
 js="const fs=require('fs'),m=require('./model.js');console.log(JSON.stringify(JSON.parse(fs.readFileSync(0)).map(m.solve)))"
 r=json.loads(subprocess.run(['node','-e',js],input=json.dumps(cases),text=True,capture_output=True,check=True).stdout)
 for s,z in zip(cases,r):
  d=oracle(s);assert z['dp']==d and z['cuts']==max(0,d[-1]-1)
  assert ''.join(z['parts'])==s and len(z['parts'])==d[-1] and all(x==x[::-1] for x in z['parts'])
  assert z['a']==list(s)
  for i in range(len(s)):
   for j in range(i,len(s)):assert z['pal'][i][j]==(s[i:j+1]==s[i:j+1][::-1])
 print('PASS',len(cases),'fresh codepoint inputs and every palindrome interval / prefix via independent shortest-path BFS')
