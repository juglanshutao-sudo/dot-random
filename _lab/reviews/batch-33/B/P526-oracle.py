import json,subprocess,random
from pathlib import Path
def cartesian(d):
 stack=[]
 for k,p in sorted(d.items()):
  node={'key':k,'priority':p,'left':None,'right':None}
  child=None
  while stack and (stack[-1]['priority'],stack[-1]['key'])>(p,k):child=stack.pop()
  node['left']=child
  if stack:stack[-1]['right']=node
  stack.append(node)
 return stack[0] if stack else None
def path(t,key):
 a=[]
 while t:
  a.append(t['key'])
  if key==t['key']:return a,True
  t=t['left'] if key<t['key'] else t['right']
 return a,False
rng=random.Random(91822)
cases=[{'seed':s,'ops':[{'op':rng.choice(['+','-','?','split']),'key':rng.randint(-12,12)} for _ in range(95)]} for s in [0,1,4294967295]+[rng.randrange(2**32) for _ in range(28)]]
cases.append({'seed':2,'ops':[{'op':'+','key':i} for i in range(-16,16)]+[{'op':'split','key':i} for i in [-999,-16,0,15,999]]+[{'op':'-','key':i} for i in range(-16,16)]})
js="const fs=require('fs'),m=require('./model.js');console.log(JSON.stringify(JSON.parse(fs.readFileSync(0,'utf8')).map(c=>m.run(c.seed,c.ops))))"
rows=json.loads(subprocess.run(['node','-e',js],input=json.dumps(cases),capture_output=True,text=True,check=True).stdout);count=0
for c,r in zip(cases,rows):
 d={};seed=c['seed']
 for o,t in zip(c['ops'],r['trace']):
  k=o['key'];op=o['op'];p,found=path(cartesian(d),k)
  assert t['path']==p and t['found']==found
  if op=='+' and k not in d:seed=(seed*1664525+1013904223)%(2**32);d[k]=seed
  elif op=='-':d.pop(k,None)
  elif op=='split':assert t['parts']==[cartesian({a:b for a,b in d.items() if a<k}),cartesian({a:b for a,b in d.items() if a>=k})]
  assert t['tree']==cartesian(d) and t['keys']==sorted(d)
  count+=1
 assert r['tree']==cartesian(d)
print('PASS',count,'fresh operations using independent monotonic-stack Cartesian reconstruction and actual pre-operation paths')
