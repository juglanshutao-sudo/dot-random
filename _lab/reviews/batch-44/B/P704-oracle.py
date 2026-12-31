import random,json,subprocess
def traversals(t):
 if t is None:return [],[],[]
 p,i,z=traversals(t['l']);q,j,w=traversals(t['r']);x=t['v'];return [x]+p+q,i+[x]+j,z+w+[x]
def iterative(pre,ino):
 if not pre:return None
 root=dict(v=pre[0],l=None,r=None);stack=[root];i=0
 for v in pre[1:]:
  t=dict(v=v,l=None,r=None);old=stack[-1]
  if i>=len(ino):raise ValueError('invalid')
  if old['v']!=ino[i]:old['l']=t
  else:
   while stack and i<len(ino)and stack[-1]['v']==ino[i]:old=stack.pop();i+=1
   old['r']=t
  stack.append(t)
 if traversals(root)[:2]!=(pre,ino):raise ValueError('invalid')
 return root
def ref(pre,ino):
 t=iterative(pre,ino);p,i,z=traversals(t);trace=[]
 def visit(t,l):
  if t is None:return 0
  a,b,c=traversals(t);size=len(a);k=l+b.index(t['v']);trace.append(dict(v=t['v'],l=l,r=l+size,k=k));visit(t['l'],l);visit(t['r'],k+1);return size
 visit(t,0);return dict(root=t,trace=trace,post=z,pre=p,ino=i)
def gen(labels,rng):
 if not labels:return None
 k=rng.randrange(len(labels));return dict(v=labels[k],l=gen(labels[:k],rng),r=gen(labels[k+1:],rng))
if __name__=='__main__':
 rng=random.Random(704);cases=[[[],[]],[['A','B','C'],['C','A','B']]]
 for _ in range(94):
  n=rng.randrange(61);L=[f'猫{i}'for i in range(n)];rng.shuffle(L);p,i,_=traversals(gen(L,rng));cases.append([p,i])
 for _ in range(40):
  n=rng.randrange(1,10);L=[str(i)for i in range(n)];cases.append([rng.sample(L,n),rng.sample(L,n)])
 js="const M=require('./model');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0)).map(v=>{try{return M.solve(...v)}catch(e){return null}})))"
 out=json.loads(subprocess.run(['node','-e',js],input=json.dumps(cases,ensure_ascii=False),text=True,capture_output=True,check=True).stdout)
 for (p,i),r in zip(cases,out):
  try:ex=ref(p,i)
  except ValueError:ex=None
  assert ex==r,(p,i,r,ex)
 print('PASS 136 fresh valid/random traversal pairs incl Unicode/60/empty; independent iterative stack reconstruction + inverse traversals and per-node interval trace, inconsistent permutations rejected')
