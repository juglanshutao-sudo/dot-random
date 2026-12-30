import sys,json,subprocess,itertools
from pathlib import Path
p=Path(sys.argv[1]).resolve();js="const M=require('./core');console.log(JSON.stringify(Array.from({length:4},(_,i)=>{let p=M.level(i);return [p,M.solve(p)]})))"
data=json.loads(subprocess.check_output(['node','-e',js],cwd=p,text=True));out=[]
def visible(a):return sum(x==max(a[:i+1]) for i,x in enumerate(a))
def fit(a,l,r):return (not l or visible(a)==l) and (not r or visible(a[::-1])==r)
for P,sol in data:
 n=P['n'];L,R,T,B=P['clues'];perms=list(itertools.permutations(range(1,n+1)));opts=[[a for a in perms if fit(a,L[i],R[i])] for i in range(n)];answers=[]
 def visit(rows,cols):
  i=len(rows)
  if i==n:
   if all(fit(c,T[j],B[j]) for j,c in enumerate(cols)):answers.append([x for a in rows for x in a])
   return
  for row in opts[i]:
   if any(row[j] in cols[j] for j in range(n)):continue
   nc=[cols[j]+[row[j]] for j in range(n)]
   # Check only top clue lower bound while rows are being placed.
   if any(T[j] and visible(c)>T[j] for j,c in enumerate(nc)):continue
   visit(rows+[row],nc)
 visit([], [[] for _ in range(n)]);assert len(answers)==1 and answers==sol
 out.append(dict(n=n,solution=answers[0]));print(n,'row permutations and completed column clues unique')
print(json.dumps(out))
