import random,json,subprocess
rng=random.Random(51);cases=[[1,[]],[1,[[0,0]]],[32,[[i,(i+1)%32]for i in range(32)]],[32,[[i,i+1]for i in range(31)]]]
for i in range(150):
 n=rng.randrange(1,33);e=[[a,b]for a in range(n)for b in range(n)if rng.random()<rng.choice([.04,.15,.5])];rng.shuffle(e);cases.append([n,e])
js="""const M=require('./model');let d=JSON.parse(require('fs').readFileSync(0,'utf8'));console.log(JSON.stringify(d.map(([n,e])=>[M.tarjan(n,e),M.kosaraju(n,e)])))"""
o=json.loads(subprocess.run(['node','-e',js],input=json.dumps(cases),text=True,check=True,capture_output=True).stdout)
for (n,e),(a,b)in zip(cases,o):
 # Independent Warshall closure; mutual reach relation classes.
 D=[[i==j or [i,j]in e for j in range(n)]for i in range(n)]
 for k in range(n):
  for i in range(n):
   if D[i][k]:
    for j in range(n):D[i][j]|=D[k][j]
 unseen=set(range(n));groups=[]
 while unseen:
  i=min(unseen);g=[j for j in sorted(unseen)if D[i][j]and D[j][i]];groups.append(g);unseen-=set(g)
 assert a['groups']==b['groups']==groups
 # Every Tarjan trace push discovers unique index, every edge from actual graph, stack pop exact SCC.
 stack=[];pushed=[];finished=[];edges=[]
 for t in a['trace']:
  ev=t['event']
  if ev=='push':assert t['v']not in pushed;pushed.append(t['v']);stack.append(t['v'])
  elif ev=='edge':assert [t['v'],t['w']]in e;edges.append([t['v'],t['w']])
  else:
   g=t['group'];assert stack[-len(g):][::-1]==g;stack=stack[:-len(g)];finished.append(sorted(g))
  assert t['stack']==stack
  for v in pushed:assert t['index'][v]==pushed.index(v) and 0<=t['low'][v]<=t['index'][v]
 assert not stack and sorted(finished)==groups and sorted(edges)==sorted(e)
 finish=[];g2=[]
 for t in b['trace']:
  if t['event']=='finish':finish.append(t['v']);assert t['finish']==finish
  else:g2.append(sorted(t['group']))
 assert sorted(finish)==list(range(n))and sorted(g2)==groups
print(len(cases),'directed graphs, independent Warshall mutual reachability components; exact Tarjan edge/pop/discovery stack and Kosaraju finish/group traces')
