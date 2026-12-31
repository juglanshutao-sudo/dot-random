import json,subprocess,random
def reference(s):
 n=len(s);dp=[[0]*n for _ in range(n)]
 for m in range(1,1<<n):
  idx=[i for i in range(n)if(m>>i)&1];a=''.join(s[i]for i in idx)
  if a==a[::-1]:
   for i in range(idx[0]+1):
    for j in range(idx[-1],n):dp[i][j]=max(dp[i][j],len(idx))
 return dp
def check(s,r,dp):
 assert r['a']==list(s)and r['dp']==dp and r['length']==(dp[0][-1]if dp else 0)
 idx=r['idx'];a=''.join(s[i]for i in idx);assert idx==sorted(set(idx)) and len(a)==r['length'] and a==a[::-1]==r['witness']
if __name__=='__main__':
 rng=random.Random(655);cases=['','🙂','abcdef','甲🐈乙🐈甲','😅a😄a😅','a'*13,'ababababababa']+[''.join(rng.choice('abcd甲🐈')for _ in range(rng.randrange(14)))for _ in range(96)]
 js="const M=require('./model');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0)).map(v=>M.solve(v))))"
 out=json.loads(subprocess.run(['node','-e',js],input=json.dumps(cases,ensure_ascii=False),text=True,capture_output=True,check=True).stdout)
 for s,r in zip(cases,out):check(s,r,reference(s))
 print('PASS 103 fresh random/boundary Unicode strings, exhaustive palindrome subsequences and all containing interval cells, exact witness/codepoints')
