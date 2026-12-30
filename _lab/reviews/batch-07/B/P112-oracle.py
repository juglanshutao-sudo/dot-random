import random,json,subprocess,math
rng=random.Random(95)
cases=[[['add',x]for x in range(100)]+[['remove',x]for x in range(100)], [['add',x]for x in range(100,0,-1)]+[['remove',x]for x in range(100,0,-1)]]
for i in range(30):
 cases.append([[rng.choice(['add','remove','has']),rng.randrange(-45,46)]for _ in range(220)])
js="""const M=require('./model');let d=JSON.parse(require('fs').readFileSync(0,'utf8'));console.log(JSON.stringify(d.map(ops=>{let t=new M.AVL();return ops.map(([op,k])=>{let r=t[op](k);return JSON.parse(JSON.stringify({r,root:t.root,values:t.values()}))})})))"""
o=json.loads(subprocess.run(['node','-e',js],input=json.dumps(cases),text=True,check=True,capture_output=True).stdout)
def inspect(node,require_balance=True,lo=-1000,hi=1000):
 if node is None:return [],0
 k=node['key'];assert lo<k<hi
 l,lh=inspect(node['left'],require_balance,lo,k);r,rh=inspect(node['right'],require_balance,k,hi)
 assert node['h']==1+max(lh,rh)
 if require_balance:assert abs(lh-rh)<=1
 return l+[k]+r,node['h']
rotations=0
for ops,out in zip(cases,o):
 S=set()
 for (op,k),r in zip(ops,out):
  if op=='has':assert r['r']==(k in S)
  else:
   exp=k not in S if op=='add'else k in S;assert r['r']['changed']==exp
   if op=='add':S.add(k)
   else:S.discard(k)
   for log in r['r']['rotations']:
    before,bh=inspect(log['before'],False);after,ah=inspect(log['after'],False);assert before==after
    b,a=log['before'],log['after'];assert b['key']==log['pivot']
    # independently verify rotation exact pivot and preserved side-subtrees
    if log['type']=='L':
     assert a['key']==b['right']['key'] and a['left']['key']==b['key']
     assert a['left']['left']==b['left'] and a['left']['right']==b['right']['left'] and a['right']==b['right']['right']
    else:
     assert a['key']==b['left']['key'] and a['right']['key']==b['key']
     assert a['right']['right']==b['right'] and a['right']['left']==b['left']['right'] and a['left']==b['left']['left']
    rotations+=1
  values,h=inspect(r['root']);assert values==sorted(S)==r['values']
print(sum(len(x)for x in cases),'AVL add/remove/has states,',rotations,'real rotations preserve sorted nodes and exact subtree transfer, BST height and balance invariant all pass')
