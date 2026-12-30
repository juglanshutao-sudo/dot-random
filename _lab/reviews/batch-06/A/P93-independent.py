import sys,json,random,itertools
from pathlib import Path
import subprocess
p=Path(sys.argv[1]);rows=json.loads((p/'evidence/experiment.json').read_text());assert len(rows)==144
def generate(seed,kind,n,m):
 def chars(n,s):
  nonlocal seed
  out=''
  for _ in range(n):
   seed=(1664525*seed+1013904223)%2**32;out+=s[seed*len(s)//2**32]
  return out
 if kind=='repeat':return 'a'*n,'a'*(m-1)+'b'
 if kind=='mixed':
  pat='a'*(m-1)+('a' if seed%2 else 'b');return chars(n,'aaab'),pat
 return chars(n,'abcd'),chars(m,'abcd')
def check(t,p,a,b):
 # Independent prefix as longest proper matching prefix/suffix, not KMP construction.
 pre=[max(k for k in range(i+1) if p[:k]==p[i+1-k:i+1]) for i in range(len(p))]
 assert b['prefix']==pre
 positions=[];i=-1
 while (i:=t.find(p,i+1))>=0:positions.append(i)
 assert a['positions']==b['positions']==positions
 count=sum(next((j+1 for j in range(len(p)) if t[i+j]!=p[j]),len(p)) for i in range(len(t)-len(p)+1))
 assert count==a['search']
 # Fallback comparisons via prefix table independently known.
 def go(j,ch):
  c=1
  while p[j]!=ch and j:
   j=pre[j-1];c+=1
  return j+1 if p[j]==ch else 0,c
 c=0;j=0
 for ch in t:
  j,k=go(j,ch);c+=k
  if j==len(p):j=pre[-1]
 assert c==b['search']
 pc=sum(go(pre[i-1],p[i])[1] for i in range(1,len(p)))
 assert pc==b['pre']
for row in rows:
 t,pat=generate(row['seed'],row['type'],1000,len(row['pattern']))
 assert (t,pat)==(row['text'],row['pattern'])
 check(t,pat,row['naive'],row['kmp'])
for k in ['random','repeat','mixed']:
 a=[x for x in rows if x['type']==k]
 print(k,len(a),sum(x['naive']['search'] for x in a),sum(x['kmp']['search'] for x in a),sum(x['kmp']['pre'] for x in a))
r=random.Random(354)
cases=[('','x'),('aaaaa','aaa'),('🐱a🐱a🐱','🐱a🐱'),('e\u0301é','é'),('A'*20000,'A'*500),('a'*20000,'a'*499+'b'),('x','long'),('a\0b\0a','\0')]
for _ in range(100):
 cases.append((''.join(r.choices('αa😀中',k=r.randrange(100))),''.join(r.choices('αa😀中',k=r.randrange(1,20)))))
js="const m=require(process.argv[1]);let a=JSON.parse(require('fs').readFileSync(0));console.log(JSON.stringify(a.map(([t,p])=>[m.naive(t,p),m.kmp(t,p)])))"
out=json.loads(subprocess.check_output(['node','-e',js,str((p/'model.js').resolve())],input=json.dumps(cases).encode()))
for (t,pat),(a,b) in zip(cases,out):check(t,pat,a,b)
print('144 archive + 108 extra text-pattern pairs, exact positions/prefix/comparison counts (Unicode code points)')
