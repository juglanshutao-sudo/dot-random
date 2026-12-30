import math,random,json,subprocess
r=random.Random(57);Q=[]
def ref(n):
 def rec(s,b,k):
  if len(s)==2*n:
   if b==0:yield s
   return
  if k<n:yield from rec(s+'(',b+1,k+1)
  if b:yield from rec(s+')',b-1,k)
 return list(rec('',0,0))
for n in range(8):
 for i,s in enumerate(ref(n)):Q.append([n,str(i),s])
for n in [8,20,50,100]:
 count=math.comb(2*n,n)//(n+1)
 for i in range(30):Q.append([n,str(0 if i==0 else count-1 if i==1 else r.randrange(count)),None])
O=json.loads(subprocess.check_output(['node','-e',"const M=require('./model.js');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0)).map(([n,r])=>{let x=M.unrank(n,BigInt(r));return [x,M.rank(x.word)]}),(_,v)=>typeof v==='bigint'?String(v):v))"],input=json.dumps(Q).encode()))
def completion(rem,b):
 if b<0 or b>rem or (rem-b)%2:return 0
 k=(rem-b)//2;return math.comb(rem,k)-(math.comb(rem,k-1) if k else 0)
for (n,rank,word),(u,z) in zip(Q,O):
 total=math.comb(2*n,n)//(n+1);assert int(u['total'])==total==int(z['total'])
 if word is not None:assert u['word']==word
 b=0;v=0
 for i,c in enumerate(u['word']):
  if c==')':v+=completion(2*n-i-1,b+1);b-=1
  else:b+=1
  assert b>=0
 assert b==0 and v==int(rank)==int(z['rank']) and z['word']==u['word']
print('PASS',len(Q),'independent exhaustive lex brackets and ballot closed-form ranks, Catalan up to n100')
